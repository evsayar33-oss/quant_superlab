"""Finite exact native technical/math/direction/exit grid. Research only.

A rotating mixed-radix catalogue avoids a materialized Cartesian product.
Use native genuine OHLCV, costs and execution simulator. This is retrospective
exploration, not independently validated OOS or prospective execution.
"""
from __future__ import annotations
from dataclasses import replace
from itertools import combinations
from math import prod
from pathlib import Path
import hashlib
import json
import time

from lab import factor_expansion as f, full_grid as grid, rules

VERSION = "native_challenger_grid_v1"
TECH = ("ema_5_13", "ema_9_21", "ema_21_50", "breakout_10", "breakout_20", "breakout_50")
WINDOWS = (10, 20, 50)
NUMERIC = ("price_pct", "price_z", "mean_cost", "volume_pct", "volume_z", "vwap")
THRESHOLDS = (0.5, 1.0, 1.5)
# Independent confirmation roles; never interpret OHLCV as actual fund flow.
FILTERS = tuple((x,) for x in NUMERIC) + tuple(combinations(NUMERIC, 2))
DIRECTIONS = ("both", "long", "short")
EXITS = (0, 18)
AXES = (TECH, WINDOWS, FILTERS, THRESHOLDS, DIRECTIONS, EXITS)
COUNT = prod(map(len, AXES))

def unrank(rank):
    if not 0 <= rank < COUNT: raise ValueError("rank outside catalog")
    chosen = []
    for axis in reversed(AXES):
        rank, i = divmod(rank, len(axis)); chosen.append(axis[i])
    return tuple(reversed(chosen))

