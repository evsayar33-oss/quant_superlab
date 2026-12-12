"""Keep Arena's legacy promotion status immutable while testing the 1x review."""
from copy import deepcopy

import pandas as pd

from lab import screen, switcher
from lab.engine import Costs


def arena_row(coin):
    return {"coin": coin, "stage": "S3", "why": "stress gate", "ret_full": .12, "stress_ret": -.02,
            "sharpe": 1.1, "nb_share": .8, "pos_years": .75, "psr": .99, "spec": {"exit_id": 28}}


def test_only_separate_lane_may_continue_stress_reject(monkeypatch):
    ix = pd.date_range("2020-01-01", periods=30, freq="4h")
    base = pd.Series(.01, index=ix)
    rows = {k: arena_row(k) for k in ("AAA", "BBB", "CCC")}
    rows["BBB"]["nb_share"] = .1
    rows["CCC"]["stage"] = "OK"
    original = deepcopy(rows)
    series = {k: (base, pd.DataFrame()) for k in rows}
    touched = []
    cost = Costs(commission=.0002, slippage=.0003)
    def delayed(symbol, spec, side, fees, delay):
        touched.append((symbol, spec["exit_id"], fees.per_turnover, delay))
        return pd.DataFrame({symbol: base}), None, None
    monkeypatch.setattr(screen, "subpanel", lambda _q, xs: xs[0])
    monkeypatch.setattr(screen, "run_spec", delayed)
    monkeypatch.setattr(screen.metrics, "dsr", lambda *_: .98)
    monkeypatch.setattr(screen.metrics, "sharpe", lambda *_: 1.0)
    reviews = screen.base_cost_reviews(rows, series, dict(sc={}, q=None, side="both", costs=cost), 8, [.1, .2])
    assert reviews["AAA"]["status"] == "BASE_COST_DISCOVERY_LEAD_NEEDS_INDEPENDENT_OOS"
    assert reviews["AAA"]["independent_oos_verified"] is False
    assert reviews["AAA"]["trade_authorized"] is False
    assert reviews["BBB"]["status"] == "BASE_PLATEAU_NOT_VERIFIED"
    assert "CCC" not in reviews
    assert touched == [("AAA", 28, .0005, 1)]
    assert rows == original


def test_delay_budget_is_explicit(monkeypatch):
    values = pd.Series([.01, .02])
    monkeypatch.setattr(screen.metrics, "dsr", lambda *_: .98)
    rows = {"AAA": arena_row("AAA")}
    fees = Costs()
    review = screen.base_cost_reviews(rows, {"AAA": (values, None)}, dict(sc={}, q=None, side="long", costs=fees),
                                      8, [.1, .2], limit=0)
    assert review["AAA"]["status"] == "WAITING_DELAY_REPLAY_BUDGET"


def test_switcher_can_show_1x_lead_without_native_stress_pass(monkeypatch):
    ix = pd.date_range("2020-01-01", periods=20, freq="1D")
    R = pd.DataFrame({"A": [.01, .02] * 10}, index=ix)
    stress = -R
    ew = pd.Series([0.0, .001] * 10, index=ix)
    monkeypatch.setattr(switcher, "grid", lambda _cfg: [{}])
    monkeypatch.setattr(switcher, "run", lambda returns, *a, **k: {"returns": returns.iloc[:, 0]})
    monkeypatch.setattr(switcher, "equal_weight", lambda *_: ew)
    monkeypatch.setattr(switcher.metrics, "sharpe", lambda x: float(x.mean()))
    result = switcher.evaluate(R, R, R, {"A": "A"}, R.notna(), 252, .0005, {}, [0], stress)
    assert result["checks"]["positive_at_cost_stress"] is False
    assert result["backtest_pass"] is False
    x = result["research_cost_review"]
    assert x["status"] == "BASE_COST_DISCOVERY_LEAD_NEEDS_INDEPENDENT_OOS"
    assert x["trade_authorized"] is False
    assert x["independent_oos_verified"] is False
