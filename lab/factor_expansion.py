"""Small, interpretable coverage-first trials on the same real candle panel."""
from __future__ import annotations

from dataclasses import asdict, replace
from itertools import product
import hashlib
import json
from pathlib import Path
import time

import pandas as pd

from lab import full_grid as grid, rules
from lab.engine import Costs

VERSION = "arena-factor-expansion-v1"
TECH = ("ema_cross_9_21", "breakout_20")
FACTORS = ("control", "volume_z20", "volume_pct20", "typical_price_vwap20")
EXITS = (0, 18)
LOOKBACK_BARS = 240
MIN_HISTORY_BARS = 96
MIN_READY_BARS = 24
FORWARD_BARS = 12


def variants():
    return [{"technical": t, "factor": f, "exit_id": e, "size_id": 0}
            for t, f, e in product(TECH, FACTORS, EXITS)]


def signals(q, variant):
    c, h, l, v = q.c, q.h, q.l, q.v
    tech = variant["technical"]
    if tech == "ema_cross_9_21":
        avg = c.ewm(span=9, adjust=False, min_periods=21).mean()
        slow = c.ewm(span=21, adjust=False, min_periods=21).mean()
        above, below = avg > slow, avg < slow
        long, short = above & below.shift(1, fill_value=False), below & above.shift(1, fill_value=False)
        exit_l, exit_s = below, above
    elif tech == "breakout_20":
        long = c > h.shift(1).rolling(20).max()
        short = c < l.shift(1).rolling(20).min()
        exit_l, exit_s = c < l.shift(1).rolling(10).min(), c > h.shift(1).rolling(10).max()
    else:
        raise ValueError("unregistered technical family")
    factor = variant["factor"]
    if factor == "volume_z20":
        prev = v.shift(1).rolling(20)
        sd = prev.std(ddof=0)
        z = (v - prev.mean()) / sd.where(sd > 0)
        long, short = long & (z >= 1), short & (z >= 1)
    elif factor == "volume_pct20":
        mean = v.shift(1).rolling(20).mean()
        pct = v / mean.where(mean > 0) - 1
        long, short = long & (pct >= 0.25), short & (pct >= 0.25)
    elif factor == "typical_price_vwap20":
        # A candle-based volume-weighted reference, not participant cost basis.
        vol = v.shift(1).rolling(20).sum()
        vwap = (((h + l + c) / 3 * v).shift(1).rolling(20).sum() / vol.where(vol > 0))
        long, short = long & (c > vwap), short & (c < vwap)
    elif factor != "control":
        raise ValueError("unregistered numeric factor")
    return rules.Signals(long, exit_l, short, exit_s)


def restrict(q, index):
    def cut(x):
        return x.reindex(index) if isinstance(x, (pd.Series, pd.DataFrame)) else x

    return replace(q, **{k: cut(getattr(q, k)) for k in ("o","h","l","c","v","bench","rf_annual","fx","member")},
                   **{g: {k: cut(x) for k, x in getattr(q,g).items()} for g in ("extra","fund","macro")})


def measured(q, v, costs, registered=None):
    s = signals(q, v)
    if registered is not None:
        s = grid.future_signals(s, q, registered)
    stress = replace(costs, commission=2 * costs.commission, slippage=2 * costs.slippage)
    return {"base": grid.metrics(q, s, v, "both", costs, registered),
            "fee_slippage_2x": grid.metrics(q, s, v, "both", stress, registered)}


def paired(q, v, costs, registered=None):
    trial = measured(q, v, costs, registered)
    if v["factor"] == "control":
        return trial
    # Match the identical source snapshot, engine, warmup, cut and risk policy.
    control = measured(q, {**v, "factor": "control"}, costs, registered)
    trial["control_same_window"] = control
    for case in ("base", "fee_slippage_2x"):
        one, ref = trial[case], control[case]
        trial[case]["delta_vs_control_net_return"] = (
            one["net_return"] - ref["net_return"]
            if one.get("net_return") is not None and ref.get("net_return") is not None
            else None
        )
    return trial


