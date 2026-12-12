import json
from pathlib import Path
import random
import shutil
import tempfile
import unittest
from scripts.arena_cache_snapshot import fingerprint
from scripts.arena_content_cache import pointer as full_pointer
from scripts.arena_delta_store import capture_base, prepare, reconstruct, read_pointer, prefer_delta


@unittest.skipUnless(shutil.which('zstd'), 'zstd absent')
class DeltaStoreTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        self.base=self.root/'base';self.base.mkdir()
        rng=random.Random(42);self.data=rng.randbytes(128*1024)
        (self.base/'bars.csv').write_bytes(self.data)
        (self.base/'sidecar.start').write_bytes(b'2019-01-01')
        self.work=self.root/'work';self.payload=self.root/'payload';self.pointer=self.root/'pointer'/'pointer.json'
        self.sha=fingerprint(self.base)
        capture_base(self.base,self.work,'1d-both','20261203',self.sha)
    def tearDown(self): self.temp.cleanup()
    def test_patch_cross_scope_exact_restore_and_next_generation(self):
        target=self.root/'target';shutil.copytree(self.base,target)
        (target/'bars.csv').write_bytes(self.data+b'new market row')
        (target/'sidecar.start').unlink();(target/'changed.start').write_bytes(b'2020-01-01')
        out=prepare(target,self.work,self.payload,self.pointer,'1d-long','20261204')
        self.assertLess(out['patch_bytes'],len(self.data)//10)
        self.assertNotEqual(out['digest'],self.sha)
        restored=reconstruct(self.base,self.work,self.payload,self.pointer,'1d-long','20261204',out['pointer_key'])
        self.assertEqual(restored['valid'],'true');self.assertEqual(fingerprint(self.base),fingerprint(target))
        (self.base/'bars.csv').write_bytes(self.data+b'next market row')
        new=prepare(self.base,self.work,self.payload,self.pointer,'1d-long','20261205')
        self.assertEqual(new['base_digest'],self.sha)
    def test_identity_pointer_requires_no_patch(self):
        from unittest.mock import patch
        with patch('scripts.arena_delta_store.archive',side_effect=AssertionError('identity must not rewrite tar')):
            out=prepare(self.base,self.work,self.payload,self.pointer,'1d-both','20261204')
        self.assertFalse((self.work/'target.tar').exists())
        self.assertEqual(out['patch_bytes'],0);self.assertEqual(out['key'],'')
        self.assertEqual(reconstruct(self.base,self.work,self.payload,self.pointer,'1d-both','20261204',out['pointer_key'])['digest'],self.sha)
    def test_corrupt_patch_does_not_replace_base(self):
        target=self.root/'target';shutil.copytree(self.base,target);(target/'bars.csv').write_bytes(self.data+b'update')
        out=prepare(target,self.work,self.payload,self.pointer,'1d-short','20261204')
        (self.payload/'patch.zst').write_bytes(b'corrupt')
        with self.assertRaises(ValueError):reconstruct(self.base,self.work,self.payload,self.pointer,'1d-short','20261204',out['pointer_key'])
        self.assertEqual(fingerprint(self.base),self.sha)
    def test_scope_future_and_wrong_matched_keys_refused(self):
        out=prepare(self.base,self.work,self.payload,self.pointer,'1d-both','20261204')
        for scope,day,key in [('4h-both','20261204',out['pointer_key']),('1d-long','20261204',out['pointer_key']),('1d-both','20261203',out['pointer_key']),('1d-both','20261204','wrong')]:
            with self.assertRaises(ValueError):read_pointer(self.pointer,scope,day,key)
        with self.assertRaises(ValueError):prepare(self.base,self.work,self.payload,self.pointer,'4h-long','20261204')
    def test_newer_full_fallback_preferred_and_older_ignored(self):
        f=self.root/'full'/'pointer.json';out=full_pointer(self.base,f,'1d-both','20261205')
        self.assertFalse(prefer_delta('20261204',f,'1d-both','20261205',out['pointer_key']))
        self.assertTrue(prefer_delta('20261205',f,'1d-both','20261205',out['pointer_key'],self.sha))
        self.assertFalse(prefer_delta('20261205',f,'1d-both','20261205',out['pointer_key'],'0'*64))
        self.assertTrue(prefer_delta('20261204',f,'1d-long','20261205',out['pointer_key']))
    def test_periodic_rebase_retains_recent_full_seed(self):
        with self.assertRaises(ValueError):
            prepare(self.base,self.work,self.payload,self.pointer,'1d-both','20261210')
        self.assertFalse(self.pointer.exists())
        self.assertEqual(fingerprint(self.base),self.sha)
    def test_incompressible_changes_fall_back_to_complete_snapshot(self):
        target=self.root/'new';shutil.copytree(self.base,target)
        (target/'bars.csv').write_bytes(random.Random(43).randbytes(128*1024))
        with self.assertRaises(ValueError):prepare(target,self.work,self.payload,self.pointer,'1d-short','20261204')
        self.assertFalse(self.pointer.exists());self.assertEqual(fingerprint(self.base),self.sha)


if __name__=='__main__':unittest.main()
