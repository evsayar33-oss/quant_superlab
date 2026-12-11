"""Read-only, fail-closed evidence lifecycle planner. No deletion API exists.

Inventory is supplied by a repository-specific producer/consumer audit; a plan
is not a deletion permit. Shared dependencies are marked transitively.
"""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import re
from pathlib import Path

SCHEMA = "guardian.evidence-lifecycle.v1"
NEGATIVE = {"terminal_negative"}
PROTECTED = {"positive", "active", "insufficient", "unknown", "shared",
             "source", "audit", "checkpoint", "ledger", "consumer_receipt"}
KINDS = NEGATIVE | PROTECTED | {"rebuildable_cache", "exact_duplicate"}
HASH = re.compile(r"[0-9a-f]{64}")

def utc(value):
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if dt.tzinfo is None:
        raise ValueError("timezone required")
    return dt.astimezone(timezone.utc)

def digest_ok(value):
    return isinstance(value, str) and HASH.fullmatch(value) is not None

def plan(inventory, now):
    if inventory.get("schema") != SCHEMA or now.tzinfo is None:
        raise ValueError("invalid inventory schema/time")
    records = inventory.get("records")
    if not isinstance(records, list):
        raise ValueError("records required")
    by_id = {}
    for item in records:
        i = item.get("id")
        if not isinstance(i, str) or not i or i in by_id:
            raise ValueError("missing or duplicate identity")
        by_id[i] = item
    missing = set()
    for item in records:
        deps = item.get("depends_on")
        if not isinstance(deps, list) or not all(isinstance(d, str) for d in deps):
            raise ValueError("explicit dependency list required")
        missing.update(d for d in deps if d not in by_id)
    roots = set()
    for i, item in by_id.items():
        kind = item.get("kind")
        if kind not in KINDS or kind in PROTECTED or item.get("pinned") is not False:
            roots.add(i)
    protected = set(roots)
    stack = list(roots)
    while stack:
        i = stack.pop()
        for d in by_id[i]["depends_on"]:
            if d in by_id and d not in protected:
                protected.add(d)
                stack.append(d)
    # Reverse references from ALL records block retirement, not only roots.
    referenced = {d for item in records for d in item["depends_on"]}
    complete = (inventory.get("inventory_complete") is True
                and inventory.get("consumer_graph_complete") is True
                and inventory.get("consumer_versions_pinned") is True
                and digest_ok(inventory.get("source_manifest_sha256"))
                and not missing)
    decisions = []
    for i, item in sorted(by_id.items()):
        kind = item.get("kind")
        action, reason = "KEEP", "unknown_or_protected"
        age = None
        try:
            age = (now - utc(item["terminal_at"])).total_seconds() / 86400
        except (KeyError, TypeError, ValueError, AttributeError):
            pass
        proof = item.get("proof") or {}
        size = item.get("bytes")
        size_ok = type(size) is int and size >= 0
        if not complete:
            reason = "incomplete_inventory_or_consumer_graph"
        elif i in protected or i in referenced:
            reason = "pinned_or_referenced"
        elif not size_ok or not digest_ok(item.get("sha256")):
            reason = "invalid_size_or_identity"
        elif age is None or age < 0:
            reason = "unknown_or_future_terminal_time"
        elif kind == "terminal_negative":
            # Never infer terminal negativity from age, absence, or no trades.
            if proof.get("terminal_verified") is not True:
                reason = "terminal_not_verified"
            elif age < 30:
                reason = "recent_terminal_evidence"
            elif age < 90:
                action, reason = "LOSSLESS_COMPRESSION_REVIEW", "closed_negative_30d"
            elif not (proof.get("negative_index_id") in protected
                      and proof.get("negative_index_id") != i
                      and by_id[proof["negative_index_id"]].get("kind") in {"audit", "consumer_receipt"}
                      and digest_ok(proof.get("negative_index_sha256"))
                      and by_id[proof["negative_index_id"]].get("sha256") == proof["negative_index_sha256"]
                      and proof.get("summary_independently_verified") is True
                      and proof.get("retention_reviewed") is True
                      and proof.get("holdout_and_research_dependence_clear") is True):
                action, reason = "LOSSLESS_COMPRESSION_REVIEW", "summary_or_dependency_proof_missing"
            elif age < 180:
                action, reason = "COMPACT_SUMMARY_REVIEW", "closed_negative_90d"
            else:
                action, reason = "MINIMAL_MEMORY_REVIEW", "closed_negative_180d"
        elif kind in {"rebuildable_cache", "exact_duplicate"}:
            survivor = by_id.get(proof.get("survivor_id"))
            if (age >= 7 and survivor and survivor["id"] != i
                and survivor["id"] in protected
                and proof.get("cold_restore_verified") is True
                and proof.get("retention_reviewed") is True
                and digest_ok(survivor.get("sha256"))
                and (kind != "exact_duplicate" or survivor["sha256"] == item["sha256"])
                and (kind != "rebuildable_cache" or proof.get("rebuild_semantic_parity") is True)):
                action, reason = "RECLAIM_REVIEW", "verified_protected_survivor"
            else:
                reason = "rebuild_or_duplicate_proof_missing"
        decisions.append({"id": i, "kind": kind, "action": action, "reason": reason,
                          "bytes": size if size_ok else None, "age_days": age,
                          "delete_authorized": False})
    actions = {}
    for d in decisions:
        row = actions.setdefault(d["action"], {"count": 0, "source_bytes": 0, "unknown_sizes": 0})
        row["count"] += 1
        if d["bytes"] is None:
            row["unknown_sizes"] += 1
        else:
            row["source_bytes"] += d["bytes"]
    return {"schema": SCHEMA, "inventory_sha256": hashlib.sha256(
                json.dumps(inventory, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest(),
            "observed_at": now.isoformat(), "inventory_complete": complete,
            "missing_dependencies": sorted(missing), "actions": actions,
            "decisions": decisions, "actual_reclaimed_bytes": 0,
            "delete_authorized": False, "mode": "READ_ONLY_PLAN"}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    args = parser.parse_args()
    print(json.dumps(plan(json.loads(args.inventory.read_text()), datetime.now(timezone.utc)), indent=2, allow_nan=False))

if __name__ == "__main__":
    main()
