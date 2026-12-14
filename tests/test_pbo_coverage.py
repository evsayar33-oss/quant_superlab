"""PBO partition accounting is transparent without changing trading gates."""
import unittest
import numpy as np
import pandas as pd

from lab import metrics


class PboCoverageTests(unittest.TestCase):
    def test_16_block_subsampling_matches_implementation(self):
        x = np.random.default_rng(42).normal(0, 0.01, (400, 3))
        data = pd.DataFrame(x, columns=["a", "b", "c"])
        out = metrics.pbo_coverage(data)
        self.assertEqual(out["partitions_possible"], 12870)
        self.assertEqual(out["partition_stride"], 7)
        self.assertEqual(out["partitions_evaluated"], 1839)
        self.assertEqual(out["status"], "ESTIMATED")
        self.assertFalse(out["independent_forward_evidence"])
        self.assertFalse(out["partition_level_confidence_interval_available"])
        self.assertIsNotNone(metrics.pbo(data))

    def test_insufficient_samples_not_confused_with_zero_pbo(self):
        out = metrics.pbo_coverage(pd.DataFrame({"a": [0.1] * 10, "b": [-0.1] * 10}))
        self.assertEqual(out["status"], "INSUFFICIENT_OBSERVATIONS_OR_VARIANTS")
        self.assertEqual(out["partitions_evaluated"], 0)

    def test_missing_cells_are_explicitly_reported(self):
        rng = np.random.default_rng(1)
        x = pd.DataFrame(rng.normal(size=(400, 2)), columns=["a", "b"])
        x.loc[0, "a"] = np.nan
        x.loc[1, "b"] = np.nan
        self.assertEqual(metrics.pbo_coverage(x)["partial_missing_cells_zero_filled"], 2)

    def test_invalid_partition_structure_rejected(self):
        with self.assertRaises(ValueError):
            metrics.pbo_coverage(pd.DataFrame({"a": [0.1]}), S=15)


class OfficialSignificanceTests(unittest.TestCase):
    def test_candidate_or_benchmark_gap_is_not_zero_return(self):
        from lab import validation
        idx = pd.date_range("2020-01-01", periods=400)
        rng = np.random.default_rng(42)
        a = pd.Series(rng.normal(0.001, 0.01, 400), index=idx)
        b = a.copy()
        b.iloc[100] = np.nan
        runs = {"a": (a, a*0, None), "b": (b, a*0, None)}
        report = validation.selection_significance(runs, idx, a*0, warm=20, n_trials=2, oos=a)
        self.assertEqual(report["selection_significance_audit"]["missing_or_nonfinite_candidate_cells"], 1)
        self.assertEqual(report["selection_significance_audit"]["missing_cells_zero_filled"], 0)
        self.assertIsNone(report["pbo"])
        self.assertIsNone(report["reality_check_p"])
        self.assertEqual(report["dsr"], 0)
        runs["b"] = (a, a*0, None)
        bench = a*0
        bench.iloc[120] = np.nan
        report = validation.selection_significance(runs, idx, bench, warm=20, n_trials=2, oos=a)
        self.assertEqual(report["selection_significance_audit"]["missing_or_nonfinite_benchmark_cells"], 1)
        self.assertIsNone(report["reality_check_p"])

    def test_observed_flat_return_is_valid_and_all_attempts_are_counted(self):
        from lab import validation
        idx = pd.date_range("2020-01-01", periods=400)
        a = pd.Series(np.random.default_rng(5).normal(.001, .01, 400), index=idx)
        runs = {"a": (a, a*0, None), "flat": (a*0, a*0, None)}
        report = validation.selection_significance(runs, idx, a*0, warm=20, n_trials=3, oos=a)
        audit = report["selection_significance_audit"]
        self.assertEqual(audit["status"], "OBSERVED_COMPLETE")
        self.assertEqual(audit["registered_trials"], 3)
        self.assertEqual(audit["observed_variants"], 2)
        self.assertFalse(audit["independent_prospective_evidence"])
        self.assertIsNone(report["pbo"])  # one non-flat candidate is not enough

    def test_finite_bootstrap_never_claims_zero_p_value(self):
        x = pd.DataFrame({"strong": np.full(120, 0.01)})
        self.assertAlmostEqual(metrics.reality_check(x, n=99), 0.01)


if __name__ == "__main__":
    unittest.main()


class InitialCapitalRiskTests(unittest.TestCase):
    def test_initial_loss_and_recovery(self):
        r = pd.Series([-.1, -.1, .3])
        self.assertAlmostEqual(metrics.max_drawdown(r), -.19)
        self.assertEqual(metrics.dd_duration_max(r), 2)
        self.assertAlmostEqual(metrics.drawdown(r).iloc[0], -.1)
        self.assertAlmostEqual(metrics.drawdown(r).iloc[-1], 0.)
