"""Federated, read-only strategy evidence library. No decisions or orders.

The persistent catalog contains locators and checksums, never duplicated market
series. Public workflows are incapable of querying private projects. Expensive
archive reads happen on demand; partial coverage is explicit, never a pass.
"""
from __future__ import annotations

import argparse
import base64
import csv
import gzip
import hashlib
import io
import json
import math
import os
import re
import shutil
import sqlite3
import statistics
import tempfile
import time
import zlib
import zipfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from . import eaverse_coverage as ev
from .mesh import NATIVE_SOURCES
from .library_scope import SCANNERS, retired_snapshot

OWNER = 'evsayar33-oss'
# A supported read-only summary contract does not mean a local mesh publisher exists.
LOCAL_MESH_PRODUCERS=set(NATIVE_SOURCES)-set(SCANNERS)-{'temel_islem'}
# Preserve source-owned library aliases; no decision propagation or acceptance.
LIBRARY_SOURCES = {**NATIVE_SOURCES, 'temel_islem': (
    ('forward_coverage', 'research/forward-evidence', 'coverage/latest.json', True),
    ('prospective', 'research/forward-evidence', 'research_reviews/prospective/latest.json', True),
)}
LIBRARY_SOURCES.update({repo: (('latest', 'fsi-state', 'latest.json', True),
                               ('checkpoint', 'fsi-state', 'checkpoint.json', True)) for repo in SCANNERS})
PRIVATE = {'us_f1_bot'}  # never probe/export this repository in a public job
MIB = 1024**2
GIB = 1024**3
SHA = re.compile(r'^[0-9a-f]{40}$')
HASH = re.compile(r'^[0-9a-f]{64}$')
SCHEMA = 'QS.strategy_evidence_library.v1'
PANEL = re.compile(r'paper-panel-\d{12}-\d{4}-([0-9a-f]{64})\.json(?:\.gz)?')
EAR_BRANCH = 'research/v18-adaptive-evidence'
EAR_MANIFEST = 'research_archive/v18/ledger/archive_manifest.json'
EAR_TAG = 'v18-evidence-archive-v1'
GUARDIAN_TAG = re.compile(r'^evidence-archive-[0-9]+$')
GUARDIAN_FILE = re.compile(r'^artifact-([0-9]+)\.(json|zip)$')
MAX_DOCUMENT = 64*MIB
MAX_RESULT_RECORD = 128*1024
# These are source-owned evidence locations, not a new trading strategy.
EXTRA = {
    'quant_superlab': {'research/full-grid-evidence': ('evidence/full_grid/receipts-', 'evidence/full_grid/catalog.json',
                       'evidence/full_grid/progress.json','evidence/full_grid/coverage-audit.json','evidence/full_grid/research-cycle-latest.json','evidence/native_challenger/','evidence/full_grid/factor-expansion/'),
                       '@default': ('decisions/evidence/',)},
    'temel_islem': {'research/forward-evidence': ('research_reviews/positive_index/',)},
    'temel_eaverse': {'@default': ('state/coverage_forward/events/', 'state/coverage_cross_v1/events/',
                                  'state/forward_ledger.jsonl', 'state/fusion_decisions.jsonl', 'research_manifest.json')},
    'early_accumulation_radar': {EAR_BRANCH: (EAR_MANIFEST, 'research_archive/v18/catalog.json'),
                                'research/v18-forward-universe': ('research_archive/v18_forward_universe/',)},
    'global_capital_radar': {'@default': ('history/adaptive_results.json','history/adaptive_forward_ledger.json',
                                         'history/adaptive_independent_ledger.json','history/native_research/')},
    'bist_orderflow_quant': {'@default': ('backtest_report.json','VERIFY_RESULTS.json'),
                            'research/bist-short-history-forward': ('research_state/short_history/',)},
    'h054_spot_bot': {'research/native-bitget-challenger': ('native-challenger/',)},
    'islem_onerisi_alarmi': {'@default': ('results/', 'reports/RESEARCH_REPORT.md')},
    'federal-incentive-radar': {'data': ('h083_',)},
    'tier1_quant_terminal': {'reports': ('validation_reports/',),'state': ('challenger_report.json',)},
}
EXTRA.update({repo: {'fsi-state': ('receipts/',)} for repo in SCANNERS})
# Do not index raw historical candles, cache, live order state beyond the
# existing source-native contracts, or binary model blobs.
EXT = ('.json', '.jsonl', '.csv', '.md', '.yaml')
POSITIVE = {'ACCEPT','DISCOVERY_PROMISING','FORWARD_REPLICATED_RESEARCH_ONLY',
            'STRATEGY_FORWARD_REPLICATED_RESEARCH_ONLY','POSITIVE','PAPER_POSITIVE','FORWARD_POSITIVE'}
FAIL_MARKERS = ('REJECT','FAIL','LOSS','RUIN','MISMATCH','INVALID','BLOCKED','NOT_REPLICATED',
                'NO_DEMONSTRATED','INSUFFICIENT','NO_TRADE','MISSING','PAUSED','MISSED_EVENTS','FALSE_ALARMS')
METRIC = {'net','net_return','net_return_pct','return_pct','net_pnl','pnl','stress_mean','net_mean',
          'net_expectancy','matched_stress_excess','profit_pct','net_pct'}
IDENTITY = {'id','rule_id','hypothesis_id','strategy_id','lock_id','sequence','asset','symbol','ticker','market','strategy','method','rule','spec'}
STATUS_KEYS = ('verdict','status','outcome','reason','decision','qualification','gate_status')


