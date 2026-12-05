from datetime import datetime,timezone
import json
from pathlib import Path
import tempfile
import unittest
from stablecoin_audit import audit,digest,SCHEMA
T=datetime(2026,12,5,tzinfo=timezone.utc)
def seal(v):return {**v,"sha256":digest(v)}
class Tests(unittest.TestCase):
    def test_missing_and_verified_then_tampered(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.assertEqual(audit(root,T)["status"],"NO_SOURCE_EVIDENCE")
            (root/"events").mkdir()
            base={"schema":SCHEMA,"research_only":True,"trade_authorized":False,"paper_approved":False}
            def write(flow):
                row=seal(base|{"observed_at":T.isoformat(),"status":"PARTIAL","features":{"flow_7d":flow,"flow_7d_pct":10.},
                   "stablecoin_inputs":{"current":{"date":"2026-12-04","value":110},"7":{"date":"2026-11-27","value":100}},
                   "market_values":{},"fiscal_context":{},"scenario_not_forecast":[]})
                summary=seal(base|{"latest_event_sha256":row["sha256"],"event_count":1,"event_set_sha256":digest([(row["observed_at"],row["sha256"])])})
                for p,v in [(root/"latest.json",row),(root/"events/one.json",row),(root/"summary.json",summary)]:p.write_text(json.dumps(v))
            write(10);r=audit(root,T);self.assertEqual(r["formula_checks"],2);self.assertFalse(r["trade_authorized"])
            write(12)
            with self.assertRaisesRegex(ValueError,"formula mismatch"):audit(root,T)
if __name__=="__main__":unittest.main()
