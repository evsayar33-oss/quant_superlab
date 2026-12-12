"""Rule-based screening funnel: the "AI agent" of the video, without an LLM.

A candidate = one entry/exit rule (lab/rules.py) on ONE coin. Every rule's whole parameter grid is
run on every coin (all of them are counted as trials). For each (coin, rule) the funnel picks the
centre of the most robust parameter region (best neighbourhood average, not the single best point),
then eliminates step by step. The FIRST failed step is written down as the reason, in plain words.

  S0 data      : at least `min_years` of history
  S1 windows   : net profitable in EVERY report window the data covers (last 3y, last 5y, full)
                 and at least `min_trades` trades
  S2 quality   : profit factor >= min_profit_factor, 1x max drawdown >= max_dd_floor
  S3 costs     : still profitable with cost_stress x (commission + slippage)
  S4 plateau   : >= min_neighbour_share_pos of the neighbouring parameter sets are profitable
  S5 delay     : entering one bar late keeps >= min_delay_retained of the Sharpe
  S6 stability : >= min_pos_year_frac of calendar years profitable
  S7 PSR       : P(true Sharpe > 0) >= min_psr
  tier A       : survivors whose Deflated Sharpe (ALL funnel trials counted) >= tier_a_min_dsr
                 -> suggested as hypotheses for the real decision gate (walk-forward, PBO, ...)

A funnel result is a LEAD, never a decision (CLAUDE.md). Survivors go to the paper arena; only the
validation gate writes decisions/registry.json.
"""
from __future__ import annotations

import math
import os
from time import monotonic
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import numpy as np
import pandas as pd

from lab import metrics, perp, rules
from lab.engine import Costs
from lab.panel import Panel
from lab.rules import Signals
from lab.trade_engine import EXIT_GRID, run_trades

_G: dict = {}
STAGE_TR = {
    "S0": "veri yetersiz", "S1": "her dönemde kârlı değil / az işlem", "S2": "kâr faktörü veya düşüş zayıf",
    "S3": "yüksek maliyette zarar", "S4": "plato yok (komşu ayarlar zararda)", "S5": "1 bar gecikmeye dayanıksız",
    "S6": "yılların çoğunda kârlı değil", "S7": "istatistiksel güven düşük (PSR)", "OK": "geçti",
}


# ------------------------------------------------------------------ helpers shared with the arena
def subpanel(p: Panel, cols: list[str]) -> Panel:
    cols = [c for c in cols if c in p.columns]
    q = replace(p, o=p.o[cols], h=p.h[cols], l=p.l[cols], c=p.c[cols], v=p.v[cols],
                member=None if p.member is None else p.member.reindex(columns=cols))
    q.fund = {k: v.reindex(columns=cols) for k, v in (p.fund or {}).items()}
    q.extra = {k: (v.reindex(columns=cols) if isinstance(v, pd.DataFrame) else v) for k, v in (p.extra or {}).items()}
    return q


def shift_signals(s: Signals, k: int = 1) -> Signals:
    def sh(x):
        return None if x is None else x.shift(k).fillna(False).astype(bool)
    return Signals(sh(s.entry_long), sh(s.exit_long), sh(s.entry_short), sh(s.exit_short))


def run_variant(p: Panel, rule: str, params: dict, exit_id: int, side: str, costs: Costs, delay: int = 0,
                filt: str = "none", confirm: dict | None = None, exit_cfg=None):
    """Run one rule variant on every coin of `p` at once (equal 1/N sizing, no slot limit, so each coin
    trades independently). Optional entry filter (rules.FILTERS) and two-signal confirmation
    confirm = {"rule": name, "params": {...}, "within": bars}: entry only when the confirming rule fired
    on the same bar or within the previous `within` bars.
    Returns stand-alone 1x returns per coin, SIGNED held exposure per coin
    (+1 long, -1 short, 0 flat; partial exits give fractions) and the trade log."""
    sig = make_variant_signals(p, rule, params, filt, confirm, delay)
    n = p.c.shape[1]
    res = run_trades(p, sig, exit_cfg or EXIT_GRID[exit_id], costs, side, None, per_asset=True)
    R = res.meta["asset_returns"] * n
    X = res.meta["held_weights"].reindex(R.index).fillna(0.0) * n
    R = R.where(p.c.notna().cummax(), np.nan)          # NaN before a coin has data
    return R, X, res.meta["trades"]


def make_variant_signals(p, rule, params, filt="none", confirm=None, delay=0, *, rule_signal=None):
    """Build signals on the exact original panel before any batching."""
    if rule_signal is None:
        def rule_signal(name, args):
            return rules.RULES[name].fn(p, **args)
    sig = rule_signal(rule, params)
    if confirm:
        sec = rule_signal(confirm["rule"], _tuples(confirm.get("params") or {}))
        sig = rules.confirm(sig, sec, int(confirm.get("within", 0)))
    if filt and filt != "none":
        sig = rules.apply_filter(sig, p, filt)
    if delay:
        sig = shift_signals(sig, delay)
    return sig

def _tuples(d: dict) -> dict:
    return {k: tuple(v) if isinstance(v, list) else v for k, v in (d or {}).items()}


def spec_label(spec: dict) -> str:
    """Short text of a variant beyond its rule parameters: filter, exit, confirmation."""
    out = []
    if spec.get("filter", "none") != "none":
        out.append(f"filtre={spec['filter']}")
    out.append(f"çıkış={EXIT_GRID[spec['exit_id']].label()}")
    if spec.get("confirm"):
        c = spec["confirm"]
        out.append(f"onay={c['rule']}(≤{c['within']} bar)")
    return " · ".join(out)


def run_spec(p: Panel, spec: dict, side: str, costs: Costs, delay: int = 0, exit_cfg=None):
    return run_variant(p, spec["rule"], _tuples(spec["params"]), spec["exit_id"], side, costs, delay,
                       spec.get("filter", "none"), spec.get("confirm"), exit_cfg)


def first_valid(p: Panel) -> dict:
    return {c: p.c[c].first_valid_index() for c in p.columns}


def fmt(params: dict) -> str:
    return ",".join(f"{k}={v}" for k, v in params.items())


def _sr_bar(r: pd.Series) -> float:
    r = r.dropna()
    sd = r.std()
    return float(r.mean() / sd) if len(r) > 30 and sd > 0 else 0.0


