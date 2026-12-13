"""Read-only historical exit recovery. Never updates official decisions or orders."""
import argparse
import hashlib
import json
from pathlib import Path
from datetime import date
import numpy as np
import pandas as pd
from lab import candidates as CD
from lab.exit_policy_research import compare,add,report

VERSION="recovery-20261213-v1"
ROOT=Path(__file__).resolve().parents[1]
SEED=ROOT/"research/strategy_recovery/seed.json"
PILOT=("H008","H020")
def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def inventory(seed):
    rows=[]
    for r in seed["rows"]:
        spec=r.get("spec") or {}
        prm=r.get("params") or {}
        reason="RULE_SIGNAL_REPLAY" if spec.get("rule") and prm and prm.get("_exit")==0 and not prm.get("_overlay") else "NEEDS_ORIGINAL_EXECUTOR_ADAPTER"
        rows.append({"id":r["id"],"original_verdict":r["verdict"],"original_reasons":r.get("reasons"),
                     "original_trials":r.get("n_trials"),"original_data_end":r.get("data_end"),
                     "recovery_key":digest({"version":VERSION,"entry":r}),"adapter":reason,
                     "status":"QUEUED" if reason=="RULE_SIGNAL_REPLAY" else "BLOCKED_ADAPTER"})
    return rows

def study(p,entry,exit_signal,side,cost,cutoff,holds=(5,10,20),max_events=1000):
    """Same signal cohort; compare to original signal exit capped at each horizon.
    Only source-observed bars and known member eligibility; overlapping event marks
    are NOT portfolio PnL. The entire historical sample is now development data.
    """
    raw=p.extra.get("source_ohlcv_valid")
    if raw is None:return {"status":"BLOCKED_RAW_PRICE_MASK"}
    valid=raw.reindex_like(p.c).fillna(False).to_numpy(dtype=bool,copy=True)
    membership=p.member
    if membership is not None:
        valid &= membership.reindex_like(p.c).fillna(False).to_numpy(dtype=bool)
    o=p.o.to_numpy(dtype=float);c=p.c.to_numpy(dtype=float)
    ev=entry.reindex_like(p.c).fillna(False).to_numpy(dtype=bool)
    ex=exit_signal.reindex_like(p.c).fillna(False).to_numpy(dtype=bool)
    end=int(p.index.searchsorted(pd.Timestamp(cutoff),side="right"))
    ii,jj=np.nonzero(ev[:end])
    hmax=max(holds)
    eligible=ii+1+hmax<end
    ii,jj=ii[eligible],jj[eligible]
    count=len(ii)
    if count>max_events:
        keep=np.sort(np.random.default_rng(42).choice(count,max_events,replace=False))
        ii,jj=ii[keep],jj[keep]
    book={};bad=0;good=0
    for i,j in zip(ii,jj):
        e=i+1
        if not valid[i:e+hmax+1,j].all():bad+=1;continue
        op=o[e:e+hmax+1,j];cl=c[e:e+hmax,j]
        if not (np.isfinite(op).all() and np.isfinite(cl).all() and (op>0).all() and (cl>0).all()):bad+=1;continue
        good+=1
        for h in holds:
            fills=side*(op[:h+1]/op[0]-1)
            triggers=side*(cl[:h]/op[0]-1)
            marks=compare(triggers,fills,cost)
            if not marks:continue
            exit_at=next((k+1 for k,v in enumerate(ex[e:e+h,j]) if v),h)
            base=float(fills[exit_at]-cost)
            marks["original_signal_capped"]={"net":base,"net_2x":base-cost,"delta":0.,"hold":exit_at}
            for m in marks.values():m["delta"]=m["net"]-base
            add(book,str(h),marks)
    summary=report(book)
    for group in summary.values():
        for metric in group.values():metric["mean_delta_vs_original_signal_capped"]=metric.pop("mean_delta_vs_fixed")
    return {"status":"MEASURED_EXPLORATORY" if good else "BLOCKED_NO_COMPLETE_PATH",
            "eligible_events_before_sampling":count,"sampled_events":len(ii),"valid_events":good,
            "invalid_events":bad,"side":side,"roundtrip_cost":cost,
            "membership_mask_present":membership is not None,
            "baseline":"original signal exit capped at each horizon, not original portfolio",
            "portfolio_return":False,"untouched_oos":False,"overlap_possible":True,"policies":summary}

def run(seed,ids,loader):
    rows={r["id"]:r for r in seed["rows"]};q=inventory(seed);lookup={r["id"]:r for r in q}
    cache={};out=[]
    for hid in ids:
        r=rows[hid];ticket=lookup[hid]
        if ticket["status"]!="QUEUED":
            out.append(ticket);continue
        spec=r["spec"];key=digest({k:spec.get(k) for k in ("universe","start","timeframe","tickers")})
        try:
            if key not in cache:cache[key]=loader(spec)
            p,costs=cache[key]
            if p.member is None and spec["universe"] in ("sp_megacap","us_largecap_100","bist30","bist100"):
                out.append({**ticket,"status":"BLOCKED_MEMBERSHIP_MASK"});continue
            cand=CD.from_spec(spec);v=CD.Variant(r["variant"],r["params"])
            sig=cand._signals(p,v)
            sides={}
            if cand.side!="short":sides["long"]=study(p,sig.entry_long,sig.exit_long,1,2*costs.per_turnover,r["data_end"])
            if cand.side!="long" and sig.entry_short is not None:sides["short"]=study(p,sig.entry_short,sig.exit_short,-1,2*costs.per_turnover,r["data_end"])
            status="MEASURED_EXPLORATORY" if any(x["status"]=="MEASURED_EXPLORATORY" for x in sides.values()) else "BLOCKED_NO_MEASURED_SIDE"
            out.append({**ticket,"status":status,"sides":sides})
        except Exception as exc:
            out.append({**ticket,"status":"BLOCKED_EXECUTION","error":f"{type(exc).__name__}: {exc}"[:300]})
    return {"schema":VERSION,"source_registry_blob":seed["source_registry_blob"],"queue":q,"results":out,
            "research_only":True,"new_forward_evidence":False,"official_verdicts_changed":False}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",required=True)
    parser.add_argument("--pilot",action="store_true")
    parser.add_argument("--inventory-only",action="store_true")
    args=parser.parse_args()
    seed=json.loads(SEED.read_text())
    ids=[r["id"] for r in inventory(seed) if r["status"]=="QUEUED"]
    if args.inventory_only:ids=[]
    elif args.pilot:ids=[i for i in PILOT if i in ids]
    else:
        week=max(0,(date.today()-date(2026,12,13)).days//7)
        ids=[ids[(week*2+i)%len(ids)] for i in range(min(2,len(ids)))]
    from run import get_panel
    out=run(seed,ids,lambda spec:get_panel(spec,False))
    Path(args.output).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"queue":len(out["queue"]),"results":[{"id":r["id"],"status":r["status"],"sides":{k:{"status":v["status"],"valid_events":v.get("valid_events")} for k,v in r.get("sides",{}).items()}} for r in out["results"]]}))

if __name__=="__main__":main()
