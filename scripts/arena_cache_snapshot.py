"""Fingerprint disposable market-data cache contents without changing files.

Arena and the current workflows restoring its prefix refresh with
LAB_CACHE_HOURS=0. Cache mtimes are not input data for these readers.
A missing or unreadable comparison leaves the ordinary save enabled.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
from datetime import datetime, timedelta, timezone


def generation(now=None, days=1):
    """UTC-aligned immutable cache generation, never a data freshness window."""
    if days not in (1, 2):
        raise ValueError("unsupported cache generation cadence")
    now = datetime.now(timezone.utc) if now is None else now
    if now.tzinfo is None:
        raise ValueError("timezone-aware UTC clock required")
    day = now.astimezone(timezone.utc).date()
    epoch = datetime(1970, 1, 1, tzinfo=timezone.utc).date()
    return (day - timedelta(days=(day - epoch).days % days)).strftime("%Y%m%d")


def fingerprint(root):
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("missing or unsupported cache root")
    records = []
    for path in sorted(root.rglob("*")):
        info = path.lstat()
        if stat.S_ISDIR(info.st_mode):
            continue
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("unsupported cache entry")
        with path.open("rb") as file:
            digest = hashlib.file_digest(file, "sha256").hexdigest()
        after = path.stat()
        if (info.st_ino, info.st_size, info.st_mtime_ns) != (
            after.st_ino, after.st_size, after.st_mtime_ns
        ):
            raise ValueError("cache entry changed during comparison")
        records.append([path.relative_to(root).as_posix(), stat.S_IMODE(info.st_mode), digest])
    if not records:
        raise ValueError("empty cache")
    return hashlib.sha256(json.dumps(records, separators=(",", ":")).encode()).hexdigest()


def redundant(root, baseline, matched_key, scope):
    # The first snapshot of a scope must be saved even if the broad fallback
    # supplied the exact bytes. Never let a different scope replace this seed.
    if not re.fullmatch(re.escape(scope) + r"[0-9]+", matched_key):
        return False
    try:
        prior = Path(baseline).read_text().strip()
        return bool(prior) and prior == fingerprint(root)
    except (OSError, ValueError):
        return False


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("phase", choices=("capture", "compare", "generation"))
    parser.add_argument("baseline", type=Path, nargs="?")
    parser.add_argument("--root", type=Path, default=Path("data/cache"))
    parser.add_argument("--days", type=int, default=1)
    args = parser.parse_args()
    if args.phase == "generation":
        print(generation(days=args.days))
        return
    if args.baseline is None:
        parser.error("cache comparison requires baseline path")
    if args.phase == "capture":
        try:
            args.baseline.write_text(fingerprint(args.root) + "\n")
        except (OSError, ValueError) as exc:
            print(f"Market-data cache comparison unavailable: {type(exc).__name__}")
    else:
        same = redundant(args.root, args.baseline, os.environ.get("RESTORED_KEY", ""),
                         os.environ["ARENA_CACHE_SCOPE"])
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            out.write(f"redundant={str(same).lower()}\n")
        print("Market-data cache unchanged; reusing restored snapshot" if same
              else "Market-data cache changed or not comparable; retaining normal save")


if __name__ == "__main__":
    main()
