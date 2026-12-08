import os
from pathlib import Path
import subprocess

import pytest

from scripts.arena_screen_reports import report_pairs, expected_names

ROOT = Path(__file__).resolve().parents[1]


def test_screen_requires_fresh_complete_pairs(tmp_path):
    a = tmp_path / "long"
    a.mkdir()
    with pytest.raises(ValueError, match="no complete"):
        report_pairs(tmp_path)
    (a / "arena_screen_long.md").write_text("report")
    with pytest.raises(ValueError, match="no complete"):
        report_pairs(tmp_path)
    (a / "arena_screen_long.csv").write_text("csv")
    b = tmp_path / "short"
    b.mkdir()
    (b / "arena_screen_short.md").write_text("partial")
    assert len(report_pairs(tmp_path)) == 1
    (b / "arena_screen_long.csv").write_text("duplicate")
    with pytest.raises(ValueError, match="duplicate"):
        report_pairs(tmp_path)


def test_monthly_requires_complete_requested_matrix(tmp_path):
    expected=expected_names("crypto_alts",["4h","1d"],["both","long","short"])
    assert len(expected)==6
    for i,name in enumerate(sorted(expected)):
        (tmp_path/f"{name}.md").write_text("report")
        if i!=0:(tmp_path/f"{name}.csv").write_text("csv")
    with pytest.raises(ValueError,match="incomplete Arena matrix"):report_pairs(tmp_path,expected)
    (tmp_path/f"{sorted(expected)[0]}.csv").write_text("csv")
    assert len(report_pairs(tmp_path,expected))==6
    (tmp_path/"arena_screen_other.md").write_text("unexpected")
    with pytest.raises(ValueError,match="unexpected"):report_pairs(tmp_path,expected)

def test_publish_preserves_old_results_and_refuses_stale_or_failed_fetch(tmp_path):
    remote, publisher, racer = [tmp_path / name for name in ("remote.git", "pub", "racer")]
    subprocess.run(["git", "init", "-q", "--bare", remote], check=True)
    env = dict(os.environ, GIT_CONFIG_GLOBAL=str(tmp_path / "gitconfig"), GIT_CONFIG_NOSYSTEM="1",
               GITHUB_REPOSITORY="test/repo", GITHUB_TOKEN="local-test")
    for url in ("https://github.com/test/repo.git", "https://x-access-token:local-test@github.com/test/repo.git"):
        subprocess.run(["git", "config", "--global", "--add", f"url.{remote}.insteadOf", url],
                       check=True, env=env)
    for work in (publisher, racer):
        work.mkdir()
        subprocess.run(["git", "init", "-q", work], check=True, env=env)

    def run(script, where=publisher, check=True):
        return subprocess.run(["bash", ROOT / "scripts" / (script + ".sh")],
                              cwd=where, env=env, check=check, capture_output=True, text=True)

    def add(work, name):
        out = work / "results"
        out.mkdir(exist_ok=True)
        (out / name).write_text(name)

    run("fetch_results")
    add(publisher, "old.md")
    run("publish_results")
    run("fetch_results")
    assert (publisher / "results/old.md").is_file()
    run("fetch_results", racer)
    add(racer, "new.md")
    run("publish_results", racer)
    add(publisher, "stale.md")
    assert run("publish_results", check=False).returncode
    assert subprocess.check_output(["git", "-C", remote, "ls-tree", "-r", "--name-only", "results"],
                                   text=True).splitlines() == ["README.md", "results/new.md", "results/old.md"]
    # A transport/lookup failure is not proof of an absent branch.
    remote.rename(tmp_path / "temporarily-unreachable.git")
    assert run("fetch_results", check=False).returncode
    assert run("publish_results", check=False).returncode
