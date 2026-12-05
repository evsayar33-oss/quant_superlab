"""Independent, read-only verification of V2 observed evidence, not source truth or ACCEPT.
No imports/execution from global_capital_radar.
"""
from datetime import datetime,date,timedelta,timezone
from pathlib import Path
from statistics import mean,stdev
import argparse,hashlib,json,math,re
SCHEMA='GCR.usd-regime.v2'
AUDIT='QS.usd-regime-audit.v2'
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def valid(x):
 if x.get('schema')!=SCHEMA or x.get('research_only') is not True or x.get('trade_authorized') is not False or x.get('paper_approved') is not False or x.get('causality')!='ASSOCIATION_ONLY' or x.get('sha256')!=digest({k:v for k,v in x.items() if k!='sha256'}):raise ValueError('invalid evidence receipt')
def same(x,y):
 if not math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-6):raise ValueError('formula mismatch')
def pct(a,b):return 100*(a/b-1)
def dt(x):
 t=datetime.fromisoformat(x)
 if t.utcoffset()!=timedelta(0):raise ValueError('non UTC clock')
 return t
def date_of(x):return date.fromisoformat(x[:10])
def source_check(s,observed):
 if not str(s.get('source_url','')).startswith('https://') or not re.fullmatch('[a-f0-9]{64}',s.get('source_sha256','')):raise ValueError('source identity')
 if s.get('source_type')=='PUBLIC_PRIMARY_EXCERPT_REVIEWED':
  e=s.get('reviewed_evidence',{})
  if s.get('source_hash_basis')!='NORMALIZED_PUBLIC_EXCERPT_NOT_RAW_DOCUMENT' or s['source_sha256']!=digest(e) or any(e.get(k)!=s.get(k) for k in ('source_url','period_end','published_at','values')) or date_of(e['reviewed_date'])>date_of(s['first_seen_at']):raise ValueError('reviewed excerpt identity')
 first=dt(s['first_seen_at']);ingested=dt(s['ingested_at']);period=date_of(s['period_end'])
 if not (period<=first.date()<=ingested.date()<=observed.date()) or first>ingested or ingested>observed:raise ValueError('source clock')
 if s.get('published_at') and (date_of(s['published_at'])<period or date_of(s['published_at'])>first.date()):raise ValueError('publication clock')
 if s['status']=='OBSERVED' and (observed.date()-period).days>s['max_age_days']:raise ValueError('stale as observed')
 for x in s.get('matched_period_receipts',[]):source_check(x,observed)

