import unittest
from research.portfolio_qualification import robustness as r

class BootstrapTests(unittest.TestCase):
    def test_joint_blocks_deterministic_and_never_promote(self):
        values=[[.01 if i%3 else -.02,.02 if i%3 else -.04] for i in range(36)]
        a=r.review(values,0,"a"*64,32)
        self.assertEqual(a,r.review(values,0,"a"*64,32))
        self.assertEqual(len(a["blocks"]),3)
        for record in a["blocks"]:
            self.assertTrue(0<record["cohort_max_mean_null_p"]<=1)
        self.assertFalse(a["paper_approved"])
    def test_ruin_not_hidden(self):
        a=r.review([[-1.,0.]]*30,0,"b"*64,8)
        self.assertEqual(a["blocks"][0]["simulated_ruin_fraction"],1)
        self.assertEqual(a["blocks"][0]["drawdown_percentiles"]["50"],1)
        self.assertEqual(r.review([[0.,0.]],0,"c"*64)["status"],"insufficient_validation_windows")
