import unittest
import importlib.util
from pathlib import Path
from fractions import Fraction as F
from itertools import product
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_horologiorum_coniugatorum/clocks.py"
s=importlib.util.spec_from_file_location("hc",P); C=importlib.util.module_from_spec(s);s.loader.exec_module(C)

class Conjugate(unittest.TestCase):
    def test_two_complete_norm_clocks(self):
        for p,split,norm,quot in ((17,16,18,9),(19,18,20,10)):
            d=C.field_clock(p)
            self.assertEqual((d["split_order"],d["norm_order"],d["quotient_order"]),(split,norm,quot))
            self.assertEqual(d["states"],p*p-1)
        self.assertEqual(C.field_clock(19)["sign_carry"],9)
    def test_golden_return_defect(self):
        self.assertEqual([C.return_order(17,k) for k in (1,2,3)],[9,153,2601])
        self.assertEqual([C.return_order(19,k) for k in (1,2,3)],[19,19,361])
        for p in (17,19):
            R=C.golden_return(p);v=R["valuation"]
            self.assertEqual(C.T.val(R["return_parameter"],p),v)
            self.assertNotEqual(R["unit_mod_p"],0)
    def test_local_chart_and_branch(self):
        for p in (17,19):
            seams=[n for n in range(p) if any(a%p==0 for a in C.T.radicands(n))]
            self.assertEqual(seams,[] if p==17 else [1,2,10,11])
            for n in range(p):
                for a in (0,1,p**2-1):
                    q=C.encode(n,p,2,a)
                    self.assertEqual(q["native_disk"] is None,n in seams)
        for n in (1,2,10,11):
            with self.assertRaises(ValueError):C.native_poly(n,19,2)
    def test_actual_five_primary_rails(self):
        rows,null,births,v,out=C.quintuple_ledger(48)
        self.assertEqual(len(out),48)
        for row in out:
            for W in ("P","Q"):
                self.assertTrue(all(C.T.depth(row["complement"][W],p)==0 for p in C.P))
            self.assertEqual(row["clock10"],row["n"]%10)
        self.assertTrue(any(row["marks"][19]["P"]["native_disk"] is None for row in out))
    def test_selected_differencing(self):
        for r,scale in ((4,2**16),(5,2**24)):
            primes=C.P[:r];exps={p:C.CT.val(C.CT.int_power_floor(p,scale,1,1),p) for p in primes}
            z=C.kernel_plan(scale,exps)
            self.assertEqual(z["L"]%48,0)
            self.assertEqual(z["L"]%20,0)
            self.assertEqual(len(z["strides"]),r-1)
            self.assertTrue(z["derivatives"])
    def test_projective_adversary(self):
        for r in (3,4,5):
            x=C.projective_control(r)
            self.assertEqual(x["upper"]["actual"],(F(1,2),0))
            self.assertEqual(x["upper"]["norm_squared"],F(1,4))
    def test_proper_subset_control(self):
        for rank in (4,5):
            for i in range(rank):
                s=[(0,(),b,(F((-1)**(sum(b)-b[i])),0)) for b in product(range(2),repeat=rank)]
                x=C.contrast(s)
                self.assertEqual(x["norm_squared"],0)
                self.assertEqual(x["actual"],(0,0))
    def test_oriented_binary_ternary_bridge(self):
        for n in range(-150,151):
            x=C.chrono_bridge(n)
            self.assertEqual(x["orientation"],(n>0)-(n<0))
            if x["in_ternary_aperture"]:
                self.assertEqual(x["orientation"],x["orientation_from_local_ternary"])
            for j in range(-12,13):
                y=C.sign_bridge(n,j)
                self.assertEqual(y["ternary_residue"],n%9)
                self.assertEqual(y["parity"],(n%2)^((j//10)%2))
        self.assertEqual(C.chrono_bridge(-5)["orientation_from_local_ternary"],1)
    def test_native_selected(self):
        for rank in (4,5):
            x=C.literal_probe(24,rank)
            self.assertLess(x["error"],F(1,10**6));self.assertGreater(x["missing"],0)
            self.assertLessEqual(x["gamma_energy"],1)
if __name__=="__main__":unittest.main()
