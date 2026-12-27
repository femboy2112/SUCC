import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_reciprocitatis_causalis'))
import pingpong as r
class Reciprocity(unittest.TestCase):
    def test_exhaustion(self):
        w=(1,2,1);self.assertEqual(r.ball(w,27)[2:4],(0,47))
        self.assertIsNone(r.get_witness(27,w))
    def test_departure(self):
        for x in range(3,256,2):
            for z in range(1,x,2):
                d,w,A,a,b=r.departure(x,z)
                self.assertEqual(d,A+min(a,b))
        self.assertEqual(r.departure(23,15)[:3],(3,(1,1),2))
    def test_peel(self):
        self.assertEqual(r.peel(53,2),35)
        self.assertEqual(r.peel(53,3),53)
        with self.assertRaises(ValueError):r.ball((1,1),13)
    def test_optimizer(self):
        self.assertEqual(r.brute_checks(160),320)
        for r0 in range(3,12,2):
            x=2**r0-1
            self.assertEqual(r.branch_min(x,0)[0],x)
            self.assertGreater(r.tr.branch(x)[3],x)
    def test_log(self):
        for m in range(1,7):
            for a in range(1,2*3**(m-1)+1):
                self.assertEqual(r.dlog(pow(2,a,3**m),m),a)
        with self.assertRaises(ValueError):r.dlog(3,2)
    def test_mixed(self):self.assertEqual(r.mixed(),(30,90,5607))
    def test_seam(self):
        row=r.get_witness(23,(1,1));self.assertEqual(row[:2],(23,15))
        _,R,D,_,_=list(r.cc.talisman_rows(100))[-1]
        self.assertEqual(r.phase_witness(row,R,81)['signed_residual'],0)
        # Replace the terminal in a claimed word: direct replay must reject.
        with self.assertRaises(AssertionError):r.phase_witness((23,17)+row[2:],R,81)
    def test_all_cut_seams(self):
        from itertools import product
        overflow=0
        for n in range(1,5):
            for w in product(range(1,4),repeat=n):
                for j in range(n+1):overflow+=r.cut_seam(w,j)['overflow']
        self.assertGreater(overflow,0)
    def test_crossing(self):self.assertEqual(r.crossings(3,1000)['non_descent'],0)
    def test_matched(self):
        rows=r.matched_sieve(4,16)
        self.assertEqual(sum(x['additional_peels'] for x in rows),0)
    def test_poles(self):self.assertGreater(r.poles(128),0)
