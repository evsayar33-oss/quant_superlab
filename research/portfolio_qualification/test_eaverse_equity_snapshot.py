import sqlite3,tempfile,unittest
from pathlib import Path
from research.portfolio_qualification import eaverse_equity_snapshot as S
class SuccessorTests(unittest.TestCase):
    def test_exact_record_read_only_and_no_accept(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"db.sqlite"
            with sqlite3.connect(p) as c:
                c.execute("CREATE TABLE attempts(version TEXT,asset TEXT,id TEXT,record BLOB)")
                c.execute("INSERT INTO attempts VALUES('v','US:A','i',?)",(b"original",))
            before=S.H.sha(p);r=S.exact_record(p,"attempts","v","US:A","i")
            self.assertEqual(r["row"]["record"],{"sqlite_blob_base64":"b3JpZ2luYWw="})
            self.assertFalse(r["central_lab_accept"]);self.assertEqual(S.H.sha(p),before)
            with self.assertRaises(ValueError):S.exact_record(p,"attempts","v","US:A","missing")
            with self.assertRaises(ValueError):S.exact_record(p,"attempts","v","CRYPTO:A","i")
