import json,hashlib,unittest
from research.portfolio_qualification.native_fleet import summarize
from research.portfolio_qualification.scope import inspect
from research.portfolio_qualification.audit import interpret,load_catalog
import tempfile

class NativeFleetTests(unittest.TestCase):
    def test_scanner_summary_requires_exact_source_bytes_and_scope(self):
        row={"schema":"FSI_US_1","research_scope":"FUNDAMENTAL_ONLY","research_only":True,"trade_authorized":False,
             "asof":"2026-12-14T09:00:00Z","historical_issuers":24}
        raw=json.dumps(row).encode()
        ident={"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest()}
        e={"latest":row,"checkpoint":{"schema":"fsi.checkpoint.v1","latest":ident}}
        m=summarize("US_SCANNER",e,{"latest":ident})
        self.assertTrue(m["source_summary_verified"])
        self.assertFalse(m["full_checkpoint_restored"])
        self.assertFalse(m["validated_alpha"])
        self.assertFalse(summarize("US_SCANNER",e,{"latest":{**ident,"bytes":1}})["source_summary_verified"])
        row["research_scope"]="TECHNICAL"
        self.assertFalse(summarize("US_SCANNER",e,{"latest":ident})["source_summary_verified"])

    def test_temel_checksum_and_no_permission_escalation(self):
        row={"schema":"temel-islem.prospective.v1","kind":"latest","research_only":True,"trade_authorized":False,
             "paper_approved":False,"direction_authorized":False,"candidates":{},"checkpoint_count":0}
        row["sha256"]=hashlib.sha256(json.dumps(row,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()).hexdigest()
        e={"latest":row,"coverage":{"observed_at":"2026-12-14T09:00:00Z"}}
        self.assertTrue(summarize("temel_islem",e,{})["source_summary_verified"])
        row["paper_approved"]=True
        self.assertFalse(summarize("temel_islem",e,{})["source_summary_verified"])

    def test_scanners_technical_axis_is_intentionally_excluded(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("bist_scanner","US_SCANNER"):
                self.assertEqual(inspect(n,d)["axes"]["technical"]["status"],"OUT_OF_SCOPE_FUNDAMENTAL_ONLY")
