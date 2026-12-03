#!/usr/bin/env bash
# Read the current results snapshot before merging new output.
set -euo pipefail
: "${GITHUB_REPOSITORY:?}"
url="https://github.com/${GITHUB_REPOSITORY}.git"
record="$(git rev-parse --git-path results-source)"
rm -f -- "$record"
temp="$(mktemp -d)"
trap 'rm -rf -- "$temp"' EXIT
if git ls-remote --exit-code --heads "$url" refs/heads/results >/dev/null; then
  git clone -q --depth 1 -b results "$url" "$temp/repo"
  test -d "$temp/repo/results"
  mkdir -p results
  cp -r "$temp/repo/results/." results/
  git -C "$temp/repo" rev-parse HEAD > "$record"
  echo "[results] fetched previous snapshot"
else
  code=$?
  if [ "$code" -ne 2 ]; then
    echo "[results] remote lookup failed; refusing to publish without preserved history" >&2
    exit "$code"
  fi
  printf '%s\n' absent > "$record"
  echo "[results] no results branch yet (verified)"
fi
