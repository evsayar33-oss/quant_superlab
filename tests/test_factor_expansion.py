import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
import pandas as pd

from lab import factor_expansion as f
from lab.engine import Costs
from lab.panel import Panel


def panel(n, *, revision=False):
    ix = pd.date_range("2026-01-01", periods=n, freq="4h")
    close = 100 + 10*np.sin(np.arange(n)*0.18) + np.arange(n)*0.02
    if revision:
        close[10] += 0.1
    b = pd.DataFrame(dict(Open=close, High=close+1, Low=close-1, Close=close,
                          Volume=100+np.arange(n)*5), index=ix)
    p = Panel.from_ohlcv({"X": b})
    p.market,p.freq = "crypto","4h"
    return p


class FactorExpansion(unittest.TestCase):
    def test_numeric_factor_is_a_real_gate_and_causal(self):
        p = panel(110)
        v = f.variants()[0]
        self.assertIn("control", {x["factor"] for x in f.variants()})
        self.assertEqual(len(f.variants()),16)
        variants = [dict(v,factor=x) for x in f.FACTORS]
        signals = [f.signals(p,x).entry_long for x in variants]
        self.assertGreater(int(signals[0].sum().iloc[0]), 0)
        self.assertTrue(any(not x.equals(signals[0]) for x in signals[1:]))
        for x,s in zip(variants,signals):
            pd.testing.assert_frame_equal(s.iloc[:80],f.signals(panel(80),x).entry_long)

    def test_noncontrol_variant_is_compared_on_exact_same_window_and_costs(self):
        p = panel(120)
        out = f.paired(p, dict(f.variants()[0], factor="volume_pct20"), Costs())
        ctrl = f.measured(p, f.variants()[0], Costs())
        self.assertEqual(out["control_same_window"], ctrl)
        self.assertEqual(out["base"]["bars"], ctrl["base"]["bars"])
        value, base = out["base"].get("net_return"), ctrl["base"].get("net_return")
        self.assertEqual(out["base"]["delta_vs_control_net_return"],
                         value-base if value is not None and base is not None else None)

    def test_short_history_registers_then_measures_exact_forward_or_holds_revisions(self):
        p=panel(50)
        now=p.index[-1]+pd.Timedelta(hours=4)
        for revised in (False,True):
            with TemporaryDirectory() as d:
                out=f.cycle(p,Costs(),["X"],d,"4h",now=now,max_work=2)
                self.assertEqual(out["new_started"],2)
                q=panel(70,revision=revised)
                out2=f.cycle(q,Costs(),["X"],d,"4h",now=q.index[-1]+pd.Timedelta(hours=4),max_work=2)
                s=json.loads(next(Path(d).rglob("state.json")).read_text())
                r=s["cells"]["0"]
                self.assertEqual(r["retrospective"]["base"]["status"],"HISTORY_TOO_SHORT_FORWARD_REGISTERED")
                if revised:
                    self.assertEqual(out2["forward_completed"],0)
                    self.assertEqual(r["forward_status"],"SOURCE_PREFIX_REVISED")
                else:
                    self.assertEqual(out2["forward_completed"],1)
                    self.assertEqual(r["forward"]["base"]["bars"],12)
                    self.assertFalse(out2["live_allowed"])

    def test_recover_source_and_evaluate_history_without_false_completed_count(self):
        p=panel(120)
        now=p.index[-1]+pd.Timedelta(hours=4)
        with TemporaryDirectory() as d:
            out=f.cycle(None,Costs(),["X"],d,"4h",now=now,max_work=2)
            self.assertEqual(out["planned"],16)
            self.assertEqual(out["registered"],0)
            self.assertEqual(out["source_status"],{"X":"WAITING_SOURCE"})
            out=f.cycle(p,Costs(),["X"],d,"4h",now=now,max_work=2)
            self.assertEqual(out["historical_with_exposure"],2)
            self.assertEqual(out["forward_completed"],0)
            self.assertEqual(out["registered"],2)
            self.assertFalse(out["paper_approved"])
