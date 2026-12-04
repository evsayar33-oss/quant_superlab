import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import pandas as pd

from lab import research_cycle as c, full_grid as g, factor_expansion as f, native_challenger_grid as n
from lab.engine import Costs
from test_factor_expansion import panel

NOW = pd.Timestamp("2026-12-04T12:00:00Z")
SCOPES = ["1d/both", "1d/long", "1d/short", "4h/both", "4h/long", "4h/short"]
RESOURCE = {"disk_free_bytes": 10*c.GIB, "memory_available_bytes": 4*c.GIB}

def health(**changes):
    result = {"observed_at": NOW.isoformat(), "errors": [], "archive_pending": 0,
              "metrics": {"repository_bytes": 55*c.MIB, "cache_bytes": 4*c.GIB, "artifact_bytes": 65*c.MIB}}
    return {**result, **changes}

def base():
    return {"universe": "test", "timeframes": ["4h", "1d"], "sides": ["both", "long", "short"],
            "exit_id": 0, "screen": {"rules": ["rsi_reversal"]},
            "stage2": {"filters": ["none"], "exits": [0], "sizes": [0], "combos": {"within": [0]}}}

class ResearchCycle(unittest.TestCase):
    def test_bounded_extra_budget_targets_only_coverage_not_returns(self):
        audit = {"scopes": [{"scope": s, "verification": "COMPLETE_ACTIVE_CATALOG",
                              "verified_distinct": 570 if s.startswith("1d") else 70,
                              "profit": 999 if s.startswith("1d") else -999} for s in SCOPES]}
        a = c.plan(SCOPES, audit, health(), RESOURCE, NOW)
        self.assertEqual(a["mode"], "HEADROOM_EXPANDED")
        self.assertEqual(sum(a["grid_seconds"].values()), 720)
        self.assertLess(a["grid_seconds"]["1d/both"], a["grid_seconds"]["4h/both"])
        self.assertTrue(all(60 <= x <= 180 for x in a["grid_seconds"].values()))
        self.assertEqual(a, c.plan(SCOPES, {"scopes": [{**r, "profit": -r["profit"]} for r in audit["scopes"]]},
                                   health(), RESOURCE, NOW))

    def test_missing_stale_incomplete_or_pressure_keeps_baseline(self):
        for report, resources in [(None, RESOURCE), (health(archive_pending=1), RESOURCE),
            (health(errors=["unknown"]), RESOURCE), (health(observed_at="2026-11-25"), RESOURCE),
            (health(), {"disk_free_bytes": 5*c.GIB, "memory_available_bytes": 4*c.GIB}),
            (health(), {"disk_free_bytes": 10*c.GIB, "memory_available_bytes": None})]:
            with self.subTest(report=report, resources=resources):
                a = c.plan(SCOPES, None, report, resources, NOW)
                self.assertEqual(a["mode"], "BASELINE")
                self.assertEqual(set(a["grid_seconds"].values()), {60})
                self.assertEqual(a["challenger_max_trials"], 24)
        self.assertTrue(c.critical_pressure({"disk_free_bytes": c.MIB, "memory_available_bytes": 4*c.GIB}))

    def test_shared_panel_and_snapshot_all_engines_even_on_partial_error(self):
        calls = []; ps = {"4h": object(), "1d": object()}
        def load(cfg, synthetic):
            tf = cfg["timeframe"]; calls.append(("load", tf)); return ps[tf], Costs()
        def grid(p, costs, cfg, assets, root, *, now, seconds):
            self.assertIs(p, ps[cfg["timeframe"]]); self.assertEqual(now, NOW)
            calls.append(("grid", cfg["timeframe"], cfg["side"]))
            if cfg["side"] == "short" and cfg["timeframe"] == "4h":
                raise ValueError("isolated engine error")
            return {"catalog_id": "x", "distinct_rank_positions_visited": 2, "new_receipts": 2}
        def factor(p, costs, assets, root, tf, *, now, seconds, max_work):
            self.assertIs(p, ps[tf]); self.assertEqual(now, NOW); calls.append(("factor", tf)); return {"new_started": 1}
        def challenger(p, costs, assets, root, tf, now, *, seconds, max_trials, receipt_root):
            self.assertIs(p, ps[tf]); self.assertEqual(now, NOW); calls.append(("challenger", tf)); return {"new_receipts": 1}
        with TemporaryDirectory() as d, patch.object(g, "run_slice", grid), patch.object(f, "cycle", factor), patch.object(n, "cycle", challenger):
            root=Path(d)/"grid"
            r = c.run_cycle(base(), ["X"], Costs(), root, Path(d)/"state", Path(d)/"receipts",
                            health(), load, now=NOW, measure=lambda _: RESOURCE)
            self.assertEqual([x for x in calls if x[0]=="load"], [("load", "4h"), ("load", "1d")])
            self.assertEqual(sum(x[0]=="grid" for x in calls),6)
            self.assertEqual(sum(x[0]=="factor" for x in calls),2)
            self.assertEqual(sum(x[0]=="challenger" for x in calls),2)
            self.assertEqual(len(r["errors"]),1)
            self.assertFalse(r["live_allowed"])
            self.assertEqual(json.loads((root/"research-cycle-latest.json").read_text())["errors"],r["errors"])

    def test_existing_catalog_and_challenger_resume_without_reinitialization(self):
        p = panel(120); now = p.index[-1] + pd.Timedelta(hours=4)
        b = {**base(), "timeframes": ["4h"], "sides": ["long"]}
        cfg = {**c.config_for(b,"4h"), "side":"long"}
        real_g, real_f, real_n = g.run_slice, f.cycle, n.cycle
        with TemporaryDirectory() as d:
            root=Path(d)/"grid"; state=Path(d)/"challenger"; receipts=Path(d)/"receipts"
            first=real_g(p,Costs(),cfg,["X"],root,now=now,seconds=30,max_trials=1)
            native=real_n(p,Costs(),["X"],state,"4h",now,max_trials=1,receipt_root=receipts)
            # One millisecond later on the same observed native prefix.
            next_now=now+pd.Timedelta(milliseconds=1)
            with patch.object(g,"run_slice",lambda *a,**kw:real_g(*a,**kw,max_trials=1)), \
                 patch.object(f,"cycle",lambda *a,**kw:real_f(*a,**{**kw,"max_work":2})), \
                 patch.object(n,"cycle",lambda *a,**kw:real_n(*a,**{**kw,"max_trials":1})):
                r=c.run_cycle(b,["X"],Costs(),root,state,receipts,None,lambda *_:(p,Costs()),
                              now=next_now,measure=lambda _:RESOURCE)
            self.assertEqual(r["errors"],[])
            result=r["scopes"]["4h/long"]
            self.assertEqual(result["catalog_id"], first["catalog_id"])
            self.assertEqual(result["new_distinct"],1)
            self.assertEqual(r["challenger"]["4h"]["catalog_id"],native["catalog_id"])
            self.assertEqual(r["challenger"]["4h"]["visited"],native["visited"]+1)
            self.assertFalse(result["live_allowed"])
            self.assertEqual(len(list(root.rglob("receipts-*.jsonl"))),2)

if __name__=="__main__":unittest.main()
