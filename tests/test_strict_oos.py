"""Independent regression checks for train-only stage pools and OOS trade provenance."""
from __future__ import annotations

import unittest
from unittest.mock import patch
import numpy as np
import pandas as pd

from lab import candidates as CD, robustness as rb, strict_oos, validation
from lab.engine import Costs
from lab.panel import Panel


class FakeRule(CD.RuleCandidate):
    def __init__(self):
        self.staged = True
        self.stage2_top = 1

    def variants(self, stage=1, seeds=None):
        if stage == 2:
            return [CD.Variant(s.key + "_exit2", {"_exit": 1}) for s in (seeds or [])]
        return []

    def overlay_variants(self, seeds):
        return []

    def run(self, panel, v, costs):
        from lab.engine import Result
        # Deliberately separate mocked return cache from model position
        # accounting to test the transition debit rather than a strategy.
        idx = panel.index
        direction = 1.0 if v.key.startswith("A") else 0.0
        weight = pd.DataFrame(direction, index=idx, columns=panel.columns)
        zero = pd.Series(0.0, index=idx)
        return Result(zero, zero, weight, zero, meta={"trades": pd.DataFrame()})


def series(data, index):
    return pd.Series(data, index=index, dtype=float)


def make_case(add_trades=False):
    idx = pd.bdate_range("2023-01-01", periods=27)
    p = Panel.from_close(
        pd.DataFrame({"C": np.linspace(100, 120, len(idx))}, index=idx),
        seed=1,
    )
    # First fold trains on first ten rows. A is strongest only in that
    # period, B wins on the complete observed series after the cutoff.
    rng = np.random.default_rng(11)
    a = np.r_[rng.normal(.02, .005, 10), rng.normal(-.002, .005, 17)]
    z = np.r_[rng.normal(-.02, .005, 10), rng.normal(.03, .005, 17)]
    x = np.r_[rng.normal(.03, .005, 10), rng.normal(-.02, .005, 17)]
    y = np.r_[rng.normal(-.02, .005, 10), rng.normal(.30, .005, 17)]
    def row(ret):
        trades = pd.DataFrame()
        if add_trades:
            trades = pd.DataFrame([
                {"entry": idx[9], "exit": idx[10], "ret": .10},
                {"entry": idx[11], "exit": idx[12], "ret": .02},
            ])
        return series(ret,idx), series(np.zeros(len(idx)),idx), trades
    records = {"A":row(a), "B":row(z), "A_exit2":row(x), "B_exit2":row(y)}
    start = [CD.Variant("A",{}), CD.Variant("B",{})]
    def mock_run(cand,panel,variants,costs):
        return {v.key: records[v.key] for v in variants}, {}
    return idx,p,start,records,mock_run


