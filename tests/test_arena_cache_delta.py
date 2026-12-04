import shutil
import tempfile
import unittest
from pathlib import Path
from scripts.arena_cache_delta import archive, unpack, patch, recover, benchmark
from scripts.arena_cache_snapshot import fingerprint


@unittest.skipUnless(shutil.which('zstd'), 'zstd absent')
class DeltaCacheTests(unittest.TestCase):
    def test_lossless_archive_and_delta_with_changed_files(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            a=root/'a';b=root/'b';a.mkdir();b.mkdir()
            data=b'2020-01-01,1.234567890123456789\n'*1000
            (a/'price.csv').write_bytes(data)
            (b/'price.csv').write_bytes(data+b'new row\n')
            (b/'new').write_bytes(b'changed');(b/'new').chmod(0o640)
            da=archive(a,root/'a.tar');db=archive(b,root/'b.tar')
            patch(root/'a.tar',root/'b.tar',root/'delta')
            recover(root/'a.tar',root/'delta',root/'recovered.tar')
            unpack(root/'recovered.tar',root/'restored',db)
            self.assertEqual(fingerprint(root/'restored'),db)
            self.assertNotEqual(da,db)
            with self.assertRaises(ValueError):
                unpack(root/'recovered.tar',root/'wrong',da)

    def test_target_larger_than_reference_window(self):
        # Regression from main 47382718330: zstd -M1024 plus patch-from
        # used the smaller reference size as maximum window. A larger target
        # decoded only after allowing the actual frame window with process caps.
        import random
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); rng=random.Random(652)
            base=root/'base.tar';target=root/'target.tar';delta=root/'delta';restored=root/'restored.tar'
            data=rng.randbytes(2*1024*1024)
            base.write_bytes(data);target.write_bytes(data+rng.randbytes(1024*1024))
            patch(base,target,delta);recover(base,delta,restored)
            self.assertEqual(restored.read_bytes(),target.read_bytes())

    def test_reject_symlink_and_path_escape(self):
        import tarfile
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); a=root/'a';a.mkdir();(a/'link').symlink_to('/tmp')
            with self.assertRaises(ValueError): archive(a,root/'a.tar')
            with tarfile.open(root/'bad.tar','w') as f:
                i=tarfile.TarInfo('../bad');f.addfile(i)
            with self.assertRaises(ValueError): unpack(root/'bad.tar',root/'bad','0'*64)

    def test_publication_requires_exact_bounded_confirmation(self):
        root=Path(__file__).resolve().parents[1]/'.github'/'actions'
        confirm=(root/'arena-confirm-cache'/'action.yml').read_text()
        self.assertEqual(confirm.count('lookup-only: true'),3)
        self.assertIn('sleep 2',confirm);self.assertIn('sleep 5',confirm)
        self.assertNotIn('restore-keys:',confirm)
        for name in ('arena-delta-save','arena-content-save'):
            text=(root/name/'action.yml').read_text()
            self.assertIn('uses: ./.github/actions/arena-confirm-cache',text)
            self.assertIn('confirmed=false',text)

    def test_comparison_requires_all_scope_seeds(self):
        with tempfile.TemporaryDirectory() as t:
            with self.assertRaises(ValueError): benchmark(Path(t),Path(t)/'output.json')


if __name__=='__main__': unittest.main()
