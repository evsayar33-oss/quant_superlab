"""Read-only historical exit recovery. Never updates official decisions or orders."""
import argparse
import recovery_storage as store
import hashlib
import json
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from lab import candidates as CD
from lab.exit_policy_research import compare_peer,add,report

VERSION="recovery-20261213-v1"
ROOT=Path(__file__).resolve().parents[1]
SEED=ROOT/"research/strategy_recovery/seed.json"
PILOT=("H008","H020")
def digest(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False).encode()).hexdigest()

def capability():
    """Only material recovery changes invalidate a completed ticket."""
    h=hashlib.sha256()
    # Include data, costs and execution as well as policy code. Never use a
    # volatile repository HEAD: unrelated commits must not requeue history.
    paths=[ROOT/"run.py",*sorted((ROOT/"lab").rglob("*.py")),*sorted((ROOT/"config").glob("*.yaml"))]
    for path in paths:
        h.update(str(path.relative_to(ROOT)).encode());h.update(b"\0");h.update(path.read_bytes());h.update(b"\0")
    return h.hexdigest()

def select_batch(queue,state,limit=2,*,by_key=False,now=None):
    epoch=int(now.timestamp()) if now is not None else None
    tickets=[r for r in queue if r["status"]=="QUEUED"]
    pending=[]
    for r in tickets:
        prev=state.get(r["recovery_key"],{})
        if prev.get("status")=="MEASURED_EXPLORATORY":continue
        # Persistent blocked evidence is not discarded, but repeated data
        # failure backs off for 1,2,4,8,16,30 days. New code gets a new key.
        attempts=prev.get("attempts",0)
        delay=min(30,2**min(max(0,attempts-1),5))*86400
        if epoch is not None and attempts and epoch-prev.get("checked_ts",0)<delay:continue
        pending.append(r)
    pending.sort(key=lambda r:(state.get(r["recovery_key"],{}).get("attempts",0),r["id"],r["recovery_key"]))
    return [r["recovery_key" if by_key else "id"] for r in pending[:limit]]

def extend_seed(seed,registry):
    """Preserve each distinct historical version, not just the latest ID."""
    rows=list(seed["rows"]);seen={digest(r) for r in rows}
    for hid,r in sorted(registry.get("hypotheses",{}).items()):
        if r.get("verdict") not in ("REJECT","WATCH"):continue
        row={"id":hid,**{k:r.get(k) for k in ("verdict","reasons","kind","spec","params","variant","data_end","n_trials")}}
        key=digest(row)
        if key not in seen:rows.append(row);seen.add(key)
    return {**seed,"rows":rows}

def update_progress(state,results,now=None):
    for r in results:
        k=r["recovery_key"]
        state[k]={"status":r["status"],"attempts":state.get(k,{}).get("attempts",0)+1,
                  "id":r["id"],"receipt_sha":digest(r),
                  "checked_ts":int(now.timestamp()) if now is not None else 0}
    return state

def inventory(seed):
    rows=[];cap=capability();seen=set()
    for r in seed["rows"]:
        spec=r.get("spec") or {}
        prm=r.get("params") or {}
        reason=("RULE_SIGNAL_REPLAY" if spec.get("rule") and prm and prm.get("_exit")==0 and not prm.get("_overlay")
                else "RULE_NATIVE_PORTFOLIO_REPLAY" if spec.get("rule") and prm
                else "WEIGHT_INTENT_REPLAY" if spec.get("strategy") and prm
                else "NEEDS_ORIGINAL_EXECUTOR_ADAPTER")
        original=digest(r);key=digest({"version":VERSION,"capability":cap,"entry":r})
        if key in seen:continue
        seen.add(key)
        rows.append({"id":r["id"],"original_verdict":r["verdict"],"original_reasons":r.get("reasons"),
                     "original_trials":r.get("n_trials"),"original_data_end":r.get("data_end"),
                     "original_version_sha":original,"capability_sha":cap,
                     "recovery_key":key,"adapter":reason,
                     "status":"QUEUED" if reason!="NEEDS_ORIGINAL_EXECUTOR_ADAPTER" else "BLOCKED_ADAPTER"})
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
            marks=compare_peer(triggers,fills,cost)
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

