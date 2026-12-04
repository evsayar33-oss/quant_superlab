import json
import unittest
from research.portfolio_qualification import eaverse_coverage as c


def row():
    evidence = {"discovery": [.1, -.05], "validation": [.02, .03]}
    evidence["sha256"] = c.digest(evidence)
    return {"asset":"BTC", "version":"coverage-2", "id":"x", "spec":"{}",
            "policy":"{}", "snapshot":"a"*64,
            "discovered":json.dumps({"metrics":{"net":.045}, "return_evidence":evidence}),
            "validated":json.dumps({"metrics":{"net":.0506}})}


class CoverageGate(unittest.TestCase):
    def test_real_path_arithmetic_never_approves(self):
        r = c.audit_record(row())
        self.assertTrue(r["path_net_reproduced"])
        self.assertFalse(r["central_lab_accept"])
        self.assertTrue(r["gate"]["blockers"])

    def test_tamper(self):
        r = row()
        r["validated"] = '{"metrics":{"net":0.9}}'
        with self.assertRaisesRegex(ValueError, "RETURN_PATH_NET_MISMATCH"):
            c.audit_record(r)

    def test_no_path_no_reproduction(self):
        r = row()
        r["discovered"] = "{}"
        self.assertFalse(c.audit_record(r)["path_net_reproduced"])


class CheckpointCapacity(unittest.TestCase):
    def test_exact_hash_and_streamed_dynamic_budget(self):
        import gzip, hashlib, sqlite3, tempfile
        from pathlib import Path
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); source = root / 'source.sqlite'; target = root / 'out.sqlite'
            with sqlite3.connect(source) as db:
                db.execute('CREATE TABLE proof(value blob)')
                db.execute('INSERT INTO proof VALUES(zeroblob(2500000))')
            raw = source.read_bytes(); archive = root / 'source.gz'
            archive.write_bytes(gzip.compress(raw, mtime=0))
            expected = hashlib.sha256(archive.read_bytes()).hexdigest()
            with patch.object(c, 'available_bytes', return_value=len(raw) - 1):
                with self.assertRaisesRegex(ValueError, 'SOURCE_EXPANDED_DISK_CAPACITY'):
                    c.expand_verified(archive, target, expected)
            self.assertFalse(target.exists()); self.assertFalse((root / 'out.sqlite.partial').exists())
            with patch.object(c, 'available_bytes', return_value=len(raw)):
                with self.assertRaisesRegex(ValueError, 'HASH_MISMATCH'):
                    c.expand_verified(archive, target, '0' * 64)
                self.assertEqual(c.expand_verified(archive, target, expected), expected)
            self.assertEqual(target.read_bytes(), raw)

    def test_disk_reserve(self):
        from collections import namedtuple
        from unittest.mock import patch
        usage = namedtuple('Usage', 'total used free')
        with patch.object(c.shutil, 'disk_usage', return_value=usage(20*c.GIB, 11*c.GIB, 9*c.GIB)):
            self.assertEqual(c.available_bytes('out.sqlite'), 7*c.GIB)
        with patch.object(c.shutil, 'disk_usage', return_value=usage(20*c.GIB, 19*c.GIB, c.GIB)):
            self.assertEqual(c.available_bytes('out.sqlite'), 0)

    def test_zstd_archive_with_same_verified_sqlite_bytes(self):
        import hashlib, shutil, sqlite3, subprocess, tempfile
        from pathlib import Path
        from unittest.mock import patch
        if not shutil.which('zstd'):
            self.skipTest('zstd command unavailable')
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); source=root/'source.sqlite'; target=root/'out.sqlite'
            with sqlite3.connect(source) as db:
                db.execute('CREATE TABLE proof(value text)'); db.execute('INSERT INTO proof VALUES(?)',('example'*10000,))
            archive=root/'source.sqlite.zst'
            subprocess.run(['zstd','-q','--long=27','-5','-T2',str(source),'-o',str(archive)],check=True)
            expected=hashlib.sha256(archive.read_bytes()).hexdigest()
            with patch.object(c,'available_bytes',return_value=source.stat().st_size):
                c.expand_verified(archive,target,expected)
            self.assertEqual(source.read_bytes(),target.read_bytes())
