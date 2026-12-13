"""Generic Eaverse research passport and independent return-path arithmetic.
This is NOT the central lab.validation backtest or an ACCEPT.
"""
import argparse
import gzip
import hashlib
import json
import math
import os
import re
import sqlite3
import shutil
import subprocess
from contextlib import contextmanager
import tempfile
from collections import Counter
from pathlib import Path
from urllib.request import Request, urlopen

from . import gate

REPO = "evsayar33-oss/eaverse"
SCHEMA = "QS.eaverse.research_receipt.v2"
GIB = 1024 ** 3
MAX_RELEASE_ASSET_BYTES = 2 * GIB - 1
NAME = re.compile(r"state-(\d{20})-([0-9a-f]{64})\.sqlite\.(gz|zst)")


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def audit_record(row, kind="technical"):
    raw = dict(row)
    spec = json.loads(raw["spec"]) if kind == "technical" else json.loads(raw["summary"]).get("design")
    outcome = json.loads(raw["discovered"] if kind == "technical" else raw["summary"])
    policy = json.loads(raw["policy"]) if kind == "technical" else {"event_version": raw["version"]}
    valid = json.loads(raw.get("validated") or "{}") if kind == "technical" else outcome.get("recent", {})
    evidence = outcome.get("return_evidence")
    reproduced = False
    if evidence is not None:
        if evidence.get("sha256") != digest({k: v for k, v in evidence.items() if k != "sha256"}):
            raise ValueError("RETURN_PATH_HASH_MISMATCH")
        for name, metrics in (("discovery", outcome["metrics"]), ("validation", valid["metrics"])):
            path = evidence[name]
            if not path or any(not math.isfinite(x) or x < -1 for x in path):
                raise ValueError("BAD_RETURN_PATH")
            net = math.prod(1 + x for x in path) - 1
            if not math.isclose(net, metrics["net"], rel_tol=1e-8, abs_tol=1e-8):
                raise ValueError("RETURN_PATH_NET_MISMATCH")
        reproduced = True
    passport = {"source_repository": REPO, "hypothesis_id": raw["id"],
                "strategy_definition": json.dumps(spec, sort_keys=True),
                "methodology_sha256": digest(policy),
                "source_evidence_sha256": raw.get("snapshot"),
                "benchmark": "not independently verified", "read_only_research": True}
    result = gate.review(passport)
    return {"schema": SCHEMA, "kind": kind, "asset": raw["asset"], "id": raw["id"],
            "version": raw["version"], "source_record_sha256": digest({k:v for k,v in raw.items() if k != "rowid"}),
            "path_net_reproduced": reproduced, "gate": result,
            "central_lab_accept": False, "paper_approved": False, "live_allowed": False}