def weight_signals(target):
    """Native target intentions, not positions or order fills; no lookahead."""
    sign=np.sign(target.fillna(0))
    before=sign.shift(1).fillna(0)
    return {1:((sign==1)&(before!=1),sign!=1),-1:((sign==-1)&(before!=-1),sign!=-1)}

def portfolio_replay(cand,p,v,costs,cutoff):
    """Native portfolio engine with the same rule, filter, sizing and costs.
    Alternative exits may change slot availability/re-entry, so this is not
    the matched-entry event experiment. No selection, no forward evidence.
    """
    from lab.trade_engine import EXIT_GRID
    from lab import metrics
    base=cand.run(p,v,costs)
    trials=[]
    original=v.params["_exit"]
    # Fixed small pilot, distinct original retained. No result-based selection.
    choices=[i for i in (0,22,34,38) if i!=original]
    end=pd.Timestamp(cutoff)
    for i in choices:
        alt=CD.Variant(v.key+"|recovery_exit="+str(i),{**v.params,"_exit":i})
        try:
            r=cand.run(p,alt,costs)
            idx=base.returns.index.intersection(r.returns.index)
            idx=idx[idx<=end]
            a,b=base.returns.reindex(idx),r.returns.reindex(idx)
            if not len(idx) or not np.isfinite(a).all() or not np.isfinite(b).all():
                trials.append({"exit":i,"status":"BLOCKED_COMMON_PATH"});continue
            base2=a-base.turnover.reindex(idx)*costs.per_turnover
            alt2=b-r.turnover.reindex(idx)*costs.per_turnover
            if not np.isfinite(base2).all() or not np.isfinite(alt2).all():
                trials.append({"exit":i,"status":"BLOCKED_COST_PATH"});continue
            trials.append({"exit":i,"policy":EXIT_GRID[i].label(),"status":"MEASURED_EXPLORATORY","bars":len(idx),
                "start":str(idx[0]),"end":str(idx[-1]),
                "original_compound":float((1+a).prod()-1),"alternative_compound":float((1+b).prod()-1),
                "original_compound_2x":float((1+base2).prod()-1),"alternative_compound_2x":float((1+alt2).prod()-1)})
        except Exception as exc:trials.append({"exit":i,"status":"BLOCKED_EXECUTION","error":str(exc)[:200]})
    return {"status":"MEASURED_EXPLORATORY" if any(x["status"]=="MEASURED_EXPLORATORY" for x in trials) else "BLOCKED_NO_COMPARABLE_PORTFOLIO",
            "original_exit":original,"trials":trials,"same_entry_intent_not_same_fills":True,"untouched_oos":False}

