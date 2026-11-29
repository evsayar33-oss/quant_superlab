import unittest
from research.portfolio_qualification import eaverse_report_gate as g

class ReportGateTests(unittest.TestCase):
    def test_all_known_report_types(self):
        for schema,key in g.REPORTS.items():
            if schema=="eaverse.intraday_joint.v1":continue # schema requires exact evidence below
            report={"schema":schema,"paper_eligible":False}
            if key:
                report[key]=[{"id":"x"}]
            result=g.review_report(report)
            self.assertTrue(result["registered_schema"])
            self.assertTrue(result["records"][0]["gate"]["blockers"])
            self.assertFalse(result["central_lab_accept"])
    def test_unknown_and_promotion(self):
        self.assertEqual(g.review_report({"schema":"unknown"})["classification"],"UNMAPPED_REPORT_BLOCKED")
        with self.assertRaisesRegex(ValueError,"UNAUTHORIZED"):
            g.review_report({"schema":"unknown","live_allowed":True})
    def test_cohort_hash(self):
        with self.assertRaisesRegex(ValueError,"HASH"):
            g.review_cohort({"panel":{"sha256":"bad"}})

    def test_intraday_exact_arithmetic_and_tampering(self):
        schema="eaverse.intraday_joint.v1";spec={"frame":"4h","direction":"long"}
        def fold(start,end):
            return {"metrics":{"net":.1},"returns":[.1],"matched_control_metrics":{"net":.02},
                    "matched_control_returns":[.02],"excess_net":.08,"from_utc":start,"through_utc":end}
        row={"frame":"4h","lane":"joint","rank":"0","spec":spec,"id":g.digest([schema,spec]),
             "status":"evaluated_descriptive","folds":{"discovery":fold("2025-01-01","2025-05-01"),
             "validation":fold("2025-05-02","2025-06-01")}}
        report={"schema":schema,"venue":"BINANCE_SPOT","historical_only":True,"spot_long_only":True,"attempts":[row]}
        report["sha256"]=g.digest(report)
        r=g.review_report(report)
        self.assertEqual(r["intraday_arithmetic"]["paths_reproduced"],4)
        self.assertFalse(r["paper_approved"])
        row["folds"]["validation"]["returns"]=[.2]
        with self.assertRaisesRegex(ValueError,"HASH"):
            g.review_report(report)
        report.pop("sha256");report["sha256"]=g.digest(report)
        with self.assertRaisesRegex(ValueError,"PATH_NET"):
            g.review_report(report)
