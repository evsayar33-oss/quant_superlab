"""Reopen compacted Eaverse equity evidence by exact key and immutable archive.
Read only; no decisions, promotion, or transfer of trading permissions.
"""
import argparse,gzip,hashlib,json,re,tempfile
from collections import Counter
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlparse
from . import eaverse_equity_handoff as handoff

SOURCE="evsayar33-oss/eaverse"
HANDOFF="https://github.com/evsayar33-oss/quant_superlab/releases/download/eaverse-equity-handoff-g137/"
MANIFEST_SHA="c30eaa91a5e483319cc00700807b02f393ca188c5b6b157c87d56230d8cc613b"
MAX_BYTES=64*1024*1024
MAX_LINE=32*1024*1024
HEX=re.compile(r"[0-9a-f]{64}")
def validate_pin(pin):
    sha=pin["sha"];url=pin["url"];records=pin["records"]
    if not HEX.fullmatch(sha) or type(records) is not int or not 0<records<=30000:
        raise ValueError("invalid archive pin")
    m=re.fullmatch(r"https://github\.com/"+SOURCE+r"/releases/download/(research-history-[0-9]{4}-[0-9]{2})/research-([0-9a-f]{64})\.jsonl\.gz",url)
    if not m or m[2]!=sha:raise ValueError("invalid source URL")
    return m[1],f"research-{sha}.jsonl.gz"
def request(url,token=None):
    headers={"User-Agent":"quant-superlab-equity-reopen/1.0","Accept":"application/vnd.github+json"}
    if token and urlparse(url).hostname=="api.github.com":headers["Authorization"]="Bearer "+token
    return urlopen(Request(url,headers=headers),timeout=45)
def fetch_exact(url,path,digest,size=None):
    h=hashlib.sha256();n=0
    with request(url) as src,Path(path).open("xb") as dst:
        while chunk:=src.read(1024*1024):
            n+=len(chunk)
            if n>MAX_BYTES or (size is not None and n>size):raise ValueError("bounded source size exceeded")
            h.update(chunk);dst.write(chunk)
    if h.hexdigest()!=digest or (size is not None and size!=n):raise ValueError("source digest/size mismatch")
    return n
def manifest(root):
    p=Path(root)/"manifest.json";fetch_exact(HANDOFF+"manifest.json",p,MANIFEST_SHA,91839)
    m=json.loads(p.read_text())
    if m.get("generation")!=137 or m.get("source_repository")!=SOURCE or m.get("scope")!=["US","BIST"]:
        raise ValueError("handoff identity mismatch")
    return m
def inventory(pins,api):
    """Match every declared dependency against current release metadata.
    Metadata SHA is not a cold byte restore; unknown digest stays unverified.
    """
    refs={};groups={};seen=set()
    for pin in pins:
        tag,name=validate_pin(pin)
        if pin["sha"] in seen:raise ValueError("duplicate pin")
        seen.add(pin["sha"]);groups.setdefault(tag,[]).append((name,pin))
    for tag,items in groups.items():
        release=api(f"https://api.github.com/repos/{SOURCE}/releases/tags/{tag}")
        found={}
        for page in range(1,21):
            rows=api(f"https://api.github.com/repos/{SOURCE}/releases/{release['id']}/assets?per_page=100&page={page}")
            if not isinstance(rows,list):raise ValueError("invalid asset page")
            for row in rows:
                name=row["name"]
                if name in found:raise ValueError("duplicate asset name")
                found[name]=row
            if len(rows)<100:break
        else:raise ValueError("asset pagination bound")
        for name,pin in items:
            row=found.get(name)
            status="MISSING"
            if row:
                if row.get("state")!="uploaded" or row.get("browser_download_url")!=pin["url"]:status="IDENTITY_MISMATCH"
                elif row.get("digest") is None:status="DIGEST_UNKNOWN"
                elif row["digest"]!="sha256:"+pin["sha"]:status="DIGEST_MISMATCH"
                elif type(row.get("size")) is not int or not 0<row["size"]<=MAX_BYTES:status="SIZE_INVALID"
                else:status="PIN_METADATA_MATCH"
            refs[pin["sha"]]={**pin,"status":status,"bytes":row.get("size") if row else None}
    return refs
