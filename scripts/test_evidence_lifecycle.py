import unittest
from datetime import datetime, timezone, timedelta
from evidence_lifecycle import plan, SCHEMA

NOW = datetime(2026, 12, 11, tzinfo=timezone.utc)
H = "a"*64

def item(i, kind, age=200, deps=None, proof=None, **kw):
    return {"id": i, "kind": kind, "pinned": False, "depends_on": deps or [],
            "terminal_at": (NOW-timedelta(days=age)).isoformat(), "sha256": H,
            "bytes": 100, "proof": proof or {}, **kw}

def inventory(rows, **kw):
    return {"schema": SCHEMA, "records": rows, "inventory_complete": True,
            "consumer_graph_complete": True, "consumer_versions_pinned": True,
            "source_manifest_sha256": H, **kw}

def result(rows, **kw):
    return {d["id"]: d for d in plan(inventory(rows, **kw), NOW)["decisions"]}

class LifecycleTests(unittest.TestCase):
    def test_transitive_protection_even_for_old_negative(self):
        rows=[item("winner","positive",deps=["middle"]), item("middle","terminal_negative",deps=["raw"]),
              item("raw","terminal_negative")]
        self.assertTrue(all(x["action"]=="KEEP" for x in result(rows).values()))

    def test_incomplete_graph_never_reclaims(self):
        rows=[item("bad","terminal_negative",proof={"terminal_verified":True}),item("x","active",deps=["missing"])]
        self.assertTrue(all(x["action"]=="KEEP" for x in result(rows).values()))
        self.assertEqual(result(rows[:1], consumer_graph_complete=False)["bad"]["action"],"KEEP")

    def test_age_is_not_negative_evidence(self):
        self.assertEqual(result([item("x","terminal_negative")])["x"]["action"],"KEEP")
        self.assertEqual(result([item("x","insufficient")])["x"]["action"],"KEEP")
        self.assertEqual(result([item("x","anything")])["x"]["action"],"KEEP")

    def test_age_tiers_and_required_summary(self):
        p={"terminal_verified":True,"negative_index_id":"negative-index","negative_index_sha256":H,"summary_independently_verified":True,
           "retention_reviewed":True,"holdout_and_research_dependence_clear":True}
        rows=[item(str(age),"terminal_negative",age=age,proof=p) for age in [29,30,89,90,179,180]]+[item("negative-index","audit")]
        self.assertEqual([result(rows)[str(x)]["action"] for x in [29,30,89,90,179,180]],
                         ["KEEP","LOSSLESS_COMPRESSION_REVIEW","LOSSLESS_COMPRESSION_REVIEW",
                          "COMPACT_SUMMARY_REVIEW","COMPACT_SUMMARY_REVIEW","MINIMAL_MEMORY_REVIEW"])
        self.assertEqual(result([item("x","terminal_negative",proof={"terminal_verified":True})])["x"]["action"],
                         "LOSSLESS_COMPRESSION_REVIEW")

    def test_negative_summary_requires_real_protected_index(self):
        p={"terminal_verified":True,"negative_index_id":"index","negative_index_sha256":H,
           "summary_independently_verified":True,"retention_reviewed":True,
           "holdout_and_research_dependence_clear":True}
        rows=[item("negative","terminal_negative",proof=p)]
        self.assertEqual(result(rows)["negative"]["action"],"LOSSLESS_COMPRESSION_REVIEW")
        rows.append(item("index","audit"))
        rows[1]["sha256"]="b"*64
        self.assertEqual(result(rows)["negative"]["action"],"LOSSLESS_COMPRESSION_REVIEW")
        rows[1]["sha256"]=H
        self.assertEqual(result(rows)["negative"]["action"],"MINIMAL_MEMORY_REVIEW")

    def test_duplicate_needs_protected_survivor_and_exact_hash(self):
        p={"survivor_id":"source","cold_restore_verified":True,"retention_reviewed":True}
        rows=[item("source","source"),item("dup","exact_duplicate",proof=p)]
        self.assertEqual(result(rows)["dup"]["action"],"RECLAIM_REVIEW")
        rows[0]["sha256"]="b"*64
        self.assertEqual(result(rows)["dup"]["action"],"KEEP")
        rows[0]["sha256"]=H
        rows[0]["kind"]="terminal_negative"
        self.assertEqual(result(rows)["dup"]["action"],"KEEP")

    def test_rebuild_cache_needs_semantic_parity_and_seven_days(self):
        p={"survivor_id":"source","cold_restore_verified":True,"retention_reviewed":True}
        rows=[item("source","source"),item("cache","rebuildable_cache",proof=p)]
        self.assertEqual(result(rows)["cache"]["action"],"KEEP")
        p["rebuild_semantic_parity"]=True
        self.assertEqual(result(rows)["cache"]["action"],"RECLAIM_REVIEW")
        rows[1]["terminal_at"]=(NOW-timedelta(days=6)).isoformat()
        self.assertEqual(result(rows)["cache"]["action"],"KEEP")

    def test_planner_cannot_authorize_deletion(self):
        p=plan(inventory([item("a","positive")]),NOW)
        self.assertFalse(p["delete_authorized"])
        self.assertFalse(p["decisions"][0]["delete_authorized"])
        self.assertEqual(p["actual_reclaimed_bytes"],0)

    def test_references_from_unprotected_records_also_block(self):
        p={"terminal_verified":True}
        rows=[item("a","terminal_negative",proof=p),item("b","terminal_negative",deps=["a"],proof=p)]
        self.assertEqual(result(rows)["a"]["action"],"KEEP")

if __name__ == "__main__":
    unittest.main()
