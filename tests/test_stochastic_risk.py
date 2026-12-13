import unittest
import json
import numpy as np
from lab import stochastic_risk as s

class StochasticRiskTests(unittest.TestCase):
    def test_seeded_finite_and_tail_models(self):
        r=np.random.default_rng(42).normal(.0002,.01,500)
        r[::50]=-.12
        a=s.diagnose(r,bars_per_year=252,paths=256,horizon=21)
        self.assertEqual(a,s.diagnose(r,bars_per_year=252,paths=256,horizon=21))
        self.assertEqual(a["status"],"DIAGNOSTIC_ONLY")
        self.assertFalse(a["gate_effect"])
        self.assertFalse(a["trade_authorized"])
        self.assertIn("terminal_p05",a["models"]["merton_style_jump_proxy"])
        for m in a["models"].values():
            self.assertTrue(0<=m["loss_probability"]<=1)
            self.assertTrue(0<=m["drawdown_p95_loss"]<=1)
        json.dumps(a,allow_nan=False)
    def test_missing_and_no_jumps(self):
        self.assertEqual(s.diagnose([0]*20,bars_per_year=252)["status"],"INSUFFICIENT_OBSERVATIONS")
        self.assertEqual(s.diagnose([0]*100,bars_per_year=252)["status"],"DEGENERATE_VARIANCE")
        self.assertEqual(s.diagnose([0]*99+[-1],bars_per_year=252)["status"],"INVALID_OR_TOTAL_LOSS_PATH")
        self.assertEqual(s.diagnose([0]*99+[float("nan")],bars_per_year=252)["status"],"INVALID_OR_TOTAL_LOSS_PATH")
        a=s.diagnose([-.01,.01]*60,bars_per_year=252,paths=64,horizon=5)
        self.assertEqual(a["models"]["merton_style_jump_proxy"]["status"],"INSUFFICIENT_TAIL_OBSERVATIONS")
    def test_ou_rejects_non_mean_reversion(self):
        self.assertEqual(s.fit_ou(np.arange(100.))["status"],"NO_MEAN_REVERTING_OU_FIT")
        rng=np.random.default_rng(31);x=[0.]
        for _ in range(500):x.append(.7*x[-1]+rng.normal())
        result=s.fit_ou(x)
        self.assertEqual(result["status"],"DESCRIPTIVE_FIT_ONLY")
        self.assertGreater(result["half_life_bars"],0)
        self.assertTrue(result["stationarity_not_proven"])
    def test_budget(self):
        with self.assertRaises(ValueError):s.diagnose([.01]*100,bars_per_year=252,paths=10000)
if __name__=="__main__":unittest.main()
