import unittest
from datetime import datetime,timezone
from research.portfolio_qualification.learning_routes import evaluate,run
from research.portfolio_qualification.native_fleet import summarize
NOW=datetime(2026,12,14,12,tzinfo=timezone.utc)
def source(total=1):
    row={"schema":"FSI_BIST_1","research_scope":"FUNDAMENTAL_ONLY","research_only":True,"trade_authorized":False,
         "asof":"2026-12-14T11:00:00Z","discovery":{"research_scope":"FUNDAMENTAL_ONLY",
         "peer_source":{"peer":"US_SCANNER","status":"SOURCE_VERIFIED","blob_sha":"a"*40,"observed_at":"2026-12-14T10:00:00Z",
                        "research_only":True,"trade_authorized":False},
         "peer_learning":{"admitted":total,"pending":23,"research_only":True,"trade_authorized":False},
         "counts":{"peer_design_admitted":total},"peer_feedback_total":0}}
    ident={"bytes":123,"sha256":"b"*64}
    return {"evidence":{"latest":row,"checkpoint":{"schema":"fsi.checkpoint.v1","latest":ident}},
            "identities":{"latest":ident},"ref_pins":{"fsi-state":"c"*40},"errors":{}}
class LearningTests(unittest.TestCase):
    def test_real_admission_contract_not_mature_feedback(self):
        r=evaluate("US_SCANNER","bist_scanner","fundamental_recipe_feedback",source(),NOW)
        self.assertEqual(r["status"],"LOCAL_ADMISSION_OBSERVED")
        self.assertEqual(r["native_feedback_recorded"],0)
        self.assertFalse(r["independent_validation_verified"])
        self.assertEqual(evaluate("US_SCANNER","bist_scanner","fundamental_recipe_feedback",source(0),NOW)["status"],"WAITING_LOCAL_ADMISSION")
    def test_wrong_checkpoint_and_stale_fail_closed(self):
        f=source();f["identities"]["latest"]={"bytes":1}
        self.assertEqual(evaluate("US_SCANNER","bist_scanner","fundamental_recipe_feedback",f,NOW)["status"],"UNVERIFIED_OR_UNAVAILABLE")
        f=source();f["evidence"]["latest"]["asof"]="2026-11-01T10:00:00Z"
        self.assertEqual(evaluate("US_SCANNER","bist_scanner","fundamental_recipe_feedback",f,NOW)["status"],"UNVERIFIED_OR_UNAVAILABLE")
    def test_private_is_never_fetched_and_no_full_fleet_claim(self):
        urls=[]
        def fetch(url,token):
            urls.append(url);raise ValueError("not present")
        r=run(NOW,fetch=fetch)
        self.assertEqual(len(r["repos"]),12)
        self.assertFalse(any("us_f1_bot" in u for u in urls))
        self.assertFalse(r["full_fleet_learning_verified"])
        self.assertTrue(all(x["status"]=="UNVERIFIED_OR_UNAVAILABLE" for x in r["routes"]))
