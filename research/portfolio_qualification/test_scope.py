import tempfile
import unittest
from pathlib import Path
from research.portfolio_qualification.scope import inspect,PROFILES,AXES
from research.portfolio_qualification.audit import load_catalog

class NativeScope(unittest.TestCase):
    def test_all_repos_and_no_false_execution(self):
        self.assertEqual(set(PROFILES),{p["name"] for p in load_catalog()["projects"]})
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            p=root/"lab"/"indicators.py";p.parent.mkdir();p.write_text("pass")
            out=inspect("quant_superlab",root)
            self.assertEqual(set(out["axes"]),set(AXES))
            self.assertEqual(out["axes"]["technical"]["status"],"IMPLEMENTATION_PRESENT_NOT_TEST_PROOF")
            self.assertIsNone(out["axes"]["technical"]["completed_trials"])
            self.assertFalse(out["complete_coverage_claim"])
            self.assertEqual(out["axes"]["fundamental_event"]["status"],"UNKNOWN_OR_UNREGISTERED_NATIVE_AXIS")
