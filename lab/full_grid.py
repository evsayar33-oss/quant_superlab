"""Independent exact, lazy multi-axis rule research. Never selects a winner.

Mixed-radix ranks cover all configured primary and confirming parameter points,
all confirmation delays, filters, exits and sizing settings, on every configured
asset. A coprime permutation distributes the schedule without sampling or loss.
All definitions are frozen before forward observations; the shared native data
prefix must remain identical. Only normal lab validation can approve trading.
"""
from __future__ import annotations
import argparse
from dataclasses import replace,asdict
from datetime import datetime,timezone
import hashlib
import gzip
import json
from math import gcd,isfinite
from pathlib import Path
import os
import time

import numpy as np
import pandas as pd
from lab import rules
from lab.engine import Costs
from lab.trade_engine import EXIT_GRID,SIZE_GRID,run_trades,trade_stats
from lab.screen import subpanel

VERSION='quant-full-grid-v1'
STRESS=2.0


def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)


def digest(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()


def engine_hash():
    root=Path(__file__).parent
    h=hashlib.sha256()
    for name in ('full_grid.py','rules.py','indicators.py','trade_engine.py','panel.py','engine.py','screen.py','data.py'):
        h.update(name.encode());h.update((root/name).read_bytes())
    return h.hexdigest()


def build_catalog(cfg,assets,*,rule_registry=None,execution=None,costs=None):
    registry=rules.RULES if rule_registry is None else rule_registry
    sc=cfg.get('screen',{});s2=cfg.get('stage2',{});co=s2.get('combos',{}) or {}
    primary=sorted(registry) if sc.get('rules','all')=='all' else sorted(set(sc['rules']))
    confirmation=sorted(set(primary)|set(co.get('extra_confirm',[])))
    def points(names):
        return [{'rule':name,'params':p} for name in names for p in rules.grid_points(registry[name].grid)]
    spec={'version':VERSION,'execution_sha256':execution or engine_hash(),'universe':cfg['universe'],
        'timeframe':cfg['timeframe'],'side':cfg['side'],'assets':sorted(set(assets)),
        'start':cfg.get('start'),'costs':asdict(costs) if costs is not None else None,
        'primary':points(primary),'confirmation':points(confirmation),
        'within':sorted(set(map(int,co.get('within',[0,3,5])))),
        'filters':sorted(set(s2.get('filters',['none']))|{'none'}),
        'exits':sorted(set(map(int,s2.get('exits',[cfg.get('exit_id',28)])))|{int(cfg.get('exit_id',28))}),
        'sizes':sorted(set(map(int,s2.get('sizes',list(range(len(SIZE_GRID))))))),
        'cost_stress':STRESS,'scope':'research_only; all configured axes; no promotion'}
    if not spec['primary'] or not spec['confirmation'] or not spec['within'] or not spec['sizes']:raise ValueError('empty catalog axis')
    # JSON-normalize tuples/list representations so persisted identities round-trip.
    return json.loads(canonical(spec))


def axes(cat):
    return (len(cat['primary']),1+len(cat['confirmation'])*len(cat['within']),len(cat['filters']),len(cat['exits']),len(cat['sizes']))


def count(cat):
    from math import prod
    return prod(axes(cat))


def unrank(cat,rank):
    if not 0<=rank<count(cat):raise ValueError('rank outside catalog')
    positions=[]
    for radix in reversed(axes(cat)):
        rank,i=divmod(rank,radix);positions.append(i)
    a,b,f,e,z=reversed(positions)
    confirm=None
    if b:
        p,w=divmod(b-1,len(cat['within']));confirm={**cat['confirmation'][p],'within':cat['within'][w]}
    return {**cat['primary'][a],'confirm':confirm,'filter':cat['filters'][f],'exit_id':cat['exits'][e],'size_id':cat['sizes'][z]}


def permutation(cat,asset,identity=None):
    n=count(cat);seed=int(digest([identity or digest(cat),asset]),16);step=seed%n or 1
    while gcd(step,n)!=1:step=(step+1)%n or 1
    return step,(seed//max(n,1))%n


def rank_at(cat,asset,position):
    n=count(cat)
    if not 0<=position<n:raise ValueError('position outside catalog')
    a,b=permutation(cat,asset);return (a*position+b)%n


def utc(value):
    t=pd.Timestamp(value);return t.tz_localize('UTC') if t.tzinfo is None else t.tz_convert('UTC')


def strict_panel(p,asset,now):
    """Use only the last contiguous actual complete crypto candle segment."""
    if asset not in p.columns:return None,'WAITING_ASSET'
    mask=p.extra.get('source_ohlcv_valid')
    if not isinstance(mask,pd.DataFrame) or asset not in mask:return None,'WAITING_NATIVE_OHLCV_MASK'
    step={'4h':pd.Timedelta(hours=4),'1d':pd.Timedelta(days=1)}.get(p.freq)
    if step is None or p.market!='crypto':return None,'WAITING_SUPPORTED_NATIVE_CLOCK'
    idx=pd.DatetimeIndex(p.index);times=pd.to_datetime(idx,utc=True)
    if idx.has_duplicates or not idx.is_monotonic_increasing:return None,'INVALID_CLOCK'
    valid=mask[asset].reindex(idx).fillna(False).to_numpy(dtype=bool)&(times+step<=utc(now))
    ends=np.flatnonzero(valid)
    if not len(ends):return None,'WAITING_NATIVE_DATA'
    end=int(ends[-1]);start=end
    if utc(now)-(times[end]+step)>step*2:return None,'WAITING_FRESH_CANDLE'
    while start>0 and valid[start-1] and times[start]-times[start-1]==step:start-=1
    q=subpanel(p,[asset]);ix=idx[start:end+1]
    def sliced(x):
        return x.reindex(ix) if isinstance(x,(pd.DataFrame,pd.Series)) else x
    q=replace(q,o=q.o.loc[ix],h=q.h.loc[ix],l=q.l.loc[ix],c=q.c.loc[ix],v=q.v.loc[ix],
        bench=sliced(q.bench),fund={k:sliced(v) for k,v in q.fund.items()},macro={k:sliced(v) for k,v in q.macro.items()},
        rf_annual=sliced(q.rf_annual),fx=sliced(q.fx),member=sliced(q.member),extra={k:sliced(v) for k,v in q.extra.items()})
    return q,None


def fingerprint(p,through):
    """Fingerprint all aligned inputs used by the frozen native signal/engine."""
    h=hashlib.sha256();cut=utc(through)
    def add(name,x):
        h.update(name.encode())
        if isinstance(x,(pd.Series,pd.DataFrame)):
            y=x.loc[pd.to_datetime(x.index,utc=True)<=cut]
            h.update(str(list(y.columns) if isinstance(y,pd.DataFrame) else y.name).encode())
            h.update(pd.util.hash_pandas_object(y,index=True).to_numpy(dtype='uint64').tobytes())
        else:h.update(str(x).encode())
    for name in ('o','h','l','c','v','bench','rf_annual','fx','member'):add(name,getattr(p,name))
    for name in ('extra','fund','macro'):
        for k,v in sorted(getattr(p,name).items()):add(name+'/'+k,v)
    add('costs_meta',canonical(p.costs_meta));return h.hexdigest()


def ensure_epoch(cell,q,now):
    start,end=utc(q.index[0]).isoformat(),utc(q.index[-1]).isoformat()
    old=cell.get('epoch');reason=None
    if old:
        if old['start']!=start or utc(end)<utc(old['through']) or fingerprint(q,old['through'])!=old['prefix_sha256']:
            reason='SOURCE_PREFIX_CHANGED_OR_GAP';cell.setdefault('sealed_epochs',[]).append({**old,'status':'INTEGRITY_HOLD','sealed_at':utc(now).isoformat(),'reason':reason})
        else:
            changed=utc(end)>utc(old['through'])
            old.update(through=end,prefix_sha256=fingerprint(q,end));return old,changed
    epoch={'id':digest([start,end,utc(now).isoformat(),old['id'] if old else None]),'registered_utc':utc(now).isoformat(),
           'start':start,'through':end,'prefix_sha256':fingerprint(q,end),'previous':old['id'] if old else None,'reason':reason}
    cell['epoch']=epoch;return epoch,True


def archive_inputs(root,asset,q,epoch,prior):
    """Immutable shared price/input archive: full first segment, then deltas.

    One source record is shared by all directions and every catalog rank.
    A later revised source never rewrites an earlier evidence file.
    """
    folder=Path(root)/'_shared_native'/q.freq/digest(asset)[:20]
    folder.mkdir(parents=True,exist_ok=True)
    target=folder/(epoch['prefix_sha256']+'.json.gz')
    if target.exists():
        with gzip.open(target,'rt',encoding='utf8') as f:existing=json.load(f)
        checksum=existing.pop('content_sha256',None)
        if existing.get('data_sha256')!=epoch['prefix_sha256'] or digest(existing)!=checksum:
            raise ValueError('native archive integrity mismatch')
        return str(target.relative_to(Path(root)))
    parent=None;ix=q.index
    if prior and prior['id']==epoch['id'] and prior['prefix_sha256']!=epoch['prefix_sha256']:
        previous=folder/(prior['prefix_sha256']+'.json.gz')
        if previous.exists():
            parent=prior['prefix_sha256'];ix=q.index[pd.to_datetime(q.index,utc=True)>utc(prior['through'])]
    def scalar(v):
        if isinstance(v,np.generic):v=v.item()
        if v is None or pd.isna(v):return None
        if isinstance(v,float) and not isfinite(v):return {'nonfinite':str(v)}
        if isinstance(v,(str,int,float,bool)):return v
        return str(v)
    def encode(x):
        if isinstance(x,pd.Series):return {'kind':'series','name':x.name,'dtype':str(x.dtype),'values':[scalar(v) for v in x.reindex(ix).tolist()]}
        if isinstance(x,pd.DataFrame):return {'kind':'frame','columns':list(map(str,x.columns)),'dtypes':[str(d) for d in x.dtypes],
            'values':[[scalar(v) for v in row] for row in x.reindex(ix).to_numpy().tolist()]}
        return {'kind':'scalar','value':x} if x is None or isinstance(x,(str,int,float,bool)) else {'kind':'repr','value':repr(x)}
    obj={'schema':'quant-full-grid-native-input-v1','asset':asset,'timeframe':q.freq,'data_sha256':epoch['prefix_sha256'],
        'parent_data_sha256':parent,'index':[str(t) for t in ix],'fields':{k:encode(getattr(q,k)) for k in ('o','h','l','c','v','bench','rf_annual','fx','member')},
        'groups':{name:{k:encode(v) for k,v in sorted(getattr(q,name).items())} for name in ('extra','fund','macro')},'market':q.market,'costs_meta':q.costs_meta}
    obj['content_sha256']=digest(obj)
    temp=target.with_suffix('.tmp')
    with gzip.open(temp,'wt',encoding='utf8') as f:f.write(canonical(obj))
    temp.replace(target)
    return str(target.relative_to(Path(root)))


def _tuples(d):return {k:tuple(v) if isinstance(v,list) else v for k,v in d.items()}


def make_signals(q,spec):
    s=rules.RULES[spec['rule']].fn(q,**_tuples(spec['params']))
    c=spec['confirm']
    if c:
        s=rules.confirm(s,rules.RULES[c['rule']].fn(q,**_tuples(c['params'])),c['within'])
    return rules.apply_filter(s,q,spec['filter'])


def future_signals(s,q,registered):
    step={'4h':pd.Timedelta(hours=4),'1d':pd.Timedelta(days=1)}[q.freq]
    post=(pd.to_datetime(q.index,utc=True)+step)>utc(registered)
    def filt(x):return None if x is None else x.where(post[:,None],False).astype(bool)
    return rules.Signals(filt(s.entry_long),filt(s.exit_long),filt(s.entry_short),filt(s.exit_short))


def metrics(q,s,spec,side,costs,registered=None):
    rr=run_trades(q,s,EXIT_GRID[spec['exit_id']],costs,side,None,SIZE_GRID[spec['size_id']],per_asset=True)
    r=rr.meta['asset_returns'].iloc[:,0];w=rr.meta['held_weights'].iloc[:,0]
    if registered is not None:
        post=pd.to_datetime(r.index,utc=True)>utc(registered);r=r.loc[post];w=w.loc[post]
    trade=rr.meta['trades'];n=int(len(trade));active=int((w.abs()>0).sum())
    if not len(r):return {'status':'WAITING_FUTURE_BARS','bars':0,'trades':0,'active_bars':0}
    if not np.isfinite(r.to_numpy()).all():raise ValueError('nonfinite return')
    stats=trade_stats(trade);equity=(1+r).cumprod();dd=(equity/equity.cummax().clip(lower=1)-1).min()
    result={'status':'MEASURED_DESCRIPTIVE' if active else 'NO_ENTRY_EVIDENCE','bars':len(r),'trades':n,'active_bars':active,
            'net_return':float(equity.iloc[-1]-1) if active else None,'max_dd':float(dd) if active else None,
            'ruin':bool((equity<=0).any()) if active else None,'win_rate':stats.get('win_rate'),'payoff':stats.get('payoff'),
            'expectancy':stats.get('avg_trade'),'profit_factor':stats.get('profit_factor')}
    return {k:(None if isinstance(v,float) and not isfinite(v) else v) for k,v in result.items()}


def evaluate(q,spec,side,costs,epoch):
    if len(q.index)<2:return {'status':'WAITING_NATIVE_WARMUP'}
    sig=make_signals(q,spec);stress=Costs(costs.commission*STRESS,costs.slippage*STRESS,costs.borrow_annual,costs.funding_annual)
    hist=metrics(q,sig,spec,side,costs);hist_stress=metrics(q,sig,spec,side,stress)
    # A new registration never uses historical positions or their PnL.
    fs=future_signals(sig,q,epoch['registered_utc'])
    forward=metrics(q,fs,spec,side,costs,epoch['registered_utc']);forward_stress=metrics(q,fs,spec,side,stress,epoch['registered_utc'])
    return {'status':forward['status'],'retrospective':hist,'retrospective_2x':hist_stress,'forward':forward,'forward_2x':forward_stress,
            'source_basis':'native actual OHLCV mask; repository loader may use provider fallback; not execution proof',
            'research_only':True,'paper_approved':False,'live_allowed':False}


def atomic(p,x):
    p.parent.mkdir(parents=True,exist_ok=True);tmp=p.with_suffix('.tmp');tmp.write_text(canonical(x)+'\n');tmp.replace(p)


def run_slice(p,costs,cfg,assets,root,*,now=None,seconds=60,max_trials=None):
    now=utc(now or datetime.now(timezone.utc));cat=build_catalog(cfg,assets,costs=costs);identity=digest(cat);n=count(cat)
    folder=Path(root)/cfg['timeframe']/cfg['side']/identity;folder.mkdir(parents=True,exist_ok=True)
    catalog_path=folder/'catalog.json';state_path=folder/'progress.json'
    if not catalog_path.exists():atomic(catalog_path,{'catalog':cat,'registered_utc':now.isoformat(),'catalog_id':identity})
    else:
        if json.loads(catalog_path.read_text())['catalog']!=cat:raise ValueError('frozen catalog mismatch')
    state=json.loads(state_path.read_text()) if state_path.exists() else {'catalog_id':identity,'asset_cursor':0,'cells':{},'materializations':0}
    if state['catalog_id']!=identity:raise ValueError('catalog progress mismatch')
    deadline=time.monotonic()+seconds;prepared={};records=[];completed=0
    # No-data assets are retained by their complete catalog, not erased by the panel loader.
    for asset in cat['assets']:
        cell=state['cells'].setdefault(asset,{'frontier':0,'retry_next':0,'retry_stop':0,'visit':0})
        q,reason=strict_panel(p,asset,now) if p is not None else (None,'WAITING_DATA_PROVIDER')
        cell['status']=reason or 'OBSERVED_NATIVE_CANDLES'
        if q is None:continue
        prior=dict(cell.get('epoch') or {})
        epoch,changed=ensure_epoch(cell,q,now)
        epoch['native_archive']=archive_inputs(root,asset,q,epoch,prior)
        if changed and cell['retry_next']>=cell['retry_stop']:
            cell['retry_next']=0;cell['retry_stop']=cell['frontier'];cell['retry_token']=epoch['prefix_sha256']
        prepared[asset]=(q,epoch)
    names=cat['assets'];idle=0
    perms={asset:permutation(cat,asset,identity) for asset in names}
    while names and time.monotonic()<deadline and (max_trials is None or completed<max_trials):
        asset=names[state['asset_cursor']%len(names)];state['asset_cursor']+=1
        cell=state['cells'][asset]
        if asset not in prepared:idle+=1
        else:
            q,epoch=prepared[asset];frontier=cell['frontier'];retry=cell['retry_next']<cell['retry_stop']
            if not retry and cell.get('retry_token')!=epoch['prefix_sha256'] and frontier:
                cell['retry_next']=0;cell['retry_stop']=frontier;cell['retry_token']=epoch['prefix_sha256'];retry=True
            if retry and (frontier>=n or cell['visit']%2):position=cell['retry_next'];cell['retry_next']+=1
            elif frontier<n:position=frontier;cell['frontier']+=1
            else:position=None
            if position is None:idle+=1
            else:
                a,b=perms[asset];rank=(a*position+b)%n;spec=unrank(cat,rank);cell['visit']+=1;idle=0
                try:result=evaluate(q,spec,cat['side'],costs,epoch)
                except Exception as exc:result={'status':'WAITING_OR_NATIVE_ERROR','reason':f'{type(exc).__name__}: {exc}'[:240],'research_only':True}
                rec={'catalog_id':identity,'asset':asset,'position':position,'rank':rank,'spec':spec,'epoch':epoch['id'],'registered_utc':epoch['registered_utc'],
                     'data_start':epoch['start'],'data_through':epoch['through'],'data_sha256':epoch['prefix_sha256'],'native_archive':epoch['native_archive'],'checked_utc':now.isoformat(),'result':result}
                records.append({**rec,'receipt_sha256':digest(rec)});completed+=1;state['materializations']+=1
        if idle>=len(names):break
    if records:
        path=folder/('receipts-'+now.strftime('%Y%m%dT%H%M%S%f')+'-'+str(os.getenv('GITHUB_RUN_ID','local'))+'.jsonl')
        if path.exists():raise ValueError('immutable batch already exists')
        with path.open('x') as f:
            for rec in records:f.write(canonical(rec)+'\n')
    atomic(state_path,state)
    result={'catalog_id':identity,'per_asset_catalog':str(n),'total_catalog':str(n*len(names)),'assets':len(names),
        'materializations':state['materializations'],'distinct_rank_positions_visited':sum(c['frontier'] for c in state['cells'].values()),
        'new_receipts':len(records),'status_by_asset':{a:c['status'] for a,c in state['cells'].items()},'research_only':True,'paper_approved':False,'live_allowed':False}
    atomic(Path(root)/cfg['timeframe']/cfg['side']/'latest.json',result)
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',required=True);ap.add_argument('--seconds',type=int,default=60);a=ap.parse_args()
    from run import load_yaml,universe,arena_panel
    base=load_yaml('config/arena.yaml');assets=universe(base['universe'])['tickers'];errors=[]
    for tf in base.get('timeframes',['4h','1d']):
        cfg={k:(dict(v) if isinstance(v,dict) else v) for k,v in base.items()}
        for k,v in (base.get('by_timeframe',{}).get(tf) or {}).items():cfg[k]={**(cfg.get(k) or {}),**v} if isinstance(v,dict) else v
        cfg['timeframe']=tf
        try:p,cost=arena_panel(cfg,False)
        except Exception as exc:
            p=None;cost=Costs(**universe(base['universe']).get('costs',{}));errors.append([tf,str(exc)[:240]])
        for side in base.get('sides',['both','long','short']):
            print(canonical(run_slice(p,cost,{**cfg,'side':side},assets,a.out,seconds=a.seconds)),flush=True)
    if errors:print('Source outages (catalog retained): '+canonical(errors),flush=True)

if __name__=='__main__':main()
