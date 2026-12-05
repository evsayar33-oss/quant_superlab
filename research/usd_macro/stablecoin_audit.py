"""Independent read-only verification of the GCR fiscal/stablecoin evidence.
No GCR code import, no retrospective strategy acceptance.
"""
import argparse
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
import hashlib
import json
import math
import statistics

SCHEMA="GCR.usd-fiscal-stablecoin.v1"
def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()
def valid(row):
    if (row["schema"]!=SCHEMA or row["research_only"] is not True or row["trade_authorized"] is not False
        or row["paper_approved"] is not False or row["sha256"]!=digest({k:v for k,v in row.items() if k!="sha256"})):
        raise ValueError("source research receipt integrity")
def same(a,b):
    if not math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-6):raise ValueError("independent formula mismatch")
def audit(root,now):
    base={"schema":"QS.usd-fiscal-independent-audit.v1","research_only":True,"trade_authorized":False,
          "paper_approved":False,"checked_at":now.isoformat()}
    root=Path(root)
    if not (root/"latest.json").exists():return base|{"status":"NO_SOURCE_EVIDENCE","events":0}
    latest=json.loads((root/"latest.json").read_bytes());summary=json.loads((root/"summary.json").read_bytes())
    valid(latest);valid(summary)
    events=[json.loads(p.read_bytes()) for p in sorted((root/"events").glob("*.json"))]
    for e in events:
        valid(e)
        t=datetime.fromisoformat(e["observed_at"])
        if t.utcoffset()!=timedelta(0) or t>now:raise ValueError("future or non-UTC source")
        cutoff=(t.date()-timedelta(days=1)).isoformat()
        if any(v["date"]>cutoff for v in e["market_values"].values()):raise ValueError("future market mark")
    if (summary["event_count"]!=len(events) or summary["event_set_sha256"]!=digest(sorted((e["observed_at"],e["sha256"]) for e in events))
            or summary["latest_event_sha256"]!=latest["sha256"] or latest not in events):raise ValueError("event manifest mismatch")
    checks=0
    for e in events:
        features=e["features"];s=e["stablecoin_inputs"];m=e["market_values"];f=e["fiscal_context"]
        for n in (7,30,90):
            key=f"flow_{n}d"
            if key in features:
                a,b=s["current"],s[str(n)]
                if (date.fromisoformat(a["date"])-date.fromisoformat(b["date"])).days!=n:raise ValueError("supply window")
                same(features[key],a["value"]-b["value"])
                same(features[key+"_pct"],100*(a["value"]/b["value"]-1));checks+=2
        sample=s.get("prior_weekly_changes",[])
        if "flow_7d_z" in features:
            same(features["flow_7d_z"],(features["flow_7d"]-statistics.mean(sample))/statistics.stdev(sample));checks+=1
        if "flow_7d_robust_z" in features:
            md=statistics.median(sample);mad=statistics.median(abs(x-md) for x in sample)
            same(features["flow_7d_robust_z"],(features["flow_7d"]-md)/(1.4826*mad));checks+=1
        for key,a,b in (("bill_policy_spread_bp","DGS3MO","DFF"),("term_10y_3m_bp","DGS10","DGS3MO")):
            if key in m:
                p=m[key];same(p["value"],100*(p["components"][a]-p["components"][b]));checks+=1
        if "cpi_yoy_pct" in f:
            old=e["calculation_inputs"]["cpi_prior_year"];v=m["CPIAUCSL"]["value"]
            same(f["cpi_yoy_pct"],100*(v/old-1));same(f["usd_domestic_purchasing_power_yoy_pct"],100*(old/v-1));checks+=2
        for k in ("public_debt","gross_debt"):
            for n in (30,365):
                key=k+f"_growth_{n}d_pct"
                if key in f:
                    old=e["calculation_inputs"][k+f"_prior_{n}d"]["value"]
                    same(f[key],100*(m[k]["value"]/old-1));checks+=1
        if "public_debt_real_growth_yoy_approx_pct" in f:
            same(f["public_debt_real_growth_yoy_approx_pct"],100*((1+f["public_debt_growth_365d_pct"]/100)/(1+f["cpi_yoy_pct"]/100)-1));checks+=1
        if "fed_net_liquidity_proxy_musd" in m:
            p=m["fed_net_liquidity_proxy_musd"];c=p["components"]
            same(p["value"],c["WALCL"]-c["WTREGEN"]-1000*c["RRPONTSYD"]);checks+=1
        for s in e["scenario_not_forecast"]:
            if s["reserve_share_assumption"] not in (0,.5,1) or s["substitution_share_assumption"] not in (0,.5,1):raise ValueError("scenario assumption")
            same(s["hypothetical_net_bill_demand_usd"],features["flow_30d"]*s["reserve_share_assumption"]*(1-s["substitution_share_assumption"]));checks+=1
    t=datetime.fromisoformat(latest["observed_at"])
    return base|{"status":"STALE_SOURCE" if now-t>timedelta(days=3) else "VERIFIED_FORMULAS_REVIEW_ONLY" if checks else "INSUFFICIENT_SOURCE",
                 "events":len(events),"formula_checks":checks,"source_status":latest["status"],
                 "source_event_sha256":latest["sha256"],"source_summary_sha256":summary["sha256"],
                 "note":"Verifies source record integrity and arithmetic, not causality, primary-source truth, or strategy acceptance."}
def main():
    p=argparse.ArgumentParser();p.add_argument("--root",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    res=audit(a.root,datetime.now(timezone.utc));a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(res,sort_keys=True,indent=2)+"\n")
    print("USD_FISCAL_INDEPENDENT",res["status"],res.get("formula_checks",0))
if __name__=="__main__":main()
