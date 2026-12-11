"""Check the upstream PAPER repository before scheduling any H121 side effects."""
from __future__ import annotations

import json
import os

from research import bridge_guard as b
from research.h121.engine import SOURCE


def source_lifecycle(fetch=b.request):
    data = json.loads(fetch(f"https://api.github.com/repos/{SOURCE}"))
    if (not isinstance(data, dict) or data.get("full_name") != SOURCE
            or type(data.get("archived")) is not bool):
        raise ValueError("H121_SOURCE_LIFECYCLE_UNVERIFIED")
    return "ARCHIVED_RETIRED" if data["archived"] else "ACTIVE"


def main():
    status = source_lifecycle()
    print(f"H121_SOURCE_LIFECYCLE {SOURCE} {status}", flush=True)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        output.write(f"status={status}\n")
    if status == "ARCHIVED_RETIRED":
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            summary.write("H121 source is archived. Observation, evidence publication and alerts skipped.\n")


if __name__ == "__main__":
    main()
