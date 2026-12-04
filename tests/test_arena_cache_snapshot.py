import os
from pathlib import Path
from datetime import datetime, timedelta, timezone

from scripts.arena_cache_snapshot import fingerprint, redundant, generation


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
    assert "steps.arena-cache.outputs.valid != 'true'" in text
    assert "steps.shared-save.outputs.confirmed != 'true'" in text
    assert 'bash scripts/commit_arena.sh' in text
    assert 'uses: ./.github/actions/arena-disposable-restore' in text
    assert 'uses: ./.github/actions/arena-disposable-save' in text
    assert text.index('bash scripts/commit_arena.sh') < text.index('uses: ./.github/actions/arena-disposable-save')


def test_two_day_utc_generation_never_changes_market_freshness():
    t = datetime(1970, 1, 1, tzinfo=timezone.utc)
    assert generation(t, 2) == generation(t + timedelta(hours=47), 2) == '19700101'
    assert generation(t + timedelta(hours=48), 2) == '19700103'
    assert len({generation(t + timedelta(days=d), 2) for d in range(14)}) == 7
    assert generation(t + timedelta(days=1), 1) == '19700102'
    assert generation(t.astimezone(timezone(timedelta(hours=2))), 2) == '19700101'


def test_grid_cache_write_only_after_evidence_and_never_replaces_fresh_fetch():
    text = (Path(__file__).resolve().parents[1] / '.github/workflows/full_grid_research.yml').read_text()
    key = 'key: full-grid-candles-${{ steps.cache-day.outputs.day }}'
    assert text.count(key) == 2
    assert 'generation --days 2' in text
    assert 'restore-keys: full-grid-candles-' in text
    assert "LAB_CACHE_HOURS: '0'" in text
    assert text.index('Fingerprint restored disposable cache') < text.index('Advance all independent engines')
    assert text.index('Persist research evidence only') < text.index('Compare disposable cache') < text.index('actions/cache/save@v4')
    assert "steps.grid-cache-compare.outputs.redundant != 'true'" in text
    assert "steps.grid-cache.outputs.cache-hit != 'true'" in text