class StrictWalkForwardTests(unittest.TestCase):
    def test_later_winner_cannot_generate_earlier_fold_seed(self):
        idx,p,first,data,mock_run = make_case()
        with patch.object(CD, "run_all", side_effect=mock_run):
            out = strict_oos.nested_walk_forward(
                FakeRule(),p,Costs(),first, {k:data[k] for k in ("A","B")},
                train_years=1.0,test_months=6,warm=0,ppy=10)
        self.assertGreater(len(out["folds"]),0)
        self.assertEqual(out["folds"][0]["variant"],"A_exit2")
        self.assertTrue(out["folds"][0]["train_only_seed_selection"])
        self.assertEqual(out["folds"][0]["test_start"],str(idx[10]))
        self.assertNotIn("B_exit2",out["folds"][0]["variant"])
        self.assertIn("A_exit2",out["cache"])
        self.assertTrue(out["complete"])
        self.assertTrue(out["gross_weights"].index.equals(out["oos"].index))
        self.assertEqual(out["gross_weights"].iloc[0], 1.0)
        self.assertTrue(out["gross_weights"].isin([0.0, 1.0]).all())

    def test_count_ledger_only_for_selected_fold_closed_trades(self):
        _,p,first,data,mock_run = make_case(add_trades=True)
        with patch.object(CD, "run_all", side_effect=mock_run):
            out = strict_oos.nested_walk_forward(
                FakeRule(),p,Costs(),first,{k:data[k] for k in ("A","B")},
                train_years=1,test_months=6,warm=0,ppy=10)
        self.assertEqual(len(out["trades"]),1)
        self.assertEqual(out["cross_boundary_trades"],1)
        self.assertTrue(out["fold_execution_verified"])
        self.assertEqual(out["cross_boundary_trades"], 1)
        # An inherited trade is not itself a reason to reject the policy
        # when actual model-transition turnover was charged.

    def test_contiguous_same_model_trade_crosses_reporting_fold_without_rejection(self):
        idx, p, first, cache, _ = make_case()
        seq = np.linspace(.01, .02, len(idx))
        noisy = seq + .006 * np.sin(np.arange(len(idx)))
        stable = .022 + .0003 * np.sin(np.arange(len(idx)))
        def make_row(values, trades=None):
            return (pd.Series(values, index=idx),
                    pd.Series(0.0, index=idx),
                    pd.DataFrame(trades or []))
        trade = {"entry": idx[14], "exit": idx[16], "ret": .08}
        records = {
            "A": make_row(noisy),
            "B": make_row(-noisy),
            "A_exit2": make_row(stable, [trade]),
            "B_exit2": make_row(-stable),
        }
        def fake_run(c, panel, variants, costs):
            return {v.key: records[v.key] for v in variants}, {}
        with patch.object(CD, "run_all", side_effect=fake_run):
            out = strict_oos.nested_walk_forward(
                FakeRule(), p, Costs(.001, .0005), first,
                {k: records[k] for k in ("A", "B")},
                train_years=1, test_months=6, warm=0, ppy=10)
        self.assertGreaterEqual(len(out["folds"]), 2)
        self.assertTrue(all(row["variant"] == "A_exit2" for row in out["folds"]))
        self.assertEqual(len(out["trades"]), 1)
        self.assertEqual(out["cross_boundary_trades"], 0)
        self.assertTrue(out["fold_execution_verified"])
        self.assertEqual(out["folds"][1]["completed_fold_trades"], 1)

    def test_actual_turnover_is_charged_at_strategy_handoff(self):
        _, p, first, data, mock_run = make_case()
        with patch.object(CD, "run_all", side_effect=mock_run):
            out = strict_oos.nested_walk_forward(
                FakeRule(), p, Costs(commission=.002, slippage=0),
                first, {k:data[k] for k in ("A", "B")},
                train_years=1, test_months=6, warm=0, ppy=10)
        self.assertTrue(out["fold_execution_verified"])
        self.assertGreater(out["first_bar_model_transition_turnover"], 0)
        self.assertGreater(out["net_model_transition_cost_adjustment"], 0)
        self.assertGreater(out["variant_switches_cost_modelled"], 0)
        first_test_day = out["folds"][0]["test_start"]
        # The initial allocation from flat must pay a realistic turnover
        # fee, even if the cached all-history version already held it.
        self.assertLess(out["oos"].loc[pd.Timestamp(first_test_day)],
                        data["A_exit2"][0].loc[pd.Timestamp(first_test_day)])
        self.assertTrue(out["folds"][0]["switch_turnover_reconciled_to_prior_fold"])

    def test_same_bar_turnover_is_not_erased_by_flat_close(self):
        class FlatChurn(FakeRule):
            def run(self, panel, v, costs):
                from lab.engine import Result
                z = pd.Series(0.0, index=panel.index)
                w = pd.DataFrame(0.0, index=panel.index, columns=panel.columns)
                return Result(z, z, w, z, meta={"trades": pd.DataFrame()})
        idx,p,first,entries,_ = make_case()
        initial = {}
        for k in ("A","B"):
            r,t,trade = entries[k]
            # Simulated round-trip turnover with no closing position.
            initial[k] = (r, pd.Series(1., index=idx), trade)
        def gen(cand, panel, variants, costs):
            return {v.key: (entries[v.key][0],
                            pd.Series(1.,index=idx),entries[v.key][2])
                    for v in variants}, {}
        with patch.object(CD, "run_all", side_effect=gen):
            out = strict_oos.nested_walk_forward(
                FlatChurn(),p,Costs(.002,0),first,initial,
                train_years=1,test_months=6,warm=0,ppy=10)
        day = pd.Timestamp(out["folds"][0]["test_start"])
        self.assertAlmostEqual(out["turnover"].loc[day],1.0)
        self.assertAlmostEqual(out["oos"].loc[day],
                               entries["A_exit2"][0].loc[day],places=8)

    def test_no_data_for_outer_fold_is_inconclusive_not_pipeline_failure(self):
        idx, p, first, cache, _ = make_case()
        out = strict_oos.nested_walk_forward(
            FakeRule(), p, Costs(), first,
            {k: cache[k] for k in ("A", "B")},
            train_years=3, test_months=6, warm=0, ppy=10)
        self.assertEqual(out["folds"], [])
        self.assertFalse(out["complete"])
        self.assertEqual(out["missing_test_bars"], 0)
        # Even an otherwise positive-looking set of metrics cannot turn
        # an empty OOS evaluation into ACCEPT or a strategy-failure claim.
        report = {
            "oos":{"years":4, "max_dd":-.1},
            "gate_sharpe":1.2,"gate_sharpe_basis":"raw",
            "dsr":.97,"n_trials":1,
            "bootstrap":{"p_sharpe_pos":.99},
            "yearly_sharpe":{"2022":1,"2023":1,"2024":1,"2025":1},
            "stress_2x_cost":{"sharpe":1.2},"benchmark":{"sharpe":0},
            "pbo":None,"reality_check_p":None,
            "kind":"strategy","oos_selection_provenance":{
                "train_only_seeds":True,"independent_fold_count":0,
                "fold_transition_accounting_complete":False,
                "test_return_gaps":0,
            },
        }
        verdict, reasons = validation.verdict(report)
        self.assertEqual(verdict,"WATCH")
        self.assertIn("INSUFFICIENT_OOS_HISTORY_NO_FOLDS", reasons)

    def test_all_missing_folds_fail_closed(self):
        _,p,first,data,_ = make_case()
        with patch.object(CD,"run_all",return_value=({},{"A_exit2":"failed"})):
            bad=dict(data)
            bad["A"]=(pd.Series(np.nan,index=p.index),bad["A"][1],bad["A"][2])
            with self.assertRaisesRegex(ValueError,"NO_TRAIN_QUALIFIED_VARIANT"):
                strict_oos.nested_walk_forward(
                    FakeRule(),p,Costs(),first,{"A":bad["A"],"B":bad["A"]},
                    train_years=1,test_months=6,warm=0,ppy=10)

    def test_verdict_never_accepts_unverified_folds_or_missing_pbo(self):
        base = {
            "oos":{"years":4.0,"max_dd":-.10},
            "gate_sharpe":1.2,"gate_sharpe_basis":"USD",
            "dsr":.97,"n_trials":2,
            "oos_usd":None,"bootstrap":{"p_sharpe_pos":.99},
            "yearly_sharpe":{"2020":1,"2021":1,"2022":1,"2023":1},
            "stress_2x_cost":{"sharpe":1},"benchmark":{"sharpe":0},
            "pbo":None,"reality_check_p":None,"kind":"strategy",
            "robustness_studies_requested":True,
            "oos_selection_provenance":{
                "train_only_seeds":True, "independent_fold_count":4,
                "fold_transition_accounting_complete":False,"test_return_gaps":0,
            }
        }
        verdict,reasons=validation.verdict(base)
        self.assertNotEqual(verdict,"ACCEPT")
        self.assertTrue(any("handoff transaction cost" in r for r in reasons))
        self.assertTrue(any("PBO" in r for r in reasons))
        # Even after a replay, missing significance cannot pass.
        base["oos_selection_provenance"]["fold_transition_accounting_complete"]=True
        self.assertNotEqual(validation.verdict(base)[0],"ACCEPT")

    def test_monte_carlo_separates_new_path_risk_from_permutation(self):
        from lab import robustness as rb
        values = np.random.default_rng(19).normal(.0005, .011, 140)
        block = validation.block_bootstrap(pd.Series(values), n=200, block=5, seed=99)
        self.assertEqual(block["method"], "CIRCULAR_STATIONARY_RETURN_BLOCK_BOOTSTRAP")
        self.assertEqual(block["simulated_paths"], 200)
        self.assertGreater(block["cagr_p05"], -1.01)
        self.assertLess(block["cagr_p05"], 1.0)
        self.assertLess(block["maxdd_p05"], 0.0)
        ledger = pd.DataFrame({"ret": [.04,-.03,.02,-.01,.03,-.02,.04,-.01,.02,-.03],
                               "weight": [1.] * 10})
        shuffle = rb.mc_trade_shuffle(ledger, n=200, seed=99)
        self.assertEqual(shuffle["method"],"TRADE_ORDER_PERMUTATION_DRAWDOWN_ONLY")
        self.assertTrue(shuffle["terminal_wealth_order_invariant"])
        self.assertAlmostEqual(shuffle["final_p05"],shuffle["final_median"],places=3)

    def test_regime_block_path_stress_is_reproducible_and_path_dependent(self):
        index = pd.date_range("2020-01-01", periods=180, freq="D")
        returns = pd.Series(np.r_[np.full(60, .004), np.full(60, -.006),
                                  np.full(60, .005)], index=index)
        turnover = pd.Series(.5, index=index)
        a = rb.regime_block_path_stress(returns, turnover, n=120, mean_block=8, seed=9)
        b = rb.regime_block_path_stress(returns, turnover, n=120, mean_block=8, seed=9)
        self.assertEqual(a, b)
        self.assertEqual(a["method"], "STATIONARY_CIRCULAR_BLOCK_WITH_COST_AND_LATENCY_STRESS")
        self.assertLessEqual(a["maxdd_p05"], 0)
        self.assertTrue(a["diagnostic_only"])

    def test_rule_needs_genuine_fold_trades_and_robustness(self):
        base = {
            "oos":{"years":4.0,"max_dd":-.10},
            "gate_sharpe":1.2,"gate_sharpe_basis":"USD",
            "dsr":.97,"n_trials":1,"oos_usd":None,
            "bootstrap":{"p_sharpe_pos":.99},
            "yearly_sharpe":{"2020":1,"2021":1,"2022":1,"2023":1},
            "stress_2x_cost":{"sharpe":1},"benchmark":{"sharpe":0},
            "pbo":None,"reality_check_p":None,"kind":"rule",
            "trade_stats":{"n_trades":0},"robustness":{},
            "robustness_studies_requested":False,
            "oos_selection_provenance":{
                "train_only_seeds":True,"independent_fold_count":4,
                "fold_transition_accounting_complete":True,"test_return_gaps":0,
            }
        }
        verdict,reasons=validation.verdict(base)
        self.assertNotEqual(verdict,"ACCEPT")
        self.assertTrue(any("genuine fold-closed OOS trades" in r for r in reasons))
        base["trade_stats"] = {"n_trades": 40}
        # Not running an optional full-history final-model diagnostic must
        # not falsely disqualify a thoroughly evaluated OOS policy.
        self.assertEqual(validation.verdict(base)[0], "ACCEPT")


