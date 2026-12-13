"""Read-only public fleet capacity coordination. No trading or remote mutations.

Local Guardians remain responsible for preservation/repair. This coordinator
does not estimate billing quotas or change research cadence from missing data.
"""
import base64
import json
import os
import re
import subprocess
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.parse import quote

METRICS=('repository_bytes','artifact_bytes','cache_bytes','release_asset_bytes')
MAX_AGE=timedelta(hours=36)
NAME=re.compile(r'[A-Za-z0-9_.-]+\Z')

def api(path):
    raw=subprocess.check_output(['gh','api',path],text=True,stderr=subprocess.PIPE,timeout=30)
    return json.loads(raw)

def discover(owner,request=api):
    if not NAME.fullmatch(owner):raise ValueError('owner')
    rows=[];seen=set()
    for page in range(1,101):
        batch=request(f'users/{owner}/repos?type=owner&per_page=100&page={page}')
        if not isinstance(batch,list):raise ValueError('repository inventory')
        for r in batch:
            if r.get('owner',{}).get('login','').lower()!=owner.lower():continue
            if r.get('private') is not False or r.get('archived') is not False:continue
            name=r['name']
            if not NAME.fullmatch(name) or name in seen:raise ValueError('repository identity')
            seen.add(name);rows.append(name)
        if len(batch)<100:return sorted(rows,key=str.lower)
    raise ValueError('inventory pagination incomplete')

def native_status(health, now):
    """Read the semantic receipt independently of capacity completeness."""
    row=health.get("native_evidence_health")
    if not isinstance(row,dict) or row.get("schema")!=1:
        return {"status":"NOT_MEASURED"}
    state=row.get("status")
    if state in ("UNVERIFIED","DEFERRED_TIME_BUDGET"):
        return {"status":state}
    if state not in ("FRESH_RECEIPT","STALE_RECEIPT","SOURCE_REPORTED_FAILURE"):
        return {"status":"UNVERIFIED"}
    try:
        stamp=datetime.fromisoformat(row["observed_at"].replace("Z","+00:00"))
        hours=row["freshness_budget_hours"]
        pin=row["receipt_pin"]
        if type(hours) is not int or not 1<=hours<=168 or not re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}",pin):
            raise ValueError("receipt fields")
        age=(now-stamp).total_seconds()/3600
        if age< -5/60:raise ValueError("receipt future")
        if state=="FRESH_RECEIPT" and age>hours:state="STALE_RECEIPT"
        return {"status":state,"observed_at":stamp.isoformat(),"age_hours":round(max(0,age),2),
                "receipt_pin":pin,"research_effectiveness_verified":False}
    except (ValueError,TypeError,KeyError,AttributeError):
        return {"status":"UNVERIFIED"}

def measure(repo,now,request=api):
    result={'repository':repo,'status':'UNKNOWN','metrics':{},'pressure':[],'native_evidence':{'status':'NOT_MEASURED'}}
    try:
        envelope=request(f'repos/{repo}/contents/repository-health.json?ref=ops-health')
        if envelope.get('encoding')!='base64' or envelope.get('size',0)>2*1024**2:raise ValueError('report format')
        content=base64.b64decode(envelope['content'])
        if len(content)>2*1024**2:raise ValueError('report size')
        h=json.loads(content)
        if h.get('repository','').lower()!=repo.lower():raise ValueError('report identity')
        t=datetime.fromisoformat(h['observed_at'].replace('Z','+00:00'))
        if not timedelta(0)<=now-t<=MAX_AGE:return {**result,'status':'STALE'}
        result['native_evidence']=native_status(h,now)
        if h.get('status')=='incomplete':return {**result,'status':'INCOMPLETE'}
        if h.get('status') not in ('ok','attention'):raise ValueError('report status')
        m=h['metrics'];policy=h.get('operational_warning_budgets',{})
        forecasts=h.get('capacity_history',{}).get('forecasts',{})
        for k in METRICS:
            v=m.get(k)
            if k=='release_asset_bytes' and h.get('release_inventory_status')!='MEASURED':continue
            if type(v) is int and v>=0:result['metrics'][k]=v
        for key,budget in policy.items():
            value=m.get(key)
            if type(budget) is not int or budget<=0 or type(value) is not int or value<0:continue
            if key=='release_asset_bytes' and key not in result['metrics']:continue
            f=forecasts.get(key,{})
            days=f.get('stress_days_to_warning_budget')
            if value>=budget:result['pressure'].append({'metric':key,'reason':'BUDGET_EXCEEDED','ratio':round(value/budget,3)})
            elif f.get('basis')=='MEASURED_DAILY_SCENARIOS' and type(days) in (float,int) and 0<=days<=14:
                result['pressure'].append({'metric':key,'reason':'PROJECTED_14D','days':days})
        result['status']='MEASURED' if len(result['metrics'])==len(METRICS) else 'PARTIAL'
    except (OSError,ValueError,TypeError,KeyError,AttributeError,subprocess.SubprocessError):
        pass
    return result

