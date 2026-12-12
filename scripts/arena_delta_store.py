"""Optional lossless Arena delta store. All failures fall back to complete cache.

The immutable base remains a v1 content cache. A v2 pointer identifies exact
scope, day, base bytes, target bytes and patch bytes. Recovered targets are
installed only after complete path/mode/file checksum verification. No remote
cache, evidence, PAPER state or Git history is removed.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import tempfile
import time

from scripts.arena_cache_delta import archive, compress, patch, recover, unpack, MAX_TAR
from scripts.arena_cache_snapshot import fingerprint
from scripts.arena_content_cache import SCOPE, DIGEST, valid_day, keys, emit, quarantine, read_pointer as read_full_pointer

SCHEMA = 'arena-delta-pointer-v2'
MAX_POINTER = 4096
MAX_PATCH_RATIO = 0.50
MAX_PREPARE_SECONDS = 30
MAX_RESTORE_SECONDS = 20
MAX_BASE_AGE_DAYS = 7


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def exact(d):
    return isinstance(d,str) and bool(DIGEST.fullmatch(d))


def identity(obj):
    fields={'schema','scope','day','base_day','base_digest','base_tar_sha','target_digest',
            'patch_sha','patch_bytes','target_tar_bytes'}
    if not isinstance(obj,dict) or set(obj)!=fields or obj['schema']!=SCHEMA:
        raise ValueError('invalid delta manifest')
    scope, day, base_day = obj['scope'], obj['day'], obj['base_day']
    base, target, patch_sha = obj['base_digest'],obj['target_digest'],obj['patch_sha']
    n, target_bytes=obj['patch_bytes'],obj['target_tar_bytes']
    if (not isinstance(scope,str) or not SCOPE.fullmatch(scope) or not valid_day(day)
            or not valid_day(base_day) or base_day>day or not all(exact(x) for x in (base,target,obj['base_tar_sha']))
            or type(n) is not int or type(target_bytes) is not int or not 0<target_bytes<=MAX_TAR):
        raise ValueError('invalid delta identity')
    if base==target:
        if n!=0 or patch_sha!='identity':raise ValueError('invalid identity patch')
    elif not exact(patch_sha) or not 0<n<=MAX_TAR:
        raise ValueError('invalid patch identity')
    tf=scope.split('-')[0]
    key=f'arena-delta-v2-{tf}-{base}-{target}-{patch_sha}' if n else ''
    pointer_key=f'arena-delta-pointer-v2-{scope}-{day}-{base}-{target}-{patch_sha}'
    return {'base_key':keys(scope,base_day,base)[0],'key':key,'pointer_key':pointer_key,
            'day':day,'digest':target,'patch_bytes':n,'base_digest':base,'base_day':base_day}


def atomic_json(path,obj):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    if path.is_symlink() or path.parent.is_symlink():raise ValueError('unsafe pointer location')
    tmp=path.with_suffix('.tmp');tmp.write_text(json.dumps(obj,separators=(',',':'))+'\n');tmp.replace(path)


def read_json(path):
    path=Path(path)
    if path.is_symlink() or path.parent.is_symlink() or path.stat().st_size>MAX_POINTER:
        raise ValueError('invalid pointer path or size')
    return json.loads(path.read_text())


def read_pointer(path,scope,day,matched):
    obj=read_json(path);out=identity(obj)
    if obj['scope']!=scope or not valid_day(day) or obj['day']>day or out['pointer_key']!=matched:
        raise ValueError('pointer scope/day/key mismatch')
    return obj,out


def prefer_delta(delta_day, full_pointer, scope, day, matched, delta_digest=None):
    """A newer full snapshot published on fallback must supersede an old delta."""
    if not valid_day(delta_day): raise ValueError('invalid delta day')
    try:
        full = read_full_pointer(full_pointer, scope, day, matched)
    except (OSError,ValueError,TypeError,KeyError):
        return True
    return full['day'] < delta_day or (full['day'] == delta_day and (delta_digest is None or full['digest'] == delta_digest))


def capture_base(root,work,scope,day,expected):
    """Use only a complete verified v1 snapshot; keep canonical base local."""
    work=Path(work);work.mkdir(parents=True,exist_ok=True)
    if not SCOPE.fullmatch(scope) or not valid_day(day) or not exact(expected):
        raise ValueError('invalid base identity')
    base=work/'base.tar';base_tmp=work/'base.tmp'
    (work/'base.json').unlink(missing_ok=True)
    if archive(root,base_tmp)!=expected:raise ValueError('base digest mismatch')
    base_tmp.replace(base)
    meta={'scope':scope,'day':day,'digest':expected,'tar_sha':digest(base)}
    atomic_json(work/'base.json',meta)
    return meta


def prepare(root,work,payload,pointer,scope,day):
    """Encode a new target only when the total saving is substantial."""
    work,payload,pointer=Path(work),Path(payload),Path(pointer)
    start=time.monotonic()
    meta=read_json(work/'base.json')
    if (set(meta)!={'scope','day','digest','tar_sha'} or not isinstance(meta['scope'],str)
            or not SCOPE.fullmatch(meta['scope']) or meta['scope'].split('-')[0]!=scope.split('-')[0]
            or not SCOPE.fullmatch(scope) or not valid_day(day) or not valid_day(meta['day'])
            or meta['day']>day or not exact(meta['digest']) or not exact(meta['tar_sha'])):
        raise ValueError('invalid or wrong timeframe base')
    if (datetime.strptime(day,'%Y%m%d')-datetime.strptime(meta['day'],'%Y%m%d')).days>=MAX_BASE_AGE_DAYS:
        # Rebase through the already verified full-cache path, retaining a
        # recent full seed for other native workflows using the legacy prefix.
        raise ValueError('periodic complete snapshot rebase due')
    base=work/'base.tar'
    if base.stat().st_size>MAX_TAR or digest(base)!=meta['tar_sha']:raise ValueError('local base mismatch')
    # Exact content/mode/path identity means the deterministic canonical tar
    # already exists as the verified base. Avoid rewriting and re-reading it.
    target_digest=fingerprint(root)
    target=work/'target.tar'
    if target_digest==meta['digest']:
        target_bytes=base.stat().st_size
    else:
        archive(root,target,expected=target_digest)
        target_bytes=target.stat().st_size
    obj={'schema':SCHEMA,'scope':scope,'day':day,'base_day':meta['day'],'base_digest':meta['digest'],
         'base_tar_sha':meta['tar_sha'],'target_digest':target_digest,'target_tar_bytes':target_bytes,
         'patch_sha':'identity','patch_bytes':0}
    # Pointer alone is sufficient when the restored and updated contents match.
    if target_digest!=meta['digest']:
        payload.mkdir(parents=True,exist_ok=True)
        if payload.is_symlink():raise ValueError('unsafe patch location')
        delta=payload/'patch.zst'
        full=work/'target.zst'
        compress(target,full);patch(base,target,delta)
        obj['patch_sha'],obj['patch_bytes']=digest(delta),delta.stat().st_size
        if obj['patch_bytes']+MAX_POINTER>MAX_PATCH_RATIO*full.stat().st_size:
            raise ValueError('delta not substantially smaller than full snapshot')
        recovered=work/'verify.tar'
        recover(base,delta,recovered)
        if recovered.stat().st_size!=target.stat().st_size or digest(recovered)!=digest(target):
            raise ValueError('local patch round trip failed')
        with tempfile.TemporaryDirectory(dir=work) as temp:
            unpack(recovered,Path(temp)/'cache',target_digest)
        print(f'ARENA_DELTA_PREPARE scope={scope} full_bytes={full.stat().st_size} patch_bytes={obj["patch_bytes"]} verified=true')
    else:
        print(f'ARENA_DELTA_PREPARE scope={scope} identity=true patch_bytes=0 verified=true')
    if time.monotonic()-start>MAX_PREPARE_SECONDS:raise ValueError('delta preparation latency exceeded')
    out=identity(obj);atomic_json(pointer,obj)
    return out


def reconstruct(root,work,payload,pointer,scope,day,matched):
    """Rebuild target from exact v1 base + optional immutable delta, then install."""
    root,work,payload=Path(root),Path(work),Path(payload)
    start=time.monotonic()
    obj,out=read_pointer(pointer,scope,day,matched)
    if fingerprint(root)!=obj['base_digest']:raise ValueError('remote base digest mismatch')
    meta=capture_base(root,work,scope,obj['base_day'],obj['base_digest'])
    base=work/'base.tar'
    if meta['tar_sha']!=obj['base_tar_sha']:raise ValueError('canonical base mismatch')
    if obj['patch_bytes']:
        delta=payload/'patch.zst'
        if (delta.is_symlink() or delta.stat().st_size!=obj['patch_bytes'] or digest(delta)!=obj['patch_sha']):
            raise ValueError('remote patch checksum mismatch')
        target=work/'restored.tar';recover(base,delta,target)
        if target.stat().st_size!=obj['target_tar_bytes']:raise ValueError('target tar size mismatch')
        # Never install partial output. The old disposable base is retained until
        # the new cache has passed complete path/mode/byte verification.
        with tempfile.TemporaryDirectory(prefix='arena-delta-install-',dir=root.parent) as temp:
            recovered=Path(temp)/'recovered';backup=Path(temp)/'base'
            unpack(target,recovered,obj['target_digest'])
            if time.monotonic()-start>MAX_RESTORE_SECONDS:raise ValueError('delta restore latency exceeded')
            root.rename(backup)
            try:recovered.rename(root)
            except BaseException:
                backup.rename(root)
                raise
    elif base.stat().st_size!=obj['target_tar_bytes']:
        raise ValueError('identity size mismatch')
    if fingerprint(root)!=obj['target_digest']:raise ValueError('installed cache digest mismatch')
    print(f'ARENA_DELTA_RESTORE scope={scope} digest={obj["target_digest"]} patch_bytes={obj["patch_bytes"]} verified=true')
    return {**out,'valid':'true'}


def cli():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['capture','prepare','read','reconstruct','reset','prefer'])
    p.add_argument('--scope',default='');p.add_argument('--day',default='');p.add_argument('--digest',default='');p.add_argument('--matched',default='')
    p.add_argument('--delta-day',default='');p.add_argument('--delta-digest',default='');p.add_argument('--full-pointer',type=Path,default=Path('data/arena-cache-pointer/pointer.json'))
    p.add_argument('--root',type=Path,default=Path('data/cache'))
    p.add_argument('--work',type=Path,default=Path(os.environ.get('RUNNER_TEMP',tempfile.gettempdir()))/'arena-delta-work')
    p.add_argument('--payload',type=Path,default=Path('data/arena-delta-payload'))
    p.add_argument('--pointer',type=Path,default=Path('data/arena-delta-pointer/pointer.json'))
    a=p.parse_args()
    if a.action=='reset':
        # Only known local disposable working data, never remote storage.
        (a.work/'base.json').unlink(missing_ok=True)
        quarantine(a.root)
        return
    try:
        if a.action=='capture':
            capture_base(a.root,a.work,a.scope,a.day,a.digest);emit({'captured':'true'})
        elif a.action=='prepare':emit(prepare(a.root,a.work,a.payload,a.pointer,a.scope,a.day))
        elif a.action=='read':emit(read_pointer(a.pointer,a.scope,a.day,a.matched)[1])
        elif a.action=='prefer':emit({'use_delta':str(prefer_delta(a.delta_day,a.full_pointer,a.scope,a.day,a.matched,a.delta_digest)).lower()})
        else:emit(reconstruct(a.root,a.work,a.payload,a.pointer,a.scope,a.day,a.matched))
    except Exception as exc:
        # Optional optimization, not a research gate. The composite retains the
        # complete cache route. No exception detail containing a path/key escapes.
        print(f'ARENA_DELTA_FALLBACK action={a.action} reason={type(exc).__name__}')
        if a.action in ('capture','reconstruct'):(a.work/'base.json').unlink(missing_ok=True)


if __name__=='__main__':cli()
