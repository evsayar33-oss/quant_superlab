"""Refuse to publish a monthly screen with no complete new result."""
import argparse
from pathlib import Path
import shutil


def report_pairs(source):
    groups = {}
    for path in sorted(source.rglob("arena_screen_*")):
        if path.suffix not in {".md", ".csv"} or not path.is_file():
            continue
        group = groups.setdefault(path.stem, {})
        if path.suffix in group or not path.stat().st_size:
            raise ValueError(f"duplicate or empty Arena screen file: {path.name}")
        group[path.suffix] = path
    pairs = [p for p in groups.values() if set(p) == {".md", ".csv"}
             and p[".md"].parent == p[".csv"].parent]
    if not pairs:
        raise ValueError("no complete fresh Arena screen report")
    return pairs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--copy-to", type=Path)
    args = parser.parse_args()
    pairs = report_pairs(args.source)
    if args.copy_to:
        args.copy_to.mkdir(parents=True, exist_ok=True)
        for group in pairs:
            for path in group.values():
                shutil.copyfile(path, args.copy_to / path.name)
    print(f"ARENA_SCREEN_COMPLETE_REPORTS {len(pairs)}")


if __name__ == "__main__":
    main()
