"""Small, fixed, real-data parity canary. No strategy promotion or state writes.

The 2024 calendar is intentionally fixed: a reproducible engineering witness,
not a current market signal, full monthly screen, or profitability evaluation.
Download original Binance public monthly spot archives and match SHA-256.
"""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
from time import monotonic

import numpy as np
import pandas as pd
import requests
import yaml

from lab import assetdata, rules, screen
from lab.engine import Costs
from lab.panel import Panel

SYMBOLS=("LINKUSDT","BTCUSDT")
MONTHS=tuple(f"2024-{m:02d}" for m in range(1,13))
ROOT=Path(__file__).resolve().parents[1]

def month_data(spec):
    symbol,month=spec
    filename=f"{symbol}-4h-{month}.zip"
    url=f"https://data.binance.vision/data/spot/monthly/klines/{symbol}/4h/{filename}"
    raw=requests.get(url,timeout=25)
    raw.raise_for_status()
    checksum=requests.get(url+".CHECKSUM",timeout=15)
    checksum.raise_for_status()
    digest=hashlib.sha256(raw.content).hexdigest()
    expected=checksum.text.split()
    if len(expected)!=2 or expected[0]!=digest or expected[1]!=filename:
        raise ValueError("official archive checksum mismatch")
    bars=assetdata._kl(raw.content)
    start=pd.Timestamp(month+"-01")
    end=start+pd.offsets.MonthBegin(1)
    idx=pd.date_range(start,end,freq="4h",inclusive="left")
    if not bars.index.equals(idx):
        raise ValueError(f"incomplete native archive {symbol} {month}")
    if not np.isfinite(bars.to_numpy()).all() or (bars[["Open","High","Low","Close"]]<=0).any().any():
        raise ValueError("invalid native OHLCV")
    if ((bars.High<bars[["Open","Close","Low"]].max(axis=1)) |
        (bars.Low>bars[["Open","Close","High"]].min(axis=1)) | (bars.Volume<0)).any():
        raise ValueError("inconsistent OHLCV")
    return symbol,month,bars,digest

def centre(name):
    return {k:v[len(v)//2] for k,v in rules.RULES[name].grid.items()}

def run(output):
    start=monotonic()
    specs=[(s,m) for s in SYMBOLS for m in MONTHS]
    with ThreadPoolExecutor(max_workers=4) as pool:
        native=list(pool.map(month_data,specs))
    frames={s:pd.concat([b for sym,_,b,_ in native if sym==s]) for s in SYMBOLS}
    receipts=[{"symbol":s,"month":m,"sha256":h,"bars":len(b)} for s,m,b,h in native]
    costs=Costs(**yaml.safe_load((ROOT/"config/universes.yaml").read_text())["crypto_alts"]["costs"])
    cases=[]; measured=[]; previous=screen._G.get("panel")
    try:
        for tf in ("4h","1d"):
            bar={s:f if tf=="4h" else f.resample("1D").agg({"Open":"first","High":"max","Low":"min","Close":"last","Volume":"sum"}) for s,f in frames.items()}
            coin="LINK/USDT"
            p=Panel.from_ohlcv({coin:bar["LINKUSDT"]},bar["BTCUSDT"]["Close"],"native_canary")
            p.freq,p.market=tf,"crypto"
            screen._G["panel"]=p
            for side in ("both","long","short"):
                jobs=[]
                for rn in ("rsi_reversal","rsi_midline","macd_cross","donchian_breakout"):
                    for filt in ("none","trend_sma200","adx20","regime_bench200"):
                        for confirmed in (False,True):
                            second="rsi_midline" if rn!="rsi_midline" else "macd_cross"
                            sp={"rule":rn,"params":centre(rn),"filter":filt,
                                "exit_id":18 if confirmed else 28,
                                "confirm":{"rule":second,"params":centre(second),"within":3} if confirmed else None}
                            tag=f"{tf}:{side}:{rn}:{filt}:{int(confirmed)}"
                            jobs.append((tag,coin,sp,side,costs))
                t=monotonic();old={x[0]:x for x in (screen._spec_job(j) for j in jobs)}
                scalar=monotonic()-t
                t=monotonic();new={x[0]:x for batch in screen._spec_batches(jobs) for x in screen._spec_batch_job(batch)}
                batched=monotonic()-t
                if old.keys()!=new.keys():raise ValueError("native canary cell coverage differs")
                trades=0
                for tag,_,sp,_,_ in jobs:
                    a,b=old[tag],new[tag]
                    if a[3] or b[3] or a[2] is None or b[2] is None:
                        raise ValueError(f"native canary unmeasured {tag}")
                    np.testing.assert_allclose(a[2],b[2],rtol=1e-12,atol=1e-12)
                    if a[2][2]!=b[2][2]:raise ValueError("trade count differs")
                    trades+=b[2][2]
                    measured.append({"coin":coin,"variant":tag,"spec":sp,"sharpe_bar":float(b[2][0]),
                                     "return":float(b[2][1]),"trades":int(b[2][2])})
                if not trades:raise ValueError("native canary had no transactions")
                cases.append({"timeframe":tf,"side":side,"bars":len(p.index),"cells":len(jobs),
                              "scalar_seconds":round(scalar,4),"batch_seconds":round(batched,4),
                              "trade_count":int(trades)})
                print("ARENA_NATIVE_CANARY_CASE",json.dumps(cases[-1]),flush=True)
    finally:
        if previous is None:screen._G.pop("panel",None)
        else:screen._G["panel"]=previous
    output.parent.mkdir(parents=True,exist_ok=True)
    receipt=screen.archive_stage2({"enabled":True,"planned_trials":len(measured),"trials":len(measured),
                                    "research_trials":measured,"unmeasured_trials":[]},
                                    output.with_name(output.stem+"-evidence.jsonl.gz"),
                                    context={"purpose":"FIXED_NATIVE_ENGINE_PARITY_ONLY","data_receipts":receipts})
    result={"schema":"arena.native_engine_canary.v1","scope":"FIXED_2024_BENCHMARK_NOT_FULL_MONTHLY_SCREEN",
            "research_only":True,"trade_authorized":False,"cases":cases,"source_receipts":receipts,
            "cells":len(measured),"archive":receipt["evidence_archive"],"total_seconds":round(monotonic()-start,3)}
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print("ARENA_NATIVE_CANARY_PASS",json.dumps({k:result[k] for k in ("cells","total_seconds")}),flush=True)

if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,default=Path("results/arena_native_canary.json"))
    run(p.parse_args().out)
