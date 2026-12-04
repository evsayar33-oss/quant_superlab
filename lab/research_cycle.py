"""Resource-aware orchestration of existing research engines (never trades).

Reuse one freshly loaded native panel per timeframe. Scheduling budgets and
telemetry are deliberately outside the hashed strategy/engine definitions:
no rank, strategy identity, price, registration or acceptance gate is changed.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
import time

import pandas as pd

from lab import factor_expansion as factor, full_grid as grid, native_challenger_grid as challenger
from lab.engine import Costs

MIB = 1024 ** 2
GIB = 1024 ** 3
BASE_GRID_SECONDS = 60
EXTRA_GRID_SECONDS = 360  # at most six extra minutes in the existing daily job
MAX_SCOPE_SECONDS = 180
BASE_SMALL_SECONDS = 15


def available_memory():
    """Conservative available memory: OS plus any finite cgroup headroom."""
    values = []
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                values.append(int(line.split()[1]) * 1024)
                break
    except (OSError, ValueError, IndexError):
        pass
    for limit, used in (("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory.current"),
                        ("/sys/fs/cgroup/memory/memory.limit_in_bytes", "/sys/fs/cgroup/memory/memory.usage_in_bytes")):
        try:
            values.append(max(0, int(Path(limit).read_text()) - int(Path(used).read_text())))
        except (OSError, ValueError):
            pass
    return min(values) if values else None


def resource_snapshot(root):
    root = Path(root)
    root.mkdir(parents=True, exist_ok=True)
    return {"disk_free_bytes": shutil.disk_usage(root).free,
            "memory_available_bytes": available_memory()}


def read_json(path):
    try:
        return json.loads(Path(path).read_text())
    except (OSError, ValueError):
        return None


def guardian_headroom(report, now):
    """Only dated, complete measured data can increase the baseline budget."""
    if not isinstance(report, dict):
        return False, "GUARDIAN_MISSING"
    try:
        observed = grid.utc(report["observed_at"])
        age = (grid.utc(now) - observed).total_seconds()
        if not 0 <= age <= 48 * 3600:
            return False, "GUARDIAN_STALE_OR_FUTURE"
        if report.get("errors") != [] or type(report.get("archive_pending")) is not int or report["archive_pending"] != 0:
            return False, "GUARDIAN_INCOMPLETE_OR_ARCHIVE_BACKLOG"
        m = report["metrics"]
        # These are operational margins, not account billing or GitHub limits.
        bounds = {"repository_bytes": 500 * MIB, "cache_bytes": 6 * GIB, "artifact_bytes": 300 * MIB}
        if any(type(m.get(k)) is not int or not 0 <= m[k] < v for k, v in bounds.items()):
            return False, "GUARDIAN_HEADROOM_NOT_VERIFIED"
    except (KeyError, TypeError, ValueError):
        return False, "GUARDIAN_UNREADABLE"
    return True, "GUARDIAN_HEADROOM_VERIFIED"


def plan(scopes, audit, guardian, resources, now):
    """Balanced extra time based only on differential verified coverage.

    No return, ranking, historical winner or direction preference can influence
    the allocation; all scopes retain their previous minimum time budget.
    """
    scopes = tuple(scopes)
    if not scopes or len(set(scopes)) != len(scopes):
        raise ValueError("distinct research scopes required")
    seconds = {scope: BASE_GRID_SECONDS for scope in scopes}
    ok, reason = guardian_headroom(guardian, now)
    disk, ram = resources.get("disk_free_bytes"), resources.get("memory_available_bytes")
    measured = type(disk) is int and type(ram) is int and disk >= 6 * GIB and ram >= 2 * GIB
    previous = {}
    if isinstance(audit, dict) and isinstance(audit.get("scopes"), list):
        for row in audit["scopes"]:
            if (isinstance(row, dict) and row.get("verification") == "COMPLETE_ACTIVE_CATALOG"
                    and isinstance(row.get("scope"), str)
                    and type(row.get("verified_distinct")) is int and row["verified_distinct"] >= 0):
                previous[row["scope"]] = row["verified_distinct"]
    # Unknown coverage is not assumed to be zero: use neutral weighting.
    weights = {s: 1.0 for s in scopes}
    if all(s in previous for s in scopes):
        peak = max(previous[s] for s in scopes)
        weights = {s: min(4.0, (peak + 1) / (previous[s] + 1)) for s in scopes}
    if ok and measured:
        # Allocate deterministic 5-second credits, respecting the per-scope cap.
        # Weighted round robin uses assigned extra time, not measured profit.
        for _ in range(EXTRA_GRID_SECONDS // 5):
            candidates = [s for s in scopes if seconds[s] + 5 <= MAX_SCOPE_SECONDS]
            if not candidates:
                break
            s = min(candidates, key=lambda x: ((seconds[x] - BASE_GRID_SECONDS) / weights[x], x))
            seconds[s] += 5
    expanded = ok and measured
    return {"mode": "HEADROOM_EXPANDED" if expanded else "BASELINE",
            "guardian_status": reason, "resources": resources,
            "grid_seconds": seconds, "verified_distinct_before": previous,
            "coverage_weights": weights, "factor_seconds": 30 if expanded else BASE_SMALL_SECONDS,
            "factor_max_work": 16 if expanded else 8,
            "challenger_seconds": 30 if expanded else BASE_SMALL_SECONDS,
            "challenger_max_trials": 48 if expanded else 24,
            "research_only": True, "paper_approved": False, "live_allowed": False}


def config_for(base, tf):
    cfg = {k: dict(v) if isinstance(v, dict) else v for k, v in base.items()}
    for k, v in (base.get("by_timeframe", {}).get(tf) or {}).items():
        cfg[k] = {**(cfg.get(k) or {}), **v} if isinstance(v, dict) else v
    cfg["timeframe"] = tf
    return cfg


def critical_pressure(resources):
    disk, ram = resources.get("disk_free_bytes"), resources.get("memory_available_bytes")
    return ((type(disk) is int and disk < GIB) or
            (type(ram) is int and ram < 512 * MIB))


def run_cycle(base, assets, fallback_costs, out, challenger_state,
              challenger_receipts, guardian, loader, *, now=None, measure=resource_snapshot):
    out = Path(out)
    timeframes = tuple(base.get("timeframes", ["4h", "1d"]))
    sides = tuple(base.get("sides", ["both", "long", "short"]))
    scopes = [f"{tf}/{side}" for tf in timeframes for side in sides]
    started = time.monotonic()
    now_fn = (lambda: grid.utc(now)) if now is not None else (lambda: pd.Timestamp.now(tz="UTC"))
    budget = plan(scopes, read_json(out / "coverage-audit.json"), guardian, measure(out), now_fn())
    report = {"schema": "quant-research-cycle-v1", "started_utc": now_fn().isoformat(),
              "budget": budget, "panel_loads": {}, "scopes": {}, "factor": {}, "challenger": {},
              "errors": [], "research_only": True, "paper_approved": False, "live_allowed": False}

    def save():
        report["elapsed_seconds"] = round(time.monotonic() - started, 3)
        report["resources_after"] = measure(out)
        grid.atomic(out / "research-cycle-latest.json", report)

    def invoke(lane, key, fn):
        t = time.monotonic()
        try:
            result = fn()
            report[lane][key] = {**result, "elapsed_seconds": round(time.monotonic() - t, 3)}
        except Exception as exc:
            report["errors"].append({"lane": lane, "scope": key,
                                     "error": f"{type(exc).__name__}: {exc}"[:240]})
        save()

    for tf in timeframes:
        if critical_pressure(measure(out)):
            report["errors"].append({"lane": "capacity", "scope": tf, "error": "MEASURED_CRITICAL_RESOURCE_PRESSURE"})
            save()
            break
        cfg = config_for(base, tf)
        t = time.monotonic()
        try:
            panel, costs = loader(cfg, False)
            source_status = "NATIVE_PANEL_LOADED"
        except Exception as exc:
            panel, costs = None, fallback_costs
            source_status = f"SOURCE_UNAVAILABLE:{type(exc).__name__}"
        snapshot_time = now_fn()  # after the actual fetch; no retroactive registration
        report["panel_loads"][tf] = {"attempts": 1, "status": source_status,
                                     "elapsed_seconds": round(time.monotonic() - t, 3),
                                     "snapshot_utc": snapshot_time.isoformat()}
        save()

        for side in sides:
            scope = f"{tf}/{side}"
            if critical_pressure(measure(out)):
                report["errors"].append({"lane": "capacity", "scope": scope, "error": "MEASURED_CRITICAL_RESOURCE_PRESSURE"})
                save()
                return report
            previous = read_json(out / tf / side / "latest.json")
            def advance_grid():
                result = grid.run_slice(panel, costs, {**cfg, "side": side}, assets, out,
                                        now=snapshot_time, seconds=budget["grid_seconds"][scope])
                # Do not mistake new catalog epochs or repeat evaluations for unique research.
                if (isinstance(previous, dict) and previous.get("catalog_id") == result["catalog_id"]
                        and type(previous.get("distinct_rank_positions_visited")) is int):
                    result["new_distinct"] = (result["distinct_rank_positions_visited"] -
                                              previous["distinct_rank_positions_visited"])
                else:
                    result["new_distinct"] = None
                return result
            invoke("scopes", scope, advance_grid)
        if critical_pressure(measure(out)):
            report["errors"].append({"lane": "capacity", "scope": tf, "error": "MEASURED_CRITICAL_RESOURCE_PRESSURE"})
            save()
            return report
        invoke("factor", tf, lambda: factor.cycle(
            panel, costs, assets, out / "factor-expansion", tf, now=snapshot_time,
            seconds=budget["factor_seconds"], max_work=budget["factor_max_work"]))
        invoke("challenger", tf, lambda: challenger.cycle(
            panel, costs, assets, challenger_state, tf, snapshot_time,
            seconds=budget["challenger_seconds"], max_trials=budget["challenger_max_trials"],
            receipt_root=challenger_receipts))
    save()
    return report


def main():
    from run import load_yaml, universe, arena_panel
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--challenger-state", type=Path, required=True)
    ap.add_argument("--challenger-receipts", type=Path, required=True)
    ap.add_argument("--guardian-report", type=Path, required=True)
    args = ap.parse_args()
    base = load_yaml("config/arena.yaml")
    u = universe(base["universe"])
    report = run_cycle(base, u["tickers"], Costs(**u.get("costs", {})), args.out,
                       args.challenger_state, args.challenger_receipts, read_json(args.guardian_report), arena_panel)
    print(grid.canonical(report), flush=True)
    if report["errors"]:
        raise SystemExit("RESEARCH_CYCLE_INCOMPLETE")


if __name__ == "__main__":
    main()