def coordinate(owner,now,request=api,private_host=None):
    names=discover(owner,request)
    scope='PUBLIC_ACTIVE_ONLY'
    if private_host is not None:
        # Only the private workflow host may contribute its own private report.
        # Never use a broad token or publish this aggregate from a public host.
        prefix=owner+'/'
        if not private_host.startswith(prefix) or not NAME.fullmatch(private_host[len(prefix):]):
            raise ValueError('private host identity')
        meta=request('repos/'+private_host)
        if (meta.get('full_name','').lower()!=private_host.lower() or meta.get('private') is not True
                or meta.get('archived') is not False):
            raise ValueError('private host scope')
        if private_host[len(prefix):].lower() in {n.lower() for n in names}:raise ValueError('duplicate host')
        names.append(private_host[len(prefix):])
        scope='PUBLIC_ACTIVE_PLUS_PRIVATE_HOST'
    rows=[measure(owner+'/'+n,now,request) for n in names]
    totals={}
    for key in METRICS:
        values=[r['metrics'][key] for r in rows if key in r['metrics']]
        totals[key]={'measured_bytes':sum(values),'covered':len(values),'expected':len(rows),
                     'complete_measured_scope':bool(rows) and len(values)==len(rows)}
    pressure=[{'repository':r['repository'],**p} for r in rows for p in r['pressure']]
    pressure.sort(key=lambda p:(p['reason']!='BUDGET_EXCEEDED',p.get('days',0),-p.get('ratio',0),p['repository']))
    health_counts={}
    for row in rows:
        status=row["native_evidence"]["status"]
        health_counts[status]=health_counts.get(status,0)+1
    health_priority=[{"repository":row["repository"],**row["native_evidence"]} for row in rows
                     if row["native_evidence"]["status"]!="FRESH_RECEIPT"]
    return {'schema':1,'observed_at':now.isoformat(),'scope':scope,
            'native_evidence_summary':{'expected':len(rows),'counts':health_counts,'effectiveness_verified':False},
            'native_evidence_priority':health_priority,
            'billing_quota':'UNKNOWN','totals':totals,'repositories':rows,'priority':pressure,
            'action_policy':'Local Guardians preserve evidence first; no cross-repo write or research throttling.'}

def main():
    owner=os.environ['GITHUB_REPOSITORY'].split('/')[0]
    host=os.environ['GITHUB_REPOSITORY'] if os.getenv('FLEET_INCLUDE_PRIVATE_HOST')=='1' else None
    report=coordinate(owner,datetime.now(timezone.utc),private_host=host)
    print(json.dumps(report,indent=2))
    if os.getenv('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:
            f.write('## Fleet capacity ('+report['scope']+')\n\n')
            for k,v in report['totals'].items():
                f.write(f"- {k}: {v['measured_bytes']} bytes across {v['covered']}/{v['expected']} repositories\n")
            for p in report['priority']:
                f.write(f"- {p['repository']}: {p['metric']} {p['reason']}\n")
            f.write('\nAccount billing limits and any other private repository usage are unknown. No research jobs are disabled.\n')

if __name__=='__main__':main()