def check_event(r,now):
 valid(r);t=dt(r['observed_at'])
 if t>now:raise ValueError('future evidence')
 for s in r['sources'].values():source_check(s,t)
 for p in r['market_values'].values():
  if date_of(p['date'])>=t.date():raise ValueError('future or incomplete mark')
 f=r['features'];i=r['formula_inputs'];n=0
 if set(f)!=set(i) or set(f)!=set(r['event_keys']) or any(v is None or not math.isfinite(v) for v in f.values()):raise ValueError('feature manifest')
 for k in ('nominal_usd_7d_pct','real_usd_3m_pct','real_usd_12m_pct','nominal_gdp_yoy_pct','fx_jpy_7d_pct','fx_eur_7d_pct','cpi_yoy_pct'):
  if k in f:
   x=i[k];same(f[k],pct(x['current'],x['prior']));n+=1
   if k=='cpi_yoy_pct':
    a,b=date_of(x['date']),date_of(x['prior_date']);
    if a.year-b.year!=1 or a.month!=b.month or (t.date()-a).days>151:raise ValueError('CPI alignment')
 if 'usd_purchasing_power_yoy_pct' in f:
  x=i['usd_purchasing_power_yoy_pct'];same(f['usd_purchasing_power_yoy_pct'],pct(x['prior'],x['current']));n+=1
 if 'public_debt_gdp_pct' in f:
  x=i['public_debt_gdp_pct'];same(f['public_debt_gdp_pct'],100*x['debt_musd']/(1000*x['gdp_busd_saar']) if 'debt_musd' in x else r['sources']['FYGFGDQ188S']['values']['value']);n+=1
 if 'interest_receipts_pct' in f:
  x=i['interest_receipts_pct'];same(f['interest_receipts_pct'],100*x['interest']/x['receipts']);n+=1
 if 'primary_balance_gdp_pct' in f:
  x=i['primary_balance_gdp_pct'];expected=x['balance_gdp_pct']+x['interest_gdp_pct'] if 'balance_gdp_pct' in x else 100*(x['receipts_usd']-x['outlays_usd']+x['interest_usd'])/x['gdp_usd_saar'];same(f['primary_balance_gdp_pct'],expected);n+=1
 if 'effective_interest_pct' in f:
  x=i['effective_interest_pct'];same(f['effective_interest_pct'],100*x['interest_musd']/x['mean_fy_boundary_debt_musd']);n+=1
 if 'r_minus_g_pp' in f:same(f['r_minus_g_pp'],f['effective_interest_pct']-f['nominal_gdp_yoy_pct']);n+=1
 for k in ('repo_policy_bp','tgcr_policy_bp','bgcr_policy_bp'):
  if k in f:x=i[k];same(f[k],100*(x['rate']-x['policy']));n+=1
 if 'sofr_volume_z' in f:
  x=i['sofr_volume_z'];same(f['sofr_volume_z'],(x['current']-x['prior_mean'])/x['prior_sd']);n+=1
 if 'funding_stress_z' in f:
  x=i['funding_stress_z']['components'];same(f['funding_stress_z'],sum((v['current']-v['mean'])/v['sd'] for v in x));n+=1
 if 'term_curve_bp' in f:x=i['term_curve_bp'];same(f['term_curve_bp'],100*(x['long']-x['short']));n+=1
 for k,src in (('swap_lines_usd_m','SWPT'),('term_premium_pct','THREEFYTP10'),('real_yield_pct','DFII10'),('inflation_expectation_pct','T10YIE')):
  if k in f:same(f[k],r['sources'][src]['values']['value']);n+=1
 for k,field in (('foreign_official_tic_usd','official_net_usd'),('foreign_private_tic_usd','private_net_usd')):
  if k in f:same(f[k],r['sources']['tic']['values'][field]);n+=1
 if 'cofer_usd_share_change_pp' in f:
  x=r['sources']['cofer']['values'];same(f['cofer_usd_share_change_pp'],x['usd_share_pct']-x['previous_share_pct']);n+=1
 if 'marketable_refi_365d_pct' in f:
  x=r['sources']['mspd']['values'];same(f['marketable_refi_365d_pct'],100*x['maturity_buckets_usd']['365']/x['constituent_principal_usd']);n+=1
 if 'net_bill_stock_change_usd' in f:
  a,b=r['sources']['mspd']['values']['monthly_totals'];same(f['net_bill_stock_change_usd'],a['bills_usd']-b['bills_usd']);n+=1
 for k,a,b,mult in [('auction_bid_to_cover','tendered','accepted',1),('auction_indirect_share_pct','indirect','competitive',100),('auction_direct_share_pct','direct','competitive',100)]:
  if k in f:x=i[k];same(f[k],mult*x[a]/x[b]);n+=1
 if 'tether_bill_est_usd' in f:
  x=r['sources']['tether']['values'];same(f['tether_bill_est_usd'],x['assets_usd']*x['cash_bucket_pct']*x['bill_of_cash_pct']/10000);same(f['tether_repo_est_usd'],x['assets_usd']*x['cash_bucket_pct']*(x['overnight_repo_of_cash_pct']+x['term_repo_of_cash_pct'])/10000);n+=2
 if 'circle_direct_treasury_usd' in f:same(f['circle_direct_treasury_usd'],r['sources']['circle']['values']['direct_treasury_usd']);n+=1
 if 'circle_lookthrough_ust_usd' in f:
  c=r['sources']['circle'];m=r['sources']['circle_mmf'];
  if c['period_end']!=m['period_end']:m=next(x for x in m['matched_period_receipts'] if x['period_end']==c['period_end'])
  a,b=c['values'],m['values'];same(f['circle_lookthrough_ust_usd'],a['direct_treasury_usd']+a['mmf_usd']*b['treasury_usd']/b['nav_usd']);same(f['circle_lookthrough_repo_usd'],a['mmf_usd']*b['treasury_repo_usd']/b['nav_usd']);n+=2
 if 'issuer_direct_ust_delta_usd' in f:
  x=i['issuer_direct_ust_delta_usd'];same(f['issuer_direct_ust_delta_usd'],x['current']-x['prior']);
  if r['substitution_bounds_usd']!=sorted([0,f['issuer_direct_ust_delta_usd']]):raise ValueError('substitution endpoints')
  n+=1
 if 'bill_absorption_pct' in f:
  x=i['bill_absorption_pct'];a,b=x['bill_current'],x['bill_prior'];d=i['issuer_direct_ust_delta_usd']
  if a['period']!=d['current_period'] or b['period']!=d['prior_period'] or a['value']<=b['value']:raise ValueError('bill quarter mismatch')
  same(x['issuer_delta_usd'],f['issuer_direct_ust_delta_usd']);same(f['bill_absorption_pct'],100*x['issuer_delta_usd']/(a['value']-b['value']));n+=1
 if 'dollarization_divergence_z' in f:
  x=i['dollarization_divergence_z'];cur=x['current'];past=x['prior_pairs'];periods=[z['period'] for z in [*past,cur]]
  if len(past)<8 or periods!=sorted(set(periods)) or cur['period']!=r['sources']['cofer']['period_end']:raise ValueError('quarter alignment')
  for y in [*past,cur]:
   a,b=date_of(y['period']),date_of(y['prior_period'])
   if a.year*12+a.month-(b.year*12+b.month)!=3 or a.month not in (3,6,9,12):raise ValueError('quarter spacing')
   same(y['stable_growth_pct'],pct(y['current_supply'],y['prior_supply']))
  a=[y['stable_growth_pct'] for y in past];b=[y['cofer_share_change_pp'] for y in past]
  same(f['dollarization_divergence_z'],(cur['stable_growth_pct']-mean(a))/stdev(a)-(cur['cofer_share_change_pp']-mean(b))/stdev(b));n+=1
 if 'token_hhi' in f:
  a=[x['units'] for x in r['sources']['stable_tokens']['values']['tokens']];same(f['token_hhi'],sum((x/sum(a))**2 for x in a));n+=1
 for k in ('usdt_depeg_bp','usdc_depeg_bp'):
  if k in f:same(f[k],10000*(i[k]['price']-1));n+=1
 if 'redemption_proxy_7d_pct' in f:same(f['redemption_proxy_7d_pct'],max(0,-f['stablecoin_supply_change_7d_pct']));n+=1
 if 'stablecoin_supply_change_7d_pct' in f:
  same(f['stablecoin_supply_change_7d_pct'],i['stablecoin_supply_change_7d_pct']['value']);n+=1
 for x in r['scenario_not_forecast']:
  d=f['public_debt_gdp_pct']
  for y in range(1,11):
   d=(1+x['i_pct']/100)*d/(1+x['g_pct']/100)-x['primary_balance_gdp_pct']+x['stock_flow_gdp_pct']
   if str(y) in x['debt_gdp_pct']:same(d,x['debt_gdp_pct'][str(y)]);n+=1
 if r['unresolved'].get('cross_currency_basis') is not None or r['unresolved'].get('auction_tail') is not None:raise ValueError('unverified basis/tail')
 return n

