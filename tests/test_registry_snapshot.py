"""Approval and allocation come from the same real registry version (offline)."""
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from lab import client


def entry(verdict="ACCEPT", **kwargs):
    return {"verdict": verdict, "validated_at": datetime.now(timezone.utc).isoformat(),
            "for_system": "bot", **kwargs}


def registry(entries, weights):
    return {"hypotheses": entries, "systems": {"bot": {"allocation": weights}}}


def test_single_snapshot_cannot_mix_approval_and_weights():
    first = registry({"A": entry(), "B": entry("REJECT")}, {"A": .7, "B": .3})
    second = registry({"A": entry("REJECT"), "B": entry()}, {"A": .1, "B": .9})
    with patch.object(client, "fetch", side_effect=[first, second]) as fetch:
        assert client.allocation("bot") == {"A": 1.0}
        fetch.assert_called_once()


def test_stale_and_wrong_system_are_excluded_and_key_is_authoritative():
    stale = entry()
    stale["validated_at"] = (datetime.now(timezone.utc) - timedelta(days=11)).isoformat()
    wrong = entry()
    wrong["for_system"] = "other"
    reg = registry({"A": entry(id="B"), "B": stale, "C": wrong}, {"A": .2,"B": .4,"C": .4})
    with patch.object(client, "fetch", return_value=reg):
        assert [x["id"] for x in client.approved("bot")] == ["A"]
        assert client.allocation("bot") == {"A": 1.0}


def test_corrupt_weights_do_not_turn_into_valid_allocations():
    for weight in (float("nan"), float("inf"), -.1, True, "0.5", 10 ** 400):
        reg = registry({"A": entry(), "B": entry()}, {"A": weight, "B": .5})
        with patch.object(client, "fetch", return_value=reg):
            assert client.allocation("bot") == {}
    reg = registry({"A": entry(), "B": entry()}, {"A": 1., "B": 3.})
    with patch.object(client, "fetch", return_value=reg):
        assert client.allocation("bot") == {"A": .25, "B": .75}


def test_bad_registry_structure_is_not_approval():
    for reg in (None, [], {"hypotheses": []}, registry({"A": None}, {})):
        with patch.object(client, "fetch", return_value=reg):
            assert client.approved("bot") == []
            assert client.allocation("bot") == {}
