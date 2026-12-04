"""Content-addressed disposable Arena snapshots, separate from PAPER state.

A scope pointer is only a cache hint. An exact payload digest is verified on
restore. Missing/mismatched snapshots fall back to the original cache route;
no cache key, research archive or Git history is remotely deleted.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
import re
import tempfile

from scripts.arena_cache_snapshot import fingerprint

SCOPE = re.compile(r"(1d|4h)-(both|long|short)")
DIGEST = re.compile(r"[0-9a-f]{64}")
SCHEMA = "arena-content-cache-v1"


def valid_day(day):
    return isinstance(day, str) and bool(re.fullmatch(r"[0-9]{8}", day)) and datetime.strptime(day, "%Y%m%d").strftime("%Y%m%d") == day


def keys(scope, day, digest):
    if not isinstance(scope, str) or not SCOPE.fullmatch(scope) or not valid_day(day) or not isinstance(digest, str) or not DIGEST.fullmatch(digest):
        raise ValueError("Invalid Arena cache identity")
    tf = scope.split("-")[0]
    return f"arena-data-{tf}-content-v1-{digest}", f"arena-pointer-v1-{scope}-{day}-{digest}"


def pointer(root, path, scope, day):
    digest = fingerprint(root)
    key, pointer_key = keys(scope, day, digest)
    manifest = {"schema": SCHEMA, "scope": scope, "day": day, "digest": digest}
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.parent.is_symlink() or path.is_symlink():
        raise ValueError("Unsupported pointer location")
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(manifest, separators=(",", ":")) + "\n")
    tmp.replace(path)
    return {"key": key, "pointer_key": pointer_key, "digest": digest, "day": day}


def read_pointer(path, scope, day, matched=None):
    path = Path(path)
    if path.is_symlink() or path.parent.is_symlink() or path.stat().st_size > 2048:
        raise ValueError("Unsupported pointer")
    obj = json.loads(path.read_text())
    if not isinstance(obj, dict) or set(obj) != {"schema", "scope", "day", "digest"} or obj["schema"] != SCHEMA or obj["scope"] != scope:
        raise ValueError("Mismatched cache pointer scope/schema")
    key, pointer_key = keys(scope, obj["day"], obj["digest"])
    if not valid_day(day) or obj["day"] > day:
        raise ValueError("Future cache pointer")
    if matched is not None and matched != pointer_key:
        raise ValueError("Pointer key does not match authenticated scope and digest")
    return {"key": key, "pointer_key": pointer_key, "digest": obj["digest"], "day": obj["day"]}


def verify(root, expected):
    try:
        return bool(DIGEST.fullmatch(expected)) and fingerprint(root) == expected
    except (OSError, ValueError, TypeError):
        return False


def legacy_eligible(scope, matched):
    return bool(SCOPE.fullmatch(scope) and re.fullmatch(r"arena-data-" + re.escape(scope) + r"-[0-9]+", matched))


def quarantine(root):
    """Move unusable/partial *local runner* cache aside before legacy restore."""
    root = Path(root)
    if root.exists() or root.is_symlink():
        dest = Path(tempfile.mkdtemp(prefix="arena-unverified-cache-", dir=root.parent)) / "cache"
        root.rename(dest)


def emit(values):
    output = os.environ.get("GITHUB_OUTPUT")
    for key, value in values.items():
        s = f"{key}={value}\n"
        if output:
            with open(output, "a") as f:
                f.write(s)
        else:
            print(s.rstrip())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=("prepare", "read", "verify", "legacy-eligible", "quarantine"))
    ap.add_argument("--scope", default="")
    ap.add_argument("--day", default="")
    ap.add_argument("--digest", default="")
    ap.add_argument("--matched", default="")
    ap.add_argument("--root", type=Path, default=Path("data/cache"))
    ap.add_argument("--pointer", type=Path, default=Path("data/arena-cache-pointer/pointer.json"))
    args = ap.parse_args()
    if args.action == "prepare":
        try:
            result = pointer(args.root, args.pointer, args.scope, args.day)
        except (OSError, ValueError, TypeError):
            print("Cache not comparable; legacy save remains available")
            return
        emit(result)
        print("ARENA_CACHE_PREPARED " + result["key"])
    elif args.action == "read":
        try:
            emit(read_pointer(args.pointer, args.scope, args.day, args.matched))
        except (OSError, ValueError, TypeError, KeyError):
            print("Cache pointer missing/invalid; legacy restore remains available")
    elif args.action == "verify":
        valid = verify(args.root, args.digest)
        emit({"valid": str(valid).lower()})
        print("ARENA_CACHE_DIGEST " + ("verified" if valid else "unverified"))
    elif args.action == "legacy-eligible":
        emit({"eligible": str(legacy_eligible(args.scope, args.matched)).lower()})
    else:
        quarantine(args.root)


if __name__ == "__main__":
    main()
