import gzip,json,sqlite3,tempfile,unittest
from pathlib import Path
from research.portfolio_qualification import eaverse_equity_full_cold as C
class ColdTests(unittest.TestCase):
    def test_exact_key_provenance(self):
        row={"version":"v","asset":"US:A","id":"i","policy":"","discovered":json.dumps({"archive":"a"*64}),"snapshot":"s","asof":"2026-01-01","source":"y","code":"c"}
        self.assertEqual(C.archived_key({"table":"attempts","row":row})[:5],("a"*64,"technical","v","US:A","i"))
        self.assertIsNone(C.archived_key({"table":"attempts","row":{**row,"policy":"actual"}}))
        with self.assertRaises(ValueError):C.archived_key({"table":"attempts","row":{**row,"discovered":"{}"}})
    def test_index_digest_and_exact_source_key(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);p=root/"a.gz";db=root/"keys.sqlite"
            row={"version":"v","asset":"US:A","id":"i","policy":"","discovered":json.dumps({"archive":"a"*64}),"snapshot":"s","asof":"2026-01-01","source":"y","code":"c"}
            line=(C.H.js({"table":"attempts","row":row})+"\n").encode()
            with gzip.open(p,"wb") as f:f.write(line)
            m={"table_counts":{"attempts":1},"table_sha256":{"attempts":C.hashlib.sha256(line).hexdigest()}}
            self.assertEqual(C.build_expected(p,db,m),{"a"*64:1})
