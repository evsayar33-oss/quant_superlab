"""Fingerprint disposable Arena cache contents without changing any files.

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
    parser.add_argument("phase", choices=("capture", "compare"))
    parser.add_argument("baseline", type=Path)
    parser.add_argument("--root", type=Path, default=Path("data/cache"))
    args = parser.parse_args()
    if args.phase == "capture":
        try:
            args.baseline.write_text(fingerprint(args.root) + "\n")
        except (OSError, ValueError) as exc:
            print(f"Arena cache comparison unavailable: {type(exc).__name__}")
    else:
        same = redundant(args.root, args.baseline, os.environ.get("RESTORED_KEY", ""),
                         os.environ["ARENA_CACHE_SCOPE"])
        with open(os.environ["GITHUB_OUTPUT"], "a") as out:
            out.write(f"redundant={str(same).lower()}\n")
        print("Arena cache unchanged; reusing restored snapshot" if same
              else "Arena cache changed or not comparable; retaining normal save")


if __name__ == "__main__":
    main()