# ------------------------------------------------------------------ grid sweep (parallel)
def _sweep_job(args):
    rule, gi, params, exit_id, side, costs = args
    p = _G["panel"]
    try:
        R, _, tr = run_variant(p, rule, params, exit_id, side, costs)
    except Exception as e:  # noqa: BLE001
        return rule, gi, None, str(e)
    out = {}
    for c in R.columns:
        r = R[c].dropna()
        nt = int((tr["asset"] == c).sum()) if len(tr) else 0
        out[c] = (_sr_bar(r), float((1 + r).prod() - 1) if len(r) else 0.0, nt)
    return rule, gi, out, None


def sweep(p: Panel, rule_names: list[str], exit_id: int, side: str, costs: Costs, workers: int | None = None):
    """Every grid point of every rule on every coin. Returns {rule: {grid_index: {coin: (sr, ret, n)}}}."""
    jobs = []
    for rn in rule_names:
        for gi, gp in enumerate(rules.grid_points(rules.RULES[rn].grid)):
            jobs.append((rn, gi, gp, exit_id, side, costs))
    workers = workers or int(os.environ.get("LAB_WORKERS", os.cpu_count() or 1))
    _G["panel"] = p
    if workers > 1 and len(jobs) > 4:
        import multiprocessing as mp
        try:
            with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
                res = list(ex.map(_sweep_job, jobs, chunksize=max(1, len(jobs) // (workers * 8))))
        except Exception:  # noqa: BLE001
            res = [_sweep_job(j) for j in jobs]
    else:
        res = [_sweep_job(j) for j in jobs]
    out, errors = {}, {}
    for rn, gi, d, err in res:
        if d is None:
            errors[f"{rn}#{gi}"] = err
            continue
        out.setdefault(rn, {})[gi] = d
    return out, errors, len(jobs)


def _spec_job(args):
    tag, coin, spec, side, costs = args
    try:
        R, _, tr = run_spec(subpanel(_G["panel"], [coin]), spec, side, costs)
    except Exception as e:  # noqa: BLE001
        return tag, coin, None, str(e)
    r = R[coin].dropna()
    return tag, coin, (_sr_bar(r), float((1 + r).prod() - 1) if len(r) else 0.0, int(len(tr))), None


# A power-of-two width keeps equal 1/N sizing exactly representable in binary.
# Spare columns are neutral; no actual asset or hypothesis is omitted.
STAGE2_BATCH = 32


def _spec_batches(jobs):
    grouped = {}
    for job in jobs:
        tag, coin, spec, side, costs = job
        grouped.setdefault((coin, spec["exit_id"], side, costs.commission, costs.slippage,
                            costs.borrow_annual, costs.funding_annual), []).append(job)
    return [items[i:i+STAGE2_BATCH] for items in grouped.values()
            for i in range(0, len(items), STAGE2_BATCH)]


def _spec_batch_job(jobs):
    """Evaluate independent virtual positions on the same native price path.

    Each cell's rule/confirmation/filter is calculated on its original single
    asset, exactly as _spec_job does. Only the already-built signals share one
    vectorized execution pass. No data, rules, costs or failed cells are dropped.
    """
    if len(jobs) == 1:
        return [_spec_job(jobs[0])]
    coin, exit_id, side, costs = jobs[0][1], jobs[0][2]["exit_id"], jobs[0][3], jobs[0][4]
    q = subpanel(_G["panel"], [coin])
    successful, failed = [], []
    # Lifetime is one immutable single-asset batch. A 32-cell batch can
    # retain at most 64 rule outputs; no state or prices carry to another
    # panel or run. Confirmation/filter functions compose without mutation.
    signals_by_rule = {}

    def rule_signal(name, args):
        # repr separates e.g. True, 1 and 1.0 instead of coalescing
        # otherwise equal dictionary keys before calling a rule.
        key = (name, repr(sorted(args.items())))
        if key not in signals_by_rule:
            signals_by_rule[key] = rules.RULES[name].fn(q, **args)
        return signals_by_rule[key]

    for job in jobs:
        tag, c, spec, mode, fee = job
        if (c, spec["exit_id"], mode, fee) != (coin, exit_id, side, costs):
            raise ValueError("unmatched stage-2 batch")
        try:
            sig = make_variant_signals(q, spec["rule"], _tuples(spec["params"]),
                                       spec.get("filter", "none"), spec.get("confirm"),
                                       rule_signal=rule_signal)
            fields = (sig.entry_long, sig.exit_long, sig.entry_short, sig.exit_short)
            # Match trade_engine.arr alignment, missing signal and NaN semantics.
            arrays = [np.zeros(len(q.index), dtype=bool) if f is None else
                      f.reindex(index=q.index,columns=q.columns).fillna(False).to_numpy().astype(bool)[:,0]
                      for f in fields]
            successful.append((tag, arrays))
        except Exception as exc:
            failed.append((tag, c, None, str(exc)))
    if not successful:
        return failed
    try:
        # Smaller batches still use a power of two, so each neutral
        # padded column's weight and the per-asset rescaling remain exact.
        width = 1 << (len(successful) - 1).bit_length()
        names = [f"trial_{i}" for i in range(width)]
        def duplicate(frame):
            return pd.DataFrame(np.repeat(frame.to_numpy(), width, axis=1), index=q.index, columns=names)
        virtual = replace(q, o=duplicate(q.o), h=duplicate(q.h), l=duplicate(q.l),
                          c=duplicate(q.c), v=duplicate(q.v),
                          member=None if q.member is None else duplicate(q.member))
        matrices = [np.zeros((len(q.index),width), dtype=bool) for _ in range(4)]
        for i, (_, arrays) in enumerate(successful):
            for m, a in zip(matrices, arrays):
                m[:,i] = a
        signals = Signals(*(pd.DataFrame(m,index=q.index,columns=names) for m in matrices))
        result = run_trades(virtual, signals, EXIT_GRID[exit_id], costs, side, None, per_asset=True)
        returns = result.meta["asset_returns"] * width
        valid = q.c[coin].notna().cummax()
        counts = result.meta["trades"]["asset"].value_counts()
        for i, (tag, _) in enumerate(successful):
            r = returns[names[i]].where(valid).dropna()
            failed.append((tag, coin, (_sr_bar(r), float((1+r).prod()-1) if len(r) else 0.0,
                                       int(counts.get(names[i],0))), None))
        return failed
    except Exception:
        # Isolate any unexpected vectorized execution failure; never convert
        # errors into zero-return trials or silently discard the remaining cells.
        return [_spec_job(job) for job in jobs]


def unmeasured_stage2(planned, results):
    """Preserve failed/missing cells so incomplete coverage cannot look complete."""
    measured = {(coin, tag) for tag, coin, value, _ in results if value is not None}
    reasons = {(coin, tag): str(error)[:300] if error else "NO_RESULT"
               for tag, coin, value, error in results if value is None}
    return [{"coin": coin, "variant": tag, "spec": spec,
             "reason": reasons.get((coin, tag), "MISSING_RESULT")}
            for (coin, tag), spec in planned.items() if (coin, tag) not in measured]


def archive_stage2(stage2, path, *, artifact_name=None, context=None):
    """Lossless deterministic compressed evidence; keep only receipt in Git."""
    import gzip
    import hashlib
    import json
    from pathlib import Path
    p = Path(path)
    p.parent.mkdir(parents=True,exist_ok=True)
    stage2 = stage2 or {}
    measured = stage2.get("research_trials", [])
    missing = stage2.get("unmeasured_trials", [])
    planned = stage2.get("planned_trials", stage2.get("trials", 0))
    if len(measured) != stage2.get("trials",0) or len(measured)+len(missing) != planned:
        raise ValueError("stage-2 evidence count mismatch")
    compact = {k:v for k,v in stage2.items() if k not in ("research_trials","unmeasured_trials")}
    compact["unmeasured_count"] = len(missing)
    tmp = p.with_suffix(p.suffix+".tmp")
    def line(obj):
        return (json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=False,
                           default=str,allow_nan=False)+"\n").encode()
    original_hash = hashlib.sha256()
    decoded_hash = hashlib.sha256()
    try:
        with tmp.open("wb") as raw:
            with gzip.GzipFile(filename="",fileobj=raw,mode="wb",mtime=0,compresslevel=6) as sink:
                def write(record):
                    payload = line(record)
                    original_hash.update(payload)
                    sink.write(payload)
                write({"schema":"arena.stage2.evidence.v1","planned":planned,
                       "measured":len(measured),"unmeasured":len(missing),"context":context or {}})
                for status, cells in (("MEASURED",measured),("UNMEASURED",missing)):
                    for cell in cells:
                        write({"status":status,**cell})
        # Verify byte-for-byte decoded payload as well as counts and transport SHA.
        with gzip.open(tmp,"rb") as source:
            first=next(source)
            decoded_hash.update(first)
            header=json.loads(first)
            counts={"MEASURED":0,"UNMEASURED":0}
            for item in source:
                decoded_hash.update(item)
                counts[json.loads(item)["status"]]+=1
        if (counts != {"MEASURED":len(measured),"UNMEASURED":len(missing)}
                or header["planned"]!=planned or original_hash.digest()!=decoded_hash.digest()):
            raise ValueError("stage-2 archive round-trip mismatch")
        with tmp.open("rb") as source:
            sha=hashlib.file_digest(source,"sha256").hexdigest()
        tmp.replace(p)
    finally:
        tmp.unlink(missing_ok=True)
    compact["evidence_archive"]={"schema":"arena.stage2.evidence.v1","filename":p.name,
                                 "artifact_name":artifact_name,"sha256":sha,"bytes":p.stat().st_size,
                                 "records":planned,"compression":"gzip-jsonl","round_trip_verified":True,
                                 "logical_sha256":original_hash.hexdigest()}
    return compact


def _pmap(fn, jobs, workers):
    workers = workers or int(os.environ.get("LAB_WORKERS", os.cpu_count() or 1))
    results=[]
    stage2 = fn is _spec_batch_job
    start=last=monotonic()
    def record(value):
        nonlocal last
        results.append(value)
        now=monotonic()
        if stage2 and (now-last>=60 or len(results)==len(jobs)):
            elapsed=max(now-start,1e-9)
            print(f"[screen] stage 2 progress: {len(results)}/{len(jobs)} batches; "
                  f"elapsed={elapsed:.1f}s; linear_remaining_estimate="
                  f"{elapsed*(len(jobs)-len(results))/len(results):.1f}s",flush=True)
            last=now
    if workers > 1 and len(jobs) > 4:
        import multiprocessing as mp
        try:
            with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
                chunk=max(1,len(jobs)//(workers*8))
                if stage2:chunk=min(chunk,4)
                for value in ex.map(fn,jobs,chunksize=chunk):
                    record(value)
        except Exception as exc:  # noqa: BLE001
            # Preserve the ordered completed prefix. A worker failure must
            # not silently restart hundreds of thousands of completed cells.
            print(f"[screen] worker recovery: {type(exc).__name__}; "
                  f"retained={len(results)}; remaining={len(jobs)-len(results)}",flush=True)
    for job in jobs[len(results):]:
        record(fn(job))
    return results


def neighbours(grid: dict) -> dict[int, list[int]]:
    """Grid points that differ in exactly one parameter by one step in its list."""
    keys = list(grid)
    pts = rules.grid_points(grid)
    pos = [tuple(grid[k].index(pt[k]) for k in keys) for pt in pts]
    where = {ps: i for i, ps in enumerate(pos)}
    nb = {}
    for i, ps in enumerate(pos):
        lst = []
        for d in range(len(keys)):
            for step in (-1, 1):
                q = list(ps); q[d] += step
                j = where.get(tuple(q))
                if j is not None:
                    lst.append(j)
        nb[i] = lst
    return nb


def plateau_pick(stats: dict, nb: dict, coin: str):
    """Centre of the most robust region. Score = min(own Sharpe, mean Sharpe of its neighbours):
    a point is good only when it AND its surroundings are good (a lone spike or a bad point between
    good ones both score low). Returns (grid_index, share of profitable neighbours or None)."""
    best, best_score = None, -np.inf
    for gi, d in stats.items():
        if coin not in d:
            continue
        nbs = [j for j in nb.get(gi, []) if j in stats and coin in stats[j]]
        own = stats[gi][coin][0]
        sc = min(own, float(np.mean([stats[j][coin][0] for j in nbs]))) if nbs else own
        if sc > best_score:
            best, best_score = gi, sc
    if best is None:
        return None, None
    nbs = [j for j in nb.get(best, []) if j in stats and coin in stats[j]]
    share = float(np.mean([stats[j][coin][1] > 0 for j in nbs])) if nbs else None
    return best, share


# ------------------------------------------------------------------ the funnel
def run(p: Panel, costs: Costs, cfg: dict, workers: int | None = None) -> dict:
    sc = cfg.get("screen", {})
    ppy = p.ppy
    metrics.set_periods(ppy)
    windows = cfg.get("report_windows_years", [3, 5, 0])
    exit_id, side = int(cfg.get("exit_id", 28)), cfg.get("side", "both")
    cps = costs.per_turnover
    stress = Costs(costs.commission * sc.get("cost_stress", 2.0), costs.slippage * sc.get("cost_stress", 2.0),
                   costs.borrow_annual, costs.funding_annual)
    fv = first_valid(p)
    end = p.index[-1]
    years = {c: ((end - t).days / 365.25 if t is not None else 0.0) for c, t in fv.items()}
    log: list[dict] = []
    for c, y in years.items():
        if y < sc.get("min_years", 3.0):
            log.append({"coin": c, "rule": "*", "params": "", "stage": "S0",
                        "why": f"{y:.1f} yıl veri var, en az {sc.get('min_years', 3.0)} yıl gerekli"})
    coins = [c for c, y in years.items() if y >= sc.get("min_years", 3.0)]
    rule_names = list(rules.RULES) if sc.get("rules", "all") == "all" else list(sc["rules"])
    # Independent descriptive history lane; no candidate from this lane
    # is admitted to stage 1 or the existing validation gate.
    short=[c for c, y in years.items() if 0<y<sc.get("min_years",3.0)]
    short_results={"scope":"SHORT_HISTORY_RESEARCH_ONLY","coins":short,"rules":rule_names,"planned_cells":0,"measured_cells":0,"errors":{}}
    if short:
        try:
            short_stats,short_errors,short_jobs=sweep(subpanel(p,short),rule_names,exit_id,side,costs,workers)
            short_results.update(planned_cells=short_jobs*len(short),measured_cells=sum(len(v) for d in short_stats.values() for v in d.values()),
                                 results={rn:{str(i):{c:{"sharpe_bar":float(v[0]) if np.isfinite(v[0]) else None,"return":float(v[1]) if np.isfinite(v[1]) else None} for c,v in g.items()} for i,g in d.items()} for rn,d in short_stats.items()},
                                 errors={str(k):str(v) for k,v in short_errors.items()})
        except Exception as exc:
            short_results["errors"]={"run":type(exc).__name__+": "+str(exc)[:300]}
    if not coins:
        return {"error":"no coin has enough history for qualification","log":log,"short_history_research":short_results}
    q = subpanel(p, coins)
    rule_names = list(rules.RULES) if sc.get("rules", "all") == "all" else list(sc["rules"])
    print(f"[screen] sweeping {len(rule_names)} rules x full grids on {len(coins)} coins ...")
    stats, errors, n_jobs = sweep(q, rule_names, exit_id, side, costs, workers)
    trial_srs = [v[0] for d in stats.values() for g in d.values() for v in g.values()]
    n_trials = max(1, len(trial_srs))
    print(f"[screen] {n_jobs} variants x {len(coins)} coins = {n_trials} trials")

    # pick the plateau centre for every (coin, rule)  -> stage-1 candidates
    cands: dict[tuple, dict] = {}
    for rn, st in stats.items():
        nb = neighbours(rules.RULES[rn].grid)
        pts = rules.grid_points(rules.RULES[rn].grid)
        for c in coins:
            gi, share = plateau_pick(st, nb, c)
            if gi is not None:
                cands[(c, rn, "base")] = {"coin": c, "stage_no": 1, "nb_share": share, "param_share": share,
                                          "spec": {"rule": rn, "params": pts[gi], "filter": "none",
                                                   "exit_id": exit_id, "confirm": None}}
    ctx = dict(q=q, cfg=cfg, sc=sc, side=side, costs=costs, stress=stress, cps=cps, ppy=ppy,
               windows=windows, fv=fv)
    rows, series = evaluate(cands, ctx)
    n_stage1_rows = len(rows)

    # ---------------- stage 2: filters x exits and two-signal combos for all measured stage-1 candidates
    s2 = cfg.get("stage2", {})
    s2_info = {"enabled": bool(s2.get("enabled", False)), "trials": 0, "candidates": 0}
    if s2_info["enabled"]:
        # Do not require standalone success before a confirmation or exit trial.
        base=list(rows)
        s2_info["candidates"] = len(base)
        filters = list(s2.get("filters", ["none"]))
        exits = [int(x) for x in s2.get("exits", [exit_id])]
        within = [int(x) for x in (s2.get("combos", {}) or {}).get("within", [0, 3, 5])]
        use_combo = bool((s2.get("combos", {}) or {}).get("enabled", True))
        # All configured rules are considered as confirmations, even S1 failures.
        reps = {"x:"+rn:rn for rn in rule_names}
        # extra confirmation rules (config stage2.combos.extra_confirm): paired with EVERY candidate,
        # same family allowed (e.g. SMC BOS + FVG), whether or not they passed stage 1 themselves
        for r_x in (s2.get("combos", {}) or {}).get("extra_confirm", []) or []:
            if r_x in rules.RULES:
                reps[f"x:{r_x}"] = r_x
        centre = lambda rn: {k: v[len(v) // 2] for k, v in rules.RULES[rn].grid.items()}   # noqa: E731
        jobs, meta = [], {}
        for k in base:
            c, rn = k[0], k[1]
            sp = cands[k]["spec"]
            for f in filters:
                for e in exits:
                    if f == "none" and e == exit_id:
                        continue           # that is the stage-1 variant itself
                    tag = f"fe|{rn}|{f}|{e}"
                    spec = {**sp, "filter": f, "exit_id": e}
                    jobs.append((tag, c, spec, side, costs)); meta[(c, tag)] = spec
            if use_combo:
                for fam, r2 in reps.items():
                    if r2 == rn:
                        continue
                    for w in within:
                        tag = f"cb|{rn}|{r2}|{w}"
                        spec = {**sp, "confirm": {"rule": r2, "params": centre(r2), "within": w}}
                        jobs.append((tag, c, spec, side, costs)); meta[(c, tag)] = spec
        print(f"[screen] stage 2: {len(base)} candidates -> {len(jobs)} filter/exit/combo variants")
        batches = _spec_batches(jobs)
        print(f"[screen] stage 2: {len(batches)} bounded execution batches (all trial cells retained)")
        batched = _pmap(_spec_batch_job, batches, workers)
        res2 = [cell for batch in batched for cell in batch]
        # Preserve the legacy plan ordering (including ties and DSR inputs).
        by_key = {(c,tag):(tag,c,v,err) for tag,c,v,err in res2}
        res2 = [by_key[(c,tag)] for tag,c,_,_,_ in jobs if (c,tag) in by_key]
        summ = {(c, tag): v for tag, c, v, err in res2 if v is not None}
        for (c, tag), v in summ.items():
            trial_srs.append(v[0])
        s2_info["trials"] = len(summ)
        s2_info["planned_trials"]=len(jobs)
        s2_info["unmeasured_trials"] = unmeasured_stage2(meta, res2)
        s2_info["research_trials"]=[{"coin":c,"variant":tag,"spec":meta[(c,tag)],"sharpe_bar":float(v[0]) if np.isfinite(v[0]) else None,"return":float(v[1]) if np.isfinite(v[1]) else None} for (c,tag),v in summ.items()]
        n_trials = max(1, len(trial_srs))
        # robust pick per candidate: score = min(own Sharpe, mean of its neighbours)
        new_cands = {}
        for k in base:
            c, rn = k[0], k[1]
            pshare = rows[k]["nb_share"]
            # filter x exit matrix: neighbours = same filter other exits + same exit other filters
            grid = {}
            for f in filters:
                for e in exits:
                    tag = "base" if (f == "none" and e == exit_id) else f"fe|{rn}|{f}|{e}"
                    v = (rows[k]["sharpe_bar"], rows[k]["ret_full"]) if tag == "base" else summ.get((c, tag))
                    if v is not None:
                        grid[(f, e)] = (tag, v[0], v[1])
            best, best_sc, best_share = None, -np.inf, None
            for (f, e), (tag, sr, _) in grid.items():
                nbs = [grid[x] for x in grid if x != (f, e) and (x[0] == f or x[1] == e)]
                sc_ = min(sr, float(np.mean([n[1] for n in nbs]))) if nbs else sr
                if sc_ > best_sc:
                    best, best_sc = (f, e, tag), sc_
                    best_share = float(np.mean([n[2] > 0 for n in nbs])) if nbs else None
            if best and best[2] != "base":
                tag = best[2]
                new_cands[(c, rn, tag)] = {"coin": c, "stage_no": 2, "param_share": pshare,
                                           "nb_share": None if best_share is None or pshare is None else min(pshare, best_share),
                                           "spec": meta[(c, tag)]}
            if use_combo:
                cb = {}
                for (cc, tag), v in summ.items():
                    if cc == c and tag.startswith(f"cb|{rn}|"):
                        _, _, r2, w = tag.split("|")
                        cb.setdefault(r2, {})[int(w)] = (tag, v[0], v[1])
                best, best_sc, best_share = None, -np.inf, None
                for r2, ws in cb.items():
                    for w, (tag, sr, _) in ws.items():
                        nbs = [ws[x] for x in ws if x != w]
                        sc_ = min(sr, float(np.mean([n[1] for n in nbs]))) if nbs else sr
                        if sc_ > best_sc:
                            best, best_sc = tag, sc_
                            best_share = float(np.mean([n[2] > 0 for n in nbs])) if nbs else None
                if best and best_sc > rows[k]["sharpe_bar"]:      # qualification remains unchanged
                    new_cands[(c, rn, best)] = {"coin": c, "stage_no": 2, "param_share": pshare,
                                                "nb_share": None if best_share is None or pshare is None else min(pshare, best_share),
                                                "spec": meta[(c, best)]}
        r2_, s2_ = evaluate(new_cands, ctx)
        rows.update(r2_); series.update(s2_)

    # The optional baseline evidence lane never feeds canonical tiers or the roster.
    reviews = base_cost_reviews(rows, series, ctx, n_trials, trial_srs)
    for key, review in reviews.items():
        rows[key]["research_cost_review"] = review

    # ---------------- DSR (every trial of BOTH stages counted), tiers, log
    for key, row in rows.items():
        if row["stage"] in ("OK", "S6", "S7", "S5"):
            row["dsr"] = round(metrics.dsr(series[key][0], n_trials, trial_srs), 3)
        row["tier"] = ("A" if row.get("dsr", 0) >= sc.get("tier_a_min_dsr", 0.9) else "B") if row["stage"] == "OK" else None
        log.append({"coin": row["coin"], "rule": row["rule"], "params": row["params"], "variant": row["variant"],
                    "stage": row["stage"], "why": row["why"]})

    def funnel_of(rs, total, s0):
        out, remaining = [], total
        for s_ in ["S0", "S1", "S2", "S3", "S4", "S5", "S6", "S7"]:
            k_ = s0 if s_ == "S0" else sum(1 for r in rs if r["stage"] == s_)
            remaining -= k_
            out.append({"stage": s_, "label": STAGE_TR[s_], "eliminated": k_, "remaining": remaining})
        return out

    st1 = [r for r in rows.values() if r["stage_no"] == 1]
    st2 = [r for r in rows.values() if r["stage_no"] == 2]
    total = len(years) * len(rule_names)
    s0 = (len(years) - len(coins)) * len(rule_names) + (len(coins) * len(rule_names) - n_stage1_rows)
    funnel = funnel_of(st1, total, s0)
    funnel2 = funnel_of(st2, len(st2), 0) if st2 else []
    return {"rows": rows, "series": series, "log": log, "funnel": funnel, "funnel2": funnel2, "stage2": s2_info,
            "n_trials": n_trials, "n_variant_runs": n_jobs, "errors": errors, "coins": coins, "candidates_total": total,
            "short_history_research":short_results, "years": {c: round(y, 2) for c, y in years.items()}, "data_start": str(p.index[0]),
            "data_end": str(p.index[-1]), "ppy": ppy, "first_valid": {c: str(t) for c, t in fv.items()}}


def evaluate(cands: dict, ctx: dict) -> tuple[dict, dict]:
    """Full report card + elimination steps S1-S7 for candidate variants (any stage).
    Identical variants are grouped into one multi-coin run."""
    q, cfg, sc, side, costs, stress = ctx["q"], ctx["cfg"], ctx["sc"], ctx["side"], ctx["costs"], ctx["stress"]
    ppy, windows, fv, cps = ctx["ppy"], ctx["windows"], ctx["fv"], ctx["cps"]
    import json as _json

    def gkey(spec):
        return _json.dumps(spec, sort_keys=True, default=str)

    def groups(keys):
        g: dict[str, list] = {}
        for k in keys:
            g.setdefault(gkey(cands[k]["spec"]), []).append(k)
        return g

    rows, series = {}, {}
    for _, ks in groups(list(cands)).items():
        spec = cands[ks[0]]["spec"]
        coins_ = [cands[k]["coin"] for k in ks]
        R, X, tr = run_spec(subpanel(q, coins_), spec, side, costs)
        for k in ks:
            c = cands[k]["coin"]
            r = R[c].dropna()
            t = tr[tr["asset"] == c] if len(tr) else tr
            card = perp.card(r, t, ppy, windows, cfg.get("account", {}), cps, costs.funding_annual, fv[c])
            rn = spec["rule"]
            rows[k] = {"coin": c, "rule": rn, "family": rules.RULES[rn].family, "params": fmt(_tuples(spec["params"])),
                       "spec": spec, "variant": spec_label(spec), "stage_no": cands[k]["stage_no"],
                       "nb_share": cands[k]["nb_share"], "card": card,
                       "sharpe": round(metrics.sharpe(r), 3), "sharpe_bar": _sr_bar(r),
                       "ret_full": float((1 + r).prod() - 1) if len(r) else 0.0,
                       "max_dd": round(metrics.max_drawdown(r), 4),
                       "psr": round(metrics.psr(r), 3), "pos_years": round(perp.pos_year_frac(r, ppy), 3),
                       "trades": int(len(t)), "stage": None, "why": ""}
            series[k] = (r, t)

    def fail(key, stage, why):
        rows[key]["stage"], rows[key]["why"] = stage, why

    for key, row in rows.items():            # S1, S2
        cd = row["card"]
        rets = {k: v["ret"] for k, v in cd.items() if not v.get("no_data")}
        bad = [k for k, v in rets.items() if v <= 0]
        if bad or row["trades"] < sc.get("min_trades", 30):
            txt = ", ".join(f"{k} {v:+.0%}" for k, v in rets.items())
            fail(key, "S1", f"{txt}; {row['trades']} işlem" + (f" (zararlı: {', '.join(bad)})" if bad else ""))
            continue
        pf = cd.get("full", {}).get("profit_factor")
        if pf is None or pf < sc.get("min_profit_factor", 1.15) or row["max_dd"] < sc.get("max_dd_floor", -0.40):
            fail(key, "S2", f"PF {pf}, 1x maks. düşüş {row['max_dd']:.0%}")
    alive = [k for k, r in rows.items() if r["stage"] is None]
    for _, ks in groups(alive).items():      # S3 cost stress
        R, _, _ = run_spec(subpanel(q, [cands[k]["coin"] for k in ks]), cands[ks[0]]["spec"], side, stress)
        for k in ks:
            r = R[cands[k]["coin"]].dropna()
            tot = float((1 + r).prod() - 1)
            rows[k]["stress_ret"] = round(tot, 4)
            if tot <= 0:
                fail(k, "S3", f"{sc.get('cost_stress', 2.0)}x maliyette getiri {tot:+.0%}")
    for key in [k for k, r in rows.items() if r["stage"] is None]:     # S4 plateau
        sh = rows[key]["nb_share"]
        if sh is None or sh < sc.get("min_neighbour_share_pos", 0.5):
            fail(key, "S4", "komşu ayar yok" if sh is None else f"komşu ayarların %{sh * 100:.0f}'i kârlı")
    alive = [k for k, r in rows.items() if r["stage"] is None]
    for _, ks in groups(alive).items():      # S5 delay
        R, _, _ = run_spec(subpanel(q, [cands[k]["coin"] for k in ks]), cands[ks[0]]["spec"], side, costs, delay=1)
        for k in ks:
            s0_ = rows[k]["sharpe"]
            s1_ = metrics.sharpe(R[cands[k]["coin"]].dropna())
            kept = s1_ / s0_ if s0_ > 0 else 0.0
            rows[k]["delay_kept"] = round(kept, 3)
            if kept < sc.get("min_delay_retained", 0.4):
                fail(k, "S5", f"1 bar geç girişte Sharpe'ın %{max(kept, 0) * 100:.0f}'i kalıyor")
    for key in [k for k, r in rows.items() if r["stage"] is None]:     # S6, S7
        row = rows[key]
        if row["pos_years"] < sc.get("min_pos_year_frac", 0.6):
            fail(key, "S6", f"yılların %{row['pos_years'] * 100:.0f}'i kârlı")
            continue
        if row["psr"] < sc.get("min_psr", 0.9):
            fail(key, "S7", f"PSR {row['psr']}")
            continue
        row["stage"], row["why"] = "OK", "tüm adımlar geçti"
    return rows, series


def base_cost_reviews(rows, series, ctx, n_trials, trial_srs, *, limit=64):
    """Continue original S3 rejects through non-cost checks in a separate lane.

    Arena screen used the same past to choose and evaluate variants, so even
    positive results here are discovery leads, not independent OOS proof or a
    forward signup. Never change canonical candidate fields, exits or tiers.
    """
    sc, q, side, costs = ctx["sc"], ctx["q"], ctx["side"], ctx["costs"]
    reviewed = {}
    pending = []
    for key, row in rows.items():
        if row["stage"] != "S3":
            continue
        ret, neighbours = row["ret_full"], row["nb_share"]
        r0, _ = series[key]
        payload = {"policy": "ARENA_BASE_COST_DISCOVERY_V1", "trade_authorized": False,
                   "stress_status": "AT_OR_BELOW_ZERO", "base_net": ret,
                   "canonical_stage": "S3", "independent_oos_verified": False}
        reviewed[key] = payload
        if not len(r0) or not np.isfinite(ret) or ret <= 0 or not np.isfinite(row["sharpe"]) or row["sharpe"] <= 0:
            payload["status"] = "BASE_NET_NOT_POSITIVE"
        elif neighbours is None or not np.isfinite(neighbours) or neighbours < sc.get("min_neighbour_share_pos", .5):
            payload["status"] = "BASE_PLATEAU_NOT_VERIFIED"
        elif row["pos_years"] < sc.get("min_pos_year_frac", .6) or row["psr"] < sc.get("min_psr", .9):
            payload["status"] = "BASE_POSITIVE_YEARS_OR_PSR_FAILED"
        else:
            try:
                dsr = float(metrics.dsr(r0, n_trials, trial_srs))
            except (RuntimeError, ValueError, ArithmeticError):
                dsr = np.nan
            payload["base_dsr"] = round(dsr, 3) if np.isfinite(dsr) else None
            if payload["base_dsr"] is None or payload["base_dsr"] < sc.get("tier_a_min_dsr", .9):
                payload["status"] = "BASE_DSR_FAILED"
            else:
                pending.append(key)
    # One single-asset replay per selected S3 lead, never mixed into canonical S5.
    pending.sort(key=lambda k: (-reviewed[k]["base_dsr"], -rows[k]["sharpe"], str(k)))
    for i, key in enumerate(pending):
        row, out = rows[key], reviewed[key]
        if i >= limit:
            out["status"] = "WAITING_DELAY_REPLAY_BUDGET"
            continue
        try:
            delayed, _, _ = run_spec(subpanel(q, [row["coin"]]), row["spec"], side, costs, delay=1)
            r1 = delayed[row["coin"]].dropna()
            kept = float(metrics.sharpe(r1)) / row["sharpe"] if len(r1) else np.nan
            out["base_delay_sharpe_retained"] = round(kept, 3) if np.isfinite(kept) else None
            out["status"] = ("BASE_COST_DISCOVERY_LEAD_NEEDS_INDEPENDENT_OOS"
                             if np.isfinite(kept) and kept >= sc.get("min_delay_retained", .4)
                             else "BASE_DELAY_FAILED")
        except (RuntimeError, ValueError, KeyError) as exc:
            out["status"] = "WAITING_DELAY_REPLAY_ERROR"
            out["error_class"] = type(exc).__name__
    return reviewed


def rank_key(row: dict):
    tier = {"A": 0, "B": 1}.get(row.get("tier"), 2)
    stage = ["OK", "S7", "S6", "S5", "S4", "S3", "S2", "S1"].index(row["stage"]) if row["stage"] in \
        ["OK", "S7", "S6", "S5", "S4", "S3", "S2", "S1"] else 9
    return (tier, stage, -(row.get("dsr") or 0), -row["sharpe"])


def markdown(res: dict, cfg: dict, roster_note: str = "") -> str:
    tf, uni = cfg.get("key", cfg.get("timeframe")), cfg.get("universe")
    L = [f"# Eleme motoru — {uni} {tf} (yön: {cfg.get('side', 'both')})", "",
         f"Veri: {res['data_start'][:10]} → {res['data_end'][:10]}. Coin: {len(res['coins'])} uygun "
         f"(toplam {len(res['years'])}). Denenen varyant: {res['n_variant_runs']} × coin = **{res['n_trials']} deneme**.",
         "Her (coin, kural) için tek en iyi nokta değil, **en sağlam bölgenin merkezi** seçildi. "
         "Bu bir aday listesidir, karar değildir. Karar sadece doğrulama kapısında verilir.", "",
         "> ⚠️ **Zaman makinesi kontrolü önerilir.** Bu liste binlerce deneme arasından seçildi; seçim süreçleri "
         "backtest'te iyi görünüp ileride çökebilir (2026-10-17 ve 10-19 testleri). Gerçek paraya aday olmadan önce "
         "`Time machine test` workflow'unu aynı yön (side) ve zaman dilimiyle çalıştırın. Kural: CLAUDE.md / AGENTS.md.", "",
         "## Huni", "", "| Adım | Ne kontrol edilir | Elenen | Kalan |", "|---|---|---|---|"]
    for f in res["funnel"]:
        L.append(f"| {f['stage']} | {f['label']} | {f['eliminated']} | {f['remaining']} |")
    s2 = res.get("stage2") or {}
    if s2.get("enabled"):
        L += ["", "## 2. aşama: filtre × çıkış × kombo (ölçülmüş tüm 1. aşama adayları)", "",
              f"{s2.get('candidates', 0)} aday → {s2.get('trials', 0)} ölçülen / "
              f"{s2.get('planned_trials', s2.get('trials', 0))} planlanan ek deneme "
              f"(ölçülemeyen: {len(s2.get('unmeasured_trials', []))}). Ölçülen denemeler DSR'a eklendi; "
              "ölçülemeyen hücreler doğrulanmış kanıt arşivinde ayrı kaydedilir. Her aday için "
              "en sağlam filtre/çıkış hücresi ve en sağlam kombo seçildi; kombo sadece kuralı tek başına geçerse aday olur. "
              "Seçilenler aynı S1–S7 adımlarından geçti.", "",
              "| Adım | Ne kontrol edilir | Elenen | Kalan |", "|---|---|---|---|"]
        for f in res.get("funnel2") or []:
            L.append(f"| {f['stage']} | {f['label']} | {f['eliminated']} | {f['remaining']} |")
    ok = sorted([r for r in res["rows"].values() if r["stage"] == "OK"], key=rank_key)
    L += ["", f"## Geçenler ({len(ok)})", ""]
    if not ok:
        L.append("**Daha iyisi bulunamadı:** kurala göre hiçbir strateji tüm adımları geçmedi. "
                 "Arena sadece kontrol üyeleriyle çalışır; switcher para ayırmaz.")
    else:
        L += ["Kazanma oranı tek başına bir şey söylemez. Sistem sadece **kazanma oranı > başabaş oranı** olduğunda kârlıdır. "
              "Başabaş = 1 / (1 + ödeme oranı); ödeme oranı = ortalama kazanç / ortalama kayıp (maliyet sonrası). "
              "Pay = kazanma oranı − başabaş. Beklenen = işlem başına ortalama net getiri.", "",
              "| Tier | Aşama | Coin | Kural | Ayar | Varyant | 3y | 5y | Tüm | Sharpe | 1x DD | PF | Kazanma | Ödeme | Başabaş | Pay | Beklenen | DSR |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in ok:
            cd = r["card"]
            def w(k):
                v = cd.get(k, {})
                return "veri yok" if v.get("no_data") else f"{v.get('ret', 0):+.0%}"
            L.append(f"| {r['tier']} | {r['stage_no']} | {r['coin']} | {r['rule']} | `{r['params']}` | {r['variant']} | {w('3y')} | {w('5y')} | {w('full')} | "
                     f"{r['sharpe']} | {r['max_dd']:.0%} | {cd.get('full', {}).get('profit_factor')} | {_pc(cd, 'win_rate')} | "
                     f"{cd.get('full', {}).get('payoff')} | {_pc(cd, 'breakeven_wr')} | {_pc(cd, 'wr_margin', True)} | "
                     f"{_pc(cd, 'expectancy', True, 2)} | {r.get('dsr')} |")
    research = [r["research_cost_review"] for r in res["rows"].values() if "research_cost_review" in r]
    if research:
        counts = {}
        for review in research:
            counts[review["status"]] = counts.get(review["status"], 0) + 1
        L += ["", "## 1× maliyet araştırması (emir ve terfi yok)", "",
              "Native S3 ve seçimler aynı. Bu ölçümler bağımsız ileri test değildir.", ""]
        L += [f"- {status}: {count}" for status, count in sorted(counts.items())]
    # agent-style narration per coin
    L += ["", "## Coin coin özet (ajan günlüğü)", ""]
    by = {}
    for r in res["rows"].values():
        by.setdefault(r["coin"], []).append(r)
    for c in sorted(res["years"]):
        if c not in by:
            why = next((x["why"] for x in res["log"] if x["coin"] == c and x["stage"] == "S0"), "işlem yok")
            L.append(f"- **{c}**: elendi (S0: {why}).")
            continue
        rs = sorted(by[c], key=rank_key)
        n_ok = sum(1 for r in rs if r["stage"] == "OK")
        best = rs[0]
        txt = (f"- **{c}**: {len(rs)} aday denendi, {n_ok} kaldı. En iyi aday {best['rule']} (`{best['params']}`, "
               f"{best['variant']}): "
               f"{best['stage']} — {best['why']}.")
        L.append(txt)
    L += ["", "## Zayıf yönler (dürüst liste)", "",
          f"- {res['n_trials']} deneme yapıldı. Bu kadar çok denemede şans eseri iyi görünen strateji çıkar. "
          "DSR bunu düzeltir; tier A sadece DSR ≥ eşik olanlardır.",
          "- Seçim ve test aynı geçmiş veride yapıldı. Gerçek test arenadaki ileri (paper) kayıttır.",
          "- Survivorship: liste bugünün coinlerinden oluşur. Borsadan silinen coinler yok, bu sonucu iyimser yapar.",
          "- Funding sabit yıllık oranla, likidasyon işlem bazında yaklaşık modellenir.",
          "- Tek borsa verisi (Bitget, yoksa OKX/KuCoin). Emir defteri ve piyasa etkisi modellenmez."]
    if roster_note:
        L += ["", "## Arena", "", roster_note]
    return "\n".join(L)


def _confirm_yaml(spec: dict) -> str:
    c = spec.get("confirm")
    if not c:
        return ""
    prm = ", ".join(f"{k}: {list(v) if isinstance(v, (list, tuple)) else v}" for k, v in c["params"].items())
    return f"\n  confirm: {c['rule']}\n  confirm_params: {{{prm}}}\n  confirm_within: [{c['within']}]"


def suggested_yaml(res: dict, cfg: dict, next_id: int) -> str:
    out = []
    for r in sorted([r for r in res["rows"].values() if r.get("tier") == "A"], key=rank_key):
        out.append(f"""- id: H{next_id:03d}
  rule: {r['rule']}
  universe: {cfg['universe']}
  tickers: [{r['coin']}]
  timeframe: {cfg['timeframe']}
  for_system: karma_perp_bot
  start: "{cfg.get('start', '2018-01-01')}"
  filters: [{r['spec'].get('filter', 'none')}]
  exits: [{r['spec']['exit_id']}]{_confirm_yaml(r['spec'])}
  side: {cfg.get('side', 'both')}
  status: active
  note: "Arena funnel tier A ({r['coin']} {r['rule']} {r['params']} {r['variant']}, DSR {r.get('dsr')})"
""")
        next_id += 1
    return "\n".join(out)


def _pc(cd: dict, k: str, sign: bool = False, nd: int = 0) -> str:
    v = cd.get("full", {}).get(k)
    if v is None:
        return "—"
    return f"{v:+.{nd}%}" if sign else f"{v:.{nd}%}"


def to_frame(res: dict) -> pd.DataFrame:
    rec = []
    for r in res["rows"].values():
        cd = r["card"]
        d = {k: r.get(k) for k in ("coin", "rule", "family", "params", "variant", "stage_no", "stage", "why", "tier", "sharpe", "max_dd",
                                   "psr", "dsr", "pos_years", "trades", "nb_share", "stress_ret", "delay_kept")}
        review = r.get("research_cost_review") or {}
        for key in ("status", "base_net", "base_dsr", "base_delay_sharpe_retained"):
            d[f"research_cost_{key}"] = review.get(key)
        for w, v in cd.items():
            if not v.get("no_data"):
                d[f"ret_{w}"] = v["ret"]
                d[f"sharpe_{w}"] = v["sharpe"]
        full = cd.get("full", {})
        for k in ("win_rate", "payoff", "breakeven_wr", "wr_margin", "expectancy", "expectancy_r", "profit_factor"):
            d[k] = full.get(k)
        rec.append(d)
    return pd.DataFrame(rec)


__all__ = ["run", "subpanel", "run_variant", "markdown", "suggested_yaml", "to_frame", "rank_key", "math"]
