"""Lossless equity handoff: original full checkpoint plus searchable equity index.
No strategy decisions, new trades, or mutation of the source ledger.
"""
import base64,gzip,hashlib,json,math,os,re,sqlite3,subprocess,tempfile
from collections import Counter
from contextlib import closing
from pathlib import Path
from urllib.request import Request,urlopen
from . import eaverse_coverage as coverage,eaverse_generation as generation

PIN_PATH=Path(__file__).with_name("eaverse_equity_handoff_pin.json")
SCHEMA="eaverse.equity_handoff.v1"
def sha(path):
    h=hashlib.sha256()
    with Path(path).open("rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
    return h.hexdigest()
def js(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False,allow_nan=False)
def encode(v):
    return {"sqlite_blob_base64":base64.b64encode(v).decode()} if isinstance(v,bytes) else v
def obj(v):
    if not isinstance(v,str):return {}
    try:
        x=json.loads(v)
        return x if isinstance(x,dict) else {}
    except (ValueError,TypeError):return {}
def positive(m):
    n=m.get("net")
    entries=m.get("entries",m.get("trades",0))
    return type(n) in (int,float) and math.isfinite(n) and n>0 and type(entries) in (int,float) and entries>0
def evidence(row):
    # Distinguish observed historical/forward profit and active state; never ACCEPT.
    sources=[]
    for field in ("initial","qualification","validated","discovered","summary","forward","result","metrics"):
        d=obj(row.get(field))
        for label,m in [(field,d),(field+".metrics",d.get("metrics",{})),
                        (field+".validation",d.get("validation",{})),
                        (field+".validation_metrics",d.get("validation_metrics",{})),
                        (field+".recent",d.get("recent",{})),
                        (field+".recent_metrics",d.get("recent_metrics",{}))]:
            if isinstance(m,dict) and positive(m):sources.append(label)
    status=str(row.get("status",""))
    active=status=="active" or status in ("conditional_active","forward_research_active","forward_active","registered","qualified_waiting_capacity")
    return {"positive_observation_fields":sources,"active_or_waiting":active,"original_status":status,
            "central_lab_accept":False,"paper_approved":False,"live_allowed":False}
def equity_index(db,out):
    """Export exact typed rows from every table with a direct asset/market key.
    Full checkpoint remains the authority for indirect/global dependencies.
    """
    counts={};labels=Counter();hashes={}
    with closing(sqlite3.connect(Path(db).resolve().as_uri()+"?mode=ro",uri=True)) as con:
        con.row_factory=sqlite3.Row
        if con.execute("PRAGMA quick_check").fetchone()[0]!="ok":raise ValueError("source SQLite integrity")
        tables=con.execute("SELECT name,sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
        with Path(out).open("xb") as raw,gzip.GzipFile(fileobj=raw,mode="wb",mtime=0,filename="") as stream:
            for t,ddl in tables:
                if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",t):raise ValueError("unexpected table name")
                cols={x[1] for x in con.execute(f'PRAGMA table_info("{t}")')}
                terms=[]
                if "asset" in cols:terms.append("(asset LIKE 'US:%' OR asset LIKE 'BIST:%')")
                if "market" in cols:terms.append("market IN ('US','BIST')")
                if not terms:continue
                where=" OR ".join(terms)
                expected=con.execute(f'SELECT count(*) FROM "{t}" WHERE {where}').fetchone()[0]
                h=hashlib.sha256();n=0
                for item in con.execute(f'SELECT * FROM "{t}" WHERE {where}'):
                    row=dict(item);grade=evidence(row)
                    record={"table":t,"row":{k:encode(v) for k,v in row.items()},"evidence":grade}
                    line=(js(record)+"\n").encode();stream.write(line);h.update(line);n+=1
                    if grade["positive_observation_fields"]:labels[t+":positive_rows"]+=1
                    if grade["active_or_waiting"]:labels[t+":active_or_waiting_rows"]+=1
                if n!=expected:raise ValueError("equity row count mismatch")
                counts[t]=n;hashes[t]=h.hexdigest()
        refs=[dict(x) for x in con.execute("SELECT sha,url,records FROM history_archives ORDER BY sha")] if any(t[0]=="history_archives" for t in tables) else []
    # Independent stream replay proves the exact row export and no truncation.
    observed=Counter();digests={}
    with gzip.open(out,"rb") as f:
        for line in f:
            item=json.loads(line);t=item["table"]
            observed[t]+=1;digests.setdefault(t,hashlib.sha256()).update(line)
    if any(observed[t]!=n or (digests.get(t) or hashlib.sha256()).hexdigest()!=hashes[t] for t,n in counts.items()):
        raise ValueError("index replay mismatch")
    return {"table_counts":counts,"table_sha256":hashes,"evidence_labels":dict(labels),"history_archive_pins":refs,
            "index_sha256":sha(out),"index_bytes":Path(out).stat().st_size,"indirect_dependencies":"full checkpoint retained"}
def fetch_pinned(pin,out):
    selected=generation.select([pin["anchor"],pin["target"]])
    if selected["generation"]!=pin["generation"] or selected["target_sha256"]!=pin["raw_sha256"]:
        raise ValueError("invalid pinned generation")
    def download(item,path):
        size=item["size"]
        if size>coverage.available_bytes(path):raise ValueError("disk capacity")
        url=f'https://github.com/{pin["source_repository"]}/releases/download/research-state-v1/{item["name"]}'
        with urlopen(Request(url,headers={"User-Agent":"quant-superlab-equity-handoff"}),timeout=120) as src,path.open("xb") as dst:
            if coverage.copy_bounded(src,dst,size,"source size mismatch")!=size:raise ValueError("source size mismatch")
    actual=generation.restore_delta(selected,out,download,max_bytes=coverage.available_bytes(out))
    if actual!=pin["raw_sha256"] or sha(out)!=actual:raise ValueError("source SHA mismatch")
def main():
    pin=json.loads(PIN_PATH.read_text());root=Path(os.environ["HANDOFF_DIR"]);root.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="equity-handoff-") as tmp:
        raw=Path(tmp)/"source.sqlite";fetch_pinned(pin,raw)
        index=root/"equity-rows.jsonl.gz";proof=equity_index(raw,index)
        # Exact full checkpoint preserves frozen executors, indirect relations,
        # and all crypto dependencies. It is an archive, not a new scan universe.
        full=root/"source.sqlite.zst"
        subprocess.run(["zstd","-q","-5","--long=27","-T2","-o",str(full),str(raw)],check=True,timeout=240)
        if not 0<full.stat().st_size<2**31:raise ValueError("release asset capacity")
        restored=Path(tmp)/"independent.sqlite"
        coverage.expand_verified(full,restored,sha(full))
        if sha(restored)!=pin["raw_sha256"]:raise ValueError("archive cold restore mismatch")
        receipt={**pin,**proof,"status":"EXACT_ARCHIVE_PROOF","archive_sha256":sha(full),"archive_bytes":full.stat().st_size,
                 "source_raw_bytes":raw.stat().st_size,"source_raw_sha256":sha(raw),
                 "external_history_archives_copied":False,"scope_cutover_authorized":False}
        (root/"manifest.json").write_text(js(receipt)+"\n")
        print("EQUITY_HANDOFF_PROOF "+js({k:v for k,v in receipt.items() if k not in ("history_archive_pins","table_sha256")}),flush=True)
if __name__=="__main__":main()