if __name__=="__main__":
    unittest.main()

def test_chronological_fragility_detects_concentrated_gain():
    from lab.robustness import chronological_fragility
    r=pd.Series([.01]*20+[-.001]*60,index=pd.date_range("2020-01-01",periods=80))
    out=chronological_fragility(r)
    assert len(out["blocks"])==4
    assert out["positive_remaining"]==3
    assert out["worst_remaining_return"]<0
    assert out["not_new_oos_or_promotion"]
    r.iloc[25]=float("nan")
    assert chronological_fragility(r)=={}


def test_base_cost_research_is_separate_from_machine_verdict():
    r = {
        "oos":{"years":4,"max_dd":-.1,"sharpe":1.2},
        "gate_sharpe":1.2,"gate_sharpe_basis":"raw","dsr":.99,"n_trials":1,
        "bootstrap":{"p_sharpe_pos":.99},"yearly_sharpe":{"2023":1,"2024":1},
        "stress_2x_cost":{"sharpe":.8},"benchmark":{"sharpe":1.0},
        "pbo":None,"kind":"strategy","oos_selection_provenance":{
            "train_only_seeds":True,"independent_fold_count":1,
            "fold_transition_accounting_complete":True,"test_return_gaps":0,
        },
    }
    assert validation.verdict(r)[0] == "WATCH"
    review = validation.research_cost_review(r)
    assert review["status"] == "FORWARD_RESEARCH_CANDIDATE"
    assert review["stress_2x_status"] == "AT_OR_BELOW_BASE_COST_BENCHMARK"
    assert review["trade_authorized"] is False
    r["oos"]["sharpe"] = 1.0
    assert validation.research_cost_review(r)["status"] == "WATCH"
    r["oos_selection_provenance"]["independent_fold_count"] = 0
    assert validation.research_cost_review(r)["stress_2x_status"] == "INSUFFICIENT_EVIDENCE"