def canonical(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode()


def digest(x):
    return hashlib.sha256(canonical(x)).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def required_sha(s, pattern=HASH):
    if not isinstance(s,str) or not pattern.fullmatch(s):raise ValueError('INVALID_SOURCE_HASH')
    return s


class GitHub:
    def __init__(self, token=None):self.token=token
    def api(self, path):
        if not path.startswith('repos/'+OWNER+'/'):raise ValueError('UNTRUSTED_API_PATH')
        repo=path.split('/')[2]
        if repo not in LIBRARY_SOURCES or repo in PRIVATE:raise ValueError('PRIVATE_OR_UNKNOWN_SOURCE')
        headers={'User-Agent':'QS-strategy-evidence-library','Accept':'application/vnd.github+json'}
        if self.token:headers['Authorization']='Bearer '+self.token
        for attempt in range(3):
            try:
                with urlopen(Request('https://api.github.com/'+path,headers=headers),timeout=30) as r:
                    data=r.read(32*MIB+1)
                break
            except HTTPError as exc:
                if attempt==2 or exc.code not in (429,500,502,503,504):raise
            except (URLError,TimeoutError):
                if attempt==2:raise
            time.sleep(2**attempt)
        if len(data)>32*MIB:raise ValueError('SOURCE_METADATA_CAPACITY')
        return json.loads(data)
    def download(self,url,path,size,sha=None,blob=None):
        # Only pinned public Git blobs or source-owned release assets; never
        # forward a token to a download host or to an arbitrary input URL.
        prefix=('https://raw.githubusercontent.com/'+OWNER+'/', 'https://github.com/'+OWNER+'/')
        if not url.startswith(prefix) or url.split('/')[4] not in LIBRARY_SOURCES or url.split('/')[4] in PRIVATE:raise ValueError('UNTRUSTED_DOWNLOAD')
        if type(size) is not int or size<0 or size>ev.available_bytes(path):raise ValueError('MEASURED_DISK_CAPACITY')
        h=hashlib.sha256();g=hashlib.sha1(f'blob {size}\0'.encode())
        try:
            with urlopen(Request(url,headers={'User-Agent':'QS-strategy-evidence-library'}),timeout=60) as r,path.open('xb') as f:
                n=0
                while chunk:=r.read(1024*1024):
                    n+=len(chunk)
                    if n>size:raise ValueError('SOURCE_SIZE_MISMATCH')
                    h.update(chunk);g.update(chunk);f.write(chunk)
            if n!=size or sha and h.hexdigest()!=sha or blob and g.hexdigest()!=blob:
                raise ValueError('SOURCE_CONTENT_HASH_MISMATCH')
            return h.hexdigest()
        except BaseException:
            path.unlink(missing_ok=True);raise


def repository_api(repo):return f'repos/{OWNER}/{repo}'


def branch_tree(api, repo, ref):
    obj=api.api(repository_api(repo)+'/commits/'+quote(ref,safe=''))
    pin=required_sha(obj['sha'],SHA)
    tree=api.api(repository_api(repo)+'/git/trees/'+pin+'?recursive=1')
    return pin, {r['path']:r for r in tree['tree'] if r.get('type')=='blob'}, bool(tree.get('truncated'))


def blob_locator(repo,ref,pin,path,row):
    return {'kind':'git_blob','repo':repo,'ref':ref,'commit':pin,'path':path,
            'git_blob_sha1':required_sha(row['sha'],SHA),'bytes':row['size'],
            'url':f'https://github.com/{OWNER}/{repo}/blob/{pin}/{quote(path,safe="/")}',
            'download':f'https://raw.githubusercontent.com/{OWNER}/{repo}/{pin}/{quote(path,safe="/")}'}


def release_locator(repo,tag,asset,sha,kind):
    return {'kind':kind,'repo':repo,'tag':tag,'name':asset['name'],'bytes':asset['size'],
            'sha256':required_sha(sha),'url':f'https://github.com/{OWNER}/{repo}/releases/download/{tag}/{asset["name"]}'}


class EaversePinnedAssetUnavailable(OSError):
    """The selected immutable release asset is gone or no longer reachable."""


def download_eaverse_pin(api, loc, path):
    try:
        api.download(loc['url'],path,loc['bytes'],sha=loc['sha256'])
    except HTTPError as exc:
        if exc.code not in (404,410):raise
        # A supplied catalog names exact historical evidence. Never swap in a
        # newer release behind its SHA. Rerun without the catalog for a fresh pin.
        raise EaversePinnedAssetUnavailable(str(exc.code)) from exc


def forecast(points, threshold):
    """Use dated measurements, Theil-Sen median slope + recent fast growth.

    Never turn missing samples into zero or assume a full cache is permanent.
    The faster positive slope is an early-warning estimate, not a guarantee.
    """
    pts=sorted({x['at']:x['bytes'] for x in points if type(x.get('bytes')) is int and x['bytes']>=0}.items())
    if not pts:return {'status':'UNKNOWN','limit':threshold}
    dates=[datetime.fromisoformat(t.replace('Z','+00:00')).timestamp()/86400 for t,_ in pts]
    slopes=[(pts[j][1]-pts[i][1])/(dates[j]-dates[i]) for i in range(len(pts)) for j in range(i+1,len(pts)) if dates[j]-dates[i]>=.25]
    recent=[(pts[j][1]-pts[j-1][1])/(dates[j]-dates[j-1]) for j in range(max(1,len(pts)-4),len(pts)) if dates[j]-dates[j-1]>=.25]
    med=statistics.median(slopes) if slopes else None;fast=max([0,med or 0,*recent])
    current=pts[-1][1];days=0 if current>=threshold else round((threshold-current)/fast,2) if fast>0 else None
    return {'status':'AT_WARNING' if current>=threshold else 'PROJECTED_WITHIN_30_DAYS' if days is not None and days<=30 else 'BELOW_WARNING',
            'bytes':current,'limit':threshold,'samples':len(pts),'median_bytes_per_day':med,
            'conservative_bytes_per_day':fast if slopes else None,'estimated_days':days}


def pages(api,path):
    """Enumerate immutable archive transport metadata; no ZIP payload downloads."""
    delim='&' if '?' in path else '?';page=1;seen=set()
    while True:
        rows=api.api(path+delim+'per_page=100&page='+str(page))
        if not isinstance(rows,list):raise ValueError('ARCHIVE_PAGINATION_SCHEMA')
        for r in rows:
            if r['id'] in seen:raise ValueError('ARCHIVE_PAGINATION_DUPLICATE')
            seen.add(r['id']);yield r
        if len(rows)<100:return
        page+=1


def api_asset_sha(asset):
    h=asset.get('digest') or ''
    return required_sha(h.removeprefix('sha256:')) if h.startswith('sha256:') else None


def guardian_sources(api,repo,archive_id=None):
    path=repository_api(repo)+'/releases'
    releases=[api.api(path+'/tags/evidence-archive-'+str(int(archive_id)//500))] if archive_id else pages(api,path)
    for release in releases:
        tag=release.get('tag_name','')
        if not GUARDIAN_TAG.fullmatch(tag) or release.get('draft'):continue
        assets=release.get('assets',[])
        if len(assets)>=30:
            assets=list(pages(api,repository_api(repo)+f'/releases/{release["id"]}/assets'))
        pairs={}
        for a in assets:
            m=GUARDIAN_FILE.fullmatch(a.get('name',''))
            if m and a.get('state')=='uploaded':
                if int(m[1])//500!=int(tag.split('-')[-1]):raise ValueError('GUARDIAN_ARCHIVE_BUCKET')
                pairs.setdefault(m[1],{})[m[2]]=a
        for aid,pair in sorted(pairs.items()):
            if archive_id and aid!=archive_id:continue
            if set(pair)!={'json','zip'}:continue  # no completed receipt yet
            z,r=pair['zip'],pair['json']
            yield {'kind':'guardian_archive','repo':repo,'archive_id':aid,'tag':tag,
                   'name':z['name'],'bytes':z['size'],'sha256':api_asset_sha(z),
                   'url':f'https://github.com/{OWNER}/{repo}/releases/download/{tag}/{z["name"]}',
                   'receipt_name':r['name'],'receipt_bytes':r['size'],'receipt_sha256':api_asset_sha(r),
                   'receipt_url':f'https://github.com/{OWNER}/{repo}/releases/download/{tag}/{r["name"]}',
                   'created_at':z.get('created_at'),'integrity':'metadata_only_until_verified_query'}


def catalog(api, previous=None, only='all', include_guardian=False):
    sources=[];projects=[];series=(previous or {}).get('capacity_series',{});new_series={}
    for repo, specs in LIBRARY_SOURCES.items():
        if only!='all' and only!=repo:continue
        project={'repo':repo,'status':'PUBLIC_SOURCE_LOCATORS','errors':[]}
        projects.append(project)
        if repo in PRIVATE:
            project['status']='PRIVATE_LOCAL_QUERY_ONLY';continue
        historical=retired_snapshot(repo,previous)
        if historical is not None:
            pins,history=historical
            sources.extend(pins);new_series.update(history)
            project['status']='HISTORICAL_PINS_ONLY' if pins else 'HISTORICAL_PINS_UNAVAILABLE'
            continue
        try:
            info=api.api(repository_api(repo))
            if info.get('private') is not False or info.get('visibility')!='public':
                project['status']='NONPUBLIC_EXCLUDED';continue
            default=info['default_branch'];groups={};native_tree_bytes=None
            for alias,ref,path,required in specs:
                if ref=='@external':continue
                groups.setdefault(default if ref=='@default' else ref,{'exact':set(),'patterns':set()})['exact'].add(path)
            for ref,patterns in EXTRA.get(repo,{}).items():
                groups.setdefault(default if ref=='@default' else ref,{'exact':set(),'patterns':set()})['patterns'].update(patterns)
            if repo in LOCAL_MESH_PRODUCERS:
                groups.setdefault('research/strategy-mesh-evidence',{'exact':set(),'patterns':set()})['exact'].add('observations/strategy_mesh/observations.jsonl')
            for ref,g in groups.items():
                try:
                    pin,rows,truncated=branch_tree(api,repo,ref)
                    if truncated:project['errors'].append({'ref':ref,'status':'TREE_TRUNCATED'})
                    paths=set(g['exact'])|{p for p in rows if p.endswith(EXT) and any(p==s or p.startswith(s) for s in g['patterns'])}
                    if repo=='temel_islem' and ref=='research/forward-evidence':
                        paths.update(p for p in rows if re.fullmatch(r'research_reviews/\d{4}-\d{2}-\d{2}\.json\.gz', p))
                        if not truncated:native_tree_bytes=sum(r['size'] for r in rows.values())
                    if repo=='quant_superlab' and ref=='research/full-grid-evidence':
                        paths.update(p for p in rows if p.startswith('evidence/full_grid/') and '/_shared_native/' not in p and p.endswith(EXT) and (Path(p).name.startswith('receipts-') or Path(p).name in ('catalog.json','progress.json','coverage-audit.json')))
                    for p in sorted(paths):
                        if p in rows:sources.append(blob_locator(repo,ref,pin,p,rows[p]))
                        else:project['errors'].append({'ref':ref,'path':p,'status':'NOT_FOUND'})
                except (OSError,ValueError,KeyError) as exc:project['errors'].append({'ref':ref,'status':type(exc).__name__,'http_code':getattr(exc,'code',None)})
            if repo=='eaverse':
                release=api.api(repository_api(repo)+'/releases/tags/research-state-v1')
                from . import eaverse_generation as generation
                selected=generation.select(release["assets"])
                if selected is None:project["errors"].append({"status":"NO_EAVERSE_CHECKPOINT"})
                else:
                    loc=release_locator(repo,"research-state-v1",selected["asset"],selected["sha256"],"eaverse_checkpoint")
                    if selected["kind"]=="delta":
                        a=selected["anchor"]
                        loc["checkpoint_kind"]="delta"
                        loc["anchor"]=release_locator(repo,"research-state-v1",a,generation.FULL.fullmatch(a["name"]).group(2),"eaverse_anchor")
                    if selected["kind"]=="multipart":
                        # Pin the manifest and only its referenced parts. No payload copied into index.
                        with tempfile.TemporaryDirectory() as d:
                            manifest=Path(d)/"manifest.json"
                            download_eaverse_pin(api,loc,manifest)
                            data=generation.multi.load_manifest(selected,manifest,2**63-1)
                            pins=generation.multi.resolve_parts(data,selected["parts"])
                        loc["checkpoint_kind"]="multipart"
                        loc["parts"]=[release_locator(repo,"research-state-v1",a,generation.multi.PART.fullmatch(a["name"]).group(1),"eaverse_part") for a in pins.values()]
                    sources.append(loc)
                panels=sorted((a for a in release["assets"] if PANEL.fullmatch(a["name"]) and a.get("state")=="uploaded"),key=lambda a:a["name"])
                if not panels:project["errors"].append({"status":"NO_EAVERSE_PANEL"})
                else:
                    a=panels[-1];sources.append(release_locator(repo,"research-state-v1",a,PANEL.fullmatch(a["name"]).group(1),"eaverse_panel"))
            if include_guardian and repo!='temel_islem':
                try:
                    sources.extend(guardian_sources(api,repo))
                except (OSError,ValueError,KeyError) as exc:
                    project['errors'].append({'status':'GUARDIAN_ARCHIVE_METADATA_INCOMPLETE','detail':type(exc).__name__})
                    current={s.get('archive_id') for s in sources if s['repo']==repo}
                    sources.extend({**s,'stale_last_verified':True} for s in (previous or {}).get('sources',[]) if s['repo']==repo and s.get('kind')=='guardian_archive' and s['archive_id'] not in current)
            # Current guardian already measures storage; preserve only bounded
            # numeric samples, not raw reports or private usage in this index.
            try:
                if repo=='temel_islem':
                    if native_tree_bytes is None:raise ValueError('SOURCE_NATIVE_TREE_INCOMPLETE')
                    key='forward_evidence_tree_bytes'
                    k=repo+':'+key;pts={p['at']:p for p in series.get(k,[])}
                    at=now();pts[at]={'at':at,'bytes':native_tree_bytes}
                    new_series[k]=sorted(pts.values(),key=lambda x:x['at'])[-14:]
                    project.setdefault('capacity',{})[key]=forecast(new_series[k],1024*MIB)
                    h={'operational_warning_budgets':{}}
                else:
                    health=api.api(repository_api(repo)+'/contents/repository-health.json?ref=ops-health')
                    h=json.loads(base64.b64decode(health['content']))
                for key,limit in h.get('operational_warning_budgets',{}).items():
                    amount=h.get('metrics',{}).get(key)
                    if type(amount) is not int or type(limit) is not int:continue
                    k=repo+':'+key;pts={p['at']:p for p in series.get(k,[])}
                    pts[h['observed_at']]={'at':h['observed_at'],'bytes':amount}
                    new_series[k]=sorted(pts.values(),key=lambda x:x['at'])[-14:]
                    project.setdefault('capacity',{})[key]=forecast(new_series[k],limit)
            except (OSError,ValueError,KeyError) as exc:project['errors'].append({'status':'CAPACITY_UNKNOWN','detail':type(exc).__name__})
        except (OSError,ValueError,KeyError) as exc:project['status']='SOURCE_UNAVAILABLE';project['errors'].append({'status':type(exc).__name__,'http_code':getattr(exc,'code',None)})
        if project['status']=='PUBLIC_SOURCE_LOCATORS':
            failed_refs={e['ref'] for e in project['errors'] if 'ref' in e and e['status']!='NOT_FOUND'}
            current={(s.get('ref'),s.get('path')) for s in sources if s['repo']==repo}
            for old in (previous or {}).get('sources',[]):
                if old['repo']==repo and old.get('ref') in failed_refs and (old.get('ref'),old.get('path')) not in current:
                    sources.append({**old,'stale_last_verified':True})
            for k,pts in series.items():
                if k.startswith(repo+':') and k not in new_series:
                    new_series[k]=pts
                    project.setdefault('capacity',{})[k.split(':',1)[1]]={'status':'STALE_MEASUREMENT','last_sample':pts[-1] if pts else None}
    return {'schema':SCHEMA,'projects':projects,'sources':sources,'capacity_series':new_series,
            'public_index_only':True,'private_research_included':False,'trade_authorized':False,
            'coverage':'registered source paths; source snapshots are not exhaustive historical replay'}


def write_catalog(result, path):
    """Stable names, verified page digests, no duplicated source payloads."""
    path=Path(path);root=path.parent;root.mkdir(parents=True,exist_ok=True)
    pages=[];groups={}
    for row in result['sources']:groups.setdefault(row['repo'],[]).append(row)
    for repo,rows in sorted(groups.items()):
        if repo in PRIVATE or repo not in LIBRARY_SOURCES:raise ValueError('PRIVATE_OR_UNKNOWN_INDEX_SOURCE')
        for start in range(0,len(rows),256):
            chunk=rows[start:start+256];raw=canonical(chunk)+b'\n'
            name=f'sources/{repo}-{start//256:06d}.json';p=root/name;p.parent.mkdir(parents=True,exist_ok=True)
            p.write_bytes(raw);pages.append({'path':name,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'count':len(chunk),'repo':repo})
    header={k:v for k,v in result.items() if k!='sources'}
    header.update(source_pages=pages,source_count=len(result['sources']))
    path.write_bytes(canonical(header)+b'\n')


def load_index(path):
    path=Path(path);r=json.loads(path.read_bytes())
    if r['schema']!=SCHEMA or r.get('private_research_included') is not False:raise ValueError('INDEX_SCHEMA')
    if 'sources' in r:return r
    rows=[]
    for entry in r['source_pages']:
        name=entry['path'];repo=entry['repo']
        if repo in PRIVATE or repo not in LIBRARY_SOURCES or not re.fullmatch(r'sources/'+re.escape(repo)+r'-[0-9]{6}\.json',name):raise ValueError('INVALID_PAGE_PATH')
        raw=(path.parent/name).read_bytes()
        if len(raw)!=entry['bytes'] or hashlib.sha256(raw).hexdigest()!=entry['sha256']:raise ValueError('INDEX_PAGE_HASH_MISMATCH')
        a=json.loads(raw)
        if len(a)!=entry['count'] or any(x['repo']!=repo for x in a):raise ValueError('INDEX_PAGE_IDENTITY')
        rows.extend(a)
    if len(rows)!=r['source_count']:raise ValueError('INDEX_COUNT_MISMATCH')
    return {**r,'sources':rows}


def status_of(row):
    out={k:v for k in STATUS_KEYS if isinstance((v:=row.get(k)),str)}
    if isinstance(row.get('stats'),dict):
        out.update({'stats.'+k:v for k in STATUS_KEYS if isinstance((v:=row['stats'].get(k)),str)})
    return out


def metrics_of(row,depth=0):
    result={k:v for k,v in row.items() if k in METRIC and type(v) in (float,int) and math.isfinite(v)}
    if depth<2:
        for k in ('metrics','stats','validation','validated','validation_metrics','recent_metrics','forward','result','initial','discovery_metrics'):
            v=row.get(k)
            if isinstance(v,dict):result.update({k+'.'+n:x for n,x in metrics_of(v,depth+1).items()})
    return result



def receipt_outcome_classification(row,loc):
    """Receipt outcome counts are fast routing hints, not validated strategies."""
    if loc.get('receipt_metadata_only') is not True or loc.get('integrity')!='verified_guardian_receipt':
        return None
    h=row.get('research_outcomes')
    if not isinstance(h,dict) or h.get('schema')!='guardian.research-outcomes.v1':
        return None
    if h.get('review_only') is not True or h.get('trade_authorized') is not False or h.get('preserve_all') is not True:
        return None
    counts=h.get('counts')
    allowed={'source_positive_label','source_negative_label','positive_metric_review',
             'negative_metric_review','zero_metric_review','mixed_review','blocked_or_inconclusive'}
    if not isinstance(counts,dict) or any(k not in allowed or type(v) is not int or v<0 or v>12000 for k,v in counts.items()):
        return None
    if sum(counts.values())>12000:return None
    if counts.get('source_positive_label',0) or counts.get('positive_metric_review',0):
        return 'GUARDIAN_POSITIVE_HINT_REVIEW_ONLY'
    if counts.get('mixed_review',0):return 'GUARDIAN_MIXED_HINT_REVIEW_ONLY'
    if counts.get('source_negative_label',0) or counts.get('negative_metric_review',0):
        return 'GUARDIAN_NEGATIVE_HINT_REVIEW_ONLY'
    if counts.get('blocked_or_inconclusive',0):return 'GUARDIAN_INCONCLUSIVE_HINT_REVIEW_ONLY'
    return 'GUARDIAN_UNKNOWN_HINT_REVIEW_ONLY'


def classification(row,loc):
    if hint:=receipt_outcome_classification(row,loc):return hint
    statuses=status_of(row);words=[s.upper() for s in statuses.values()]
    if loc.get('repo')=='quant_superlab' and loc.get('path')=='decisions/registry.json' and row.get('verdict')=='ACCEPT':return 'SOURCE_REGISTRY_ACCEPT_NOT_NEW_AUTHORIZATION'
    if any(any(m in s for m in FAIL_MARKERS) for s in words):return 'SOURCE_REPORTED_FAILURE_OR_BLOCK'
    if (loc.get('repo')=='temel_islem' and row.get('status')=='POSITIVE_RESEARCH_CANDIDATE'):
        return 'SOURCE_POSITIVE_LABEL_REVIEW_ONLY'
    if any(s in POSITIVE for s in words):return 'SOURCE_POSITIVE_LABEL_REVIEW_ONLY'
    values=metrics_of(row).values()
    if any(v>0 for v in values) and any(v<0 for v in values):return 'SOURCE_MIXED_METRICS_REVIEW_ONLY'
    if any(v>0 for v in values):return 'SOURCE_POSITIVE_METRIC_REVIEW_ONLY'
    if any(v<0 for v in values):return 'SOURCE_NEGATIVE_METRIC_REVIEW_ONLY'
    return 'UNCLASSIFIED_SOURCE_RECORD'


def records(obj,pointer=''):
    if isinstance(obj,dict):
        if any(k in obj for k in IDENTITY) or status_of(obj) or metrics_of(obj):yield pointer or '/',obj
        for k,v in obj.items():
            if isinstance(v,(dict,list)):
                yield from records(v,pointer+'/'+str(k).replace('~','~0').replace('/','~1'))
    elif isinstance(obj,list):
        for i,v in enumerate(obj):yield from records(v,pointer+'/'+str(i))


def document_records(path,source_path):
    if source_path.endswith('.json.gz'):
        # Git blob verification precedes decoding. Bound decompression as well.
        with gzip.open(path,'rb') as f:
            raw=f.read(MAX_DOCUMENT+1)
        if len(raw)>MAX_DOCUMENT:raise ValueError('DEFERRED_GZIP_DOCUMENT_MEMORY_CAPACITY')
        yield from records(json.loads(raw))
    elif source_path.endswith('.json'):
        yield from records(json.loads(path.read_bytes()))
    elif source_path.endswith('.jsonl'):
        with path.open(encoding='utf-8') as f:
            for i,line in enumerate(f,1):
                if line.strip():
                    for p,r in records(json.loads(line)):yield f'line:{i}'+p,r
    elif source_path.endswith('.csv'):
        with path.open(encoding='utf-8',newline='') as f:
            for i,row in enumerate(csv.DictReader(f),2):
                for key in METRIC.intersection(row):
                    try:
                        n=float(row[key])
                        if math.isfinite(n):row[key]=n
                    except (ValueError,TypeError):pass
                yield f'row:{i}',row
    else:
        # Text is a design document, not empirical evidence.
        with path.open(encoding='utf-8') as f:
            for i,line in enumerate(f,1):
                if line.strip():yield f'line:{i}',{'design_text':line.rstrip()}


class Search:
    def __init__(self,query='',identity=None,positive=False,limit=25):
        self.terms=query.casefold().split();self.identity=identity;self.positive=positive;self.limit=limit
        self.total=0;self.hits=[];self.stats=[];self.seen=set();self.per_repo=Counter()
    def matches(self,row,ptr,loc):
        if self.identity and self.identity not in [str(row.get(k)) for k in ('id','rule_id','hypothesis_id','strategy_id','sequence','lock_id')] and self.identity not in ptr.split('/'):return False
        kind=classification(row,loc)
        if self.positive and kind not in ('SOURCE_REGISTRY_ACCEPT_NOT_NEW_AUTHORIZATION','SOURCE_POSITIVE_LABEL_REVIEW_ONLY','SOURCE_POSITIVE_METRIC_REVIEW_ONLY','GUARDIAN_POSITIVE_HINT_REVIEW_ONLY'):return False
        raw=canonical(row)
        hay=(loc['repo']+' '+ptr+' '+raw.decode()).casefold()
        return all(t in hay for t in self.terms)
    def add(self,row,ptr,loc,extra=None):
        if not self.matches(row,ptr,loc):return
        rh=digest(row);k=(loc.get('url'),ptr,rh)
        if k in self.seen:return
        self.total+=1
        # Never retain an unbounded set of matched historical records in RAM.
        if self.per_repo[loc['repo']]>=self.limit:return
        self.per_repo[loc['repo']]+=1;self.seen.add(k);raw=canonical(row)
        item={'source':loc,'record_path':ptr,'record_sha256':rh,'classification':classification(row,loc),
              'source_status':status_of(row),'source_metrics':metrics_of(row),'trade_authorized_by_library':False}
        if len(raw)<=MAX_RESULT_RECORD:item['record']=row
        else:item['record_omitted_from_result']='large; exact source locator and digest retained'
        if extra:item.update(extra)
        self.hits.append(item)
    def report(self):
        grouped={}
        for item in self.hits:grouped.setdefault(item['source']['repo'],[]).append(item)
        chosen=[]
        for i in range(self.limit):
            for group in grouped.values():
                if i<len(group) and len(chosen)<self.limit:chosen.append(group[i])
        return {'schema':SCHEMA,'query_terms':self.terms,'id':self.identity,'positive_only':self.positive,
                'matching_records':self.total,'returned_records':len(chosen),'results_truncated':self.total>len(chosen),
                'sources_checked':self.stats,'records':chosen,'trade_authorized':False,
                'coverage':'only successfully read sources; unavailable/deferred sources are not zero results'}


def parse_json(v):
    if v is None or v=='':return v
    if isinstance(v,bytes):
        if not v.startswith(b'EAVJSON\x01') or len(v)<44:raise ValueError('UNKNOWN_PACKED_RECORD')
        n=int.from_bytes(v[8:12],'big');expected=v[12:44]
        if n>32*MIB:raise ValueError('PACKED_RECORD_CAPACITY')
        raw=bounded_inflate(v[44:],n)
        if len(raw)!=n or hashlib.sha256(raw).digest()!=expected:raise ValueError('PACKED_RECORD_HASH')
        v=raw.decode()
    if isinstance(v,str) and v[:1] in ('{','['):return json.loads(v)
    return v


def bounded_inflate(data,limit):
    z=zlib.decompressobj();raw=z.decompress(data,limit+1)
    if len(raw)>limit or not z.eof or z.unused_data or z.unconsumed_tail:raise ValueError('DECODE_CAPACITY_OR_INTEGRITY')
    return raw


def eaverse_archive_detail(api,db,archive,table,key,tmp):
    required_sha(archive)
    src=db.execute('SELECT url,records FROM history_archives WHERE sha=?',(archive,)).fetchone()
    if not src:raise ValueError('ARCHIVE_LOCATOR_MISSING')
    match=re.fullmatch(r'https://github\.com/'+OWNER+r'/eaverse/releases/download/(research-history-\d{4}-\d{2})/research-'+archive+r'\.jsonl\.gz',src[0])
    if not match:raise ValueError('ARCHIVE_LOCATOR_UNTRUSTED')
    tag=match.group(1);release=api.api(repository_api('eaverse')+'/releases/tags/'+tag)
    name='research-'+archive+'.jsonl.gz';asset=next((x for x in release['assets'] if x['name']==name and x.get('state')=='uploaded'),None)
    if not asset:raise ValueError('ARCHIVE_ASSET_MISSING')
    loc=release_locator('eaverse',tag,asset,archive,'eaverse_archive');path=tmp/name
    if not path.exists():api.download(loc['url'],path,loc['bytes'],sha=archive)
    kind='technical' if table=='attempts' else 'event';found=None;n=0;total=0
    with gzip.open(path,'rb') as f:
        while line:=f.readline(64*MIB+1):
            total+=len(line);n+=1
            if len(line)>64*MIB or total>2*GIB or n>src[1]:raise ValueError('ARCHIVE_EXPANSION_OR_COUNT')
            ob=json.loads(line);r=ob['row']
            if ob['type']==kind and tuple(r[k] for k in ('version','asset','id'))==key:
                if found:raise ValueError('ARCHIVE_DUPLICATE_KEY')
                found={k:parse_json(v) for k,v in r.items()}
    if n!=src[1] or found is None:raise ValueError('ARCHIVE_RECORD_MISSING_OR_COUNT_MISMATCH')
    return loc,found


def query_eaverse_db(dbpath,loc,search,api=None,tmp=None,asset=None):
    n=0
    with sqlite3.connect(Path(dbpath).resolve().as_uri()+'?mode=ro',uri=True) as db:
        db.row_factory=sqlite3.Row
        tables={x[0] for x in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        for table in ('attempts','event_trials','paper','native_paper_candidates','foundry_cohorts','direction_checks'):
            if table not in tables:continue
            cols={r[1] for r in db.execute('PRAGMA table_info('+table+')')}
            where=[];params=[]
            if asset:where.append('asset=?');params.append(asset)
            if search.identity:
                key='id' if 'id' in cols else 'sequence'
                where.append(key+'=?');params.append(search.identity)
            sql='SELECT * FROM '+table+(' WHERE '+' AND '.join(where) if where else '')
            for row in db.execute(sql,params):
                n+=1
                # Avoid loading the large opaque candidate record for a
                # nonmatching summary; exact queries always recover it.
                r={k:parse_json(v) for k,v in dict(row).items() if k not in ('record','result') or search.identity or table=='paper'}
                key=tuple(str(r.get(k,'')) for k in ('version','asset','id'))
                ptr=table+'/'+('/'.join(key) if 'id' in r else str(r['sequence']))
                summary=r.get('discovered',r.get('summary',{}));a=summary.get('archive') if isinstance(summary,dict) else None
                if isinstance(summary,dict):
                    r['source_summary_status']=summary.get('outcome')
                    if 'outcome' in summary:r['outcome']=summary['outcome']
                    for name in ('discovery_metrics','validation_metrics','recent_metrics'):
                        if name in summary:r[name]=summary[name]
                extra={'source_table':table,'source_record_is_archived':bool(a)}
                if a:
                    p=db.execute('SELECT url FROM history_archives WHERE sha=?',(a,)).fetchone()
                    extra['detail_locator']={'sha256':a,'url':p[0] if p else None,'key':key}
                    if search.identity and api and tmp and search.per_repo[loc['repo']]<search.limit and search.matches(r,ptr,loc):
                        try:
                            detail,full=eaverse_archive_detail(api,db,a,table,key,tmp)
                            extra['verified_archive_detail']={'source':detail,'record_sha256':digest(full),'record':full} if len(canonical(full))<=MAX_RESULT_RECORD else {'source':detail,'record_sha256':digest(full),'record_omitted':'large; exact archive verified'}
                        except (OSError,ValueError,KeyError) as exc:extra['archive_detail_error']=type(exc).__name__+': '+str(exc)[:120]
                search.add(r,ptr,loc,extra)
    return n


def ear_batches(api,manifest,manifest_loc,tmp):
    if manifest.get('schema')!='EAR.v18.archive.v1':raise ValueError('EAR_MANIFEST_SCHEMA')
    prior='GENESIS';last=0;parts=[];fragment=None;batch_sources=[]
    for i,r in enumerate(manifest['shards']):
        rawsha=required_sha(r['sha256']);size=r['bytes'];base=f'v18-shard-{i:06d}-{rawsha}'
        if r['name']!=f'ledger-{i:06d}.jsonl' or type(size) is not int or not 0<size<=8*MIB:raise ValueError('EAR_SHARD_MANIFEST')
        encoding=r.get('encoding')
        if encoding not in (None,'gzip','zstd'):raise ValueError('EAR_SHARD_ENCODING')
        packed=encoding is not None
        transport=required_sha(r['transport_sha256']) if packed else rawsha
        suffix={'gzip':'.jsonl.gz','zstd':'.jsonl.zst'}.get(encoding,'.jsonl')
        name=base+('-'+transport if packed else '')+suffix
        tsize=r['transport_bytes'] if packed else size
        if r['asset']!=name or type(tsize) is not int or not 0<tsize<=size:raise ValueError('EAR_SHARD_TRANSPORT')
        tag=EAR_TAG if i<900 else EAR_TAG+f'-{i//900:06d}'
        loc=release_locator('early_accumulation_radar',tag,{'name':name,'size':tsize},transport,'ear_shard')
        path=tmp/name
        api.download(loc['url'],path,tsize,sha=transport)
        try:
            with (ev.checkpoint_stream(path) if packed else path.open('rb')) as f:
                raw=f.read(size+1)
                # Raise inside the stream context so an oversized zstd frame
                # is terminated instead of waiting for unread output.
                if len(raw)!=size or hashlib.sha256(raw).hexdigest()!=rawsha:raise ValueError('EAR_LOGICAL_SHA')
            for line in raw.splitlines():
                obj=json.loads(line);h=obj.pop('sha256');clock=obj['scan_utc_ms']
                if obj['prev_sha256']!=prior or digest(obj)!=h or clock<=last:raise ValueError('EAR_CHAIN_INTEGRITY')
                last=clock;prior=h;p=obj.get('fragment');batch_sources.append(loc)
                if p is not None:
                    identity=(p['id'],p['total'],obj['observed_ms'])
                    if not parts:fragment=identity
                    if fragment!=identity or p['total']<2 or p['index']!=len(parts):raise ValueError('EAR_FRAGMENT_ORDER')
                    parts.append(obj['compressed'])
                    if sum(map(len,parts))>256*MIB:raise ValueError('EAR_FRAGMENT_CAPACITY')
                    if len(parts)<p['total']:continue
                    payload=''.join(parts)
                    if digest(payload)!=p['id']:raise ValueError('EAR_FRAGMENT_SHA')
                    parts=[];fragment=None
                else:
                    if parts:raise ValueError('EAR_FRAGMENT_INCOMPLETE')
                    payload=obj['compressed']
                batch=json.loads(bounded_inflate(base64.b64decode(payload,validate=True),256*MIB))
                if batch['observed_ms']!=obj['observed_ms']:raise ValueError('EAR_BATCH_CLOCK')
                yield batch,h,clock,list({s['url']:s for s in batch_sources}.values())
                batch_sources=[]
        finally:path.unlink(missing_ok=True)
    if parts:raise ValueError('EAR_FRAGMENT_INCOMPLETE')


def guardian_receipt(receipt,loc):
    a=receipt['artifact'];sha=required_sha(receipt['sha256'])
    if (str(a['id'])!=loc['archive_id'] or receipt['repository']!=OWNER+'/'+loc['repo']
            or receipt['release_tag']!=loc['tag'] or receipt['round_trip_verified'] is not True
            or receipt['bytes']!=loc['bytes'] or a['size_in_bytes']!=loc['bytes']
            or (loc.get('sha256') and sha!=loc['sha256'])):
        raise ValueError('GUARDIAN_RECEIPT_IDENTITY')
    return sha


def read_guardian_zip(path,receipt,loc,search,status,tmp,deadline):
    """No extractall, no trusted paths, bounded extraction; CRC + archive SHA."""
    incomplete=[];name=str(receipt['artifact'].get('name','artifact'))
    with zipfile.ZipFile(path) as z:
        for i,m in enumerate(z.infolist()):
            if time.monotonic()>deadline:
                status['status']='PARTIAL_QUERY_TIME_BUDGET';return
            if m.is_dir():continue
            if not m.filename.endswith(EXT):continue
            if m.file_size>MAX_DOCUMENT:
                incomplete.append({'member':m.filename,'status':'DEFERRED_DOCUMENT_CAPACITY'});continue
            if m.filename.startswith('/') or '..' in Path(m.filename).parts:
                incomplete.append({'member':m.filename,'status':'UNSAFE_MEMBER_NAME'});continue
            member=tmp/f'member-{i}'
            try:
                if m.file_size>ev.available_bytes(member):raise ValueError('MEASURED_DISK_CAPACITY')
                with z.open(m) as src,member.open('xb') as f:
                    n=0
                    while chunk:=src.read(1024*1024):
                        n+=len(chunk)
                        if n>m.file_size:raise ValueError('ZIP_MEMBER_SIZE')
                        f.write(chunk)
                if n!=m.file_size:raise ValueError('ZIP_MEMBER_SIZE')
                for ptr,row in document_records(member,m.filename):
                    search.add(row,f'{name}/{m.filename}::{ptr}',loc,{'verified_guardian_archive_sha256':receipt['sha256'],
                               'artifact_id':loc['archive_id'],'artifact_name':name,'artifact_workflow_run':receipt['artifact'].get('workflow_run')})
                    status['records_scanned']+=1
                    if time.monotonic()>deadline:
                        status['status']='PARTIAL_QUERY_TIME_BUDGET';return
            except (OSError,ValueError,TypeError,RuntimeError,zipfile.BadZipFile) as exc:
                incomplete.append({'member':m.filename,'status':type(exc).__name__})
            finally:member.unlink(missing_ok=True)
    if incomplete:status.update(status='PARTIAL_ARCHIVE_MEMBERS',deferred_members=incomplete[:100],deferred_count=len(incomplete))


def query_guardian_archive(api,loc,search,status,tmp,deadline,deep):
    if not loc.get('receipt_sha256'):
        status['status']='GUARDIAN_RECEIPT_ASSET_HASH_UNAVAILABLE';return
    p=tmp/'receipt.json'
    if loc['receipt_bytes']>MAX_DOCUMENT:raise ValueError('GUARDIAN_RECEIPT_CAPACITY')
    api.download(loc['receipt_url'],p,loc['receipt_bytes'],sha=loc['receipt_sha256'])
    receipt=json.loads(p.read_bytes());sha=guardian_receipt(receipt,loc)
    verified={**loc,'sha256':sha,'integrity':'verified_guardian_receipt','artifact_name':receipt['artifact'].get('name')}
    if not deep:
        search.add(receipt,'/guardian_receipt',{**verified,'receipt_metadata_only':True})
        status['records_scanned']=1;status['status']='RECEIPT_ONLY_ARCHIVE_NOT_READ';return
    archive=tmp/'artifact.zip'
    api.download(loc['url'],archive,loc['bytes'],sha=sha)
    read_guardian_zip(archive,receipt,verified,search,status,tmp,deadline)


def scan(api,cat,search,repo='all',deep=False,asset=None,seconds=900,archive=False,archive_id=None):
    if repo in PRIVATE:raise ValueError('PRIVATE_REPOSITORY_USE_LOCAL_QUERY')
    if repo!='all' and repo not in LIBRARY_SOURCES:raise ValueError('UNKNOWN_REPO')
    started=time.monotonic()
    sources=[s for s in cat['sources'] if repo=='all' or s['repo']==repo]
    # Exact deep searches first, then bounded native snapshots. No bulk
    # archives are mirrored into the catalog or retained in the runner cache.
    if archive_id:
        sources=[s for s in sources if s.get('archive_id')==archive_id]
        if not sources:search.stats.append({'source':{'repo':repo,'archive_id':archive_id},'status':'ARCHIVE_ID_NOT_IN_INDEX'})
    elif archive:sources=[s for s in sources if s['kind']=='guardian_archive']
    else:sources=[s for s in sources if s['kind']!='guardian_archive']
    sources.sort(key=lambda s:0 if s['kind']=='eaverse_checkpoint' or s.get('path')==EAR_MANIFEST else 1)
    for loc in sources:
        if time.monotonic()-started>seconds:
            search.stats.append({'source':loc,'status':'DEFERRED_QUERY_TIME_BUDGET'});continue
        status={'source':loc,'status':'READ','records_scanned':0};search.stats.append(status)
        try:
            with tempfile.TemporaryDirectory() as d:
                tmp=Path(d);path=tmp/'source'
                if loc['kind']=='guardian_archive':
                    query_guardian_archive(api,loc,search,status,tmp,started+seconds,deep or bool(archive_id));continue
                if loc['kind']=='eaverse_checkpoint':
                    if not deep:status['status']='DEEP_QUERY_REQUIRED';continue
                    db=tmp/"source.sqlite"
                    if loc.get("checkpoint_kind")=="delta":
                        from . import eaverse_generation as generation
                        a=loc["anchor"];pins={loc["name"]:loc,a["name"]:a}
                        selected=generation.select([{"name":x["name"],"size":x["bytes"],"state":"uploaded"} for x in pins.values()])
                        if selected["kind"]!="delta" or selected["sha256"]!=loc["sha256"] or generation.FULL.fullmatch(a["name"]).group(2)!=a["sha256"]:
                            raise ValueError("EAVERSE_DELTA_CATALOG_PIN")
                        generation.restore_delta(selected,db,lambda item,path:download_eaverse_pin(api,pins[item["name"]],path),max_bytes=ev.available_bytes(db))
                    elif loc.get("checkpoint_kind")=="multipart":
                        from . import eaverse_generation as generation
                        pins={x["name"]:x for x in [loc,*loc["parts"]]}
                        if len(pins)!=1+len(loc["parts"]):raise ValueError("EAVERSE_MULTIPART_DUPLICATE_PIN")
                        selected=generation.select([{"name":x["name"],"size":x["bytes"],"digest":"sha256:"+x["sha256"],"state":"uploaded"} for x in pins.values()])
                        if selected["kind"]!="multipart" or selected["sha256"]!=loc["sha256"]:
                            raise ValueError("EAVERSE_MULTIPART_CATALOG_PIN")
                        generation.multi.restore_generation(selected,db,lambda item,path:download_eaverse_pin(api,pins[item["name"]],path),max_bytes=ev.available_bytes(db))
                    else:
                        archive=tmp/('checkpoint.sqlite.'+loc['name'].rsplit('.',1)[1]);download_eaverse_pin(api,loc,archive)
                        ev.expand_verified(archive,db,loc['sha256'])
                    status['records_scanned']=query_eaverse_db(db,loc,search,api,tmp,asset=asset)
                    continue
                if loc['bytes']>MAX_DOCUMENT and loc.get('path',loc.get('name','')).endswith(('.json','.json.gz')):
                    status['status']='DEFERRED_JSON_DOCUMENT_MEMORY_CAPACITY';continue
                if loc['kind']=='git_blob':
                    rawsha=api.download(loc['download'],path,loc['bytes'],blob=loc['git_blob_sha1'])
                    loc={**loc,'sha256':rawsha}
                elif loc['kind']=='eaverse_panel':download_eaverse_pin(api,loc,path)
                else:api.download(loc['url'],path,loc['bytes'],sha=loc['sha256'])
                if loc.get('path')==EAR_MANIFEST and deep:
                    man=json.loads(path.read_bytes());count=0
                    for b,h,clock,parts in ear_batches(api,man,loc,tmp):
                        for k in ('attempts','locks','decisions','shadows','strategy_forward_new','strategy_forward_decisions','asset_forward_new','asset_forward_decisions','alerts'):
                            for i,r in enumerate(b.get(k,[])):
                                if not isinstance(r,dict):continue
                                count+=1
                                search.add(r,f'batch:{clock}/{k}/{i}',loc,{'verified_batch_sha256':h,'archive_shards':parts,'observed_ms':b['observed_ms']})
                        status['records_scanned']=count
                        if time.monotonic()-started>seconds:status['status']='PARTIAL_QUERY_TIME_BUDGET';break
                    continue
                for ptr,row in document_records(path,loc.get('path',loc.get('name','source.json'))):
                    search.add(row,ptr,loc);status['records_scanned']+=1
                    if time.monotonic()-started>seconds:status['status']='PARTIAL_QUERY_TIME_BUDGET';break
        except EaversePinnedAssetUnavailable as exc:
            status.update(status='EAVERSE_PINNED_ASSET_GONE_OR_UNAVAILABLE',http_code=int(str(exc)),
                          recovery='Refresh the catalog or search without --catalog for current evidence; historical pin was not changed.')
        except (OSError,ValueError,KeyError,TypeError,sqlite3.Error,OverflowError,EOFError,zipfile.BadZipFile) as exc:
            status.update(status='SOURCE_READ_FAILED_OR_INCOMPLETE',error=type(exc).__name__+': '+str(exc)[:160])
    return search.report()


def local_query(root,repo,search):
    """Explicit local-only search, for a private checkout. No network/writes."""
    if repo not in NATIVE_SOURCES:raise ValueError('UNKNOWN_LOCAL_SOURCE')
    root=Path(root).resolve()
    import subprocess
    pin=required_sha(subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip(),SHA)
    for alias,ref,relative,required in NATIVE_SOURCES[repo]:
        if ref!='@default':continue
        p=(root/relative).resolve()
        loc={'repo':repo,'kind':'private_local_blob','commit':pin,'path':relative,'url':f'https://github.com/{OWNER}/{repo}/blob/{pin}/{quote(relative,safe="/")}'}
        s={'source':loc,'status':'READ','records_scanned':0};search.stats.append(s)
        try:
            if not p.is_relative_to(root):raise ValueError('UNSAFE_LOCAL_PATH')
            # Read the committed source, not uncommitted local/private files.
            raw=subprocess.check_output(['git','-C',str(root),'show',pin+':'+relative])
            if len(raw)>MAX_DOCUMENT:raise ValueError('DEFERRED_DOCUMENT_CAPACITY')
            loc['sha256']=hashlib.sha256(raw).hexdigest()
            with tempfile.TemporaryDirectory() as d:
                tmp=Path(d)/'source';tmp.write_bytes(raw)
                for ptr,row in document_records(tmp,relative):search.add(row,ptr,loc);s['records_scanned']+=1
        except (OSError,ValueError,subprocess.CalledProcessError) as exc:s.update(status='SOURCE_UNAVAILABLE',error=type(exc).__name__)
    return search.report()


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('action',choices=['index','search','local-search'])
    p.add_argument('--out',type=Path,required=True);p.add_argument('--catalog',type=Path);p.add_argument('--previous',type=Path)
    p.add_argument('--paged',action='store_true');p.add_argument('--repo',default='all');p.add_argument('--query',default='');p.add_argument('--id');p.add_argument('--asset');p.add_argument('--positive',action='store_true');p.add_argument('--deep',action='store_true');p.add_argument('--limit',type=int,default=25);p.add_argument('--seconds',type=int,default=900);p.add_argument('--root',type=Path);p.add_argument('--archive',action='store_true');p.add_argument('--archive-id')
    a=p.parse_args();api=GitHub(os.getenv('GH_TOKEN'))
    if not 1<=a.limit<=100 or not 1<=a.seconds<=1800:raise ValueError('QUERY_BUDGET')
    if a.archive_id and not re.fullmatch(r'[0-9]+',a.archive_id):raise ValueError('INVALID_ARCHIVE_ID')
    if a.action=='index':result=catalog(api,load_index(a.previous) if a.previous and a.previous.is_file() else None,a.repo,include_guardian=True)
    else:
        s=Search(a.query,a.id,a.positive,a.limit)
        if a.action=='local-search':
            if not a.root:raise ValueError('LOCAL_ROOT_REQUIRED')
            result=local_query(a.root,a.repo,s)
        else:
            if a.catalog:cat=load_index(a.catalog)
            elif a.archive_id and a.repo!='all':
                if a.repo in PRIVATE or a.repo not in LIBRARY_SOURCES:raise ValueError('PRIVATE_OR_UNKNOWN_SOURCE')
                cat={'sources':list(guardian_sources(api,a.repo,a.archive_id))}
            else:cat=catalog(api,only=a.repo,include_guardian=a.archive or bool(a.archive_id))
            result=scan(api,cat,s,a.repo,a.deep or bool(a.id),a.asset,a.seconds,a.archive,a.archive_id)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    if a.action=='index' and a.paged:write_catalog(result,a.out)
    else:a.out.write_bytes(canonical(result)+b'\n')
    print(json.dumps({'schema':SCHEMA,'projects':len(result.get('projects',[])),'locators':len(result.get('sources',[])),
                      'matches':result.get('matching_records'),'returned':result.get('returned_records'),
                      'source_statuses':dict(Counter(x['status'] for x in result.get('sources_checked',[]))),'trade_authorized':False}))


if __name__=='__main__':main()