def records(path,pin):
    if handoff.sha(path)!=pin["sha"]:raise ValueError("archive file digest")
    count=0;seen=set()
    with gzip.open(path,"rb") as f:
        while line:=f.readline(MAX_LINE+1):
            if len(line)>MAX_LINE:raise ValueError("archive row bound")
            item=json.loads(line);kind=item["type"];row=item["row"]
            if kind not in ("technical","event"):raise ValueError("unknown archived record type")
            key=(kind,row["version"],row["asset"],row["id"])
            if key in seen:raise ValueError("duplicate archive key")
            seen.add(key);count+=1
            if count>pin["records"]:raise ValueError("archive count exceeded")
            yield key,row
    if count!=pin["records"]:raise ValueError("archive count mismatch")
def reopen(path,pin,key):
    if key[2].split(":",1)[0] not in ("US","BIST"):raise ValueError("not retired equity")
    match=None
    for k,row in records(path,pin):
        if k==key:match=row
    if match is None:raise ValueError("exact key not found")
    return {"record":match,"archive_sha256":pin["sha"],"key":list(key),"original_record_sha256":hashlib.sha256(handoff.js(match).encode()).hexdigest(),"central_lab_accept":False,"paper_approved":False,"live_allowed":False}
def main():
    import os
    parser=argparse.ArgumentParser()
    parser.add_argument("--archive-sha")
    parser.add_argument("--kind",choices=("technical","event"))
    parser.add_argument("--version");parser.add_argument("--asset");parser.add_argument("--id")
    args=parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="equity-reopen-") as d:
        root=Path(d);m=manifest(root)
        def api(url):
            with request(url,os.getenv("GH_TOKEN")) as f:return json.load(f)
        refs=inventory(m["history_archive_pins"],api)
        counts=Counter(x["status"] for x in refs.values())
        valid=[x for x in refs.values() if x["status"]=="PIN_METADATA_MATCH"]
        if args.archive_sha:
            pin=refs[args.archive_sha]
            if pin["status"]!="PIN_METADATA_MATCH" or not all((args.kind,args.version,args.asset,args.id)):
                raise ValueError("unverified pin or incomplete exact key")
            p=root/"source.gz";fetch_exact(pin["url"],p,pin["sha"],pin["bytes"])
            print(handoff.js(reopen(p,pin,(args.kind,args.version,args.asset,args.id))))
            return
        # Bounded deterministic cold sample, preserving all referenced assets.
        samples=[];tested=0
        for pin in valid[:8]:
            p=root/(pin["sha"]+".gz");fetch_exact(pin["url"],p,pin["sha"],pin["bytes"])
            key=next((k for k,_ in records(p,pin) if k[2].startswith(("US:","BIST:"))),None)
            if key:
                proof=reopen(p,pin,key)
                samples.append({"archive_sha256":pin["sha"],"key":proof["key"],"record_sha256":proof["original_record_sha256"]})
            else:
                for _ in records(p,pin):pass
            tested+=1
        print("EQUITY_ARCHIVE_DEPENDENCIES "+handoff.js({"generation":137,"manifest_sha256":MANIFEST_SHA,"pins":len(refs),"statuses":dict(counts),"referenced_compressed_bytes":sum(x["bytes"] or 0 for x in refs.values()),"cold_sample_archives":tested,"equity_reopened":samples,"unverified":[x["sha"] for x in refs.values() if x["status"]!="PIN_METADATA_MATCH"],"all_cold_verified":False,"source_retention_required":True,"cutover_authorized":False}),flush=True)
        if len(valid)!=len(refs) or not samples:raise ValueError("unresolved archive dependencies")
if __name__=="__main__":main()
