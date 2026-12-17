"""Compact successor handoff: one exact database, no second large equity index.

The original g137 index remains searchable. Newer records can be queried by
their original keys directly from the successor database. Every referenced
cold archive is verified again against the actual successor keys. This is
a snapshot, NOT authorization to partition a moving source ledger.
"""
import hashlib,json,os,sqlite3,subprocess,tempfile,time
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from . import eaverse_equity_handoff as H
from . import eaverse_equity_archive_reopen as R
from . import eaverse_equity_full_cold as C
from . import eaverse_coverage as coverage

PIN=Path(__file__).with_name("eaverse_equity_snapshot_g139.json")
SOURCE_BUDGET=1400000000

def cold_proof(raw,root,api):
    index=root/"temporary-index.gz"
    proof=H.equity_index(raw,index)
    db=root/"expected.sqlite"
    expected=C.build_expected(index,db,proof)
    pins=R.inventory(proof["history_archive_pins"],api)
    if any(v["status"]!="PIN_METADATA_MATCH" for v in pins.values()) or set(expected)-set(pins):
        raise ValueError("unverified successor archive dependencies")
    if sum(p["bytes"] for p in pins.values())>SOURCE_BUDGET:
        raise ValueError("successor cold transfer bound")
    with ThreadPoolExecutor(max_workers=4) as pool:
        verified=list(pool.map(lambda p:C.verify_one(p,db,root),pins.values()))
    if len(verified)!=len(pins) or sum(v["equity_keys_matched"] for v in verified)!=sum(expected.values()):
        raise ValueError("successor cold proof incomplete")
    return {**proof,"archive_files":len(verified),"archive_records":sum(v["archive_records"] for v in verified),
        "compacted_equity_keys_matched":sum(expected.values()),"cold_source_bytes":sum(v["bytes"] for v in verified),
        "all_pins_cold_verified":True,"archive_receipts_sha256":hashlib.sha256(H.js(verified).encode()).hexdigest(),
        "archive_receipts":verified}

def exact_record(db,table,version,asset,key):
    if table not in ("attempts","event_trials","native_paper_candidates","independent_forward_trials"):
        raise ValueError("unsupported exact-key table")
    if not asset.startswith(("US:","BIST:")):raise ValueError("not retired equity")
    with closing(sqlite3.connect(Path(db).resolve().as_uri()+"?mode=ro",uri=True)) as conn:
        conn.row_factory=sqlite3.Row
        rows=conn.execute(f'SELECT * FROM "{table}" WHERE version=? AND asset=? AND id=?',(version,asset,key)).fetchall()
        if len(rows)!=1:raise ValueError("missing or ambiguous exact key")
        return {"table":table,"row":{k:H.encode(v) for k,v in dict(rows[0]).items()},
                "central_lab_accept":False,"paper_approved":False,"live_allowed":False}

def main():
    start=time.monotonic();pin=json.loads(PIN.read_text());out=Path(os.environ["HANDOFF_DIR"]);out.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="equity-successor-") as tmp:
        root=Path(tmp);raw=root/"source.sqlite";H.fetch_pinned(pin,raw)
        def api(url):
            with R.request(url,os.getenv("GH_TOKEN")) as f:return json.load(f)
        proof=cold_proof(raw,root,api)
        full=out/"source.sqlite.zst"
        subprocess.run(["zstd","-q","-5","--long=27","-T2","-o",str(full),str(raw)],check=True,timeout=240)
        if not 0<full.stat().st_size<2**31:raise ValueError("release capacity")
        restored=root/"cold.sqlite";coverage.expand_verified(full,restored,H.sha(full))
        if H.sha(restored)!=pin["raw_sha256"]:raise ValueError("successor exact restore")
        manifest={**pin,**proof,"archive_sha256":H.sha(full),"archive_bytes":full.stat().st_size,
            "source_raw_bytes":raw.stat().st_size,"source_raw_sha256":H.sha(raw),
            "status":"EXACT_SUCCESSOR_SNAPSHOT","source_retention_required":True,
            "external_archives_copied":False,"separate_index_published":False,
            "final_cutover_authorized":False,"central_lab_accept":False,"paper_approved":False,"live_allowed":False}
        (out/"manifest.json").write_text(H.js(manifest)+"\n")
        print("EQUITY_SUCCESSOR_PROOF "+H.js({k:v for k,v in manifest.items() if k not in ("history_archive_pins","table_sha256","archive_receipts")}),flush=True)
        print("SUCCESSOR_ELAPSED_SECONDS "+str(round(time.monotonic()-start,2)),flush=True)
if __name__=="__main__":main()
