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
