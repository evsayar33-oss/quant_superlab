import unittest
from types import SimpleNamespace
from unittest.mock import patch
from lab import candidates as c
class Continuity(unittest.TestCase):
    def test_all_grid_points_not_sampled(self):
        rule=SimpleNamespace(source="test",grid={"x":list(range(1601))})
        with patch.dict(c.rules.RULES,{"coverage_test":rule}):
            candidate=c.RuleCandidate("coverage_test",exits=[0])
            rows=candidate.variants()
            self.assertEqual(len(rows),1601)
            self.assertEqual({r.params["x"] for r in rows},set(range(1601)))

    def test_exact_mixed_radix_catalog_and_permutation(self):
        from lab import full_grid as g
        registry={'A':SimpleNamespace(grid={'n':[2,5]}),'B':SimpleNamespace(grid={'m':[0,1]})}
        cfg={'universe':'test','timeframe':'4h','side':'long','exit_id':0,'stage2':{'filters':['none','trend_sma200'],'exits':[0,1],'sizes':[0,1],'combos':{'within':[0,3]}}}
        cat=g.build_catalog(cfg,['X','Y'],rule_registry=registry,execution='test')
        n=g.count(cat);self.assertEqual(n,4*9*2*2*2)
        self.assertEqual(len({g.canonical(g.unrank(cat,i)) for i in range(n)}),n)
        self.assertEqual({g.rank_at(cat,'X',i) for i in range(n)},set(range(n)))

    def test_missing_candle_never_treated_as_observed(self):
        import pandas as pd,numpy as np
        from lab.panel import Panel
        from lab import full_grid as g
        ix=pd.date_range('2026-01-01',periods=10,freq='4h');price=np.arange(10)+100.
        bars=pd.DataFrame({'Open':price,'High':price+1,'Low':price-1,'Close':price,'Volume':5.},index=ix)
        p=Panel.from_ohlcv({'X':bars.drop(ix[4]),'Y':bars});p.freq='4h';p.market='crypto'
        self.assertTrue(pd.notna(p.c.loc[ix[4],'X']))  # legacy convenience fill remains
        q,reason=g.strict_panel(p,'X',ix[-1]+pd.Timedelta(hours=4))
        self.assertIsNone(reason);self.assertEqual(list(q.index),list(ix[5:]))
        epoch,_=g.ensure_epoch({},q,ix[-1]+pd.Timedelta(hours=4));self.assertEqual(epoch['start'],g.utc(ix[5]).isoformat())

    def test_forward_mask_and_source_revision(self):
        import pandas as pd,numpy as np
        from lab.panel import Panel
        from lab import full_grid as g,rules
        ix=pd.date_range('2026-01-01',periods=8,freq='4h');price=np.arange(8)+100.
        bars=pd.DataFrame({'Open':price,'High':price+1,'Low':price-1,'Close':price,'Volume':5.},index=ix)
        p=Panel.from_ohlcv({'X':bars});p.freq='4h';p.market='crypto'
        q,_=g.strict_panel(p,'X',ix[-1]+pd.Timedelta(hours=4));cell={}
        e,_=g.ensure_epoch(cell,q,ix[3]);signals=pd.DataFrame(True,index=q.index,columns=q.columns)
        s=g.future_signals(rules.Signals(signals,signals),q,ix[3]);self.assertFalse(s.entry_long.iloc[:3,0].any());self.assertTrue(s.entry_long.iloc[3:,0].all())
        p.c.iloc[0,0]+=1.;q2,_=g.strict_panel(p,'X',ix[-1]+pd.Timedelta(hours=4))
        e2,_=g.ensure_epoch(cell,q2,ix[-1]+pd.Timedelta(hours=4));self.assertNotEqual(e['id'],e2['id']);self.assertEqual(cell['sealed_epochs'][0]['status'],'INTEGRITY_HOLD')

    def test_native_shared_archive_and_real_trade_engine_cycle(self):
        import pandas as pd,numpy as np,tempfile,json,gzip
        from pathlib import Path
        from lab.panel import Panel
        from lab.engine import Costs
        from lab import full_grid as g
        ix=pd.date_range('2026-01-01',periods=90,freq='4h');price=100+np.sin(np.arange(90)/3)*3
        bars=pd.DataFrame({'Open':price,'High':price+1,'Low':price-1,'Close':price,'Volume':5.},index=ix)
        def panel(n):
            p=Panel.from_ohlcv({'X':bars.iloc[:n]});p.freq='4h';p.market='crypto';return p
        cfg={'universe':'test','timeframe':'4h','side':'long','exit_id':0,'screen':{'rules':['rsi_reversal']},'stage2':{'exits':[0],'filters':['none'],'sizes':[0],'combos':{'within':[0]}}}
        with tempfile.TemporaryDirectory() as d:
            first=g.run_slice(panel(80),Costs(),cfg,['X','MISSING'],d,now=ix[79]+pd.Timedelta(hours=4),seconds=30,max_trials=1)
            self.assertEqual(first['new_receipts'],1);self.assertEqual(first['status_by_asset']['MISSING'],'WAITING_ASSET')
            paths=list(Path(d).rglob('receipts-*.jsonl'));rec=json.loads(paths[0].read_text());self.assertNotEqual(rec['result']['status'],'WAITING_OR_NATIVE_ERROR',rec['result'])
            self.assertEqual(rec['result']['forward']['status'],'WAITING_FUTURE_BARS')
            native=Path(d)/rec['native_archive'];self.assertTrue(native.exists());saved=json.loads(gzip.open(native,'rt').read());self.assertEqual(len(saved['index']),80)
            second=g.run_slice(panel(90),Costs(),cfg,['X','MISSING'],d,now=ix[-1]+pd.Timedelta(hours=4),seconds=30,max_trials=2)
            self.assertEqual(second['new_receipts'],2)
            snapshots=list(Path(d).rglob('*.json.gz'));self.assertEqual(len(snapshots),2)
            deltas=[json.loads(gzip.open(p,'rt').read()) for p in snapshots];delta=next(p for p in deltas if p['parent_data_sha256']);self.assertEqual(len(delta['index']),10)