def inspect_db(path):
    counts, errors = Counter(), []
    cohort_diagnostics=[]
    tie_diagnostics=[]
    rank_ledger={"status":"not_in_checkpoint","lanes":[]}
    with sqlite3.connect(Path(path).resolve().as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        from . import coverage_ledger
        try:
            rank_ledger=coverage_ledger.inspect(db)
        except (ValueError,TypeError,OverflowError) as exc:
            counts["invalid"]+=1
            rank_ledger={"status":"invalid","lanes":[]}
            errors.append({"id":"combination_rank_ledger","error":str(exc)})
        for kind, sql in (("technical", "SELECT * FROM attempts WHERE policy<>''"),
                          ("event", "SELECT * FROM event_trials WHERE calendar<>''")):
            for row in db.execute(sql):
                try:
                    receipt = audit_record(row, kind)
                    counts[kind + "_reviewed"] += 1
                    counts["paths_reproduced"] += int(receipt["path_net_reproduced"])
                    counts["blocked"] += int(bool(receipt["gate"]["blockers"]))
                except (ValueError, TypeError, KeyError, OverflowError) as exc:
                    counts["invalid"] += 1
                    if len(errors) < 50:
                        errors.append({"id": row["id"], "error": str(exc)})
        counts["archived_not_replayed"] = db.execute("SELECT count(*) FROM attempts WHERE policy=''").fetchone()[0] + db.execute("SELECT count(*) FROM event_trials WHERE calendar=''").fetchone()[0]
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='foundry_cohorts'").fetchone():
            from . import eaverse_report_gate
            # Bounded diagnostic work per execution; every cohort still gets
            # arithmetic verification. Rotate a deterministic daily window.
            import datetime
            total=db.execute("SELECT count(*) FROM foundry_cohorts").fetchone()[0]
            start=(datetime.date.today().toordinal()*24)%max(1,total)
            for i,row in enumerate(db.execute("SELECT evidence,forward,status FROM foundry_cohorts ORDER BY rowid")):
                cohort={}
                try:
                    cohort=json.loads(row[0])
                    sample=(i-start)%max(1,total)<24
                    receipt=eaverse_report_gate.review_cohort(cohort,with_robustness=sample)
                    if sample:
                        cohort_diagnostics.append({"id":cohort["selected_id"],"diagnostic":receipt["robustness"]})
                    else:
                        counts["cohort_resampling_deferred"]+=1
                    if receipt.get('pbo_numerical_diagnostic'):
                        counts['cohort_pbo_numerical_tie_sensitive']+=1
                        tie_diagnostics.append({'id':cohort['selected_id'],**receipt['pbo_numerical_diagnostic']})
                    else:
                        counts['cohorts_reproduced']+=1
                    counts["cohort_pbo_available"]+=int(receipt["pbo"] is not None)
                    counts["cohort_dsr_available"]+=int(receipt["dsr"] is not None)
                    forward=json.loads(row[1])
                    if row[2]=="forward_matured_research_only":
                        result=forward["result"]
                        if result["sha256"]!=digest({k:v for k,v in result.items() if k!="sha256"}) or result["bars"]!=90:
                            raise ValueError("FORWARD_RECEIPT_MISMATCH")
                        if not math.isclose(math.prod(1+x for x in result["returns"])-1,result["metrics"]["net"],abs_tol=1e-8,rel_tol=1e-8):
                            raise ValueError("FORWARD_RETURN_MISMATCH")
                        counts["forward_path_arithmetic_reproduced"]+=1
                except (ValueError,TypeError,KeyError,OverflowError) as exc:
                    counts["invalid"]+=1
                    if len(errors)<50:
                        errors.append({"id":cohort.get("selected_id"),"error":str(exc)})
    return {"schema": SCHEMA, "counts": dict(counts), "errors": errors,
            "rank_ledger":rank_ledger,"cohort_resampling":cohort_diagnostics,"cohort_pbo_numerical_diagnostics":tie_diagnostics,
            "central_lab_accept": False, "paper_approved": False, "live_allowed": False}


def available_bytes(path):
    """Use measured runner disk, not a fixed raw checkpoint limit.

    Keep at least 1 GiB or ten percent of the device free for audit tools.
    Re-measure after download so compressed and raw files fit together.
    """
    usage = shutil.disk_usage(Path(path).parent)
    return max(0, usage.free - max(GIB, usage.total // 10))


def copy_bounded(source, target, limit, error, *, hasher=None):
    size = 0
    while chunk := source.read(1024 * 1024):
        if size + len(chunk) > limit:
            raise ValueError(error)
        target.write(chunk)
        if hasher is not None:
            hasher.update(chunk)
        size += len(chunk)
    return size


@contextmanager
def checkpoint_stream(archive):
    if Path(archive).suffix == '.gz':
        with gzip.open(archive, 'rb') as stream:
            yield stream
        return
    if Path(archive).suffix != '.zst':
        raise ValueError('SOURCE_CHECKPOINT_FORMAT')
    # zstd's bounded 128 MiB window, no shell or unbounded in-memory read.
    with subprocess.Popen(['zstd', '-q', '-d', '-c', '--long=27', str(archive)],
                          stdout=subprocess.PIPE) as proc:
        try:
            yield proc.stdout
            if proc.wait() != 0:
                raise ValueError('SOURCE_ZSTD_DECODE_FAILED')
        finally:
            if proc.poll() is None:
                proc.terminate(); proc.wait()


def expand_verified(archive, out, expected):
    """Verify source bytes and SQLite integrity before exposing any database."""
    archive, out = Path(archive), Path(out)
    if out.exists():
        raise FileExistsError(out)
    if archive.stat().st_size > MAX_RELEASE_ASSET_BYTES:
        raise ValueError("SOURCE_COMPRESSED_LIMIT")
    with archive.open('rb') as f:
        actual = hashlib.file_digest(f, 'sha256').hexdigest()
    if actual != expected:
        raise ValueError("SOURCE_CHECKPOINT_HASH_MISMATCH")
    budget = available_bytes(out)
    temp = out.with_name(out.name + '.partial')
    try:
        with checkpoint_stream(archive) as stream, temp.open('xb') as f:
            copy_bounded(stream, f, budget, 'SOURCE_EXPANDED_DISK_CAPACITY')
        with sqlite3.connect(temp.resolve().as_uri() + '?mode=ro', uri=True) as db:
            if db.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                raise ValueError('SOURCE_SQLITE_INTEGRITY')
        temp.replace(out)
    finally:
        # Temporary local scratch only; never remove a remote checkpoint.
        temp.unlink(missing_ok=True)
    return actual


def fetch_checkpoint(out):
    out = Path(out)
    url = f"https://api.github.com/repos/{REPO}/releases/tags/research-state-v1"
    headers = {"User-Agent": "quant-superlab-coverage-audit", "Accept": "application/vnd.github+json"}
    if os.getenv("GH_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        release = json.load(response)
    from . import eaverse_generation as generation
    selected=generation.select(release["assets"])
    if selected is None:raise ValueError("NO_SOURCE_CHECKPOINT")
    asset=selected["asset"]
    if selected["kind"] in ("delta","multipart"):
        def download(item,path):
            size=item["size"]
            if size>available_bytes(path):raise ValueError("SOURCE_COMPRESSED_DISK_CAPACITY")
            with urlopen(Request(f"https://github.com/{REPO}/releases/download/research-state-v1/{item['name']}",headers={"User-Agent":"quant-superlab"}),timeout=120) as response,path.open("xb") as f:
                if copy_bounded(response,f,size,"SOURCE_COMPRESSED_SIZE_MISMATCH")!=size:raise ValueError("SOURCE_COMPRESSED_SIZE_MISMATCH")
        if selected["kind"]=="multipart":generation.multi.restore_generation(selected,out,download,max_bytes=available_bytes(out))
        else:generation.restore_delta(selected,out,download,max_bytes=available_bytes(out))
        return selected["sha256"]
    expected = NAME.fullmatch(asset["name"]).group(2)
    limit = min(MAX_RELEASE_ASSET_BYTES, available_bytes(out))
    size = asset.get('size')
    if type(size) is not int or not 0 < size <= limit:
        raise ValueError('SOURCE_COMPRESSED_DISK_CAPACITY')
    # The archive is temporary, not another permanent copy of the Eaverse ledger.
    with tempfile.TemporaryDirectory(dir=out.parent) as directory:
        archive = Path(directory) / ('source.sqlite.' + NAME.fullmatch(asset['name']).group(3))
        with urlopen(Request(f"https://github.com/{REPO}/releases/download/research-state-v1/{asset['name']}", headers={"User-Agent": "quant-superlab"}), timeout=60) as response, archive.open('xb') as f:
            if copy_bounded(response, f, size, 'SOURCE_COMPRESSED_SIZE_MISMATCH') != size:
                raise ValueError('SOURCE_COMPRESSED_SIZE_MISMATCH')
        return expand_verified(archive, out, expected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "source.sqlite"
        sha = fetch_checkpoint(path)
        report = inspect_db(path)
    report["source_checkpoint_sha256"] = sha
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, indent=2, allow_nan=False))
    print(json.dumps(report["counts"]))
    if report["counts"].get("invalid"):
        raise SystemExit("INVALID_EAVERSE_EVIDENCE")


if __name__ == "__main__":
    main()
