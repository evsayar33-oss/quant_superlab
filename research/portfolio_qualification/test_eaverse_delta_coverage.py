import hashlib
import json
from pathlib import Path
import shutil
import sqlite3
import struct
import subprocess
import tempfile
import unittest

from research.portfolio_qualification import eaverse_delta_reader as reader
from research.portfolio_qualification import eaverse_delta_coverage as delta


def fixture(root):
    base, target = root/'base.sqlite', root/'target.sqlite'
    with sqlite3.connect(base) as db:
        db.execute('CREATE TABLE attempts(policy TEXT)')
        db.execute('CREATE TABLE event_trials(calendar TEXT)')
        db.execute("INSERT INTO attempts VALUES('')")
    shutil.copyfile(base, target)
    with sqlite3.connect(target) as db:
        db.execute("INSERT INTO event_trials VALUES('')")
    b, t = base.read_bytes(), target.read_bytes()
    header = dict(block_size=4096, base_bytes=len(b), target_bytes=len(t),
                  base_sha256=reader.digest(base), target_sha256=reader.digest(target))
    encoded = json.dumps(header).encode()
    raw = reader.MAGIC + struct.pack('>I', len(encoded)) + encoded
    for i in range(0, len(t), 4096):
        block = t[i:i+4096]
        raw += b'R'+struct.pack('>Q',i) if block == b[i:i+4096] else b'D'+block
    a, d = root/'anchor.zst', root/'delta.zst'
    for p, data in ((a,b),(d,raw)):
        p.write_bytes(subprocess.check_output(['zstd','-q','-c'], input=data))
    receipt = dict(schema=reader.SCHEMA, **header, base_archive_bytes=a.stat().st_size,
                   base_archive_sha256=reader.digest(a), delta_bytes=d.stat().st_size,
                   delta_sha256=reader.digest(d))
    r = root/'receipt.json'; r.write_text(json.dumps(receipt))
    return a, d, target, r, receipt


class ReceiptTests(unittest.TestCase):
    def test_digest_and_duplicate_keys(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)/'receipt.json'; p.write_bytes(b'{"a":1}')
            self.assertEqual(delta.verified_receipt(p, reader.digest(p)), {'a':1})
            with self.assertRaises(ValueError):
                delta.verified_receipt(p, '0'*64)
            p.write_bytes(b'{"a":1,"a":2}')
            with self.assertRaises(ValueError):
                delta.verified_receipt(p, reader.digest(p))
            p.write_bytes(b' '*4097)
            with self.assertRaises(ValueError):
                delta.verified_receipt(p, reader.digest(p))


@unittest.skipUnless(shutil.which('zstd'), 'zstd required')
class DeltaTests(unittest.TestCase):
    def test_exact_restore_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); a,d,t,r,receipt = fixture(root); out=root/'out.sqlite'
            self.assertEqual(reader.restore_pair(a,d,out,receipt,max_bytes=1024**2),reader.digest(t))
            self.assertEqual(out.read_bytes(),t.read_bytes())
            with self.assertRaises(FileExistsError):
                reader.restore_pair(a,d,out,receipt,max_bytes=1024**2)

    def test_corruption_and_budget_fail_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); a,d,t,r,receipt = fixture(root); out=root/'out.sqlite'
            for change, limit in (({'target_sha256':'0'*64},1024**2), ({'target_bytes':True},1024**2), ({},1)):
                with self.assertRaises(ValueError):
                    reader.restore_pair(a,d,out,{**receipt,**change},max_bytes=limit)
                self.assertFalse(out.exists())
            d.write_bytes(b'bad')
            with self.assertRaises(ValueError):
                reader.restore_pair(a,d,out,receipt,max_bytes=1024**2)
            self.assertFalse(out.exists())

    def test_actual_superlab_inspector_parity(self):
        from research.portfolio_qualification.eaverse_coverage import inspect_db
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); a,d,t,r,receipt = fixture(root)
            report = delta.audit_pair(a,d,r,reader.digest(r),scratch=root)
            proof = report.pop('source_delta_contract')
            self.assertEqual(report, inspect_db(t))
            self.assertEqual(proof['target_sqlite_sha256'],reader.digest(t))
            self.assertEqual(report['counts']['archived_not_replayed'],2)
            self.assertFalse(report['central_lab_accept'] or report['paper_approved'] or report['live_allowed'])
