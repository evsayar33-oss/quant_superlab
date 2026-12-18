from copy import deepcopy
from datetime import datetime
import pandas as pd
import pytest
from lab import shadow_daily as sd


def manifest(tag="H005"):
    return {"hypothesis": tag, "evidence": {"first": 1}, "trade_authorized": False}


def fetch(spec, session, prior, end, prev):
    assert prev is None or prev["session"] == prior
    return {"scores": {}, "target": "fresh"}


def test_never_backfills_or_overwrites_first_seen():
    state = {"trials": {}}
    h = manifest()
    key = sd.registration_key(h)
    sd.process(state, "t0", "2026-12-11", "2026-12-10", False, [h], fetch)
    assert state["trials"][key]["observations"] == []
    sd.process(state, "t1", "2026-12-14", "2026-12-11", False, [h], fetch)
    assert state["trials"][key]["observations"][0]["first_observed_at"] == "t1"
    before = deepcopy(state)
    h2 = {**h, "evidence": {"first": 2}}
    sd.process(state, "retry", "2026-12-14", "2026-12-11", False, [h2], fetch)
    assert state == before
    sd.process(state, "t3", "2026-12-16", "2026-12-15", False, [h2], fetch)
    assert state["trials"][key]["status"] == "PAUSED_MISSED_SESSION"
    assert state["trials"][key]["observations"] == before["trials"][key]["observations"]


def test_recover_delayed_same_session_not_next_session():
    state = {"trials": {}}
    h = manifest()
    key = sd.registration_key(h)
    def missing(*_):
        raise ValueError("no exact candle")
    sd.process(state, "t0", "2026-12-11", "2026-12-10", False, [h], fetch)
    sd.process(state, "t1", "2026-12-14", "2026-12-11", False, [], missing)
    assert state["trials"][key]["status"] == "WAITING_EXACT_DATA"
    sd.process(state, "t2", "2026-12-14", "2026-12-11", False, [], fetch)
    assert state["trials"][key]["observations"][0]["first_observed_at"] == "t2"


def test_forward_decision_ignores_stress_only_when_positive_base():
    row = {"research_cost_review": {"policy": "BASE_COST_RESEARCH_V1", "trade_authorized": False,
                                  "status": "FORWARD_RESEARCH_CANDIDATE", "stress_2x_status": "AT_OR_BELOW_BASE_COST_BENCHMARK"},
           "oos": {"cagr": .1}}
    assert sd.eligible(row)
    row["oos"]["cagr"] = 0
    assert not sd.eligible(row)
    row["oos"]["cagr"] = .1
    row["research_cost_review"]["trade_authorized"] = True
    assert not sd.eligible(row)


def test_next_open_trade_and_later_return_paired_at_both_costs():
    a, b = {"A": 1}, {"A": .5, "B": .5}
    one = {"A": 100, "B": 100}
    two = {"A": 101, "B": 99}
    zero = {"A": 0, "B": 0}
    p = {"held_from_open": {}, "entry_turnover": {}}
    ranks = sd.weights_at_close(pd.DataFrame({"A": [90., 100.], "B": [100., 100.]}),
                              {"params": {"lookback": 1, "skip": 0, "top_n": 1}})
    assert ranks == (a, b)
    scores, held, turnover = sd.opening_marks(ranks, p, one, one, zero, .0005)
    assert scores == {}
    assert held == {"strategy": a, "control": b}
    assert turnover == {"strategy": 1., "control": 1.}
    scores, held, turnover = sd.opening_marks(None, {"held_from_open": held, "entry_turnover": turnover},
                                              two, one, zero, .0005)
    assert scores["strategy"]["1x"] == pytest.approx(.0095)
    assert scores["strategy"]["2x"] == pytest.approx(.009)
    assert scores["control"]["1x"] == pytest.approx(-.0005)
    assert scores["control"]["2x"] == pytest.approx(-.001)

def test_exact_nyse_calendar_includes_prior_and_real_month_end():
    import exchange_calendars as ec
    cal = ec.get_calendar("XNYS")
    assert sd.exact_grid(cal, "2026-12-14", "2026-12-11", 1).tolist() == [
        pd.Timestamp("2026-12-11"), pd.Timestamp("2026-12-14")]
    long = sd.exact_grid(cal, "2026-12-31", "2026-12-30", 252)
    assert len(long) == 253
    assert cal.next_session(pd.Timestamp("2026-12-30")).month == 12
    assert cal.next_session(pd.Timestamp("2026-12-31")).month == 1


@pytest.mark.parametrize(("observed", "expected"), [
    ("2026-12-17T02:27:14+00:00", "2026-12-16"),
    ("2026-12-18T01:29:56+00:00", "2026-12-17"),
    ("2026-12-16T09:52:00+00:00", None),
    ("2026-12-17T05:01:00+00:00", None),
    ("2026-12-24T18:59:59+00:00", None),
    ("2026-12-24T19:00:00+00:00", "2026-12-24"),
    ("2026-12-25T22:20:00+00:00", None),
])
def test_publication_window_uses_current_new_york_session(observed, expected):
    closes = {
        "2026-12-16": "2026-12-16T21:00:00Z",
        "2026-12-17": "2026-12-17T21:00:00Z",
        "2026-12-18": "2026-12-18T21:00:00Z",
        "2026-12-24": "2026-12-24T18:00:00Z",
    }

    class Calendar:
        def is_session(self, session):
            return str(session.date()) in closes

        def session_close(self, session):
            return pd.Timestamp(closes[str(session.date())])

    session = sd.publication_session(datetime.fromisoformat(observed), Calendar())
    assert (str(session.date()) if session is not None else None) == expected
