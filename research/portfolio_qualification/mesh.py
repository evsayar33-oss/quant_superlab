"""Read-only, repo-native research evidence bridge.

Every repository runs this locally, with its own GitHub Actions token. Private
data never enters quant_superlab. Outputs are hashed observations and an
isolated exploratory research artifact, NOT trade instructions or validated PnL.

No provider data, missing samples, intraday bars or historical delisted
constituents are fabricated. Repository-specific strategy engines stay source
of truth; this module never imports or patches them.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

from .audit import load_catalog
from .synthesis import designs
from research.source_discovery.telemetry import trace_native_sources, SCHEMA as SOURCE_TRACE_SCHEMA

SCHEMA = "QS.mesh.native_observation.v1"
RESULT_SCHEMA = "QS.mesh.research_design_study.v1"
SHA = re.compile(r"^[0-9a-f]{40}$")
BRANCH = re.compile(r"^[A-Za-z0-9._/-]{1,110}$")
MAX_SOURCE_BYTES = 3000000
# Match Eaverse panel.py publisher bound (16 MiB), not the narrower native-code limit.
MAX_RELEASE_PANEL_BYTES = 16 * 1024 * 1024
MAX_ROWS = 25000

# Primary/secondary sources have different roles. No retrospective first-seen
# observation is created from old snapshots on installation day.
NATIVE_SOURCES = {
    "bist_scanner": (("latest","fsi-state","latest.json",True),("checkpoint","fsi-state","checkpoint.json",True)),
    "US_SCANNER": (("latest","fsi-state","latest.json",True),("checkpoint","fsi-state","checkpoint.json",True)),
    "temel_islem": (("latest","research/forward-evidence","research_reviews/prospective/latest.json",True),("coverage","research/forward-evidence","coverage/latest.json",True)),
    "temel_eaverse": (
        ("latest", "@default", "state/latest.json", True),
        ("coverage", "@default", "state/coverage_forward/report.json", False),
        ("cross", "@default", "state/coverage_cross_v1/report.json", False)),
    "quant_superlab": (
        ("registry", "@default", "decisions/registry.json", True),
        ("hypotheses", "@default", "hypotheses/registry.yaml", False),
        ("early_bridge", "research/h119-autonomous-evidence", "research_evidence/h119/latest.json", False),
        ("tier1_bridge", "research/h120-tier1-evidence", "tier1_h120/latest.json", False)),
    "early_accumulation_radar": (
        ("crypto", "research/v13-crypto-alpha-evidence", "research_archive/v13_crypto/latest.json", True),
        ("v11", "research/v11-pattern-evidence", "research_archive/v11/latest.json", False),
        ("equity", "research/v13-alpha-evidence", "research_archive/v13/latest.json", False),
        ("adaptive", "research/v18-adaptive-evidence", "research_archive/v18/latest.json", False)),
    "eaverse": (
        ("release_panel", "@external", "eaverse_paper_panel.json", True),
        ("strategy_version", "@default", "eaverse/research.py", False)),
    "federal-incentive-radar": (
        ("h083", "data", "h083_last_attempt.json", True),
        ("forward", "data", "h083_forward_status.json", False),
        ("watch", "data", "event_watch_status.json", False),
        ("econ", "data", "economic_intelligence_status.json", False)),
    "global_capital_radar": (
        ("forecasts", "@default", "history/forecasts.json", True),
        ("selection", "@default", "history/method_selection.json", False),
        ("outcomes", "@default", "history/rotation/outcomes.json", False)),
    "h054_spot_bot": (
        ("paper_status", "@default", "state/state.json", True),
        ("paper_balances", "@default", "state/paper.json", False),
        ("local_registry", "@default", "decisions/registry.json", False),
        ("independent_band30", "paper/regime-band30-bitget", "state.json", False)),
    "us_f1_bot": (
        ("demo", "@default", "data/state.json", True),
        ("shadow", "@default", "data/shadow/paired_state.json", False)),
    "bist_orderflow_quant": (
        ("daily_state", "@default", "data/engine_state_v3.json", True),
        ("variants", "@default", "data/variants_report.json", False),
        ("backtest", "@default", "data/backtest_report_v3.json", False),
        ("forward_signals", "@default", "data/signals_ledger.csv", False),
        ("trade_log", "@default", "data/trade_log.csv", False)),
    "tier1_quant_terminal": (
        ("state", "state", "terminal_state.json", True),
        ("performance", "state", "performance_ledger.json", False),
        ("research30", "state", "research_30d/observations.csv", False),
        ("research30_manifest", "state", "research_30d/manifest.json", False),
        ("historical", "reports", "validation_reports/historical_replay_summary.json", False)),
    "islem_onerisi_alarmi": (
        ("strategy_book", "@default", "STRATEGY_BOOK.md", True),
        ("forward", "@default", "results/forward_test_nq_spx_xau.csv", False),
        ("prospective_status", "research/ict-firstseen-ohlcv", "observations/ict/source_status.json", False)),
}
# These are NOT generic alpha thresholds. They are minimum evidence quantities
# for reporting descriptive research, never auto-certification of a strategy.
DEFAULT_REQUIRED = {"min_distinct_events": 30, "min_matched_controls": 60,
                    "min_independent_blocks": 8}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True,
                ensure_ascii=False, separators=(",", ":"), allow_nan=False
                ).encode("utf-8")).hexdigest()


def utc(value):
    if value is None or value == "":
        return None
    try:
        t = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except (TypeError, ValueError):
        return None
    if t.tzinfo is None:
        return None
    return t.astimezone(timezone.utc)


def git(root, args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                          check=True, timeout=50).stdout


def fetch_branch(root, branch):
    if not BRANCH.fullmatch(branch) or branch.startswith((".", "-", "/")) or ".." in branch:
        raise ValueError("UNTRUSTED_BRANCH")
    git(root, ["fetch", "--depth=1", "origin", "refs/heads/" + branch])
    sha = git(root, ["rev-parse", "FETCH_HEAD"]).decode().strip()
    if not SHA.fullmatch(sha):
        raise ValueError("UNTRUSTED_SOURCE_COMMIT")
    return sha


def raw_source(root, ref, path, pins, release_file=None):
    if not isinstance(path, str) or path.startswith("/") or ".." in path.split("/"):
        raise ValueError("UNTRUSTED_SOURCE_PATH")
    if ref == "@external":
        if release_file is None:
            raise FileNotFoundError("EXTERNAL_SOURCE_NOT_LOADED")
        p = Path(release_file)
        if p.name != path or not p.is_file():
            raise FileNotFoundError("EXTERNAL_SOURCE_MISMATCH")
        # Bounded read: do not drop legitimate published panels or read an
        # arbitrarily large file into memory. Other native source caps stay fixed.
        limit = MAX_RELEASE_PANEL_BYTES
        with p.open("rb") as source:
            data = source.read(limit + 1)
        if len(data) > limit:
            raise ValueError("NATIVE_SOURCE_EXCEEDS_BOUNDED_BYTES")
        pin = "release-" + hashlib.sha256(data).hexdigest()
    elif ref == "@default":
        data = (root / path).read_bytes()
        pin = git(root, ["rev-parse", "HEAD"]).decode().strip()
    else:
        if ref not in pins:
            pins[ref] = fetch_branch(root, ref)
        pin = pins[ref]
        data = git(root, ["show", pin + ":" + path])
    if ref != "@external" and len(data) > MAX_SOURCE_BYTES:
        raise ValueError("NATIVE_SOURCE_EXCEEDS_BOUNDED_BYTES")
    return data, pin


def json_obj(source):
    try:
        data = json.loads(source)
        return data if isinstance(data, (dict, list)) else {}
    except (ValueError, UnicodeDecodeError):
        return {}


def safe_number(value):
    if isinstance(value, bool):
        return None
    try:
        n = float(value)
        return n if math.isfinite(n) else None
    except (TypeError, ValueError):
        return None


def adaptive_ear_study(report):
    if not isinstance(report,dict) or not str(report.get("schema","")).startswith("EAR.adaptive.v18"):
        return {"status":"V18_SOURCE_UNAVAILABLE","validated_alpha":False}
    counts=report.get("rule_statuses",{})
    if not isinstance(counts,dict):
        counts={}
    return {"status":"ACTUAL_NATIVE_V18_TESTS_RESEARCH_ONLY",
            "actual_tests":report.get("total_actual_tests"),"unique_rules":report.get("unique_rules"),
            "historical_observations":report.get("historical_observations"),
            "first_seen_observations":report.get("first_seen_observations"),
            "native_discovery_statuses":counts,
            "observed_lanes":report.get("test_lanes",{}),
            "active_frozen_locks":len(report.get("active_locks",[])),
            "paper_mark_candidates":len(report.get("mark_paper",[])),
            "validated_alpha":False,"automatic_promotion":False}


def h054_band_study(book_state):
    """Independently compare observed, matched simulation NAVs; no executable fills."""
    cohort=book_state.get("research_shadows",{})
    if not cohort or cohort.get("schema")!="h054.band_challenger.first_seen.v1":
        return {"status":"WAITING_FIRST_MATCHED_OBSERVATION","validated_alpha":False}
    books=cohort.get("books",{})
    if set(books)!={"20pp","25pp","30pp"} or cohort.get("paper_approved") is not False or cohort.get("live_approved") is not False:
        return {"status":"SHADOW_CONTRACT_INVALID","validated_alpha":False}
    stamps=None
    metrics={}
    try:
        start=cohort["started_ms"]
        for name,b in sorted(books.items()):
            if b["start_ms"]!=start:
                raise ValueError("inconsistent start")
            ts=[(x["candle_ms"],x["observed_ms"]) for x in b["ticks"]]
            nav=[safe_number(x["nav"]) for x in b["ticks"]]
            if not ts or ts!=sorted(set(ts)) or any(t[1]<start for t in ts) or any(v is None or v<=0 for v in nav):
                raise ValueError("incomplete observation")
            if stamps is not None and stamps!=ts:
                raise ValueError("unmatched observation windows")
            stamps=ts
            peak=10000.;dd=0.
            for v in nav:
                peak=max(peak,v);dd=max(dd,1-v/peak)
            metrics[name]={"observations":len(nav),"return_pct":100*(nav[-1]/10000.-1),
                           "max_drawdown_pct":100*dd,"simulated_trades":len(b["trades"]),
                           "continuity_gap_count":sum(g["count"] for g in b.get("continuity_gaps",[]))}
    except (KeyError,TypeError,ValueError):
        return {"status":"SHADOW_WINDOWS_UNMATCHED_OR_INVALID","validated_alpha":False}
    baseline=metrics["30pp"]["return_pct"]
    for v in metrics.values():
        v["difference_vs_30pp_pp"]=v["return_pct"]-baseline
    return {"status":"MATCHED_FIRST_SEEN_QUOTE_COSTED_SIMULATION_RESEARCH_ONLY",
            "matched_observations":len(stamps),"books":metrics,
            "skipped_observations":len(cohort.get("skipped",[])),
            "assumption":"top-of-book reference; realized execution depth is not verified",
            "validated_alpha":False,"automatic_promotion":False}


def native_summary(repo, contents):
    """Explicit repo-native semantics; the output is NOT synthesized alpha."""
    j = {k: json_obj(raw) for k, raw in contents.items()}
    m = {}
    asof = None
    if repo in ("bist_scanner","US_SCANNER","temel_islem"):
        from .native_fleet import summarize
        m=summarize(repo,j,{k:{"bytes":len(v),"sha256":hashlib.sha256(v).hexdigest()} for k,v in contents.items()})
        asof=m.get("observed_at")
    elif repo == "quant_superlab":
        a = j.get("registry", {}).get("hypotheses", {})
        if not isinstance(a, dict):
            a = {}
        m = {"registered_variants": len(a),
             "verdicts": dict(Counter(v.get("verdict", "UNKNOWN") for v in a.values())),
             "accepted_ids": sorted(k for k, v in a.items() if v.get("verdict") == "ACCEPT"),
             "h119_new_milestones": j.get("early_bridge", {}).get("new_hypotheses_or_milestones"),
             "h120_observed_snapshots": j.get("tier1_bridge", {}).get("observed_snapshots")}
        stamps = [utc(v) for v in (
            j.get("registry", {}).get("updated"),
            j.get("early_bridge", {}).get("asof_utc"),
            j.get("tier1_bridge", {}).get("asof_utc"))]
        stamps = [v for v in stamps if v is not None]
        asof = max(stamps).isoformat() if stamps else None
    elif repo == "temel_eaverse":
        meta = j.get("latest", {}).get("metadata", {})
        m = {k: meta.get(k) for k in ("cell_count", "expected_cell_count",
             "observable_cells", "proven_cells", "fusion_registered", "fusion_settled")}
        m["coverage_methods"] = len(j.get("coverage", {}).get("methods", []))
        m["cross_methods"] = len(j.get("cross", {}).get("methods", []))
        asof = meta.get("observed_at")
    elif repo == "early_accumulation_radar":
        a = j.get("crypto", {})
        b = j.get("v11", {})
        m = {"crypto_variants": a.get("strategy_variants_tested"),
             "asof_observations": a.get("asof_observations"),
             "matured_modeled_outcomes": a.get("modeled_outcomes"),
             "pending_forward_horizons": a.get("pending_future_outcomes"),
             "frozen_crypto_trials": a.get("frozen_trials"),
             "v11_matured_cases": b.get("matured_case_control_samples")}
        adaptive=j.get("adaptive",{})
        m["adaptive_v18"]=adaptive_ear_study(adaptive)
        clocks=[t for t in (utc(a.get("asof_utc")),utc(adaptive.get("asof"))) if t is not None]
        asof=max(clocks).isoformat() if clocks else None
    elif repo == "eaverse":
        panel = j.get("release_panel", {})
        m = {"panel_keys": sorted(panel)[:25] if isinstance(panel, dict) else [],
             "reported_entries": len(panel.get("entries", []))
                 if isinstance(panel, dict) and isinstance(panel.get("entries"), list) else None,
             "native_research_present": isinstance(panel.get("research"), dict)
                 if isinstance(panel, dict) else False,
             "release_is_forward_truth": False}
        asof = (panel.get("published_at") or panel.get("generated_utc") or panel.get("generated_at")
                if isinstance(panel, dict) else None)
    elif repo == "federal-incentive-radar":
        a, f, w = (j.get(k, {}) for k in ("h083", "forward", "watch"))
        m = {"h083_state": a.get("state"), "h083_session": a.get("session"),
             "h083_counts_as_forward": a.get("counts_as_forward_month"),
             "h083_forward_months": f.get("forward_months_closed"),
             "h083_paper_approved_count": f.get("approved_paper_rules"),
             "priced": w.get("priced_tickers"),
             "eligible": w.get("eligible_tickers"),
             "coverage": w.get("data_coverage_pct"),
             "alpha_validated": w.get("validated_alpha"),
             "event_alpha_hypotheses_distinct_from_h083": 5}
        asof = a.get("attempted_at_utc")
    elif repo == "global_capital_radar":
        a = j.get("forecasts", {})
        s = j.get("selection", {})
        v = j.get("outcomes", {})
        m = {"selection_count": len(s) if isinstance(s, dict) else 0,
             "outcomes_count": len(v) if isinstance(v, (list, dict)) else None,
             "forecast_shape": list(a)[:15] if isinstance(a, dict) else type(a).__name__,
             "selected_alpha_proven": False}
        # Forecasts are keyed by target/series, not a single report header.
        # Published 'issued' timestamps, never forecast target dates, define
        # what information was actually knowable at this scan.
        asof = None
        if isinstance(a, dict):
            stamps = [utc(row.get("issued")) for row in a.values()
                      if isinstance(row, dict)]
            stamps = [t for t in stamps if t is not None]
            asof = max(stamps).isoformat() if stamps else (
                a.get("generated_utc") or a.get("asof_utc"))
    elif repo == "h054_spot_bot":
        a, h = j.get("paper_status", {}), j.get("local_registry", {}).get("hypotheses", {})
        b = j.get("independent_band30", {})
        m = {"paper_equity": a.get("equity"),
             "approved_reason": a.get("why"), "bar": a.get("last_bar"),
             "independent_band30_ticks": len(b.get("ticks", [])),
             "independent_band30_finalized": b.get("finalized"),
             "band_challenger_research":h054_band_study(b),
             "live_verdicts": {k: v.get("live_verdict") for k, v in h.items()},
             "paper_verdicts": {k: v.get("verdict") for k, v in h.items()}}
        asof = a.get("updated_at")
    elif repo == "us_f1_bot":
        a, b = j.get("demo", {}), j.get("shadow", {})
        s = a.get("risk_snapshot", {})
        m = {"demo_nav": s.get("nav_usd"), "initial_cash": a.get("capital_usd"),
             "strategy_revision": a.get("strategy_revision"),
             "shadow_sessions": b.get("sessions"),
             "shadow_closed_control": len(b.get("control", {}).get("closed_cycles", [])),
             "shadow_closed_candidate": len(b.get("candidate", {}).get("closed_cycles", []))}
        # Native session dates are not observation timestamps. New paired
        # shadow state writes record the actual successful collection time.
        shadow_stamp = utc(b.get("last_observed_utc"))
        session_match = (b.get("control", {}).get("last_date") ==
                         b.get("candidate", {}).get("last_date"))
        m["shadow_last_session"] = b.get("control", {}).get("last_date") if session_match else None
        asof = shadow_stamp.isoformat() if shadow_stamp and session_match and m["shadow_last_session"] else None
    elif repo == "bist_orderflow_quant":
        a, b, live = j.get("variants", {}), j.get("backtest", {}), j.get("daily_state", {})
        m = {"historical_variant_count": len(a.get("variants", [])),
             "backtest_cagr_pct": b.get("portfolio", {}).get("cagr_pct"),
             "period": b.get("period"), "historical_pit_verified": False,
             "actual_last_closed_bist_session": live.get("last_eod_date"),
             "live_state_run_type": live.get("last_run", {}).get("mode"),
             "live_state_run_status": live.get("last_run", {}).get("status")}
        asof = live.get("last_run", {}).get("utc") or a.get("generated_at")
    elif repo == "tier1_quant_terminal":
        a, b, live = (j.get(k, {}) for k in ("performance", "historical", "state"))
        row_count = sum(1 for line in contents.get("research30", b"").splitlines()[1:]
                        if line.strip())
        m = {"performance_records": len(a.get("records", [])),
             "historical_graded": b.get("summary", {}).get("records_graded"),
             "research30_samples": row_count,
             "research30_experiment_status": j.get("research30_manifest", {}).get("status"),
             "native_state_status": live.get("status"),
             "research30_forward_gate_approved": False}
        asof = live.get("last_updated") or a.get("meta", {}).get("last_cycle")
    elif repo == "islem_onerisi_alarmi":
        m = {"strategy_book_bytes": len(contents.get("strategy_book", b"")),
             "forward_csv_present": "forward" in contents,
             "historical_holdout_is_prospective": False}
        status = j.get("prospective_status", {})
        if (isinstance(status, dict)
                and status.get("schema") == "ICT.prospective_source_status.v1"
                and status.get("research_only") is True
                and status.get("paper_approved") is False
                and status.get("live_allowed") is False
                and status.get("historical_bars_are_not_prospective_signals") is True
                and re.fullmatch(r"[a-f0-9]{64}", str(status.get("ledger_head_sha256", "")))
                and isinstance(status.get("record_count"), int)
                and status["record_count"] > 0
                and isinstance(status.get("exact_markets"), list)
                and isinstance(status.get("proxy_markets"), list)):
            stamp = utc(status.get("captured_utc"))
            if stamp:
                asof = stamp.isoformat()
                m.update(native_raw_capture_count=status["record_count"],
                         exact_markets=status["exact_markets"], proxy_markets=status["proxy_markets"],
                         failed_source_count=status.get("failed_source_count"),
                         source_head_sha256=status["ledger_head_sha256"],
                         captures_are_not_strategy_forward_outcomes=True)
    return m, asof


def bist_training_only(variants):
    """Historical comparison uses *first half only* to choose a challenger.

    Second half is disclosed as a RETROSPECTIVE comparison, never untouched
    independent OOS or real fills, since these variants were already explored.
    """
    rows = []
    for v in variants.get("variants", []):
        t = safe_number(v.get("cagr_h1_pct"))
        f = safe_number(v.get("cagr_h2_pct"))
        if not v.get("name") or t is None or f is None:
            continue
        rows.append({"name": v["name"], "training_first_half_pct": t,
                     "published_second_half_pct": f})
    control = next((r for r in rows if r["name"] == "base"), None)
    if not control or len(rows) < 2:
        return {"status": "INSUFFICIENT_HISTORICAL_VARIANT_PANEL",
                "eligible_variants": len(rows)}
    # No search on holdout.
    selected = max((r for r in rows if r["name"] != "base"),
                   key=lambda r: (r["training_first_half_pct"], r["name"]))
    return {"status": "EXPLORATORY_ONLY_HISTORICAL_PIT_UNVERIFIED",
            "selection_rule": "highest_first_half_cagr_excluding_base",
            "selected": selected, "control": control,
            "second_half_excess_pct_points": round(
                 selected["published_second_half_pct"] -
                 control["published_second_half_pct"], 4),
            "candidate_count_including_control": len(rows),
            "validated_alpha": False, "ready_for_paper": False}


def f1_shadow_study(demo, shadow):
    """Require distinct sessions, matured positions and true paired evidence."""
    sessions = shadow.get("sessions", 0)
    try:
        sessions = int(sessions)
    except (TypeError, ValueError):
        sessions = 0
    c = shadow.get("control", {})
    t = shadow.get("candidate", {})
    cc, tc = len(c.get("closed_cycles", [])), len(t.get("closed_cycles", []))
    return {"status": ("WAITING_FOR_90_INDEPENDENT_SESSIONS_AND_CLOSED_TRADES"
                       if sessions < 90 or not cc or not tc
                       else "PAIRED_SHADOW_MATURED_NEEDS_OOS_COST_STRESS_REVIEW"),
            "sessions": sessions, "control_closed_cycles": cc,
            "candidate_closed_cycles": tc,
            "independent_alpha_verified": False, "production_promotion": False}


def ict_holdout(study_text):
    """Audit the PRESELECTED six rules, not hunt positive rows in the holdout."""
    counts = {"selected": 0, "selected_positive_holdout": 0,
              "selected_negative_holdout": 0, "unparsed": 0}
    for line in study_text.splitlines():
        if not line.startswith("|") or line.startswith("|---"):
            continue
        fields = [x.strip() for x in line.strip("|").split("|")]
        if len(fields) < 10 or fields[0] not in ("NQ", "SPX", "XAU", "XAG", "BTC", "ETH"):
            continue
        value = safe_number(fields[9])
        if value is None:
            counts["unparsed"] += 1
        else:
            counts["selected"] += 1
            if value > 0:
                counts["selected_positive_holdout"] += 1
            else:
                counts["selected_negative_holdout"] += 1
    return {**counts, "status": "HISTORICAL_PRESELECTED_HOLDOUT_NOT_FUTURE_PAPER",
            "selection_from_holdout_permitted": False, "validated_alpha": False}


def tier1_asof_flow_study(raw):
    """Two fixed, genuinely observed future 4h hypotheses: taker direction,
    and signed-taker direction only when the observed book agrees.

    This is hypothesis comparison, NEVER an actual entry/exit fill or an
    independent trading proof. Book/tape snapshot coverage is bounded;
    neither sample can establish CVD or market-wide order flow.
    """
    if not raw:
        return {"status": "RESEARCH30_SOURCE_UNAVAILABLE", "tested": {}}
    try:
        data = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
    except UnicodeError:
        return {"status": "RESEARCH30_SOURCE_INVALID_ENCODING", "tested": {}}
    by_asset = {}
    for asset in ("BTC", "ETH"):
        records = []
        for x in data:
            if x.get("asset") != asset or x.get("market") != "spot":
                continue
            hour = utc(x.get("ts"))
            actual_ms = safe_number(x.get("observed_at_ms"))
            price = safe_number(x.get("reference_price"))
            if hour is None or actual_ms is None or price is None or price <= 0:
                continue
            try:
                t = datetime.fromtimestamp(actual_ms / 1000, timezone.utc)
            except (OverflowError, OSError, ValueError):
                continue
            # 'ts' is an hour label. Use the later ACTUAL observation time
            # for feature eligibility so a 08:03 quote is never a signal at 08:00.
            if not hour <= t <= hour + timedelta(hours=1):
                continue
            records.append((t, price, x))
        records.sort(key=lambda x: x[0])
        # Dedup repeated source provider observations at the same hour.
        unique = {}
        for t, price, row in records:
            unique[t] = (t, price, row)
        by_asset[asset] = [unique[t] for t in sorted(unique)]
    tested = {}
    for variant in ("signed_taker_only", "signed_taker_and_book_agree"):
        totals = Counter()
        by_symbol = {}
        for asset, rows in by_asset.items():
            prior_start = None
            n = hit = always_long = 0
            pending = 0
            for i, (stamp, price, item) in enumerate(rows):
                if prior_start and stamp < prior_start + timedelta(hours=4):
                    continue
                if item.get("status") != "OK_SAMPLE":
                    continue
                im = safe_number(item.get("imbalance"))
                if im is None or im == 0:
                    continue
                if variant.endswith("book_agree"):
                    book = safe_number(item.get("book_imbalance"))
                    book_ms = safe_number(item.get("book_ts"))
                    observed_ms = safe_number(item.get("observed_at_ms"))
                    # Indicative book snapshot must precede the actual signal
                    # observation and be within five minutes; never substitute
                    # stale L1, a later book, or orderbook depth for actual fills.
                    if (book is None or book == 0 or book * im <= 0
                        or book_ms is None or observed_ms is None
                        or not 0 <= observed_ms - book_ms <= 5 * 60 * 1000):
                        continue
                future = next(((ft, fp) for ft, fp, _ in rows[i + 1:]
                               if stamp + timedelta(hours=4) <= ft
                               <= stamp + timedelta(hours=5)), None)
                if future is None:
                    pending += 1
                    continue
                change = future[1] / price - 1
                if change == 0:
                    continue
                n += 1
                hit += (im > 0) == (change > 0)
                always_long += change > 0
                prior_start = stamp
            by_symbol[asset] = {
                "nonoverlapping_matured_n": n,
                "direction_hit_rate": round(hit / n, 5) if n else None,
                "always_long_same_sample": round(always_long / n, 5) if n else None,
                "pending_no_4h_to_5h_future": pending,
            }
            totals["n"] += n
        tested[variant] = {
            "assets": by_symbol,
            "total_matured_nonoverlap": totals["n"],
            "status": ("DESCRIPTIVE_ONLY_NOT_COSTED_ALPHA" if totals["n"] >= 100
                       else "INSUFFICIENT_GENUINE_4H_HORIZONS"),
            "do_not_optimize_on_future_outcomes": True,
            "trade_authorized": False,
        }
    return {
        "status": "TIER1_PROSPECTIVE_SIGNED_FLOW_EXPLORATORY",
        "from_real_source_samples_only": True,
        "no_continuous_cvd_or_executable_fills": True,
        "tested": tested,
        "readiness_for_paper": False,
    }


def native_study(repo, contents):
    if repo in ("bist_scanner","US_SCANNER","temel_islem"):
        m,_=native_summary(repo,contents)
        return m
    j = {k: json_obj(raw) for k, raw in contents.items()}
    if repo == "temel_eaverse":
        return {"status": "NATIVE_FUSION_CATALOG_OBSERVED_RESEARCH_ONLY",
                "coverage_methods": len(j.get("coverage", {}).get("methods", [])),
                "cross_methods": len(j.get("cross", {}).get("methods", [])),
                "validated_alpha": False, "automatic_promotion": False}
    if repo == "bist_orderflow_quant":
        return bist_training_only(j.get("variants", {}))
    if repo == "us_f1_bot":
        return f1_shadow_study(j.get("demo", {}), j.get("shadow", {}))
    if repo == "islem_onerisi_alarmi":
        return ict_holdout(contents.get("strategy_book", b"").decode("utf-8", "replace"))
    if repo == "global_capital_radar":
        selected = j.get("selection", {})
        return {"status": "WAITING_FOR_INDEPENDENT_FORWARD_METHOD_SAMPLES"
                if not selected else "METHOD_OUTCOMES_REQUIRE_CAUSAL_RECHECK",
                "selected_methods": len(selected) if isinstance(selected, dict) else None,
                "validated_alpha": False}
    if repo == "early_accumulation_radar":
        s = j.get("crypto", {})
        return {"status": ("WAITING_FOR_REAL_4H_OUTCOMES" if s.get("modeled_outcomes") == 0
                           else "OUTCOMES_PRESENT_NOT_AUTOMATIC_ALPHA"),
                "v13_modeled_outcomes": s.get("modeled_outcomes"),
                "pending_horizons": s.get("pending_future_outcomes"),
                "adaptive_v18":adaptive_ear_study(j.get("adaptive",{})),
                "validated_alpha": False}
    if repo == "federal-incentive-radar":
        a, s = j.get("h083", {}), j.get("forward", {})
        return {"status": "H083_RESEARCH_NOT_TWO_COMPLETED_FORWARD_MONTHS"
                if not s.get("forward_months_closed") else "H083_FORWARD_AUDIT_REQUIRED",
                "h083_counts_as_forward_month": a.get("counts_as_forward_month"),
                "h083_months": s.get("forward_months_closed"),
                "separate_causal_event_alpha_hypotheses": 5,
                "validated_alpha": False}
    if repo == "h054_spot_bot":
        a = j.get("local_registry", {}).get("hypotheses", {})
        return {"status": "INDEPENDENT_PAPER_OBSERVATION_ONLY",
                "paper_rules": sorted(k for k, v in a.items()
                                      if v.get("verdict") == "PAPER_ACCEPT"),
                "band_challenger_research":h054_band_study(j.get("independent_band30",{})),
                "live_authorized": False}
    if repo == "eaverse":
        return {"status": "RELEASE_PAPER_SOURCE_REQUIRES_NATIVE_RESEARCH_GATES",
                "auto_promoted_from_cross_repo": False}
    if repo == "quant_superlab":
        return {"status": "OFFICIAL_ACCEPT_VERDICTS_DISTINCT_FROM_NEW_HYPOTHESES",
                "proposed_candidate_accepted": False}
    if repo == "tier1_quant_terminal":
        study = tier1_asof_flow_study(contents.get("research30", b""))
        study["historical_replay_not_forward_proof"] = True
        study["forward_strategy_validated"] = False
        return study
    raise ValueError("UNKNOWN_REPO_NATIVE_STUDY")


def snapshot(root, repo, release_file=None):
    if repo not in NATIVE_SOURCES:
        raise ValueError("UNRECOGNIZED_SOURCE_REPOSITORY")
    root = Path(root)
    contents, pins, errors, file_meta = {}, {}, {}, {}
    for alias, ref, path, required in NATIVE_SOURCES[repo]:
        try:
            data, commit = raw_source(root, ref, path, pins, release_file)
            contents[alias] = data
            file_meta[alias] = {"sha256": hashlib.sha256(data).hexdigest(),
                                "commit": commit, "bytes": len(data),
                                "reference": ref, "path": path}
        except (subprocess.CalledProcessError, OSError, ValueError,
                TimeoutError) as exc:
            errors[alias] = {"type": type(exc).__name__, "required": required}
    primary = NATIVE_SOURCES[repo][0][0]
    if primary not in contents:
        # No first-seen evidence if the critical native source is unavailable.
        status = "MISSING_REQUIRED_PRIMARY_EVIDENCE"
    else:
        status = "OBSERVED_UNPROMOTED"
    summary, source_asof = native_summary(repo, contents)
    if repo in ("bist_scanner","US_SCANNER","temel_islem") and not summary.get("source_summary_verified"):
        status="MISSING_REQUIRED_PRIMARY_EVIDENCE"
    stamp = utc(source_asof)
    captured = datetime.now(timezone.utc).isoformat()
    # Aggregate data-shape, source clocks and gaps only, never underlying
    # prices/private positions/raw market files. Keep in EACH source repo.
    detailed = trace_native_sources(contents, file_meta, errors, captured)
    return {
        "schema": SCHEMA, "repo": "evsayar33-oss/" + repo,
        "captured_utc": captured,
        "source_telemetry": detailed,
        "native_observation_utc": stamp.isoformat() if stamp else None,
        "native_observation_raw": str(source_asof) if source_asof is not None else None,
        "source_data_digest": digest({k: v["sha256"] for k, v in file_meta.items()}),
        "inputs": file_meta, "input_errors": errors, "data_status": status,
        "asof_source_not_reconstructed_from_current_prices": True,
        "native_metrics": summary, "research": native_study(repo, contents),
        "cross_repo_strategy_promoted": False, "paper_approved_by_mesh": False,
        "live_trade_authorized_by_mesh": False,
    }


def read_chain(path):
    path = Path(path)
    if not path.is_file():
        return []
    out, old_hash, last = [], "GENESIS", None
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        proof = dict(row)
        proof.pop("sha256", None)
        if (proof.get("prev_sha256") != old_hash or
            row.get("sha256") != digest(proof)):
            raise ValueError("MESH_SHA_CHAIN_TAMPERED")
        stamp = utc(row.get("captured_utc"))
        if stamp is None or (last is not None and stamp <= last):
            raise ValueError("MESH_NON_MONOTONIC_CAPTURE_CLOCK")
        out.append(row)
        last = stamp
        old_hash = row["sha256"]
    return out


def append_snapshot(path, snap):
    if snap.get("schema") != SCHEMA:
        raise ValueError("UNTRUSTED_NATIVE_SNAPSHOT")
    old = read_chain(path)
    if snap.get("data_status") != "OBSERVED_UNPROMOTED":
        return {"status": "NO_APPEND_PRIMARY_SOURCE_UNAVAILABLE",
                "recorded_snapshots": len(old)}
    same_source = bool(old and old[-1]["source_data_digest"] == snap["source_data_digest"])
    old_telemetry = old[-1].get("source_telemetry", {}) if old else {}
    new_telemetry = snap.get("source_telemetry", {})
    # On installation, record richer evidence ONCE as a same-source revision.
    # Absolutely do not count this as a fresh market observation or outcome.
    telemetry_upgrade = bool(same_source and
        new_telemetry.get("schema") == SOURCE_TRACE_SCHEMA and
        old_telemetry.get("schema") != SOURCE_TRACE_SCHEMA)
    if same_source and not telemetry_upgrade:
        return {"status": "UNCHANGED_NATIVE_DATA_NO_SYNTHETIC_NEW_OBSERVATION",
                "recorded_snapshots": len(old)}
    prev_asof = None
    for prior in reversed(old):
        if prior.get("native_observation_utc"):
            prev_asof = utc(prior["native_observation_utc"])
            break
    current_asof = utc(snap.get("native_observation_utc"))
    if prev_asof and current_asof and current_asof < prev_asof:
        raise ValueError("SOURCE_ASOF_REWIND_BLOCKED")
    snap = dict(snap)
    # Historical corrections can be recorded but never counted as new events.
    snap["source_revision_same_observation"] = bool(
        telemetry_upgrade or (prev_asof and current_asof and prev_asof == current_asof))
    snap["telemetry_only_revision"] = bool(telemetry_upgrade)
    previous_capture = utc(old[-1]["captured_utc"]) if old else None
    if previous_capture and utc(snap["captured_utc"]) <= previous_capture:
        raise ValueError("STALE_NEW_CAPTURE_CLOCK")
    snap["prev_sha256"] = old[-1]["sha256"] if old else "GENESIS"
    snap["sha256"] = digest(snap)
    dest = Path(path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("a", encoding="utf-8") as f:
        f.write(json.dumps(snap, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False) + "\n")
    return {"status": ("RECORDED_TELEMETRY_UPGRADE_NOT_NEW_MARKET_OBSERVATION"
                       if telemetry_upgrade else "APPENDED_SOURCE_OBSERVATION_OR_REVISION"),
            "recorded_snapshots": len(old) + 1, "new_sha256": snap["sha256"],
            "same_observation_revision": snap["source_revision_same_observation"]}


def run(repo, root, out, ledger, release_file=None):
    p = next((p for p in load_catalog()["projects"] if p["name"] == repo), None)
    if p is None:
        raise ValueError("REPO_NOT_IN_SOURCE_SPECIFIC_CATALOG")
    s = snapshot(root, repo, release_file)
    before = read_chain(ledger) if ledger else []
    result = append_snapshot(ledger, s) if ledger else {
        "status": "DRY_RUN_NO_APPEND", "recorded_snapshots": len(before)}
    after = read_chain(ledger) if ledger else before
    last_native_asof = utc(s.get("native_observation_utc"))
    valid_original_observations = sum(
        x.get("source_revision_same_observation") is False and
        x.get("native_observation_utc") is not None for x in after)
    from .scope import inspect
    coverage = inspect(repo, root)
    candidate_set = designs(p)
    experiments = [{
        "id": x["id"], "features": x["signal_information_groups"],
        "status": "DESIGN_ONLY_NOT_PREREGISTERED_OR_SIMULATED",
        "market_scope": p["domain"],
        "outcome_not_invented": True,
        "required": DEFAULT_REQUIRED,
        "source_observed_snapshots": valid_original_observations,
        "true_future_trades_tested": 0,
        "paper_approved": False,
        "live_approved": False,
    } for x in candidate_set]
    report = {
        "schema": RESULT_SCHEMA, "source_repository": s["repo"],
        "data_status": s["data_status"], "native_observation_utc": s["native_observation_utc"],
        "source_data_digest": s["source_data_digest"],
        "native_source_coverage": len(s["inputs"]),
        "native_source_errors": s["input_errors"],
        "source_telemetry": s["source_telemetry"],
        "source_native_metrics": s["native_metrics"],
        "native_research_analysis": s["research"],
        "research_scope": coverage,
        "research_ideas": len(experiments),
        "first_seen_observation_count": valid_original_observations,
        "append_state": result,
        "execution_policy": ("research-only; no external repo's strategy imported; "
                             "all real entries/fills, OOS and promotion are forbidden "
                             "until source-native gates independently pass"),
        "current_hypotheses_not_a_paper_or_live_acceptance": True,
        "cross_repo_auto_promotion": False,
    }
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "source_audit.json").write_text(
        json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "research_scope.json").write_text(
        json.dumps(coverage, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "source_detail.json").write_text(
        json.dumps(s["source_telemetry"], indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8")
    (out / "design_queue.json").write_text(
        json.dumps({"schema": "QS.mesh.design_queue.v1", "source": s["repo"],
                    "designs": experiments}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    md = ["# " + repo + " — repo-native data-first research",
          "", "Data state: **" + s["data_status"] + "**.",
          "Existing genuinely observed snapshots: **" +
              str(valid_original_observations) + "**.",
          "New frozen research ideas: **0** (design-only candidates: " + str(len(experiments)) + ").",
          "Native study: **" + str(s["research"].get("status", "NO_STUDY")) + "**.",
          "No validated new alpha, independent PAPER_ACCEPT or LIVE_ACCEPT issued.",
          "No source data are published to quant_superlab.",
          "Metadata-only source traces: **" +
              str(s["source_telemetry"]["source_count"]) +
              "** files, missing **" +
              str(s["source_telemetry"]["missing_source_count"]) + "**.",
          "Report dates are NOT evidence of earlier public availability.",
          "", "Collection: **" + result["status"] + "**."]
    md += ["", "## Native executable research scope (not strategy approval)",
           *[f"- {axis}: {value['status']} — {', '.join(value['paths']) or 'no native implementation registered'}"
             for axis, value in coverage["axes"].items()],
           "", "Code presence never means a completed or validated trial."]
    if s["input_errors"]:
        md += ["", "Missing sources: " + ", ".join(
            k + "=" + x["type"] for k, x in sorted(s["input_errors"].items()))]
    (out / "report.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    return report


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--repo", required=True)
    a.add_argument("--root", default=".")
    a.add_argument("--out", default="out/native_mesh")
    a.add_argument("--ledger")
    a.add_argument("--release-panel")
    args = a.parse_args()
    report = run(args.repo, args.root, args.out, args.ledger, args.release_panel)
    print("MESH", args.repo, report["data_status"],
          report["native_research_analysis"]["status"],
          report["append_state"]["status"],
          "ideas", report["research_ideas"])


if __name__ == "__main__":
    main()