def audit(root,now):
 root=Path(root);base={'schema':AUDIT,'research_only':True,'trade_authorized':False,'paper_approved':False,'checked_at':now.isoformat()}
 if not (root/'latest.json').exists():return base|{'status':'NO_SOURCE_EVIDENCE'}
 latest=json.loads((root/'latest.json').read_bytes());summary=json.loads((root/'summary.json').read_bytes());valid(latest);valid(summary)
 events=[json.loads(p.read_bytes()) for p in sorted((root/'events').glob('*.json'))];n=sum(check_event(x,now) for x in events)
 if latest not in events or summary['event_count']!=len(events) or summary['latest_event_sha256']!=latest['sha256'] or summary['event_set_sha256']!=digest(sorted((x['observed_at'],x['sha256']) for x in events)):raise ValueError('manifest mismatch')
 if any(x.get('accept') is not False for x in summary['tracks']):raise ValueError('unapproved acceptance')
 if summary.get('registered_tracks',0)<1:raise ValueError('empty registered family')
 status='VERIFIED_RESEARCH_ONLY' if n and now-dt(latest['observed_at'])<=timedelta(days=3) else 'STALE_OR_INSUFFICIENT'
 return base|{'status':status,'source_event_sha256':latest['sha256'],'source_summary_sha256':summary['sha256'],'source_status':latest['status'],'events':len(events),'formula_checks':n,'registered_tracks':summary['registered_tracks'],'missing_features':latest['missing_features'],'note':'Independent arithmetic, clock and manifest only; not primary-source truth, causal validation or live authority.'}
def publish_receipt(res,out,receipt_dir=None):
 res={**res,'sha256':digest(res)}
 out.parent.mkdir(parents=True,exist_ok=True)
 if receipt_dir and res['status']=='VERIFIED_RESEARCH_ONLY':
  receipt_dir.mkdir(parents=True,exist_ok=True)
  path=receipt_dir/(res['source_event_sha256']+'-'+res['source_summary_sha256']+'.json')
  # Preserve the first audited receipt for this exact event and summary.
  for candidate in (path,out):
   if not candidate.exists():continue
   old=json.loads(candidate.read_bytes())
   same_pair=all(old.get(k)==res.get(k) for k in ('source_event_sha256','source_summary_sha256'))
   valid_old=old.get('schema')==AUDIT and old.get('research_only') is True and old.get('trade_authorized') is False and old.get('paper_approved') is False and old.get('status')=='VERIFIED_RESEARCH_ONLY' and old.get('sha256')==digest({k:v for k,v in old.items() if k!='sha256'}) and same_pair
   if candidate==path and not valid_old:raise ValueError('immutable audit receipt mismatch')
   if valid_old and dt(old['checked_at'])<=dt(res['checked_at']):res=old;break
  if not path.exists():path.write_text(json.dumps(res,sort_keys=True,indent=2)+'\n')
 out.write_text(json.dumps(res,sort_keys=True,indent=2)+'\n');return res

def main():
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--receipt-dir',type=Path);a=p.parse_args();res=publish_receipt(audit(a.root,datetime.now(timezone.utc)),a.out,a.receipt_dir);print('USD_REGIME_AUDIT',res['status'],res.get('formula_checks',0))
if __name__=='__main__':main()
