import sys,unittest,importlib.util
from fractions import Fraction as F
from pathlib import Path
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_gammae_computationalis"
sys.path.insert(0,str(P))
import computational as C
sp=importlib.util.spec_from_file_location("computational_probe",P/"probe.py")
probe=importlib.util.module_from_spec(sp);sp.loader.exec_module(probe)
sys.path.pop(0)

class ComputationalGamma(unittest.TestCase):
    def test_finite_order_group(self):
        x=[F(7,3),-2,F(1,7),0,9,1]
        for q in (16,F(1,16)):
            for a,b in ((F(1,2),F(5,3)),(F(-7,5),F(3,7)),(0,1)):
                for direction in (True,False):
                    self.assertEqual(C.apply(a,q,C.apply(b,q,x,direction),direction),C.apply(a+b,q,x,direction))
                    self.assertEqual(C.apply(-a,q,C.apply(a,q,x,direction),direction),x)
    def test_actual_signed_source_join(self):
        for J in (0,2,23,50):
            r=C.source_history(J,5,F(3,2))
            self.assertEqual(C.apply(1,16,r["past"]),r["v"])
            self.assertEqual(C.apply(1,F(1,16),r["future"],False),r["v"])
        # Upper-reference anchor is not the uncorrected zero origin.
        self.assertNotEqual(C.source_history(0,2,F(1,2))["v"][0],0)
    def test_stroboscopic_carry(self):
        for Q in (2,3,5):
            for s in (1,F(1,2),F(-1,3),3):
                for q in (16,F(1,16)):C.strobe(s,q,Q,12)
        r=C.strobe(F(1,2),F(1,16),2,7)
        self.assertLess(r["fold"][2],0)
        self.assertNotEqual(r["fine"][2],r["coarse"][2])
    def test_winding_descent_control(self):
        r=C.unfold_mutation()
        self.assertEqual((r["output_y"][0]-r["output_x"][0])%1,F(1,16))
    def test_shared_vs_independent_tensor(self):
        x=[F((-1)**j) for j in range(8)]
        r=C.shared_history(12,F(1,16),[x,x])
        self.assertEqual(r["joint"],[1]*8)
        self.assertEqual(r["independent"],[(F(15,17)**24)]*8)
    def test_exact_boundary_fold(self):
        q=F(1,16)
        for s in (1,2,4):
            for n in (2,7,11):
                self.assertTrue(0<C.exact_boundary(s,q,n)<1)
            if s==1:
                self.assertEqual(C.bilateral_integer(s,q,3),(1-q)/(1+q)*q**3)
    def test_huge_native_order_and_interval_control(self):
        a=C.cyclic_kernel(8,18,2)
        self.assertGreater(a["s"],10**20)
        self.assertEqual(a["multiplier"][0],(1,1))
        self.assertLess(a["multiplier"][4][1],F(1,10000))
        self.assertLess(a["weights"][0][0],1)
        b=C.interval_power(F(2,3),F(2,3),7)
        self.assertLessEqual(b[0],F(2,3)**7)
        self.assertGreaterEqual(b[1],F(2,3)**7)
    def test_actual_native_complement_lift(self):
        bank=C.DA.shell(160,1,2,80,2,-1)
        r=C.measure(bank,bank["blocks"][0],1,1,1)
        self.assertGreater(len(r["cells"]),0)
        self.assertTrue(any(c["lift"]["winding"] for c in r["cells"]))
        self.assertLessEqual(r["inverse_debt_lower"],r["complement_defect_upper"])
        self.assertLess(r["primary_retention_upper"],1)
    def test_control_deficits(self):
        r=C.controls()
        self.assertGreater(r["aligned_complement"]["deficit"][0],F(3,4))
        self.assertLess(r["constant_complement"]["deficit"][1],F(1,100000))
    def test_oriented_response_reconstruction(self):
        for q in (F(1,16),F(1,16**18)):
            a=C.response_control(q)
            self.assertEqual(C.recover_correlations(q,a["oriented"]),a["correlation"])
            self.assertNotEqual(a["oriented"],a["reversed_oriented"])
    def test_receipt(self):
        self.assertEqual(probe.encode(probe.run())+b"\n",(P/"receipt.json").read_bytes())
if __name__=="__main__":unittest.main()
