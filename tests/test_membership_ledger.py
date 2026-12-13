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
