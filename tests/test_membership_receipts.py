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
