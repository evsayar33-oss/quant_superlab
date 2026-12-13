import unittest
from types import SimpleNamespace
import pandas as pd
from lab.strategy_recovery import study,inventory

class Recovery(unittest.TestCase):
    def test_matched_signal_and_next_open(self):
        ix=pd.date_range("2020-01-01",periods=8)
        o=pd.DataFrame({"A":[100,100,101,103,103,103,103,103]},index=ix)
        c=o.copy();c.iloc[1,0]=104
        mask=o>0
        p=SimpleNamespace(o=o,c=c,index=ix,member=mask,extra={"source_ohlcv_valid":mask.copy()})
        e=mask & False;e.iloc[0,0]=True
        x=mask & False;x.iloc[2,0]=True
        r=study(p,e,x,1,.001,ix[-1],holds=(3,))
        self.assertEqual(r["valid_events"],1)
        self.assertAlmostEqual(r["policies"]["3"]["target_1"]["mean_net"],.009)
        self.assertAlmostEqual(r["policies"]["3"]["original_signal_capped"]["mean_net"],.029)
        self.assertAlmostEqual(r["policies"]["3"]["target_1"]["mean_delta_vs_original_signal_capped"],-.02)
        p.extra["source_ohlcv_valid"].iloc[2,0]=False
        self.assertEqual(study(p,e,x,1,.001,ix[-1],holds=(3,))["valid_events"],0)
    def test_queue_does_not_change_verdict(self):
        seed={"rows":[{"id":"H1","verdict":"REJECT","spec":{"rule":"rsi"},"params":{"_exit":0}}]}
        self.assertEqual(inventory(seed)[0]["status"],"QUEUED")
        self.assertEqual(seed["rows"][0]["verdict"],"REJECT")

    def test_persistent_batch_skips_measured_and_retries_blocked(self):
        from lab.strategy_recovery import select_batch,update_progress,extend_seed
        q=[{"id":x,"status":"QUEUED","recovery_key":x} for x in ("A","B","C")]
        state=update_progress({},[{"id":"A","recovery_key":"A","status":"MEASURED_EXPLORATORY"},{"id":"B","recovery_key":"B","status":"BLOCKED_EXECUTION"}])
        self.assertEqual(select_batch(q,state),["C","B"])
        self.assertEqual(extend_seed({"rows":[{"id":"A"}]},{"hypotheses":{"A":{"verdict":"REJECT"},"B":{"verdict":"WATCH"}}})["rows"][0],{"id":"A"})

    def test_weight_intent_not_held_positions(self):
        from lab.strategy_recovery import weight_signals
        t=pd.DataFrame({"A":[0,.2,.3,-.4,0]})
        x=weight_signals(t)
        self.assertEqual(list(x[1][0].A),[False,True,False,False,False])
        self.assertEqual(list(x[-1][0].A),[False,False,False,True,False])
        self.assertTrue(x[1][1].A.iloc[3])

    def test_versioned_queue_preserves_original_and_selects_exact_keys(self):
        from lab.strategy_recovery import extend_seed,select_batch,update_progress
        from datetime import datetime,timezone,timedelta
        from unittest.mock import patch
        original={"id":"H1","verdict":"REJECT","spec":{"rule":"rsi"},"params":{"_exit":0},"variant":"a","data_end":"2020-01-01","reasons":None,"kind":None,"n_trials":1}
        changed={**original,"variant":"b","data_end":"2021-01-01"}
        seed=extend_seed({"rows":[original]},{"hypotheses":{"H1":changed}})
        self.assertEqual(len(seed["rows"]),2)
        self.assertEqual(seed["rows"][0],original)
        self.assertEqual(extend_seed(seed,{"hypotheses":{"H1":changed}}),seed)
        now=datetime(2026,12,13,tzinfo=timezone.utc)
        with patch("lab.strategy_recovery.capability",return_value="v1"):
            q=inventory(seed)
        self.assertNotEqual(q[0]["recovery_key"],q[1]["recovery_key"])
        state=update_progress({},[{**q[0],"status":"BLOCKED_EXECUTION"}],now)
        self.assertEqual(select_batch(q,state,by_key=True,now=now),[q[1]["recovery_key"]])
        self.assertEqual(len(select_batch(q,state,by_key=True,now=now+timedelta(days=1))),2)
        with patch("lab.strategy_recovery.capability",return_value="v2"):
            self.assertTrue(set(x["recovery_key"] for x in inventory(seed)).isdisjoint(x["recovery_key"] for x in q))
