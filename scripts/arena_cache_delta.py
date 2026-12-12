"""Bounded, lossless deterministic Arena cache archive and Zstandard patch benchmark.

Cache only; no research state or trading input is modified. Every recovery is
checked against the original path/mode/file SHA-256 fingerprint. A patch is never
accepted on size alone. No third-party Python packages are needed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import resource
import subprocess
import tarfile
import tempfile
import time

from scripts.arena_cache_snapshot import fingerprint

MIB = 1024 ** 2
MAX_RAW = 512 * MIB
MAX_FILES = 40000
MAX_TAR = MAX_RAW + 64 * MIB
MAX_SECONDS = 45


def archive(root, dest, *, expected=None):
    root, dest = Path(root), Path(dest)
    if expected is None:
        expected = fingerprint(root)
    nfiles, total = 0, 0
    with tarfile.open(dest, 'w', format=tarfile.PAX_FORMAT) as tar:
        for path in sorted(root.rglob('*')):
            st = path.lstat()
            if stat.S_ISDIR(st.st_mode):
                continue
            if not stat.S_ISREG(st.st_mode):
                raise ValueError('unsupported cache entry')
            nfiles += 1
            total += st.st_size
            if nfiles > MAX_FILES or total > MAX_RAW:
                raise ValueError('cache archive bound exceeded')
            info = tarfile.TarInfo(path.relative_to(root).as_posix())
            info.size, info.mode = st.st_size, stat.S_IMODE(st.st_mode)
            with path.open('rb') as f:
                tar.addfile(info, f)
    if nfiles < 1 or dest.stat().st_size > MAX_TAR or fingerprint(root) != expected:
        raise ValueError('cache changed or archive bound exceeded')
    return expected


def unpack(source, root, expected):
    root, source = Path(root), Path(source)
    if root.exists() or root.is_symlink() or source.stat().st_size > MAX_TAR:
        raise ValueError('unsafe destination or archive size')
    root.mkdir(parents=True)
    total, names = 0, set()
    with tarfile.open(source, 'r:') as tar:
        for info in tar:
            name = PurePosixPath(info.name)
            if (not info.isfile() or not name.parts or name.is_absolute() or '..' in name.parts
                    or name.as_posix() != info.name or info.name in names or info.size < 0):
                raise ValueError('unsafe archive member')
            names.add(info.name)
            total += info.size
            if len(names) > MAX_FILES or total > MAX_RAW:
                raise ValueError('cache extraction bound exceeded')
            dest = root.joinpath(*name.parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(info) as inp, dest.open('xb') as out:
                while block := inp.read(1024 * 1024):
                    out.write(block)
            dest.chmod(info.mode & 0o7777)
    if not names or fingerprint(root) != expected:
        raise ValueError('recovered cache fingerprint mismatch')


def zstd(*args):
    def limit():
        resource.setrlimit(resource.RLIMIT_FSIZE, (MAX_TAR, MAX_TAR))
        # The CLI's -M flag in patch mode incorrectly clamps the decoder's
        # window to the smaller reference size on actual growing Arena data.
        # Bound the independent process instead; no unbounded output or RAM.
        cap = 3 * 1024**3
        resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    subprocess.run(['zstd', '-q', '-T1', *map(str, args)], check=True, timeout=MAX_SECONDS, preexec_fn=limit)


def compress(source, dest):
    zstd('-3', '-f', source, '-o', dest)


def patch(base, target, dest):
    if max(Path(base).stat().st_size, Path(target).stat().st_size) > MAX_TAR:
        raise ValueError('patch input exceeds bound')
    zstd('-5', '--patch-from=' + str(base), '-f', target, '-o', dest)


def recover(base, delta, dest):
    # zstd patch identities are always checked by the full fingerprint after
    # decoding; never trust a delta merely because the codec exited successfully.
    if Path(base).stat().st_size > MAX_TAR or Path(delta).stat().st_size > MAX_TAR:
        raise ValueError('patch input exceeds bound')
    # The target may be larger than its base. Permit a 1 GiB frame window
    # (both input and output remain bounded below 576 MiB).
    zstd('-d', '--patch-from=' + str(base), '--long=30', '-f', delta, '-o', dest)
    if Path(dest).stat().st_size > MAX_TAR:
        raise ValueError('patch output exceeds bound')


def file_overlap(roots):
    hashes, raw, sizes, count = {}, 0, [], 0
    for root in roots:
        size = 0
        for path in sorted(Path(root).rglob('*')):
            if not path.is_file() or path.is_symlink():
                continue
            with path.open('rb') as f:
                digest = hashlib.file_digest(f, 'sha256').hexdigest()
            n = path.stat().st_size
            raw += n
            size += n
            count += 1
            hashes.setdefault(digest, n)
        sizes.append(size)
    return {'files': count, 'unique_files': len(hashes), 'raw_bytes': raw,
            'unique_file_bytes': sum(hashes.values()), 'snapshot_sizes': sizes}


def benchmark(root, output):
    root, output = Path(root), Path(output)
    names = [f'{period}-{side}' for period in ('previous', 'current') for side in ('both', 'long', 'short')]
    roots = {n: root / n for n in names if (root / n).is_dir()}
    if len(roots) != len(names):
        raise ValueError('all six exact scope/time snapshots required')
    with tempfile.TemporaryDirectory(dir=root) as temp:
        work = Path(temp)
        meta = {}
        for name, folder in roots.items():
            tar = work / (name + '.tar')
            digest = archive(folder, tar)
            full = work / (name + '.zst')
            compress(tar, full)
            meta[name] = {'sha256': digest, 'tar_bytes': tar.stat().st_size, 'full_bytes': full.stat().st_size}
        pairs = []
        # Cross-scope anchors and the same scope on two actual recorded dates.
        for base in names[:3] + names[3:]:
            targets = names[3:] if base.startswith('previous-') else [n for n in names[3:] if n != base]
            for target in targets:
                delta, restored = work/'diff.zst', work/'recovered.tar'
                a, b = work/(base+'.tar'), work/(target+'.tar')
                t = time.monotonic()
                patch(a,b,delta)
                encoded = time.monotonic()-t
                t=time.monotonic()
                recover(a,delta,restored)
                dest=Path(tempfile.mkdtemp(dir=work))/'cache'
                unpack(restored,dest,meta[target]['sha256'])
                decoded=time.monotonic()-t
                import shutil
                shutil.rmtree(dest.parent)
                pairs.append({'base':base,'target':target,'patch_bytes':delta.stat().st_size,
                    'full_bytes':meta[target]['full_bytes'],'encode_seconds':round(encoded,3),
                    'restore_seconds':round(decoded,3),'verified':True})
        baseline=sum(v['full_bytes'] for v in meta.values())
        # Compare actual strategies over these two dates: one stable shared base
        # per timeframe, independent bases per scope, and best base for only
        # current scopes. Include each full anchor exactly once.
        shared=[]
        for base in names[:3]:
            # Keep other prior snapshots intact; only current delta replaces full.
            shared.append({'base':base,'bytes': sum(meta[n]['full_bytes'] for n in names[:3])+sum(p['patch_bytes'] for p in pairs if p['base']==base and p['target'] in names[3:])})
        per_scope=sum(meta[n]['full_bytes'] for n in names[:3])+sum(p['patch_bytes'] for p in pairs if p['base'].removeprefix('previous-')==p['target'].removeprefix('current-') and p['base'].startswith('previous-'))
        current=sum(meta[n]['full_bytes'] for n in names[3:])
        current_options=[{'base':n,'bytes':meta[n]['full_bytes']+sum(p['patch_bytes'] for p in pairs if p['base']==n)} for n in names[3:]]
        result={'schema':'arena-delta-benchmark-v1','full_bytes':baseline,'snapshots':meta,'pairs':pairs,
                'same_scope_two_day_bytes':per_scope,'shared_two_day':shared,'current_full_bytes':current,
                'current_shared':current_options,'file_overlap':file_overlap(roots.values())}
        output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
        print('ARENA_DELTA_BENCHMARK '+json.dumps(result,sort_keys=True,separators=(',',':')))
        return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    benchmark(args.root,args.output)


if __name__=='__main__':
    main()
