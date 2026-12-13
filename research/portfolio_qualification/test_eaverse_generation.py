import unittest
from research.portfolio_qualification import eaverse_generation as G

class Generation(unittest.TestCase):
    def test_select_latest_and_fail_closed(self):
        full={"name":"state-00000000000000000010-"+"a"*64+".sqlite.zst","size":100}
        delta={"name":"state-delta-v2-00000000000000000011-"+"a"*64+"-"+"b"*64+"-"+"c"*64+".zip","size":50}
        self.assertEqual(G.select([full])["kind"],"full")
        self.assertEqual(G.select([delta,full])["target_sha256"],"b"*64)
        with self.assertRaises(ValueError):G.select([delta])
        with self.assertRaises(ValueError):G.select([full,delta,dict(delta)])
        with self.assertRaises(ValueError):G.select([full,{"name":"state-delta-v2-invalid","size":20}])
