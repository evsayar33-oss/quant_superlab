import gzip,json,tempfile,unittest
from pathlib import Path
from research.portfolio_qualification import eaverse_equity_archive_reopen as R
class ReopenTests(unittest.TestCase):
    def test_exact_row_and_missing_key(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"a.gz"
            row={"version":"v","asset":"US:A","id":"a","spec":"original"}
            with gzip.open(p,"wt") as f:f.write(json.dumps({"type":"technical","row":row})+"\n")
            pin={"sha":R.handoff.sha(p),"records":1}
            self.assertEqual(R.reopen(p,pin,("technical","v","US:A","a"))["record"],row)
            with self.assertRaises(ValueError):R.reopen(p,pin,("technical","v","US:A","b"))
            with self.assertRaises(ValueError):R.reopen(p,{**pin,"records":2},("technical","v","US:A","a"))
    def test_pin_and_metadata(self):
        s="a"*64;name="research-"+s+".jsonl.gz"
        pin={"sha":s,"records":1,"url":"https://github.com/"+R.SOURCE+"/releases/download/research-history-2026-12/"+name}
        row={"name":name,"state":"uploaded","browser_download_url":pin["url"],"digest":"sha256:"+s,"size":20}
        def api(url):return [row] if "/assets?" in url else {"id":1}
        self.assertEqual(R.inventory([pin],api)[s]["status"],"PIN_METADATA_MATCH")
        with self.assertRaises(ValueError):R.validate_pin({**pin,"url":"https://example.com/"+name})
