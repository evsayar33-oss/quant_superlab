import os
from pathlib import Path

from scripts.arena_cache_snapshot import fingerprint, redundant


def test_identical_rewrite_skips_only_same_scope(tmp_path):
    root = tmp_path / "cache"
    root.mkdir()
    bars = root / "bars.csv"
    bars.write_text("timestamp,close\n1,2\n")
    baseline = tmp_path / "before"
    baseline.write_text(fingerprint(root))
    bars.write_text("timestamp,close\n1,2\n")
    os.utime(bars, (100, 100))
    assert redundant(root, baseline, "arena-data-1d-long-27", "arena-data-1d-long-")
    assert not redundant(root, baseline, "", "arena-data-1d-long-")
    assert not redundant(root, baseline, "arena-data-1d-short-27", "arena-data-1d-long-")
    assert not redundant(root, baseline, "arena-data-1d-long-27-extra", "arena-data-1d-long-")


def test_changed_series_and_sidecar_are_not_suppressed(tmp_path):
    root = tmp_path / "cache"
    root.mkdir()
    bars = root / "bars.csv"
    bars.write_text("timestamp,close\n1,2\n")
    baseline = tmp_path / "before"
    baseline.write_text(fingerprint(root))
    key = "arena-data-4h-both-1"
    scope = "arena-data-4h-both-"
    bars.write_text("timestamp,close\n1,3\n")
    assert not redundant(root, baseline, key, scope)
    bars.write_text("timestamp,close\n1,2\n")
    bars.with_suffix(".start").write_text("2025-01-01")
    assert not redundant(root, baseline, key, scope)
    bars.unlink()
    assert not redundant(root, baseline, key, scope)


def test_missing_baseline_or_unsupported_entry_defaults_to_save(tmp_path):
    root = tmp_path / "cache"
    root.mkdir()
    bars = root / "bars.csv"
    bars.write_text("1")
    baseline = tmp_path / "before"
    key = "arena-data-4h-short-1"
    scope = "arena-data-4h-short-"
    assert not redundant(root, baseline, key, scope)
    baseline.write_text(fingerprint(root))
    (root / "alias").symlink_to(bars)
    assert not redundant(root, baseline, key, scope)


def test_arena_same_daily_key_for_restore_and_save_without_freshness_change():
    text=(Path(__file__).resolve().parents[1]/'.github/workflows/arena.yml').read_text()
    key='key: arena-data-${{ matrix.timeframe }}-${{ matrix.side }}-${{ steps.cache-day.outputs.day }}'
    assert text.count(key)==2
    assert 'date -u +%Y%m%d' in text
    assert "LAB_CACHE_HOURS: '0'" in text
    assert "steps.arena-cache.outputs.cache-hit != 'true'" in text
    assert 'bash scripts/commit_arena.sh' in text
