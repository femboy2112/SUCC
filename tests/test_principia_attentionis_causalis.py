import sys, unittest, importlib.util
from pathlib import Path
from fractions import Fraction as F

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_attentionis_causalis"
sp=importlib.util.spec_from_file_location("native_attention",P/"attention.py")
A=importlib.util.module_from_spec(sp);sp.loader.exec_module(A)

class TestChronologicalAttention(unittest.TestCase):
    def test_actual_source_with_lanes_and_prefix(self):
        for params in ((0,6,4),(17,8,11),(43,5,2)):
            z=A.source(*params)
            self.assertEqual(A.recover(z["rows"],z["outputs"]),z["history"]["v"])
            self.assertTrue(all(sum(r["delta"])==0 for r in z["derivatives"]))
    def test_signed_susceptibility(self):
        p=[F(1,3),F(1,6),F(1,2)]
        h=[F(-3),F(2),F(1)]
        self.assertEqual(A.susceptibility(p,[F(7)]*3),[0]*3)
        self.assertLess(A.cross(p,h,[-x for x in h]),0)
        self.assertGreater(A.cross(p,h,h),0)
        A.secant(p,h,F(1,10))
    def test_boundary_semigroup_and_adversaries(self):
        z=A.stationary_controls()
        self.assertNotEqual(z["conditional_product"],z["conditional_order5"])
        self.assertEqual(z["adaptive_mean"],F(1,4))
    def test_mixed_native_cell(self):
        for params in ((160,1,2,80,2,-1),(320,0,1,150,1,1)):
            z=A.cell(params,3)
            self.assertGreaterEqual(len(z["rows"]),2)
            self.assertEqual(z["Q"],18)
            self.assertEqual(len(z["lift"]["winding"]),len(z["rows"])-1)
            self.assertGreater(z["rows"][-1]["clock"]["shape"],10**20)
            self.assertGreater(z["rows"][-1]["clock"]["tail"][0],0)
    def test_outward_clock_contains_exact_small_order(self):
        x=[F(1,7),F(2,3),F(3,11)]
        p=A.row(x,2,5)["p"]
        bounds=A.clock_row(x,2,5,A.Q)["p"]
        self.assertTrue(all(l<=q<=u for q,(l,u) in zip(p,bounds)))
    def test_authentic_fo_tail_interval(self):
        z=A.fo_probe(96,5,3,4,1,(1,))
        for r in z["rows"]:
            self.assertGreater(r["denominator"][0],0)
            for a in r["turns"]:
                self.assertLessEqual(*a["interval"])
        self.assertGreater(z["tail"],0)
    def test_causal_revaluation_zero_if_same_old_conditional(self):
        z=A.derivative([F(2,3),F(1,3)],[F(1,3),F(1,6),F(1,2)])
        self.assertEqual(z["historical"],[0]*3)
        self.assertEqual(z["arrival"],z["delta"])

if __name__=="__main__":unittest.main()
