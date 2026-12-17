"""One-time full cold verification of pinned equity history and exact key joins.

No duplicate remote archive, no deletion, no strategy acceptance. Source
archives remain immutable and retained. The permanent checkpoint remains
the authority for indirect/global dependencies.
"""
import gzip,hashlib,json,sqlite3,tempfile,time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from . import eaverse_equity_archive_reopen as R
from . import eaverse_equity_handoff as H

INDEX_SHA="c7aff48fa7219d949f7ed6b7d6aa889641876b4ea5e09be10c60cd99f8d27cf8"
INDEX_BYTES=303159777
SOURCE_BUDGET=1200000000
UNPACKED_LIMIT=128*1024*1024
def download_index(path):
    h=hashlib.sha256();n=0
    with R.request(R.HANDOFF+"equity-rows.jsonl.gz") as src,Path(path).open("xb") as dst:
        while chunk:=src.read(1024*1024):
            n+=len(chunk)
            if n>INDEX_BYTES:raise ValueError("index exceeds pinned size")
            h.update(chunk);dst.write(chunk)
    if n!=INDEX_BYTES or h.hexdigest()!=INDEX_SHA:raise ValueError("index hash or size mismatch")
def archived_key(item):
    table=item["table"];row=item["row"]
    if table=="attempts" and row.get("policy")=="":
        kind="technical";summary=json.loads(row["discovered"])
    elif table=="event_trials" and row.get("calendar")=="":
        kind="event";summary=json.loads(row["summary"])
    else:return None
    sha=summary.get("archive")
    if not isinstance(sha,str) or not R.HEX.fullmatch(sha):
        raise ValueError("compacted equity row without valid archive identity")
    if not row["asset"].startswith(("US:","BIST:")):raise ValueError("scope mismatch")
    # These provenance fields survived native compaction unchanged.
    fields=["snapshot","asof"]+(["source","code"] if kind=="technical" else [])
    meta={k:row[k] for k in fields}
    return sha,kind,str(row["version"]),row["asset"],row["id"],H.js(meta)
def build_expected(index,db_path,manifest):
    counts=Counter();hashes={};rows=0
    with closing(sqlite3.connect(db_path)) as db:
        db.execute("CREATE TABLE expected(sha TEXT,kind TEXT,version TEXT,asset TEXT,id TEXT,meta TEXT,PRIMARY KEY(sha,kind,version,asset,id)) WITHOUT ROWID")
        with gzip.open(index,"rb") as f,db:
            while line:=f.readline(R.MAX_LINE+1):
                if len(line)>R.MAX_LINE:raise ValueError("index row bound")
                item=json.loads(line);table=item["table"];counts[table]+=1
                hashes.setdefault(table,hashlib.sha256()).update(line)
                rec=archived_key(item)
                if rec:
                    db.execute("INSERT INTO expected VALUES (?,?,?,?,?,?)",rec);rows+=1
        for t,n in manifest["table_counts"].items():
            if counts[t]!=n or (hashes.get(t) or hashlib.sha256()).hexdigest()!=manifest["table_sha256"][t]:
                raise ValueError("index table digest mismatch")
        if set(counts)-set(manifest["table_counts"]):raise ValueError("unexpected index table")
        refs={x[0]:x[1] for x in db.execute("SELECT sha,count(*) FROM expected GROUP BY sha")}
    if sum(refs.values())!=rows:raise ValueError("expected row count mismatch")
    return refs
def verify_one(pin,db_path,root):
    path=root/(pin["sha"]+".gz")
    R.fetch_exact(pin["url"],path,pin["sha"],pin["bytes"])
    with closing(sqlite3.connect(Path(db_path).resolve().as_uri()+"?mode=ro",uri=True)) as db:
        wanted={(k,v,a,i):json.loads(m) for k,v,a,i,m in db.execute("SELECT kind,version,asset,id,meta FROM expected WHERE sha=?",(pin["sha"],))}
    matched=set();seen=set();count=0;unpacked=0
    try:
        with gzip.open(path,"rb") as f:
            while line:=f.readline(R.MAX_LINE+1):
                unpacked+=len(line)
                if len(line)>R.MAX_LINE or unpacked>UNPACKED_LIMIT:raise ValueError("archive expansion bound")
                item=json.loads(line);row=item["row"];kind=item["type"]
                if kind not in ("technical","event"):raise ValueError("record kind")
                key=(kind,str(row["version"]),row["asset"],row["id"])
                if key in seen:raise ValueError("duplicate archive key")
                seen.add(key);count+=1
                if count>pin["records"]:raise ValueError("archive record count bound")
                if key in wanted:
                    if any(row.get(k)!=v for k,v in wanted[key].items()):raise ValueError("compacted provenance mismatch")
                    matched.add(key)
        if count!=pin["records"] or matched!=set(wanted):raise ValueError("archive count or exact equity key mismatch")
        return {"sha":pin["sha"],"archive_records":count,"equity_keys_matched":len(matched),"bytes":pin["bytes"]}
    finally:path.unlink(missing_ok=True)
def main():
    import os
    start=time.monotonic()
    with tempfile.TemporaryDirectory(prefix="equity-full-cold-") as d:
        root=Path(d);manifest=R.manifest(root)
        def api(url):
            with R.request(url,os.getenv("GH_TOKEN")) as f:return json.load(f)
        pins=R.inventory(manifest["history_archive_pins"],api)
        if any(x["status"]!="PIN_METADATA_MATCH" for x in pins.values()):raise ValueError("unverified source pins")
        if sum(x["bytes"] for x in pins.values())>SOURCE_BUDGET:raise ValueError("bounded transfer exceeded")
        index=root/"equity-index.gz";download_index(index)
        db=root/"expected.sqlite";expected=build_expected(index,db,manifest)
        if set(expected)-set(pins):raise ValueError("index references unknown source archive")
        verified=[]
        with ThreadPoolExecutor(max_workers=4) as pool:
            for result in pool.map(lambda x:verify_one(x,db,root),pins.values()):
                verified.append(result)
                if len(verified)%32==0:print("COLD_ARCHIVE_PROGRESS "+str(len(verified)),flush=True)
        if len(verified)!=len(pins) or sum(x["equity_keys_matched"] for x in verified)!=sum(expected.values()):
            raise ValueError("incomplete cold proof")
        receipt={"schema":"eaverse.equity_cold_proof.v1","generation":137,"manifest_sha256":R.MANIFEST_SHA,
          "index_sha256":INDEX_SHA,"archive_files":len(verified),"compressed_bytes":sum(x["bytes"] for x in verified),
          "archive_records":sum(x["archive_records"] for x in verified),
          "compacted_equity_keys_matched":sum(expected.values()),"archives_with_equity_refs":len(expected),
          "all_pins_cold_verified":True,"archive_receipts_sha256":hashlib.sha256(H.js(verified).encode()).hexdigest(),
          "elapsed_seconds":round(time.monotonic()-start,2),"source_retention_required":True,
          "external_archives_copied":False,"final_cutover_authorized":False}
        print("EQUITY_FULL_COLD_PROOF "+H.js(receipt),flush=True)
        if os.getenv("COLD_PROOF_OUT"):
            Path(os.environ["COLD_PROOF_OUT"]).write_text(H.js({"receipt":receipt,"archives":verified})+"\n")
if __name__=="__main__":main()
