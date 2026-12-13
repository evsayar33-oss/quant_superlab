import unittest
from research.portfolio_qualification import eaverse_generation as G

class Generation(unittest.TestCase):
    def test_select_latest_and_fail_closed(self):
        full={"name":"state-00000000000000000010-"+"a"*64+".sqlite.zst","size":100}
        delta={"name":"state-delta-v2-00000000000000000011-"+"a"*64+"-"+"b"*64+"-"+"c"*64+".zip","size":50}
        self.assertEqual(G.select([full])["kind"],"full")
        self.assertEqual(G.select([delta,full])["target_sha256"],"b"*64)
        with self.assertRaises(ValueError):G.select([delta])
        with self.assertRaises(ValueError):G.select([full,delta,dict(delta)])
        with self.assertRaises(ValueError):G.select([full,{"name":"state-delta-v2-invalid","size":20}])

    def test_exact_independent_restore_and_corruption(self):
        import shutil,tempfile,json,zipfile
        from pathlib import Path
        from research.portfolio_qualification.test_eaverse_delta_coverage import fixture
        from research.portfolio_qualification.eaverse_coverage import inspect_db
        if not shutil.which("zstd"):self.skipTest("zstd required")
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);anchor,patch,target,_,receipt=fixture(root)
            a={"name":"state-00000000000000000010-"+G.file_sha(anchor)+".sqlite.zst","size":anchor.stat().st_size}
            bundle=root/"bundle.zip"
            with zipfile.ZipFile(bundle,"w",compression=zipfile.ZIP_STORED) as z:
                z.writestr("manifest.json",json.dumps({"schema":G.SCHEMA,"generation":11,"anchor":{"name":a["name"],"bytes":a["size"]},"receipt":receipt}));z.write(patch,"delta.zst")
            b={"name":"state-delta-v2-00000000000000000011-"+receipt["base_archive_sha256"]+"-"+receipt["target_sha256"]+"-"+G.file_sha(bundle)+".zip","size":bundle.stat().st_size}
            selected=G.select([a,b]);out=root/"out.sqlite"
            def download(item,path):shutil.copyfile(anchor if item["name"]==a["name"] else bundle,path)
            self.assertEqual(G.restore_delta(selected,out,download,max_bytes=1024**2),receipt["target_sha256"])
            self.assertEqual(inspect_db(out),inspect_db(target))
            bundle.write_bytes(b"corrupt")
            with self.assertRaises(ValueError):G.restore_delta(selected,root/"bad.sqlite",download,max_bytes=1024**2)
            self.assertFalse((root/"bad.sqlite").exists())
