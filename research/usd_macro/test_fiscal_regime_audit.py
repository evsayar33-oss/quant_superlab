import unittest,tempfile,json
from pathlib import Path
from datetime import datetime,timezone,timedelta
from fiscal_regime_audit import check_event,digest,valid,source_check,publish_receipt,AUDIT
T=datetime(2026,12,5,tzinfo=timezone.utc)
def example():
 a={'schema':'GCR.usd-regime.v2','research_only':True,'trade_authorized':False,'paper_approved':False,'causality':'ASSOCIATION_ONLY','observed_at':T.isoformat(),'sources':{},'market_values':{},'features':{'cpi_yoy_pct':10},'formula_inputs':{'cpi_yoy_pct':{'current':110,'prior':100,'date':'2026-09-01','prior_date':'2025-09-01'}},'event_keys':{'cpi_yoy_pct':'x'},'scenario_not_forecast':[],'unresolved':{'cross_currency_basis':None,'auction_tail':None}};a['sha256']=digest(a);return a
class Tests(unittest.TestCase):
 def test_valid_and_resigned_tamper(self):
  a=example();self.assertEqual(check_event(a,T),1);a.pop('sha256');a['features']['cpi_yoy_pct']=99;a['sha256']=digest(a);valid(a)
  with self.assertRaises(ValueError):check_event(a,T)
 def test_public_excerpt_digest_not_raw(self):
  e={'source_url':'https://example.test/issuer','period_end':'2026-09-30','published_at':None,'values':{'amount':123},'reviewed_date':'2026-12-05','locator':'page 4'}
  s={**e,'source_type':'PUBLIC_PRIMARY_EXCERPT_REVIEWED','source_hash_basis':'NORMALIZED_PUBLIC_EXCERPT_NOT_RAW_DOCUMENT','reviewed_evidence':e,'source_sha256':digest(e),'first_seen_at':T.isoformat(),'ingested_at':T.isoformat(),'status':'OBSERVED','max_age_days':160}
  source_check(s,T)
  s['values']={'amount':456}
  with self.assertRaises(ValueError):source_check(s,T)
 def test_immutable_receipt(self):
  r={'schema':AUDIT,'research_only':True,'trade_authorized':False,'paper_approved':False,'status':'VERIFIED_RESEARCH_ONLY','source_event_sha256':'a'*64,'source_summary_sha256':'b'*64,'checked_at':T.isoformat()}
  with tempfile.TemporaryDirectory() as d:
   out=Path(d)/'latest.json';folder=Path(d)/'receipts'
   a=publish_receipt(r,out);b=publish_receipt({**r,'checked_at':(T+timedelta(days=1)).isoformat()},out,folder);self.assertEqual(a,b);self.assertEqual(json.loads(next(folder.glob('*.json')).read_bytes()),a)
 def test_matched_bill_absorption(self):
  r=example();r.pop('sha256');r['features'].update(issuer_direct_ust_delta_usd=10,bill_absorption_pct=20)
  r['formula_inputs'].update(issuer_direct_ust_delta_usd={'current':110,'prior':100,'current_period':'2026-09-30','prior_period':'2026-06-30'},bill_absorption_pct={'issuer_delta_usd':10,'bill_current':{'period':'2026-09-30','value':150},'bill_prior':{'period':'2026-06-30','value':100}})
  r['event_keys'].update(issuer_direct_ust_delta_usd='y',bill_absorption_pct='z');r['substitution_bounds_usd']=[0,10];r['sha256']=digest(r);self.assertEqual(check_event(r,T),3)
  r.pop('sha256');r['formula_inputs']['bill_absorption_pct']['bill_prior']['period']='2026-03-31';r['sha256']=digest(r)
  with self.assertRaises(ValueError):check_event(r,T)
 def test_divergence_arithmetic_and_enough_history(self):
  from statistics import mean,stdev
  from calendar import monthrange
  def d(y,m):return f'{y:04d}-{m:02d}-{monthrange(y,m)[1]:02d}'
  pairs=[]
  for n in range(9):
   y=2024+n//4;m=3*(n%4+1);p_y=y-(m==3);p_m=12 if m==3 else m-3
   pairs.append({'period':d(y,m),'prior_period':d(p_y,p_m),'stable_growth_pct':n+1,'prior_supply':100,'current_supply':101+n,'cofer_share_change_pp':n*n/10})
  x=pairs[-1];past=pairs[:-1];a=[q['stable_growth_pct'] for q in past];b=[q['cofer_share_change_pp'] for q in past];v=(x['stable_growth_pct']-mean(a))/stdev(a)-(x['cofer_share_change_pp']-mean(b))/stdev(b)
  r=example();r.pop('sha256');r['features']['dollarization_divergence_z']=v;r['event_keys']['dollarization_divergence_z']='q';r['formula_inputs']['dollarization_divergence_z']={'current':x,'prior_pairs':past}
  r['sources']['cofer']={'source_url':'https://example.test/fixture','source_sha256':'a'*64,'first_seen_at':T.isoformat(),'ingested_at':T.isoformat(),'period_end':x['period'],'published_at':None,'status':'OBSERVED','max_age_days':1000};r['sha256']=digest(r)
  self.assertEqual(check_event(r,T),2)
  r.pop('sha256');r['formula_inputs']['dollarization_divergence_z']['prior_pairs']=past[1:];r['sha256']=digest(r)
  with self.assertRaises(ValueError):check_event(r,T)
 def test_no_future_or_trade(self):
  a=example();a.pop('sha256');a['trade_authorized']=True;a['sha256']=digest(a)
  with self.assertRaises(ValueError):check_event(a,T)
if __name__=='__main__':unittest.main()
