"""Count actual outcomes from frozen-grid receipts without touching the execution hash."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path

from lab.full_grid import atomic, count, digest

MAX_FILES = 512
MAX_BYTES = 64 * 1024 * 1024
MAX_LINE = 1024 * 1024


def classify(result, stage):
    row = result.get(stage) or {}
    status = row.get("status")
    if status == "MEASURED_DESCRIPTIVE":
        if row.get("active_bars", 0) <= 0 or row.get("net_return") is None:
            raise ValueError(f"{stage} claims measured without exposure/return")
        return "MEASURED_WITH_EXPOSURE"
    if status in {"NO_ENTRY_EVIDENCE", "WAITING_FUTURE_BARS"}:
        return status
    return result.get("status") or "UNCLASSIFIED"


def scoped_result(root, latest_path):
    latest = json.loads(latest_path.read_text())
    identity = latest["catalog_id"]
    folder = latest_path.parent / identity
    payload = json.loads((folder / "catalog.json").read_text())
    catalog = payload["catalog"]
    if digest(catalog) != identity or payload["catalog_id"] != identity:
        raise ValueError("coverage audit catalog identity mismatch")
    n = count(catalog)
    assets = set(catalog["assets"])
    planned = n * len(assets)
    declared = int(latest["distinct_rank_positions_visited"])
    if planned != int(latest["total_catalog"]) or not 0 <= declared <= planned:
        raise ValueError("coverage audit catalog total mismatch")
    files = sorted(folder.glob("receipts-*.jsonl"), reverse=True)
    total_bytes = 0
    clipped = len(files) > MAX_FILES
    newest = {}
    seen_receipts = 0
    for p in files[:MAX_FILES]:
        total_bytes += p.stat().st_size
        if total_bytes > MAX_BYTES:
            clipped = True
            break
        with p.open("rb") as stream:
            for raw in iter(lambda: stream.readline(MAX_LINE + 1), b""):
                if len(raw) > MAX_LINE:
                    raise ValueError("coverage audit receipt line exceeds limit")
                row = json.loads(raw)
                proof = row.pop("receipt_sha256")
                if digest(row) != proof or row.get("catalog_id") != identity:
                    raise ValueError("coverage audit receipt digest mismatch")
                asset, position = row["asset"], row["position"]
                if asset not in assets or type(position) is not int or not 0 <= position < n:
                    raise ValueError("coverage audit receipt outside catalog")
                key = asset, position
                if key not in newest or row["checked_utc"] > newest[key]["checked_utc"]:
                    newest[key] = row
                seen_receipts += 1
    visited = len(newest)
    if not clipped and visited != declared:
        raise ValueError("coverage audit visited frontier does not match verifiable receipts")

    historical = Counter(classify(row["result"], "retrospective") for row in newest.values())
    forward = Counter(classify(row["result"], "forward") for row in newest.values())
    reasons = Counter(latest["status_by_asset"].values())
    return {
        "scope": str(latest_path.parent.relative_to(root)), "catalog_id": identity,
        "planned": str(planned), "unvisited": str(planned - declared),
        "frontier_visited": declared, "verified_distinct": visited,
        "verified_receipts": seen_receipts, "asset_statuses": dict(sorted(reasons.items())),
        "historical": dict(sorted(historical.items())), "forward": dict(sorted(forward.items())),
        "verification": "PARTIAL_BUDGET" if clipped else "COMPLETE_ACTIVE_CATALOG",
    }


def audit(root, *, expected_scopes=None):
    root = Path(root)
    available = {str(p.parent.relative_to(root)): p for p in root.glob("*/*/latest.json")}
    expected = set(expected_scopes or available)
    missing = sorted(expected - set(available))
    scopes = [scoped_result(root, available[s]) for s in sorted(expected & set(available))]
    complete = bool(scopes) and not missing and all(
        s["verification"] == "COMPLETE_ACTIVE_CATALOG" for s in scopes
    )
    def total(stage, status):
        return sum(s[stage].get(status, 0) for s in scopes)
    return {
        "schema": "quant-full-grid-coverage-v1",
        "scope": "active catalog ids only; descriptive results, not approval",
        "verification": "COMPLETE_ACTIVE_CATALOGS" if complete else "PARTIAL_OR_MISSING",
        "missing_scopes": missing, "scopes": scopes,
        "planned": str(sum(int(s["planned"]) for s in scopes)),
        "verified_distinct": sum(s["verified_distinct"] for s in scopes),
        "historical_with_exposure": total("historical", "MEASURED_WITH_EXPOSURE"),
        "forward_with_exposure": total("forward", "MEASURED_WITH_EXPOSURE"),
        "waiting_future_bars": total("forward", "WAITING_FUTURE_BARS"),
        "research_only": True, "paper_approved": False, "live_allowed": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--config", type=Path, default=Path("config/arena.yaml"))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    import yaml
    base = yaml.safe_load(args.config.read_text())
    expected = [f"{tf}/{side}" for tf in base.get("timeframes", ["4h", "1d"])
                for side in base.get("sides", ["both", "long", "short"])]
    result = audit(args.root, expected_scopes=expected)
    if args.out:
        atomic(args.out, result)
    print(json.dumps({k:v for k,v in result.items() if k != "scopes"}, sort_keys=True))


if __name__ == "__main__":
    main()
