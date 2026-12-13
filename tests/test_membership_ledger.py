import copy
import hashlib
import json
import unittest
from datetime import date, datetime
from lab.membership_ledger import SCHEMA, verify

def evidence(day):
    return {"source_url":"https://www.spglobal.com/spdji/en/", "source_sha256":"a"*64,
            "published_at":day+"T13:00:00Z", "acquired_at":day+"T14:00:00Z"}

def fixture():
    return {"schema":SCHEMA, "index":"SP500",
            "baseline":dict(evidence("2026-12-01"), session="2026-12-01",
                            members=["T"+str(i) for i in range(500)]),
            "coverage":dict(evidence("2026-12-11"), from_session="2026-12-01",
                            through_session="2026-12-11", complete=True, retention_approved=True),
            "changes":[dict(evidence("2026-12-02"), id="change1", effective_session="2026-12-08",
                            effective_at="SESSION_OPEN", add=["NEW"], remove=["T0"]),
                       dict(evidence("2026-12-04"), id="change2", effective_session="2026-12-21",
                            effective_at="SESSION_OPEN", add=["LATER"], remove=["T1"])]}

def run(record, digest=None):
    raw=json.dumps(record).encode()
    return verify(raw, expected_sha256=digest or hashlib.sha256(raw).hexdigest(), index="SP500",
                  session=date(2026,12,11), decision_at=datetime.fromisoformat("2026-12-11T21:00:00+00:00"),
                  universe=["T0","T1","NEW","LATER"])

class Ledger(unittest.TestCase):
    def test_effective_not_announcement(self):
        r=run(fixture())
        self.assertEqual(r["member_symbols"],["NEW","T1"])
        self.assertEqual(r["non_member_symbols"],["LATER","T0"])
        self.assertFalse(r["trade_authorized"])

    def test_announced_sp500_rebalance_does_not_apply_before_core_open(self):
        record = fixture()
        record["baseline"]["members"][-2:] = ["ARE", "MOS"]
        record["changes"][1].update(
            add=["LNG", "ROIV"], remove=["ARE", "MOS"],
            source_url="https://www.spglobal.com/spdji/en/documents/indexnews/announcements/"
                       "20261204-1485929/1485929_shuffle546-december2026.pdf",
            published_at="2026-12-04T22:15:00Z", acquired_at="2026-12-05T00:00:00Z")
        # Member baseline and coverage timestamps are synthetic.
        def at(day, heard, decision):
            record["coverage"].update(through_session=day, published_at=heard, acquired_at=heard)
            raw = json.dumps(record).encode()
            return verify(raw, expected_sha256=hashlib.sha256(raw).hexdigest(),
                          index="SP500", session=date.fromisoformat(day),
                          decision_at=datetime.fromisoformat(decision),
                          universe=["ARE", "LNG", "MOS", "ROIV"])

        old = at("2026-12-18", "2026-12-18T19:00:00+00:00", "2026-12-18T21:00:00+00:00")
        self.assertEqual(old["member_symbols"], ["ARE", "MOS"])
        with self.assertRaisesRegex(ValueError, "planned, not yet effective"):
            at("2026-12-21", "2026-12-21T14:00:00+00:00", "2026-12-21T14:29:59+00:00")
        current = at("2026-12-21", "2026-12-21T14:00:00+00:00", "2026-12-21T14:30:00+00:00")
        self.assertEqual(current["member_symbols"], ["LNG", "ROIV"])
        self.assertEqual(current["non_member_symbols"], ["ARE", "MOS"])
        self.assertFalse(current["trade_authorized"])

    def test_fail_closed(self):
        for mutate in (
            lambda r:r["coverage"].update(complete=False),
            lambda r:r["coverage"].update(through_session="2026-12-10"),
            lambda r:r["coverage"].update(retention_approved=False),
            lambda r:r["baseline"].update(members=["T0"]),
            lambda r:r["baseline"].update(source_url="https://example.com/etf"),
            lambda r:r["changes"][0].update(remove=["ABSENT"]),
            lambda r:r["changes"][0].update(acquired_at="2026-12-12T14:00:00Z"),
            lambda r:r["changes"][1].update(id="change1"),
        ):
            r=fixture()
            mutate(r)
            with self.assertRaises(ValueError):
                run(r)
        with self.assertRaises(ValueError):
            run(fixture(),"0"*64)

if __name__=="__main__":
    unittest.main()
