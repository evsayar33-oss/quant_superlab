import unittest
from datetime import datetime,timezone
from fiscal_regime_audit import check_event,digest,valid
T=datetime(2026,12,5,tzinfo=timezone.utc)
def example():
 a={'schema':'GCR.usd-regime.v2','research_only':True,'trade_authorized':False,'paper_approved':False,'causality':'ASSOCIATION_ONLY','observed_at':T.isoformat(),'sources':{},'market_values':{},'features':{'cpi_yoy_pct':10},'formula_inputs':{'cpi_yoy_pct':{'current':110,'prior':100,'date':'2026-09-01','prior_date':'2025-09-01'}},'event_keys':{'cpi_yoy_pct':'x'},'scenario_not_forecast':[],'unresolved':{'cross_currency_basis':None,'auction_tail':None}};a['sha256']=digest(a);return a
class Tests(unittest.TestCase):
 def test_valid_and_resigned_tamper(self):
  a=example();self.assertEqual(check_event(a,T),1);a.pop('sha256');a['features']['cpi_yoy_pct']=99;a['sha256']=digest(a);valid(a)
  with self.assertRaises(ValueError):check_event(a,T)
 def test_no_future_or_trade(self):
  a=example();a.pop('sha256');a['trade_authorized']=True;a['sha256']=digest(a)
  with self.assertRaises(ValueError):check_event(a,T)
if __name__=='__main__':unittest.main()