def test_exposure_is_distinct_from_nonzero_returns():
    from lab import metrics
    idx = pd.date_range("2020-01-01", periods=4)
    r = pd.Series([0., .01, 0., -.01], index=idx)
    g = pd.Series([1., 0., .5, 2.], index=idx)
    m = metrics.summary(r, gross_weights=g)
    assert m["time_in_market"] == .75
    assert m["mean_gross_exposure"] == .875
    assert m["mean_unallocated_notional_proxy"] == .375
    assert metrics.summary(r, gross_weights=g.iloc[:-1])["time_in_market"] is None
    assert metrics.summary(r)["time_in_market"] is None

def test_meta_ranker_ignores_outer_returns_and_counts_inner_trials():
    idx=pd.bdate_range("2020-01-01",periods=90)
    rng=np.random.default_rng(42)
    a=rng.normal(.004,.01,90);b=rng.normal(.001,.01,90)
    def rows(x,y):
        return {"A":(pd.Series(x,index=idx),None,None),"B":(pd.Series(y,index=idx),None,None)}
    first=strict_oos.meta_rank(rows(a,b),["A","B"],idx,0,60)
    a[60:]=-0.9;b[60:]=0.9
    second=strict_oos.meta_rank(rows(a,b),["A","B"],idx,0,60)
    assert first==second
    assert first[1]["inner_trials"]==3
    assert first[1]["method"] in strict_oos.META_METHODS

def test_meta_research_uses_existing_handoff_and_never_expands_stage():
    _,p,first,data,mock_run=make_case()
    with patch.object(CD,"run_all",side_effect=AssertionError("meta must not expand")):
        out=strict_oos.nested_walk_forward(FakeRule(),p,Costs(.002,0),first,
            {k:data[k] for k in ("A","B")},train_years=1,test_months=6,warm=0,ppy=10,meta_research=True)
    assert out["trials"]==2
    assert out["fold_execution_verified"]
    assert out["first_bar_model_transition_turnover"]>0
    assert all(f["variant"] in ("A","B") and "meta_ranker" in f for f in out["folds"])
