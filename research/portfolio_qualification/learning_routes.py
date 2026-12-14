"""Audit actual native learning handoffs, distinct from design or approval.

Only typed, compatible source/destination contracts are observed. No arbitrary
all-to-all strategy propagation, private data export, remote execution, or
assertion that source-native results are independent validation.
"""
from datetime import datetime,timezone,timedelta
from pathlib import Path
from collections import Counter
import argparse,json,os,re
from .audit import collect,get_text,load_catalog
from .native_fleet import summarize

SCHEMA="QS.native_learning_routes.v1"
SCANNERS=("bist_scanner","US_SCANNER")
HASH=re.compile(r"[a-f0-9]{64}")
SHA=re.compile(r"[a-f0-9]{40}")
ROUTES=(
    ("US_SCANNER","bist_scanner","fundamental_recipe_feedback"),
    ("bist_scanner","US_SCANNER","fundamental_recipe_feedback"),
    ("global_capital_radar","early_accumulation_radar","crypto_publisher_agreement"),
    ("global_capital_radar","temel_eaverse","etf_publisher_agreement"),
    ("tier1_quant_terminal","quant_superlab","h120_evidence_reader"),
    ("early_accumulation_radar","quant_superlab","h119_evidence_reader"),
)
FEEDS={
    "bist_scanner":{"latest":("fsi-state","latest.json"),"checkpoint":("fsi-state","checkpoint.json")},
    "US_SCANNER":{"latest":("fsi-state","latest.json"),"checkpoint":("fsi-state","checkpoint.json")},
    "early_accumulation_radar":{"latest":("research/v18-adaptive-evidence","research_archive/v18/latest.json")},
    "temel_eaverse":{"latest":("main","state/latest.json"),"agreement":("main","state/coverage_publisher_agreement_v1/report.json")},
    "quant_superlab":{"h119":("research/h119-autonomous-evidence","research_evidence/h119/latest.json"),
                     "h120":("research/h120-tier1-evidence","tier1_h120/latest.json")},
}
def n(v):
    if type(v) is not int or v<0:raise ValueError("invalid native counter")
    return v

def fresh(value,now,days=7):
    dt=datetime.fromisoformat(value.replace("Z","+00:00"))
    if dt.utcoffset() is None or not timedelta(0)<=now-dt<=timedelta(days=days):
        raise ValueError("stale or future native receipt")
    return dt.isoformat()

def scanner(source,destination,f,now):
    e=f["evidence"]
    verified=summarize(destination,e,f.get("identities",{}))
    if not verified["source_summary_verified"]:raise ValueError("checkpoint/report mismatch")
    d=e["latest"]["discovery"];p=d["peer_source"];l=d["peer_learning"]
    if d["research_scope"]!="FUNDAMENTAL_ONLY" or p["peer"]!=source or any(
        x.get("research_only") is not True or x.get("trade_authorized") is not False for x in (p,l)):
        raise ValueError("wrong peer scope")
    stamp=fresh(e["latest"]["asof"],now)
    total=n(d["counts"].get("peer_design_admitted",0))
    feedback=n(d.get("peer_feedback_total",0))
    admitted=n(l["admitted"]);pending=n(l["pending"])
    if admitted>total or feedback>total:raise ValueError("inconsistent native admission")
    link=p["status"]
    if link=="SOURCE_VERIFIED":
        fresh(p["observed_at"],now)
        if not SHA.fullmatch(p["blob_sha"]):raise ValueError("missing peer blob identity")
    return {"observed_at":stamp,"source_transport_status":link,"admitted_this_cycle":admitted,
            "admitted_total":total,"pending_local_designs":pending,"native_feedback_recorded":feedback,
            "status":"LOCAL_ADMISSION_OBSERVED" if total else "WAITING_LOCAL_ADMISSION" if link=="SOURCE_VERIFIED" else "SOURCE_UNAVAILABLE",
            "source_blob":p.get("blob_sha"),"feedback_is_independent_validation":False}

def early(f,now):
    a=f["evidence"]["latest"];p=a["peer_flow_synthesis"]
    if not str(a["schema"]).startswith("EAR.adaptive.v18") or p["version"]!="EAR.GCR-publisher-agreement.v1" or p["peer"]!="global_capital_radar" or a["paper_approved"] is not False or a["trade_authorized"] is not False or p["independent_upstream_proven"] is not False:
        raise ValueError("EAR peer contract")
    stamp=fresh(a["asof"],now)
    measurements=p.get("measurements",[])
    if not isinstance(measurements,list):raise ValueError("EAR measurements")
    registered=n(p["new_registration_count"])
    return {"observed_at":stamp,"plan_count":n(p["plan_count"]),"registered_this_cycle":registered,
            "reported_native_measurements":len(measurements),
            "status":"LOCAL_FORWARD_REGISTRATION_REPORTED" if registered or measurements else "WAITING_LOCAL_ADMISSION"}

