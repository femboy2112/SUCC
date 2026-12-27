import unittest
from fractions import Fraction as Q
from pathlib import Path
import sys,importlib.util
PATH=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_collisionis_arithmeticae"
sys.path.insert(0,str(PATH))
import collision as C
s=importlib.util.spec_from_file_location("collisionis_probe",PATH/"probe.py")
P=importlib.util.module_from_spec(s);s.loader.exec_module(P)
class TestCollision(unittest.TestCase):
    def test_native_recurrence_and_formal_residue(self):
        for j in range(-30,61):
            self.assertEqual(C.U(j,4),(4*j*j+15)%16)
            self.assertEqual(C.U(j,4,True),8*j%16)
            self.assertEqual(C.U(j+1,20),(16*C.U(j,20)-C.gp(j,2**20))%2**20)
        for J in range(1,40):
            d=min(J,8)
            self.assertEqual(C.U(J,4*d),C.V.resid(C.V.upper_raw(J),16**d))
    def test_derivative_isometry(self):
        for j in range(-11,13):
            for h in (1,2,3,4,6,8,16,32,52,99):
                self.assertEqual(C.v2((C.F(j+h,24)-C.F(j,24))%2**24),C.v2(h))
    def test_critical_lift(self):
        for n in range(1,80):
            x=C.alpha(n)
            self.assertEqual(C.F(x,n),0)
            self.assertEqual(C.alpha(n+1)%2**n,x)
        self.assertEqual(C.alpha(2),2)
    def test_critical_quadratic_order(self):
        n=60;a=C.alpha(n);u=C.U(a,n)
        for r in range(15):
            for h in (1,3,7):
                x=a+h*2**r
                self.assertEqual(C.v2((C.U(x,n)-u)%2**n),2+2*r)
    def test_local_balls(self):
        n=60;a=C.alpha(n)
        for r in (0,1,3,5,9):
            for k in (1,3):
                x=a+k*2**r
                for dd in (r+2,r+3,r+6):C.local_fold(x,x+2**dd,n)
    def test_fibers_exhaustive(self):
        for n in range(1,11):
            tally={}
            for x in range(2**n):tally[C.U(x,n)]=tally.get(C.U(x,n),0)+1
            for y in range(2**n):
                a=C.fold_fiber(n,y)
                self.assertEqual(a["count"],tally.get(y,0))
    def test_incomplete_fiber_counts(self):
        for n in (5,9,18,41):
            for st,L in ((-9,32),(37,111),(100,23)):
                for x in (st,st+L//2,st+L):
                    y=C.U(x,n)
                    self.assertEqual(C.interval_fiber(C.fold_fiber(n,y),st,L),
                                     sum(C.U(j,n)==y for j in range(st,st+L)))
    def test_stationary_phase(self):
        for n in (1,5,7,8,10):
            for h in (1,3,-15):
                for a in (0,1,8,24,63):C.gauss_check(n,h,a)
    def test_complete_discrepancy(self):
        for n in (5,7,9,11):
            C.complete_discrepancy(n,[(Q(1,17),Q(1,32)),(Q(31,32),Q(1,8)),(Q(0),Q(1))])
    def test_native_high_exact(self):
        for s,N,k in ((0,1,1),(0,23,1),(17,13,3),(63,12,2)):
            a=C.native_cohorts(s,N,k)
            self.assertLessEqual(a["deep_exact_max"],6)
            self.assertLessEqual(a["deep_binary_exact_max"],6)
            self.assertLessEqual(a["deep_ordered_atom_square"],Q(12*a["deep_count"],N**4))
            if N>20:self.assertGreater(a["deep_count"],0)
    def test_actual_odd_gamma_step(self):
        a=C.native_cohorts(0,25,1)
        steps=[t for d in a["cohorts"] for t in d["transitions"]]
        self.assertTrue(any(t["t"]>1 for t in steps))
        self.assertTrue(any(t["t"]==1 for t in steps))
        self.assertTrue(all(t["gamma_kick"]>0 for t in steps))
    def test_knockout_rigorous_budget(self):
        for s,N,k,H in ((0,1,1,1),(0,13,1,7),(19,11,2,16)):
            a=C.knockout(s,N,k,H)
            self.assertLessEqual(abs(a["reference_collision"]),a["reference_cap"])
    def test_odd_alignment_countermodel(self):
        a=C.odd_alignment_control(9,15,2)
        self.assertGreater(a["mutant_mean"],Q(99,100))
        self.assertTrue(all(x["u"]==Q(x["crt"]["phase2"]) for x in a["rows"]))
    def test_signed_van_der_corput(self):
        for s,N,k,h,R in ((0,1,1,1,2),(0,12,1,1,4),(19,8,2,3,2)):
            a=C.differencing(s,N,k,h,R)
            if a["representatives"]:
                self.assertLessEqual(a["direct_mean_square_range"][0]*a["representatives"]**2,a["squared_cap"])
    def test_receipt_replay(self):
        import json,gzip
        self.assertEqual(P.run(),json.loads(gzip.decompress((PATH/"receipt.json.gz").read_bytes())))
if __name__=="__main__":unittest.main()
