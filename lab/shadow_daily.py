"""Bounded NYSE daily prospective research ledger. Never imports broker/live code."""
from __future__ import annotations

import hashlib
import json
import math
import os
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / "research/shadow_daily/ledger.json"
POLICY = "NY_DAILY_MONTHLY_XSMOM_V1"
SEED = "485b887d79530d15a282fb564f24820b9791031a"
# Legacy 1x Sharpe 1.219 > 1.195, CAGR +33.93%, and historical gates passed.
# Config and evidence are pinned; this is not post-hoc forward performance.
SEED_HASH = "0d7a16dbf78597cf91a794299db0d83ae385e3eb4e1825cc37f2df866bad9cd8"
SEED_UNIVERSE = {"market": "us", "membership": "sp500", "costs": {"commission": .0002, "slippage": .0003},
                 "tickers": "AAPL MSFT NVDA AMZN GOOGL META BRK-B JPM V UNH XOM JNJ PG MA HD COST AVGO LLY ABBV MRK PEP KO WMT BAC CVX ORCL CSCO ADBE CRM NFLX".split()}
MAX_CANDIDATES = 4
MAX_BARS = 126


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, allow_nan=False).encode()).hexdigest()


def freeze(hid, row, uni, evidence):
    spec, params = row["spec"], row["params"]
    if spec.get("strategy") != "xs_momentum" or row.get("timeframe") != "1d" or uni.get("market") != "us":
        return None
    if set(params) != {"lookback", "skip", "top_n"} or any(type(v) is not int for v in params.values()):
        return None
    symbols = list(spec.get("tickers") or uni["tickers"])
    if (not 2 <= len(symbols) <= 35 or len(set(symbols)) != len(symbols)
            or not all(re.fullmatch(r"[A-Z0-9-]{1,10}", t) for t in symbols)
            or not 1 <= params["top_n"] < len(symbols)
            or not 0 <= params["skip"] < params["lookback"] <= 300
            or uni.get("membership") != "sp500"):
        return None
    costs = uni["costs"]
    if set(costs) != {"commission", "slippage"} or not all(0 <= float(x) < .02 for x in costs.values()):
        return None
    return dict(policy=POLICY, hypothesis=f"SHADOW-{hid}-FIXED-BASKET", source_hypothesis=hid,
                variant=row["variant"], params=params, symbols=symbols,
                costs=costs, universe=spec["universe"], eligibility="FIXED_DECLARED_BASKET_OVER_PROSPECTIVE_TRIAL", evidence=evidence,
                data_source="YAHOO_EXACT_XNYS_DAILY", currency="USD", trade_authorized=False)


def eligible(row):
    x = row.get("research_cost_review") or {}
    cagr = (row.get("oos") or {}).get("cagr")
    return (x.get("policy") == "BASE_COST_RESEARCH_V1"
            and x.get("status") == "FORWARD_RESEARCH_CANDIDATE"
            and x.get("trade_authorized") is False
            and isinstance(cagr, (int, float)) and math.isfinite(cagr) and cagr > 0)


def registration_key(manifest):
    return digest({k: v for k, v in manifest.items() if k != "evidence"})


def process(book, run_at, session, prior_session, month_end, candidates, data):
    """Only append the most recent released session; never replay a missing one."""
    out = book["trials"]
    for manifest in candidates:
        key = registration_key(manifest)
        if key not in out and len(out) < MAX_CANDIDATES:
            out[key] = dict(manifest=manifest, registered_at=run_at, registered_session=session,
                            observations=[], status="REGISTERED_NO_OBSERVATIONS")
    for trial in out.values():
        manifest = trial["manifest"]
        if trial["status"] in ("COMPLETE_RESEARCH_ONLY", "PAUSED_MISSED_SESSION"):
            continue
        rows = trial["observations"]
        prev = rows[-1] if rows else None
        latest = prev["session"] if prev else trial["registered_session"]
        if latest >= session:
            continue
        if latest != prior_session:
            trial["status"] = "PAUSED_MISSED_SESSION"
            continue
        try:
            observation = data(manifest, session, prior_session, month_end, prev)
        except (RuntimeError, ValueError, OSError) as exc:
            trial["status"] = "WAITING_EXACT_DATA"
            print(f"{manifest['hypothesis']}: {type(exc).__name__}: {exc}")
            continue
        rows.append(dict(observation, session=session, first_observed_at=run_at))
        matched = [r["scores"] for r in rows if r["scores"] and set(r["scores"]) == {"strategy", "control"}]
        trial["paired_returns"] = {"sessions": len(matched), "compounded_net": {
            name: {cost: (math.prod(1 + r[name][cost] for r in matched) - 1) if matched else None
                   for cost in ("1x", "2x")} for name in ("strategy", "control")}}
        trial["status"] = ("COMPLETE_RESEARCH_ONLY" if len(rows) >= MAX_BARS
                           else "OBSERVING_RETURNS" if observation["scores"] else "OBSERVING_NO_SETTLED_RETURN")
    return book


