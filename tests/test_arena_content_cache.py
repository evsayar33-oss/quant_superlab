import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from scripts import arena_content_cache as c


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.root = Path(self.temp.name) / 'cache'
        self.root.mkdir()
        (self.root / 'native.csv').write_bytes(b'ts,close\n1,2\n')
        self.ptr = Path(self.temp.name) / 'pointer' / 'pointer.json'

    def tearDown(self):
        self.temp.cleanup()

    def test_exact_content_shared_only_within_timeframe_and_scope_pointer_independent(self):
        a = c.pointer(self.root, self.ptr, '1d-long', '20261204')
        b = c.pointer(self.root, self.ptr, '1d-short', '20261204')
        d = c.pointer(self.root, self.ptr, '4h-long', '20261204')
        self.assertEqual(a['key'], b['key'])
        self.assertNotEqual(a['pointer_key'], b['pointer_key'])
        self.assertNotEqual(a['key'], d['key'])
        self.assertTrue(c.verify(self.root, d['digest']))

    def test_changed_data_preserves_distinct_identity(self):
        a = c.pointer(self.root, self.ptr, '4h-both', '20261204')
        (self.root / 'native.csv').write_bytes(b'ts,close\n1,3\n')
        b = c.pointer(self.root, self.ptr, '4h-both', '20261204')
        self.assertNotEqual(a['key'], b['key'])
        self.assertFalse(c.verify(self.root, a['digest']))
        self.assertTrue(c.verify(self.root, b['digest']))

    def test_stale_pointer_allowed_as_seed_but_wrong_scope_and_future_rejected(self):
        a = c.pointer(self.root, self.ptr, '4h-both', '20261204')
        self.assertEqual(c.read_pointer(self.ptr, '4h-both', '20261205', a['pointer_key']), a)
        with self.assertRaises(ValueError):
            c.read_pointer(self.ptr, '4h-both', '20261205', 'wrong-key')
        with self.assertRaises(ValueError):
            c.read_pointer(self.ptr, '4h-short', '20261205')
        with self.assertRaises(ValueError):
            c.read_pointer(self.ptr, '4h-both', '20261203')
        obj = json.loads(self.ptr.read_text()); obj['digest'] = '../not-a-hash'
        self.ptr.write_text(json.dumps(obj))
        with self.assertRaises(ValueError):
            c.read_pointer(self.ptr, '4h-both', '20261205')

    def test_missing_corrupt_or_extra_files_do_not_validate(self):
        a = c.pointer(self.root, self.ptr, '1d-both', '20261204')
        (self.root / 'extra').write_bytes(b'x')
        self.assertFalse(c.verify(self.root, a['digest']))
        c.quarantine(self.root)
        self.assertFalse(self.root.exists())
        moved = list(self.root.parent.glob('arena-unverified-cache-*/cache/native.csv'))
        self.assertEqual(len(moved), 1)
        self.assertEqual(moved[0].read_bytes(), b'ts,close\n1,2\n')
        self.assertFalse(c.verify(self.root, a['digest']))

    def test_migration_only_exact_legacy_scope(self):
        self.assertTrue(c.legacy_eligible('4h-both', 'arena-data-4h-both-20261204'))
        self.assertFalse(c.legacy_eligible('4h-both', 'arena-data-4h-short-20261204'))
        self.assertFalse(c.legacy_eligible('4h-both', 'arena-data-4h-content-v1-' + 'a'*64))
        self.assertFalse(c.legacy_eligible('4h-both', 'arena-data-4h-both-20261204-x'))

    def test_workflow_keeps_legacy_route_and_evidence_order(self):
        arena = (Path(__file__).resolve().parents[1] / '.github/workflows/arena.yml').read_text()
        self.assertIn("LAB_CACHE_HOURS: '0'", arena)
        self.assertIn('Original cache recovery if optional restore failed', arena)
        self.assertIn('Original save route if new content cache was not confirmed', arena)
        self.assertLess(arena.index('Persist only this book'), arena.index('Publish one verified delta or full snapshot'))
        self.assertIn('steps.shared-save.outputs.confirmed != \'true\'', arena)


if __name__ == '__main__':
    unittest.main()
