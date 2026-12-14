import hashlib
import json
import unittest
from datetime import date, datetime

from lab.membership_receipts import FORMAT, verify_receipt


class TestExactMembership(unittest.TestCase):
    def setUp(self):
        self.row = dict(schema=FORMAT, index="SP500", session="2026-12-11",
                        provenance="INDEX_ADMINISTRATOR",
                        source_url="https://www.spglobal.com/example",
                        published_at="2026-12-11T21:20:00Z",
                        acquired_at="2026-12-11T21:30:00Z",
                        members=["BRK.B", "AAPL"] + [f"T{i}" for i in range(498)])

    def verify(self, pinned=None):
        raw = json.dumps(self.row).encode()
        return verify_receipt(raw, expected_sha256=pinned or hashlib.sha256(raw).hexdigest(),
                              expected_session=date(2026, 12, 11),
                              decision_at=datetime.fromisoformat("2026-12-11T22:00:00Z"),
                              universe=["BRK-B", "AAPL", "NOTINDEX"])

    def test_exact_snapshot_and_share_class_alias(self):
        result = self.verify()
        self.assertEqual(result["member_symbols"], ["AAPL", "BRK-B"])
        self.assertEqual(result["non_member_symbols"], ["NOTINDEX"])
        self.assertFalse(result["trade_authorized"])

    def test_rejects_stale_and_future_data(self):
        self.row["session"] = "2026-08-18"
        with self.assertRaisesRegex(ValueError, "requested session"):
            self.verify()
        self.row["session"] = "2026-12-11"
        self.row["acquired_at"] = "2026-12-12T00:00:00Z"
        with self.assertRaisesRegex(ValueError, "decision time"):
            self.verify()

    def test_rejects_proxy_and_partial_membership(self):
        self.row["provenance"] = "ETF_HOLDINGS"
        with self.assertRaisesRegex(ValueError, "proxy"):
            self.verify()
        self.row["provenance"] = "INDEX_ADMINISTRATOR"
        self.row["members"] = ["AAPL"]
        with self.assertRaisesRegex(ValueError, "partial"):
            self.verify()

    def test_rejects_unpinned_or_ambiguous_snapshot(self):
        with self.assertRaisesRegex(ValueError, "digest mismatch"):
            self.verify("0" * 64)
        self.row["members"].append("BRK-B")
        with self.assertRaisesRegex(ValueError, "duplicate ticker"):
            self.verify()


class CandidateMembershipTests(unittest.TestCase):
    def setUp(self):
        from lab.membership_receipts import CANDIDATE_FORMAT
        self.row=dict(schema=CANDIDATE_FORMAT,index="SP500",session="2026-12-11",
                      retention_approved=True,complete_for_declared_universe=True,
                      declared_universe=["AAPL","BRK-B","NOTINDEX"],answers=[])
        for sym,member in (("AAPL",True),("BRK.B",True),("NOTINDEX",False)):
            self.row["answers"].append(dict(symbol=sym,member=member,provenance="INDEX_ADMINISTRATOR",
                source_url="https://www.spglobal.com/example",source_sha256="b"*64,
                basis="EXPLICIT_INDEX_MEMBERSHIP_ANSWER",effective_session="2026-12-11",
                published_at="2026-12-11T21:15:00Z",acquired_at="2026-12-11T21:30:00Z"))

    def verify(self,decision="2026-12-11T22:00:00Z",universe=None,pin=None):
        from lab.membership_receipts import verify_candidate_receipt
        raw=json.dumps(self.row).encode()
        return verify_candidate_receipt(raw,expected_sha256=pin or hashlib.sha256(raw).hexdigest(),
            expected_session=date(2026,12,11),decision_at=datetime.fromisoformat(decision),
            universe=universe or ["AAPL","BRK-B","NOTINDEX"])

    def test_exact_candidates_without_full_roster(self):
        out=self.verify()
        self.assertEqual(out["member_symbols"],["AAPL","BRK-B"])
        self.assertEqual(out["non_member_symbols"],["NOTINDEX"])
        self.assertFalse(out["full_index_roster_verified"])
        self.assertFalse(out["trade_authorized"])

    def test_missing_and_proxy_answers_fail_closed(self):
        row=self.row["answers"].pop()
        with self.assertRaises(ValueError):self.verify()
        self.row["answers"].append(row)
        row["basis"]="ABSENT_FROM_ETF"
        with self.assertRaises(ValueError):self.verify()

    def test_date_universe_digest_and_retention(self):
        for kwargs in ({"decision":"2026-12-11T14:00:00Z"},{"universe":["AAPL"]},{"pin":"0"*64}):
            with self.assertRaises(ValueError):self.verify(**kwargs)
        self.row["retention_approved"]=False
        with self.assertRaises(ValueError):self.verify()
