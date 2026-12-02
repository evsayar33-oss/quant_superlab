"""Regression: same-name rule and portfolio strategy are distinct scan families."""
import numpy as np
import pandas as pd
from unittest.mock import patch

from lab import scanner
from lab.engine import Costs
from lab.panel import Panel
from lab.strategies import REGISTRY


def test_weekly_turn_of_month_strategy_cannot_be_a_rule_parent():
    index = pd.date_range("2015-01-02", periods=520, freq="W-FRI")
    rng = np.random.default_rng(42)
    prices = pd.DataFrame(100*np.exp(np.cumsum(rng.normal(.002,.03,(len(index),3)),axis=0)),
                          index=index,columns=list("ABC"))
    panel = Panel.from_close(prices)
    panel.freq = "1w"
    subset = {name: REGISTRY[name] for name in ("equal_weight","turn_of_month")}
    with patch.dict(REGISTRY,subset,clear=True), patch.dict("os.environ",{"LAB_WORKERS":"1"}):
        result = scanner.scan(panel,Costs(0,0),rule_names=["turn_of_month","ma_cross"],
                              combo_top=2,combo_within=(0,))
    board = result["board"]
    # Daily-only entry rule is flat on weekly bars; portfolio weights are not.
    assert "strategy:turn_of_month" in set(board.family)
    assert "turn_of_month" not in set(board.family)
    assert not any("turn_of_month+" in f or "+turn_of_month" in f for f in board.family)
    leads = scanner.suggest_yaml({**result, "benchmark_sharpe": -100}, "test")
    assert "strategy: turn_of_month" in leads
    assert "rule: turn_of_month" not in leads


def test_empty_families_result_keeps_board_schema():
    board = scanner._families(pd.DataFrame(),pd.DataFrame(),{},pd.Series(dtype=float),0,[],52,Costs(),{})
    assert board.empty and "wf_oos_sharpe" in board and "family" in board


def test_generic_validation_preserves_dedicated_routes():
    from run import generic_validation_specs, load_yaml, DEDICATED_VALIDATION
    hyps = load_yaml("hypotheses/registry.yaml")
    selected = {h["id"] for h in generic_validation_specs(hyps)}
    active = {h["id"] for h in hyps if h.get("status") == "active"}
    assert selected | set(DEDICATED_VALIDATION) == active
    assert not selected & set(DEDICATED_VALIDATION)
    assert {h["id"] for h in generic_validation_specs(hyps, "H001,H002")} == {"H001","H002"}
    try:
        generic_validation_specs(hyps, "H055")
    except ValueError as exc:
        assert "xsec.yml" in str(exc)
    else:
        raise AssertionError("perpetual study reached generic validator")
