import unittest
import tempfile
import pandas as pd
from lab import native_challenger_grid as g
from lab.engine import Costs
from test_factor_expansion import panel

class NativeChallenger(unittest.TestCase):
    def test_exact_finite_catalog(self):
        self.assertEqual(len({g.unrank(i) for i in range(g.COUNT)}),g.COUNT)
        self.assertEqual({g.unrank(i)[4] for i in range(g.COUNT)},set(g.DIRECTIONS))
    def test_causal_signals(self):
        for factor in g.NUMERIC:
            v=("ema_9_21",20,(factor,),.5,"both",0)
            a=g.signals(panel(120),v);b=g.signals(panel(90),v)
            pd.testing.assert_frame_equal(a.entry_long.iloc[:90],b.entry_long)
            pd.testing.assert_frame_equal(a.entry_short.iloc[:90],b.entry_short)
    def test_missing_data_does_not_visit_and_actual_receipts(self):
        with tempfile.TemporaryDirectory() as d:
            p=panel(120);now=p.index[-1]+pd.Timedelta(hours=4)
            r=g.cycle(None, Costs(),["X"],d,"4h",now,max_trials=2)
            self.assertEqual(r["visited"],0)
            r=g.cycle(p, Costs(),["X","MISSING"],d,"4h",now,max_trials=2)
            self.assertEqual(r["visited"],2)
            self.assertFalse(r["live_allowed"])