def cycle(panel, costs, assets, root, timeframe, *, now, seconds=15, max_work=8):
    """Advance exactly reproducible experiments with separate new/revisit lanes."""
    root = Path(root)
    now = grid.utc(now)
    names = sorted(set(assets))
    spec = variants()
    definition = {"version": VERSION, "timeframe": timeframe, "assets": names, "variants": spec,
                  "costs": asdict(costs), "forward_bars": FORWARD_BARS,
                  "execution_sha256": grid.engine_hash(),
                  "research_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  "history_bars": MIN_HISTORY_BARS, "warmup": MIN_READY_BARS}
    tag = grid.digest(definition)
    loc = root / timeframe / tag
    loc.mkdir(parents=True, exist_ok=True)
    file = loc / "state.json"
    old = json.loads(file.read_text()) if file.exists() else None
    state = old or {"definition": definition, "frozen_utc": now.isoformat(),
                    "next": 0, "cells": {}, "asset_status": {}}
    if state["definition"] != definition:
        raise ValueError("factor experiment definition changed")
    # Interleave assets *within* each variant so one active asset cannot dominate.
    jobs = [(a, spec[(offset + i) % len(spec)])
            for offset in range(len(spec)) for i, a in enumerate(names)]
    cache = {}

    def prepare(a):
        if a not in cache:
            cache[a] = (grid.strict_panel(panel, a, now) if panel is not None
                        else (None, "WAITING_SOURCE"))
        q, cause = cache[a]
        if q is None or len(q.index) < MIN_READY_BARS:
            state["asset_status"][a] = cause or "WAITING_CAUSAL_WARMUP"
            return None
        state["asset_status"][a] = "OBSERVED_NATIVE_CANDLES"
        return q

    deadline = time.monotonic() + seconds
    evaluated = advances = 0
    # Refresh the oldest preregistrations first, but leave half the work for new hypotheses.
    pending = sorted(((int(k), row) for k,row in state["cells"].items()
                      if row["forward_status"] in {"WAITING_FUTURE_BARS","WAITING_SOURCE","SOURCE_PREFIX_UNAVAILABLE"}),
                     key=lambda x: (x[1].get("last_checked", ""), x[0]))
    for pos, row in pending[:max_work // 2]:
        if time.monotonic() >= deadline:
            break
        a, v = jobs[pos]
        q = prepare(a)
        row["last_checked"] = now.isoformat()
        if q is None:
            row["forward_status"] = "WAITING_SOURCE"
            continue
        idx = pd.DatetimeIndex(pd.to_datetime(q.index, utc=True))
        origin, anchor, reg = (grid.utc(row[k]) for k in ("start", "anchor", "registered"))
        if origin not in idx or anchor not in idx:
            row["forward_status"] = "SOURCE_PREFIX_UNAVAILABLE"
            continue
        q = restrict(q, q.index[idx >= origin])
        if grid.fingerprint(q, anchor) != row["prefix_sha256"]:
            row["forward_status"] = "SOURCE_PREFIX_REVISED"
            continue
        idx = pd.DatetimeIndex(pd.to_datetime(q.index, utc=True))
        post = q.index[idx > reg]
        if len(post) < FORWARD_BARS:
            row["forward_status"] = "WAITING_FUTURE_BARS"
            continue
        q = restrict(q, q.index[q.index <= post[FORWARD_BARS - 1]])
        row["forward"] = paired(q, v, costs, reg)
        row["forward_through"] = grid.utc(post[FORWARD_BARS - 1]).isoformat()
        row["forward_status"] = row["forward"]["base"]["status"]
        advances += 1

    # No-data positions remain in the exact catalogue. A persistent cyclic
    # cursor retries them without erasing any existing measurement.
    for _ in jobs:
        if evaluated >= max_work - len(pending[:max_work//2]) or time.monotonic() >= deadline:
            break
        pos = state["next"] % len(jobs)
        state["next"] = (pos + 1) % len(jobs)
        if str(pos) in state["cells"]:
            continue
        a, v = jobs[pos]
        q = prepare(a)
        if q is None:
            continue
        archive = Path("_shared_native") / timeframe / grid.digest(a)[:20] / (
            grid.fingerprint(q,q.index[-1]) + ".json.gz")
        shared = root.parent / archive
        q = restrict(q, q.index[-LOOKBACK_BARS:])
        start, anchor = grid.utc(q.index[0]).isoformat(), grid.utc(q.index[-1]).isoformat()
        snap = {"asset": a, "variant": v, "registered": now.isoformat(),
                "start": start, "anchor": anchor, "prefix_sha256": grid.fingerprint(q,anchor),
                "forward_status": "WAITING_FUTURE_BARS",
                "shared_archive": str(archive) if shared.is_file() else None}
        if len(q.index) >= MIN_HISTORY_BARS:
            snap["retrospective"] = paired(q, v, costs)
        else:
            snap["retrospective"] = {"base": {"status": "HISTORY_TOO_SHORT_FORWARD_REGISTERED"}}
        state["cells"][str(pos)] = snap
        evaluated += 1

    report = {"catalog_id": tag, "planned": len(jobs), "new_started": evaluated,
              "forward_completed": advances, "registered": len(state["cells"]),
              "historical_with_exposure": sum(
                  r["retrospective"]["base"]["status"] == "MEASURED_DESCRIPTIVE"
                  for r in state["cells"].values()),
              "forward_with_exposure": sum(
                  r["forward_status"] == "MEASURED_DESCRIPTIVE" for r in state["cells"].values()),
              "historical_matched_control": sum(
                  r["retrospective"]["base"].get("delta_vs_control_net_return") is not None
                  for r in state["cells"].values()),
              "status_counts": pd.Series([r["forward_status"] for r in state["cells"].values()],
                                         dtype="object").value_counts().to_dict(),
              "source_status": state["asset_status"],"research_only":True,
              "paper_approved":False,"live_allowed":False}
    grid.atomic(file, state)
    grid.atomic(root / timeframe / "latest.json", report)
    return report


def main():
    """Run on the panel already loaded by the current independent grid."""
    import argparse
    from run import load_yaml, universe, arena_panel
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--seconds", type=int, default=60)
    a = parser.parse_args()
    base = load_yaml("config/arena.yaml")
    assets = universe(base["universe"])["tickers"]
    failed = []
    for tf in base.get("timeframes", ["4h", "1d"]):
        cfg = {k: dict(v) if isinstance(v, dict) else v for k,v in base.items()}
        for k,v in (base.get("by_timeframe",{}).get(tf) or {}).items():
            cfg[k] = {**(cfg.get(k) or {}), **v} if isinstance(v, dict) else v
        cfg["timeframe"] = tf
        try:
            p, costs = arena_panel(cfg, False)
        except Exception as exc:
            p = None
            costs = Costs(**universe(base["universe"]).get("costs", {}))
            print("Source unavailable", tf, type(exc).__name__)
        for side in base.get("sides", ["both","long","short"]):
            print(grid.canonical(grid.run_slice(p, costs, {**cfg,"side":side}, assets,
                                               a.out, seconds=a.seconds)), flush=True)
        try:
            print(grid.canonical(cycle(p, costs, assets, a.out / "factor-expansion", tf,
                                       now=pd.Timestamp.now(tz="UTC"))), flush=True)
        except Exception as exc:
            failed.append(f"{tf}:{type(exc).__name__}:{exc}")
    if failed:
        raise SystemExit("FACTOR_EXPANSION_UNVERIFIED " + "; ".join(failed))


if __name__ == "__main__":
    main()