def signals(q, variant):
    tech, n, factors, threshold, direction, exit_id = variant
    c,h,l,v=q.c,q.h,q.l,q.v
    if tech.startswith("ema_"):
        _,a,b=tech.split("_");a,b=int(a),int(b)
        fast=c.ewm(span=a,adjust=False,min_periods=b).mean()
        slow=c.ewm(span=b,adjust=False,min_periods=b).mean()
        above,below=fast>slow,fast<slow
        long,short=above&below.shift(1,fill_value=False),below&above.shift(1,fill_value=False)
        exit_l,exit_s=below,above
    else:
        ntech=int(tech.split("_")[1]); long=c>h.shift(1).rolling(ntech).max()
        short=c<l.shift(1).rolling(ntech).min()
        exit_l=c<l.shift(1).rolling(max(2,ntech//2)).min()
        exit_s=c>h.shift(1).rolling(max(2,ntech//2)).max()
    pm=c.shift(1).rolling(n); vm=v.shift(1).rolling(n)
    for factor in factors:
        if factor=="price_pct":
            value=c/c.shift(n)-1; cut=.01*threshold
        elif factor=="price_z":
            sd=pm.std(ddof=0);value=(c-pm.mean())/sd.where(sd>0);cut=threshold
        elif factor=="mean_cost":
            avg=pm.mean();value=c/avg.where(avg>0)-1;cut=.005*threshold
        elif factor=="vwap":
            vol=vm.sum(); avg=((h+l+c)/3*v).shift(1).rolling(n).sum()/vol.where(vol>0)
            value=c/avg.where(avg>0)-1;cut=.005*threshold
        elif factor=="volume_pct":
            avg=vm.mean();value=v/avg.where(avg>0)-1;cut=.25*threshold
        elif factor=="volume_z":
            sd=vm.std(ddof=0);value=(v-vm.mean())/sd.where(sd>0);cut=threshold
        else: raise ValueError("unknown factor")
        long=long&(value>=cut)
        short=short&((value>=cut) if factor.startswith("volume") else (value<=-cut))
    return rules.Signals(long,exit_l,short,exit_s)

def evaluate(q, variant, costs):
    tech,n,factors,threshold,side,exit_id=variant
    s=signals(q,variant)
    spec={"exit_id":exit_id,"size_id":0}
    doubled=replace(costs,commission=costs.commission*2,slippage=costs.slippage*2)
    return { "base":grid.metrics(q,s,spec,side,costs),
             "stress":grid.metrics(q,s,spec,side,doubled),
             "research_only":True,"paper_approved":False,"live_allowed":False }

def cycle(panel,costs,assets,root,timeframe,now,seconds=15,max_trials=24, receipt_root=None):
    root=Path(root)/timeframe
    root.mkdir(parents=True,exist_ok=True)
    identity=grid.digest([VERSION,AXES,sorted(set(assets)),grid.engine_hash(),
                          hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),vars(costs)])
    file=root/(identity+".json")
    state=json.loads(file.read_text()) if file.exists() else {"catalog_id":identity,"asset_cursor":0,"assets":{}}
    if state["catalog_id"]!=identity: raise ValueError("catalog identity")
    names=sorted(set(assets)); prepared={}
    for a in names:
        cell=state["assets"].setdefault(a,{"next":0,"evaluated":0,"waiting":0,"errors":0})
        q,reason=grid.strict_panel(panel,a,now) if panel is not None else (None,"WAITING_SOURCE")
        cell["source_status"]=reason or "OBSERVED_NATIVE_CANDLES"
        if q is not None and len(q.index)>=96:prepared[a]=f.restrict(q,q.index[-240:])
        elif q is not None:cell["source_status"]="WAITING_NATIVE_WARMUP"
    deadline=time.monotonic()+seconds; receipts=[];idle=0
    while names and idle<len(names) and len(receipts)<max_trials and time.monotonic()<deadline:
        a=names[state["asset_cursor"]%len(names)];state["asset_cursor"]+=1
        cell=state["assets"][a]; q=prepared.get(a)
        if q is None or cell["next"]>=COUNT:idle+=1;continue
        pos=cell["next"]
        # Multiplicative permutation is bijective: co-prime to COUNT.
        rank=(pos* (COUNT-1)+int(grid.digest([identity,a])[:12],16))%COUNT
        variant=unrank(rank); idle=0
        try:
            outcome=evaluate(q,variant,costs)
        except Exception as exc:
            cell["errors"]+=1;cell["source_status"]="RETRY_ENGINE_ERROR"
            # Do not silently advance or treat an exception as completed.
            prepared.pop(a,None);continue
        # The native simulator distinguishes no exposure from measured returns.
        result={"asset":a,"rank":rank,"variant":variant,"data_sha256":grid.fingerprint(q,q.index[-1]),
                "first":str(q.index[0]),"last":str(q.index[-1]),"result":outcome}
        receipts.append(result)
        cell["next"]+=1;cell["evaluated"]+=outcome["base"]["status"]=="MEASURED_DESCRIPTIVE"
        cell["waiting"]+=outcome["base"]["status"]!="MEASURED_DESCRIPTIVE"
    # Checkpoint bounded by assets, receipts compact, one file per finite run.
    # No per-trial source-data copy. Full grid already retains shared native archive.
    if receipts:
        path=(Path(receipt_root)/timeframe if receipt_root else root/identity)/("receipts-"+grid.utc(now).strftime("%Y%m%dT%H%M%S%f")+".json")
        grid.atomic(path,receipts)
    grid.atomic(file,state)
    report={"catalog_id":identity,"catalog_size_per_asset":COUNT,"planned":COUNT*len(names),
            "visited":sum(x["next"] for x in state["assets"].values()),
            "actual_exposure":sum(x["evaluated"] for x in state["assets"].values()),
            "no_exposure_or_waiting":sum(x["waiting"] for x in state["assets"].values()),
            "engine_errors":sum(x["errors"] for x in state["assets"].values()),
            "new_receipts":len(receipts),"paper_approved":False,"live_allowed":False,
            "data_scope":"RETROSPECTIVE_ONLY_NO_FUNDAMENTAL_PROXY"}
    grid.atomic(root/"latest.json",report)
    return report

def main():
    import argparse
    import pandas as pd
    from run import load_yaml, universe, arena_panel
    arg=argparse.ArgumentParser();arg.add_argument("--out",required=True,type=Path);arg.add_argument("--receipts",type=Path);a=arg.parse_args()
    base=load_yaml("config/arena.yaml"); assets=universe(base["universe"])["tickers"]
    for tf in base.get("timeframes",["4h","1d"]):
        cfg={**base,"timeframe":tf}
        for k,v in (base.get("by_timeframe",{}).get(tf) or {}).items():
            cfg[k]={**(cfg.get(k) or {}),**v} if isinstance(v,dict) else v
        try:p,costs=arena_panel(cfg,False)
        except Exception:
            from lab.engine import Costs
            p=None;costs=Costs(**universe(base["universe"]).get("costs",{}))
        print(grid.canonical(cycle(p,costs,assets,a.out,tf,pd.Timestamp.now(tz="UTC"),receipt_root=a.receipts)))
if __name__=="__main__":main()