def run(seed,ids,loader):
    rows={digest(r):r for r in seed["rows"]};q=inventory(seed)
    lookup={r["recovery_key"]:r for r in q}
    cache={};out=[]
    for key in ids:
        ticket=lookup.get(key)
        if ticket is None:
            matches=[r for r in q if r["id"]==key]
            if len(matches)!=1:raise ValueError("ambiguous or missing original hypothesis version")
            ticket=matches[0]
        r=rows[ticket["original_version_sha"]]
        if ticket["status"]!="QUEUED":
            out.append(ticket);continue
        spec=r["spec"];key=digest({k:spec.get(k) for k in ("universe","start","timeframe","tickers")})
        try:
            if key not in cache:cache[key]=loader(spec)
            p,costs=cache[key]
            if p.member is None and spec["universe"] in ("sp_megacap","us_largecap_100","bist30","bist100"):
                out.append({**ticket,"status":"BLOCKED_MEMBERSHIP_MASK"});continue
            cand=CD.from_spec(spec);v=CD.Variant(r["variant"],r["params"])
            # Current carry costs cannot be represented by the event mark adapter.
            if ticket["adapter"]!="RULE_NATIVE_PORTFOLIO_REPLAY" and (costs.borrow_annual or costs.funding_annual):
                out.append({**ticket,"status":"BLOCKED_CARRY_MODEL_ADAPTER"});continue
            if ticket["adapter"]=="RULE_NATIVE_PORTFOLIO_REPLAY":
                result=portfolio_replay(cand,p,v,costs,r["data_end"])
                out.append({**ticket,"status":result["status"],"native_portfolio":result});continue
            sides={}
            if ticket["adapter"]=="WEIGHT_INTENT_REPLAY":
                if r["params"].get("_overlay"):
                    # Original overlay-scaled held positions are not entry intentions.
                    out.append({**ticket,"status":"BLOCKED_ORIGINAL_OVERLAY_ADAPTER"});continue
                target=cand.strat(p,**{k:x for k,x in v.params.items() if not k.startswith("_")})
                if p.member is not None:target=target.where(p.member.reindex_like(target).fillna(False),0)
                for side,(entry,exit_signal) in weight_signals(target).items():
                    mark=study(p,entry,exit_signal,side,2*costs.per_turnover,r["data_end"])
                    mark["baseline"]="original target direction exit capped; not portfolio weights or fills"
                    sides["long" if side==1 else "short"]=mark
            else:
                sig=cand._signals(p,v)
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
    parser.add_argument("--state-dir")
    args=parser.parse_args()
    seed=json.loads(SEED.read_text())
    state_dir=Path(args.state_dir) if args.state_dir else None
    state={}
    if state_dir:
        state_dir.mkdir(parents=True,exist_ok=True)
        state_file=state_dir/"progress.json"
        if state_file.exists():state=json.loads(state_file.read_text())
        saved=state_dir/"seed.json"
        if saved.exists():seed=json.loads(saved.read_text())
        seed=extend_seed(seed,json.loads((ROOT/"decisions/registry.json").read_text()))
    now=datetime.now(timezone.utc)
    q=inventory(seed)
    ids=[r["recovery_key"] for r in q if r["status"]=="QUEUED"]
    if args.inventory_only:ids=[]
    elif args.pilot:ids=[r["recovery_key"] for r in q if r["status"]=="QUEUED" and r["id"] in PILOT][:2]
    elif state_dir:ids=select_batch(q,state,by_key=True,now=now)
    else:ids=ids[:2]
    capacity=store.inspect(state_dir) if state_dir else None
    if capacity and capacity["status"]=="DEFERRED_STORAGE":ids=[]
    elif capacity and capacity["status"]=="THROTTLED_STORAGE":ids=ids[:1]
    from run import get_panel
    out=run(seed,ids,lambda spec:get_panel(spec,False))
    if state_dir and not args.inventory_only:
        added=raw=0
        if capacity["status"]!="DEFERRED_STORAGE":
            for r in out["results"]:
                receipt=store.preserve(state_dir,r["recovery_key"],r)
                if receipt["receipt_sha"]!=digest(r):raise ValueError("RECOVERY_DIGEST_CONTRACT")
                added+=receipt["added_bytes"];raw+=receipt["raw_bytes"]
            store.write_json(state_file,update_progress(state,out["results"],now))
            store.write_json(saved,seed)
        out["storage"]={**capacity,"added_compressed_bytes":added,"raw_receipt_bytes":raw}
        print("RECOVERY_STORAGE",json.dumps(out["storage"],sort_keys=True))
    Path(args.output).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"queue":len(out["queue"]),"results":[{"id":r["id"],"status":r["status"],"sides":{k:{"status":v["status"],"valid_events":v.get("valid_events")} for k,v in r.get("sides",{}).items()}} for r in out["results"]]}))

if __name__=="__main__":main()
