"""Explicit read-only Superlab audit of a trusted Eaverse delta pair.

Full-checkpoint production selection remains unchanged. The receipt digest must
come from an independently trusted publication, never from the delta itself.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from . import eaverse_delta_reader as reader


def verified_receipt(path, expected_sha256):
    if not isinstance(expected_sha256, str) or not reader.SHA.fullmatch(expected_sha256):
        raise ValueError('invalid trusted receipt digest')
    with Path(path).open('rb') as src:
        raw = src.read(4097)
    if len(raw) > 4096 or hashlib.sha256(raw).hexdigest() != expected_sha256:
        raise ValueError('delta receipt size or digest mismatch')
    def unique(pairs):
        result = {}
        for k, v in pairs:
            if k in result:
                raise ValueError('duplicate delta receipt key')
            result[k] = v
        return result
    return json.loads(raw, object_pairs_hook=unique)


def audit_pair(anchor, delta, receipt_path, receipt_sha256, *, scratch):
    receipt = verified_receipt(receipt_path, receipt_sha256)
    usage = shutil.disk_usage(scratch)
    limit = max(0, usage.free - max(reader.GIB, usage.total // 10))
    with tempfile.TemporaryDirectory(prefix='qs-eaverse-delta-', dir=scratch) as root:
        target = Path(root) / 'source.sqlite'
        sha = reader.restore_pair(anchor, delta, target, receipt, max_bytes=limit)
        from .eaverse_coverage import inspect_db
        report = inspect_db(target)
    report['source_delta_contract'] = {
        'schema': reader.SCHEMA, 'receipt_sha256': receipt_sha256,
        'anchor_archive_sha256': receipt['base_archive_sha256'],
        'delta_archive_sha256': receipt['delta_sha256'],
        'target_sqlite_sha256': sha,
    }
    return report


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('anchor', 'delta', 'receipt', 'out'):
        p.add_argument('--' + key, type=Path, required=True)
    p.add_argument('--receipt-sha256', required=True)
    p.add_argument('--scratch', type=Path, default=Path(tempfile.gettempdir()))
    args = p.parse_args()
    if args.out.exists():
        raise FileExistsError(args.out)
    report = audit_pair(args.anchor, args.delta, args.receipt, args.receipt_sha256, scratch=args.scratch)
    encoded = json.dumps(report, indent=2, allow_nan=False) + '\n'
    with args.out.open('x', encoding='utf8') as out:
        out.write(encoded)
    if report['counts'].get('invalid'):
        raise SystemExit('INVALID_EAVERSE_EVIDENCE')


if __name__ == '__main__':
    main()