def temel(f,now):
    a=f["evidence"]["latest"];r=f["evidence"]["agreement"]
    p=a["native_etf_research"]["session_relative_v1"]["publisher_agreement_v1"]
    if (p["schema"]!="CAPITAL_GCR_PUBLISHER_AGREEMENT_V1" or r["schema"]!=p["schema"]
            or p["research_only"] is not True or p["paper_approved"] is not False
            or p["live_allowed"] is not False or p["imported_peer_outcomes"] is not False
            or r["paper_approved"] is not False or r["live_allowed"] is not False
            or r["selection_permitted"] is not False or not SHA.fullmatch(a["metadata"]["source_sha"])):
        raise ValueError("ETF peer contract")
    stamp=fresh(a["metadata"]["observed_at"],now)
    clock=datetime.fromtimestamp(n(r["observed_at"]),timezone.utc)
    if not timedelta(0)<=now-clock<=timedelta(days=7):raise ValueError("stale coverage state")
    methods=r["methods"];size=len(methods)
    if not 0<size<=64 or len(set(methods))!=size or any(not x.startswith("gcr_publisher_agreement_v1:") for x in methods):raise ValueError("unknown catalogue")
    pending=priced=0
    for track,t in r["tracks"].items():
        if track.startswith("SGOV/") or track.split("/")[-1] not in ("4S","1G"):continue
        bits=0
        for row in t["pending"]:
            b=int(row["rules"],16)
            if b<=0 or b>>size or b&bits:raise ValueError("pending mask overlap")
            bits|=b
        pending+=bits.bit_count()
        seen=0
        for mask,count,*_ in t["groups"]:
            b=int(mask,16)
            if b<=0 or b>>size or b&seen:raise ValueError("group mask overlap")
            seen|=b
            priced+=b.bit_count()*n(count)
        if seen!=(1<<size)-1:raise ValueError("missing method group")
    if pending!=n(p["method_cells"]["pending"]) or priced!=n(p["method_cells"]["priced_method_windows"]):
        raise ValueError("summary/state mismatch")
    return {"observed_at":stamp,"source_commit":a["metadata"]["source_sha"],"local_pending_method_windows":pending,
            "local_priced_method_windows":priced,"status":"LOCAL_FORWARD_REGISTRATION_REPORTED" if pending or priced else "WAITING_LOCAL_ADMISSION"}

def lab(route,f,now):
    alias="h119" if route.startswith("h119") else "h120"
    a=f["evidence"][alias]
    expected="QS.h119.autonomous_alpha.v1" if alias=="h119" else "QS.h120.tier1_intelligence.v1"
    if a["schema"]!=expected:raise ValueError("wrong lab bridge")
    if alias=="h120" and (a["research_only"] is not True or a["production_logic"]!="UNCHANGED"):
        raise ValueError("wrong H120 scope")
    return {"observed_at":fresh(a["asof_utc"],now),"status":"EVIDENCE_READER_NOT_NATIVE_HYPOTHESIS_ADMISSION",
            "source_commits":a["source_commits"]}

def evaluate(source,destination,kind,f,now):
    base={"source":source,"destination":destination,"route":kind,"destination_commit_pins":f.get("ref_pins",{}),
          "destination_file_hashes":f.get("identities",{}),"research_only":True,"trade_authorized":False,
          "independent_validation_verified":False}
    try:
        if f.get("errors"):raise ValueError("source files unavailable")
        result=scanner(source,destination,f,now) if kind=="fundamental_recipe_feedback" else early(f,now) if kind=="crypto_publisher_agreement" else temel(f,now) if kind=="etf_publisher_agreement" else lab(kind,f,now)
        return {**base,**result}
    except (ValueError,TypeError,KeyError,AttributeError,OverflowError) as exc:
        return {**base,"status":"UNVERIFIED_OR_UNAVAILABLE","reason":type(exc).__name__}

def run(now=None,fetch=get_text,token=None):
    now=now or datetime.now(timezone.utc)
    loaded={name:collect({"name":name,"source_visibility":"public","feeds":feeds},fetch=fetch,token=token) for name,feeds in FEEDS.items()}
    routes=[evaluate(s,d,k,loaded[d],now) for s,d,k in ROUTES]
    active=[p["name"] for p in load_catalog()["projects"] if p.get("lifecycle")!="historical_only"]
    repos={name:{"status":"PRIVATE_LOCAL_ONLY" if name=="us_f1_bot" else "TYPED_ROUTE_REPORTED" if any(name in (r["source"],r["destination"]) for r in routes) else "NO_NATIVE_TRANSFER_CONTRACT_VERIFIED",
                 "route_count":sum(name in (r["source"],r["destination"]) for r in routes)} for name in active}
    return {"schema":SCHEMA,"observed_at":now.isoformat(),"routes":routes,"repos":repos,
            "route_status_counts":dict(Counter(r["status"] for r in routes)),
            "full_fleet_learning_verified":False,"all_to_all_enabled":False,"trade_authorized":False}

def main():
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    data=run(token=os.getenv("GH_TOKEN"))
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(data,sort_keys=True,indent=2,allow_nan=False)+"\n")
    for route in data["routes"]:
        print("NATIVE_LEARNING_ROUTE",route["source"],route["destination"],route["status"],flush=True)

if __name__=="__main__":main()