def weights_at_close(closes, manifest):
    """Same 12–skip ranking convention as Superlab, with real month-ends."""
    p = manifest["params"]
    values = closes.iloc[-1-p["skip"]] / closes.iloc[-1-p["lookback"]] - 1
    # Match the strategy's original order when resolving ties. The prospective
    # basket is frozen at registration; neither strategy nor control rotates it.
    top = values.sort_values(ascending=False, kind="stable").head(p["top_n"])
    return ({t: 1 / p["top_n"] for t in top.index}, {t: 1 / len(closes.columns) for t in closes.columns})


def opening_marks(target, previous, opens, prior_opens, dividends, unit_cost):
    """Prior-close intent fills at the next open; settle previous open holdings now."""
    holdings = previous["held_from_open"]
    raw = {t: (opens[t] + dividends[t]) / prior_opens[t] - 1 for t in opens}
    marks, held, pending = {}, {}, {}
    for i, name in enumerate(("strategy", "control")):
        old = holdings.get(name, {})
        urn = sum(w * raw[t] for t, w in old.items())
        if target is None:
            # Ex-dividend cash stays cash. Price weights drift until next rebalance.
            held[name] = {t: w * opens[t] / prior_opens[t] / (1 + urn) for t, w in old.items()}
            pending[name] = 0.0
        else:
            held[name] = target[i]
            drift = {t: w * opens[t] / prior_opens[t] / (1 + urn) for t, w in old.items()}
            pending[name] = sum(abs(held[name].get(t, 0) - drift.get(t, 0)) for t in opens)
        turn = previous["entry_turnover"].get(name, 0.0)
        if old or turn:
            marks[name] = {"gross_open_to_open": urn, "1x": urn - unit_cost * turn,
                           "2x": urn - 2 * unit_cost * turn, "entry_turnover": turn}
    return marks, held, pending


def exact_grid(cal, session, prior_session, lookback):
    end = pd.Timestamp(session)
    sessions = cal.sessions_in_range(end - pd.Timedelta(days=800), end)
    index = pd.DatetimeIndex(sessions[-(lookback + 1):]).tz_localize(None)
    if (len(index) != lookback + 1 or index[-1] != end
            or index[-2] != pd.Timestamp(prior_session)):
        raise ValueError("NYSE calendar window is incomplete")
    return index


