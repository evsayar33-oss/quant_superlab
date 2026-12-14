import json
from datetime import datetime,timezone
from pathlib import Path
import tempfile
import unittest
from research.portfolio_qualification import fleet_memory as m

class FleetMemoryTests(unittest.TestCase):
    def test_receipt_identity_dedup_revision_and_private_denial(self):
        projects=[{"name":"early_accumulation_radar","source_visibility":"public"},
                  {"name":"us_f1_bot","source_visibility":"private"}]
        repo="evsayar33-oss/early_accumulation_radar";scope=[repo,"research","latest.json"]
        clock="2026-12-14T12:00:00+00:00";pin="b"*40
        calls=[]
        def fetch(url,token):
            calls.append(url)
            self.assertNotIn("us_f1_bot",url)
            if "/git/ref/" in url:return json.dumps({"object":{"sha":"a"*40}})
            if "raw.githubusercontent" not in url:return json.dumps({"private":False,"visibility":"public","archived":False})
            self.assertIsNone(token)
            row={"receipt_scope":scope,"receipt_pin":pin,"observed_at":clock,
                 "receipt_identity":m.hashlib.sha256(json.dumps([*scope,pin],separators=(",",":")).encode()).hexdigest(),
                 "trade_authorized":False,"status":"FRESH_RECEIPT","source_counts":{"total_actual_tests":100}}
            return json.dumps({"observed_at":"2026-12-14T14:00:00+00:00","native_evidence_health":row})
        now=datetime(2026,12,14,15,tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)
            a=m.collect(p,projects,fetch,"test",now,True)
            self.assertEqual(a["durable_records"],1)
            self.assertFalse(a["full_trial_ledger_verified"])
            self.assertEqual(m.collect(p,projects,fetch,"test",now,True)["new_receipts"],0)
            pin="c"*40
            b=m.collect(p,projects,fetch,"test",now,True)
            self.assertEqual(b["durable_records"],2)
            self.assertEqual(b["repos"][0]["status"],"SOURCE_REVISION")
            pin="b"*40
            self.assertEqual(m.collect(p,projects,fetch,"test",now,True)["new_receipts"],0)
            path=next(p.glob("journal-*.jsonl"))
            path.write_text(path.read_text().replace('"total_actual_tests":100','"total_actual_tests":999',1))
            with self.assertRaises(ValueError):m.read_history(p)

if __name__=="__main__":unittest.main()
