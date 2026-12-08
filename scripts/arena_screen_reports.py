"""Refuse to publish a monthly screen with no complete new result."""
import argparse
import json
from pathlib import Path
import shutil


def report_pairs(source, expected=None):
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
    if expected is not None:
        complete={pair[".md"].stem for pair in pairs}
        if complete!=set(expected) or set(groups)!=set(expected):
            raise ValueError(f"incomplete Arena matrix: missing={sorted(set(expected)-complete)}, "
                             f"unexpected={sorted(set(groups)-set(expected))}")
    return pairs

def expected_names(universe,timeframes,sides):
    if not universe or not timeframes or not sides:
        raise ValueError("empty Arena matrix")
    return {f"arena_screen_{universe}_{tf}"+("" if side=="both" else f"_{side}")
            for tf in timeframes for side in sides}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--copy-to", type=Path)
    parser.add_argument("--universe")
    parser.add_argument("--timeframes")
    parser.add_argument("--sides")
    args = parser.parse_args()
    expected=None
    if any((args.universe,args.timeframes,args.sides)):
        expected=expected_names(args.universe,json.loads(args.timeframes),json.loads(args.sides))
    pairs = report_pairs(args.source,expected)
    if args.copy_to:
        args.copy_to.mkdir(parents=True, exist_ok=True)
        for group in pairs:
            for path in group.values():
                shutil.copyfile(path, args.copy_to / path.name)
    print(f"ARENA_SCREEN_COMPLETE_REPORTS {len(pairs)}")


if __name__ == "__main__":
    main()