def read_exact(manifest, session, prior_session, month_end, previous):
    import yfinance as yf
    import exchange_calendars as ec

    symbols = manifest["symbols"]
    cal = ec.get_calendar("XNYS")
    lookback = manifest["params"]["lookback"] if month_end else 1
    index = exact_grid(cal, session, prior_session, lookback)
    frame = yf.download(symbols, start=str(index[0].date()),
                        end=str((index[-1] + pd.Timedelta(days=1)).date()), interval="1d",
                        auto_adjust=False, actions=True, threads=False, group_by="ticker",
                        timeout=15, progress=False)
    opens, prior, div, closes = {}, {}, {}, {}
    for sym in symbols:
        if sym not in frame.columns.get_level_values(0):
            raise ValueError(f"{sym}: absent")
        f = frame[sym].copy()
        f.index = pd.DatetimeIndex(f.index).tz_localize(None)
        if not f.index.is_unique:
            raise ValueError(f"{sym}: duplicate session")
        f = f.reindex(index)
        fields = ["Open", "High", "Low", "Close", "Adj Close", "Volume", "Dividends", "Stock Splits"]
        if not set(fields).issubset(f.columns):
            raise ValueError(f"{sym}: incomplete price fields")
        row = f.iloc[-1]
        if (not all(math.isfinite(float(row[k])) and row[k] > 0 for k in fields[:6])
                or row["Low"] > min(row["Open"], row["Close"])
                or row["High"] < max(row["Open"], row["Close"])
                or not math.isfinite(float(row["Dividends"])) or row["Dividends"] < 0
                or row["Stock Splits"] != 0):
            raise ValueError(f"{sym}: nonexact or unsupported corporate action")
        old_open = float(f.loc[pd.Timestamp(prior_session), "Open"])
        if previous is not None and (not math.isfinite(old_open) or old_open <= 0
                                      or old_open != previous["captured_opens"][sym]):
            raise ValueError(f"{sym}: frozen previous open mismatch")
        if month_end and not all(math.isfinite(float(v)) and v > 0 for v in f["Adj Close"]):
            raise ValueError(f"{sym}: incomplete lookback")
        opens[sym], prior[sym], div[sym], closes[sym] = float(row["Open"]), old_open, float(row["Dividends"]), f["Adj Close"]
    target = previous["next_open_target"] if previous else None
    scores, held, turnover = opening_marks(target, previous, opens, prior, div, sum(manifest["costs"].values())) if previous else (None, {}, {})
    next_target = None
    targets_evidence = None
    if month_end:
        p = manifest["params"]
        targets_evidence = {"fixed_basket_digest": digest(symbols),
                            "ranking_input_digest": digest([(t, float(closes[t].iloc[-1-p["lookback"]]),
                                                             float(closes[t].iloc[-1-p["skip"]])) for t in symbols])}
        next_target = weights_at_close(pd.DataFrame(closes, columns=symbols), manifest)
    return dict(captured_opens=opens, cash_dividends=div, held_from_open=held,
                entry_turnover=turnover, scores=scores, next_open_target=next_target,
                signal_evidence=targets_evidence)


def publication_session(now, cal):
    """The observation must belong to today's exchange-local session."""
    local = now.astimezone(ZoneInfo("America/New_York"))
    session = pd.Timestamp(local.date())
    if not cal.is_session(session):
        return None
    if now < cal.session_close(session).to_pydatetime() + timedelta(hours=1):
        return None
    return session


def main():
    import exchange_calendars as ec

    now = datetime.now(timezone.utc)
    cal = ec.get_calendar("XNYS")
    today = publication_session(now, cal)
    if today is None:
        local = now.astimezone(ZoneInfo("America/New_York"))
        print(f"Outside same-session publication window: ny_date={local.date()} observed_utc={now.isoformat()}")
        return
    session, prior = str(today.date()), str(cal.previous_session(today).date())
    month_end = cal.next_session(today).month != today.month
    cfg = yaml.safe_load((ROOT / "config/universes.yaml").read_text())
    seed_path = ROOT / "research/shadow_daily/H005_seed.json"
    seed = json.loads(seed_path.read_text())
    if digest(seed) != SEED_HASH:
        raise ValueError("legacy evidence differs from pinned decision")
    candidates = []
    for path in sorted((ROOT / "decisions/parts").glob("H*.json")):
        row = json.loads(path.read_text())
        if eligible(row):
            h = freeze(path.stem, row, cfg[row["spec"]["universe"]], dict(decision_digest=digest(row), validated_at=row["validated_at"]))
            if h:
                candidates.append(h)
    # Bootstrap the exact previously audited H005 even before its next weekly validation.
    h = freeze("H005", seed, SEED_UNIVERSE, dict(decision_commit=SEED, decision_digest=SEED_HASH))
    if not h:
        raise ValueError("pinned H005 manifest invalid")
    candidates.insert(0, h)
    book = json.loads(STATE.read_text()) if STATE.exists() else dict(policy=POLICY, trade_authorized=False, trials={})
    out = process(book, now.isoformat(), session, prior, month_end, candidates, read_exact)
    tmp = STATE.with_suffix(".tmp")
    tmp.write_text(json.dumps(out, indent=2, allow_nan=False) + "\n")
    os.replace(tmp, STATE)


if __name__ == "__main__":
    main()
