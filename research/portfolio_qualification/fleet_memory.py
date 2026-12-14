"""Federated, non-promoting native evidence receipt memory.

Only public source metadata is copied. A receipt is not a trial, and a
source revision is not a fresh independent market observation. The source
repositories retain their full native ledgers and decision authority.
"""
from __future__ import annotations
import argparse
import base64
import binascii
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen
from urllib.parse import quote
from .audit import get_text, load_catalog

SCHEMA="QS.fleet_receipt_memory.v1"
OWNER="evsayar33-oss"
HEX=re.compile(r"^[0-9a-f]{40}(?:[0-9a-f]{24})?$")
KEY=re.compile(r"^[A-Za-z0-9_.-]{1,100}$")
STATUS=re.compile(r"^[A-Z0-9_]{1,100}$")


def canonical(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def stamp(value):
    dt=datetime.fromisoformat(value.replace("Z","+00:00"))
    if dt.tzinfo is None:raise ValueError("naive clock")
    return dt.astimezone(timezone.utc)


NATIVE_BYTE_CAP=16*1024*1024


def verified_proof(row):
    expected=("NATIVE_RELEASE_CONTENT_VERIFIED" if row["source_scope"][1]=="@release"
              else "NATIVE_BLOB_CONTENT_VERIFIED")
    return row.get("native_blob_proof")==expected


def public_bytes(url, accept):
    """Bounded public-only content transport; no credentials."""
    with urlopen(Request(url,headers={"User-Agent":"qs-fleet-public/1","Accept":accept}),timeout=30) as response:
        raw=response.read(NATIVE_BYTE_CAP+1)
    if len(raw)>NATIVE_BYTE_CAP:raise ValueError("native bytes exceed bound")
    return raw


def verify_release_panel(repo,scope,pin,fetch,binary_fetch):
    if (repo!=OWNER+"/eaverse" or scope!=[repo,"@release","research-state-v1"]
            or not re.fullmatch(r"[a-f0-9]{64}",pin)):
        return "NATIVE_RELEASE_PROOF_NOT_CHECKED"
    try:
        tag=scope[2]
        doc=json.loads(fetch(f"https://api.github.com/repos/{repo}/releases/tags/{tag}",None))
        pattern=re.compile(r"paper-panel-[0-9]{12}-[0-9]{4}-"+pin+r"\.json(?:\.gz)?")
        matches=[a for a in doc["assets"] if pattern.fullmatch(a["name"]) and a.get("state")=="uploaded"]
        if len(matches)!=1:return "NATIVE_RELEASE_ASSET_NOT_LOCATED"
        a=matches[0];size=a["size"]
        if type(size) is not int or not 0<size<=NATIVE_BYTE_CAP or a.get("digest")!="sha256:"+pin:
            return "NATIVE_RELEASE_METADATA_UNVERIFIED"
        if binary_fetch is None:return "NATIVE_RELEASE_PROOF_NOT_CHECKED"
        raw=binary_fetch(f"https://github.com/{repo}/releases/download/{tag}/{quote(a['name'],safe='')}","application/octet-stream")
        return ("NATIVE_RELEASE_CONTENT_VERIFIED" if len(raw)==size and hashlib.sha256(raw).hexdigest()==pin
                else "NATIVE_RELEASE_DIGEST_MISMATCH")
    except (OSError,ValueError,TypeError,KeyError,AttributeError,RuntimeError):
        return "NATIVE_RELEASE_UNAVAILABLE"


def verify_git_blob(repo, pin, fetch, binary_fetch=None):
    """Independently verify bounded public blob bytes, never export payload.

    A blob hash proves content identity, not its historical branch position,
    market validity or a genuinely untouched test. Release SHA-256 receipts
    and synthetic day-path selectors need a different native proof adapter.
    """
    if not re.fullmatch(r"[a-f0-9]{40}",pin):
        return "NATIVE_RELEASE_PROOF_NOT_CHECKED"
    try:
        # No credential on the content request, even if visibility changes
        # between the metadata check and this fetch.
        data=json.loads(fetch(f"https://api.github.com/repos/{repo}/git/blobs/{pin}",None))
        size=data["size"]
        if (data.get("sha")!=pin or data.get("encoding")!="base64"
                or type(size) is not int or not 0<size<=2_000_000
                or not isinstance(data.get("content"),str)):
            return "NATIVE_BLOB_METADATA_UNVERIFIED"
        raw=base64.b64decode("".join(data["content"].split()),validate=True)
        if len(raw)!=size or hashlib.sha1(f"blob {size}\0".encode()+raw).hexdigest()!=pin:
            return "NATIVE_BLOB_DIGEST_MISMATCH"
        return "NATIVE_BLOB_CONTENT_VERIFIED"
    except (OSError,ValueError,TypeError,KeyError,AttributeError,RuntimeError,binascii.Error):
        if binary_fetch is not None:
            try:
                raw=binary_fetch(f"https://api.github.com/repos/{repo}/git/blobs/{pin}","application/vnd.github.raw+json")
                if 0<len(raw)<=NATIVE_BYTE_CAP and hashlib.sha1(f"blob {len(raw)}".encode()+bytes([0])+raw).hexdigest()==pin:
                    return "NATIVE_BLOB_CONTENT_VERIFIED"
                return "NATIVE_BLOB_DIGEST_MISMATCH"
            except (OSError,ValueError,TypeError,RuntimeError):pass
        return "NATIVE_BLOB_UNAVAILABLE"


def source(project,fetch=get_text,token=None,binary_fetch=None):
    if binary_fetch is None and fetch is get_text:binary_fetch=public_bytes
    name=project["name"];repo=OWNER+"/"+name
    # Static private deny-list plus live visibility check; raw fetch is
    # deliberately unauthenticated, including for previously public repos.
    if project.get("source_visibility")!="public":
        return {"repo":repo,"status":"PRIVATE_SOURCE_NOT_EXPORTED"}
    try:
        meta=json.loads(fetch(f"https://api.github.com/repos/{repo}",token))
        if meta.get("private") is not False or meta.get("visibility")!="public" or meta.get("archived") is True:
            return {"repo":repo,"status":"NONPUBLIC_OR_ARCHIVED_NOT_EXPORTED"}
        ref=json.loads(fetch(f"https://api.github.com/repos/{repo}/git/ref/heads/ops-health",token))
        pin=ref["object"]["sha"]
        if not re.fullmatch(r"[a-f0-9]{40}",pin):raise ValueError("bad health ref")
        raw=fetch(f"https://raw.githubusercontent.com/{repo}/{pin}/repository-health.json",None)
        doc=json.loads(raw)
        row=doc["native_evidence_health"]
        scope=row["receipt_scope"];native_pin=row["receipt_pin"];identity=row["receipt_identity"]
        if (not isinstance(scope,list) or len(scope)!=3 or scope[0]!=repo
                or any(not isinstance(x,str) or not x or len(x)>300 for x in scope)
                or not isinstance(native_pin,str) or not HEX.fullmatch(native_pin)
                or identity!=hashlib.sha256(json.dumps([*scope,native_pin],separators=(",",":")).encode()).hexdigest()
                or row.get("trade_authorized") is not False):
            raise ValueError("native receipt identity mismatch")
        native_clock=stamp(row["observed_at"]);health_clock=stamp(doc["observed_at"])
        if native_clock>health_clock:raise ValueError("future source receipt")
        status=row["status"]
        if not isinstance(status,str) or not STATUS.fullmatch(status):raise ValueError("bad source status")
        counts={k:v for k,v in row.get("source_counts",{}).items()
                if isinstance(k,str) and KEY.fullmatch(k) and type(v) is int and v>=0}
        return {"repo":repo,"status":"SOURCE_RECEIPT_OBSERVED","receipt_identity":identity,
                "source_scope":scope,"source_pin":native_pin,"source_observed_at":native_clock.isoformat(),
                "health_commit":pin,"health_sha256":hashlib.sha256(raw.encode()).hexdigest(),
                "health_observed_at":health_clock.isoformat(),
                "native_blob_proof":(verify_release_panel(repo,scope,native_pin,fetch,binary_fetch)
                                     if scope[1]=="@release" else verify_git_blob(repo,native_pin,fetch,binary_fetch)),
                "native_status":status,"source_counts":counts}
    except (OSError,ValueError,TypeError,KeyError,AttributeError,RuntimeError) as exc:
        return {"repo":repo,"status":"SOURCE_UNAVAILABLE_OR_INVALID","error_type":type(exc).__name__}


def read_history(root):
    """Stream ordered monthly shards; no growing in-memory history."""
    last="GENESIS";clocks={};count=0
    for p in sorted(Path(root).glob("journal-*.jsonl")):
        with p.open(encoding="utf-8") as f:
            for line in f:
                if len(line)>8192:raise ValueError("oversized fleet record")
                row=json.loads(line);proof={k:v for k,v in row.items() if k!="sha256"}
                if row.get("schema")!=SCHEMA or row.get("prev_sha256")!=last or row.get("sha256")!=digest(proof):
                    raise ValueError("fleet receipt chain changed")
                scope=tuple(row["source_scope"]);clock=stamp(row["source_observed_at"]);identity=row["receipt_identity"]
                if len(scope)!=3 or scope[0]!=row["repo"]:raise ValueError("fleet receipt scope mismatch")
                prior=clocks.get(scope)
                if prior and clock<prior[0]:raise ValueError("fleet receipt clock rewind")
                if row.get("proof_upgrade",False):
                    if (not prior or clock!=prior[0] or identity not in prior[1]
                            or prior[1][identity] or not verified_proof(row)
                            or row.get("independent_trial_proven") is not False
                            or row.get("trade_authorized") is not False):
                        raise ValueError("invalid fleet proof upgrade")
                    prior[1][identity]=True
                elif prior and clock==prior[0]:
                    if identity in prior[1]:raise ValueError("fleet receipt repeated")
                    prior[1][identity]=verified_proof(row)
                else:clocks[scope]=(clock,{identity:verified_proof(row)})
                last=row["sha256"];count+=1
    return last,clocks,count


def collect(root,projects=None,fetch=get_text,token=None,now=None,write=False):
    now=(now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    projects=[p for p in (projects if projects is not None else load_catalog()["projects"])
              if p.get("lifecycle","active")=="active"]
    if len({p["name"] for p in projects})!=len(projects):raise ValueError("duplicate projects")
    root=Path(root)
    last,clocks,count=read_history(root)
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows=list(pool.map(lambda p:source(p,fetch,token),projects))
    new=[];report=[];upgrades=0
    for row in sorted(rows,key=lambda x:x["repo"]):
        result={"repo":row["repo"],"status":row["status"]}
        if row["status"]=="SOURCE_RECEIPT_OBSERVED":
            clock=stamp(row["source_observed_at"]);identity=row["receipt_identity"]
            prior=clocks.get(tuple(row["source_scope"]))
            result["native_blob_proof"]=row["native_blob_proof"]
            if clock>now or stamp(row["health_observed_at"])>now:result["status"]="FUTURE_SOURCE_CLOCK"
            elif prior and clock<prior[0]:result["status"]="OLDER_RECEIPT_NOT_APPENDED"
            elif prior and clock==prior[0] and identity in prior[1]:
                result["durable_content_verified"]=prior[1][identity]
                if not prior[1][identity] and verified_proof(row):
                    entry={**row,"schema":SCHEMA,"collected_at":now.isoformat(),
                           "same_observation_revision":False,"proof_upgrade":True,
                           "independent_trial_proven":False,"trade_authorized":False,"prev_sha256":last}
                    entry["sha256"]=digest(entry);last=entry["sha256"];new.append(entry)
                    upgrades+=1
                    result["status"]="EXISTING_RECEIPT_PROOF_UPGRADED"
                    result["durable_content_verified"]=write
                else:result["status"]="UNCHANGED_RECEIPT_NOT_APPENDED"
            else:
                revision=bool(prior and clock==prior[0])
                entry={**row,"schema":SCHEMA,"collected_at":now.isoformat(),
                       "same_observation_revision":revision,"independent_trial_proven":False,
                       "trade_authorized":False,"prev_sha256":last}
                entry["sha256"]=digest(entry);last=entry["sha256"];new.append(entry)
                result["status"]="SOURCE_REVISION" if revision else "NEW_SOURCE_RECEIPT"
                result["durable_content_verified"]=write and verified_proof(row)
        report.append(result)
    if write and new:
        root.mkdir(parents=True,exist_ok=True)
        path=root/("journal-"+now.strftime("%Y-%m")+".jsonl")
        # A serialized GitHub workflow is the sole writer; append only.
        with path.open("a",encoding="utf-8") as f:
            for entry in new:f.write(canonical(entry)+"\n")
            f.flush();os.fsync(f.fileno())
        verified,_,total=read_history(root)
        if verified!=last or total!=count+len(new):raise ValueError("fleet append readback mismatch")
    result={"schema":SCHEMA,"asof":now.isoformat(),"active_catalog_repositories":len(projects),
            "new_receipts":len(new)-upgrades,"proof_upgrades":upgrades,
            "durable_records":count+len(new) if write else count,
            "durable_content_verified_count":sum(x.get("durable_content_verified") is True for x in report),
            "repos":report,"private_data_exported":False,"full_trial_ledger_verified":False,
            "native_blob_content_verified_count":sum(x.get("native_blob_proof")=="NATIVE_BLOB_CONTENT_VERIFIED" for x in report),
            "native_release_content_verified_count":sum(x.get("native_blob_proof")=="NATIVE_RELEASE_CONTENT_VERIFIED" for x in report),
            "independent_preregistration_proven":False,"trade_authorized":False}
    return result


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    result=collect(args.root,token=os.getenv("GH_TOKEN"),write=args.write)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("FLEET_RECEIPT_MEMORY",json.dumps(result,sort_keys=True))


if __name__=="__main__":main()
