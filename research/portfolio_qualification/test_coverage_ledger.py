import sqlite3
import unittest
from research.portfolio_qualification import coverage_ledger as c

class CoverageLedger(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.db.executescript("""
        CREATE TABLE combination_cursor(asset,frame,lane,version,next_rank);
        CREATE TABLE combination_debt_bits(asset,frame,lane,version,chunk,reason,bits,count);
        CREATE TABLE combination_pending(asset,frame,lane,version,rank);
        INSERT INTO combination_cursor VALUES('ABC','1d','exact','v1','100000000000000000000');
        INSERT INTO combination_pending VALUES('ABC','1d','exact','v1','4');
        """)
        self.db.execute("INSERT INTO combination_debt_bits VALUES (?,?,?,?,?,?,?,?)",
                        ("ABC","1d","exact","v1","0"*40,"blocked_history",b"\x05",2))
    def test_exact_big_integer_and_legacy_debt(self):
        r=c.inspect(self.db)["lanes"][0]
        self.assertEqual(r["blocked"],"3")
        self.assertEqual(r["covered_or_preexisting"],"99999999999999999997")
    def test_overlap(self):
        self.db.execute("UPDATE combination_pending SET rank='2'")
        with self.assertRaisesRegex(ValueError,"DUPLICATE"):
            c.inspect(self.db)
    def test_wrong_count(self):
        self.db.execute("UPDATE combination_debt_bits SET count=1")
        with self.assertRaisesRegex(ValueError,"BITMAP_COUNT"):
            c.inspect(self.db)
    def test_outside_frontier(self):
        self.db.execute("UPDATE combination_cursor SET next_rank='2'")
        with self.assertRaisesRegex(ValueError,"BEYOND"):
            c.inspect(self.db)

    def test_long_exact_chunk_and_focus_visits(self):
        chunk=10**70
        self.db.execute("UPDATE combination_cursor SET next_rank=?", (str(chunk*1024+12),))
        self.db.execute("INSERT INTO combination_cursor VALUES('ABC','1d','focus_core_visit','v1','999')")
        self.db.execute("INSERT INTO combination_debt_bits VALUES(?,?,?,?,?,?,?,?)",
                        ("ABC","1d","exact","v1",f"~{len(str(chunk)):06d}:{chunk}","blocked_data",b"\x08",1))
        result=c.inspect(self.db)
        self.assertEqual(result["asset_frame_lanes"],1)
        self.assertEqual(result["lanes"][0]["blocked"],"4")
