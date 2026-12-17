import gzip,json,sqlite3,tempfile,unittest
from pathlib import Path
from research.portfolio_qualification import eaverse_equity_handoff as H
class EquityHandoffTests(unittest.TestCase):
    def test_exact_equity_export_and_no_gate(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);db=root/"s.sqlite";out=root/"rows.gz"
            with sqlite3.connect(db) as c:
                c.execute("CREATE TABLE native_paper_candidates(asset TEXT,id TEXT,status TEXT,initial TEXT,record BLOB)")
                c.executemany("INSERT INTO native_paper_candidates VALUES(?,?,?,?,?)",[
                    ("US:A","1","conditional_active",'{"validation":{"net":0.2,"entries":3}}',b"abc"),
                    ("BIST:B","2","queued",'{"validation":{"net":-0.1,"entries":3}}',None),
                    ("CRYPTO:C","3","active",'{}',None)])
                c.execute("CREATE TABLE history_archives(sha TEXT,url TEXT,records INTEGER)")
                c.execute("INSERT INTO history_archives VALUES('sha','https://example.invalid/archive',4)")
            before=H.sha(db);proof=H.equity_index(db,out)
            self.assertEqual(H.sha(db),before)
            self.assertEqual(proof["table_counts"]["native_paper_candidates"],2)
            self.assertEqual(proof["evidence_labels"]["native_paper_candidates:positive_rows"],1)
            with gzip.open(out,"rt") as f:rows=[json.loads(l) for l in f]
            self.assertEqual(rows[0]["row"]["record"],{"sqlite_blob_base64":"YWJj"})
            self.assertFalse(any(x["evidence"]["central_lab_accept"] for x in rows))
            self.assertEqual(len(proof["history_archive_pins"]),1)
    def test_profit_without_entries_is_not_positive_evidence(self):
        self.assertFalse(H.positive({"net":1,"trades":0}))
        self.assertFalse(H.positive({"net":True,"entries":1}))
