import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_confluentiae_ramorum'))
import confluence as c
import dynamic_sieve as d
import sieve as s
class Confluence(unittest.TestCase):
    def test_two_rate(self):
        for x in range(1,256,2):c.blocks(x,6)
    def test_sharp(self):
        self.assertEqual(c.blocks(11,1)[0][6],'6')
    def test_pole(self):self.assertEqual(c.test_poles()[0],12600)
    def test_lattice(self):
        self.assertEqual(c.inverse((1,1,2,3),5),7)
        self.assertEqual(c.inverse((1,1,1,5),5),15)
        with self.assertRaises(ValueError):c.inverse((2,),3)
    def test_phases(self):self.assertEqual(c.test_phases(),1778)
    def test_rewrites(self):self.assertEqual(c.test_rewrite(),19)
    def test_dp(self):self.assertEqual(d.check_bank(4,12),81)
    def test_sieve(self):self.assertEqual(s.bank_sieve(3,8)['N'],3)
    def test_dynamic(self):
        a=d.run(4,16,1);self.assertLess(float(c.F(a['rows'][-1]['upper'])),1/6)
