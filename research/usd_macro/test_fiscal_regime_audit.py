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
 def test_no_future_or_trade(self):
  a=example();a.pop('sha256');a['trade_authorized']=True;a['sha256']=digest(a)
  with self.assertRaises(ValueError):check_event(a,T)
if __name__=='__main__':unittest.main()
