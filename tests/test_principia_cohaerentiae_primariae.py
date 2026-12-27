"""Exact source/carry, crossover and screen controls (not asymptotic proof)."""
import importlib.util
import math
import unittest
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_cohaerentiae_primariae"
spec=importlib.util.spec_from_file_location("cp_probe",HERE/"probe.py")
cp=importlib.util.module_from_spec(spec);spec.loader.exec_module(cp)

class CohaerentiaePrimariae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows=cp.rt.history(291)

    def test_all_clock_full_winding(self):
        z=cp.tiny_history(291,self.rows)
        self.assertTrue(any(x["plateau"] for x in z))
        self.assertTrue(any(d==9 for x in z for ell,d,a in x["rails"]["P"]["parts"]))
        for n in (3,21,58,107,169,291):
            for W in ("P","Q"):
                # Independently sum all original chronological literal address lanes.
                raw=sum((F(c,d)*16**(n-j) for j in range(1,n+1)
                         for c,d in cp.rt.lanes(j,W)),F())
                q=z[n-1]["rails"][W]
                self.assertEqual(z[n-1]["H"]*raw,q["m"]+q["theta"])

    def test_tiny_primary_against_literal(self):
        for n in (19,29,66,122,175,285):
            H=self.rows[n]["H"]
            for W in ("P","Q"):
                theta,sig,parts=cp.tiny_anchor(n,H,W)
                self.assertEqual(theta,H*self.rows[n][W]%1)
                for ell,den,a in parts:
                    self.assertEqual(cp.er.mod(den*H*self.rows[n][W],den),a)

    def test_true_birth_winding_and_sector(self):
        for n in (5,13,14,41,64,122,140,281):
            if not cp.birth(self.rows,n):continue
            z=cp.birth_record(self.rows,n)
            self.assertEqual(z["annihilations"],z["pruned"])
            for d in z["rails"].values():
                self.assertNotEqual(d["beta"],d["without_gamma"])
                self.assertEqual(d["theta"],z["H"]*d["raw"]%1)

    def test_unwrapped_composition(self):
        for W in ("P","Q"):
            cp.transport(self.rows,17,81,290,W)

    def test_balanced_thresholds(self):
        for s,q in ((19,11),(49,13),(7,25),(15,15)):
            cp.threshold(s,q)

    def test_ternary_birth_two_limbs(self):
        for a in (2,3,4,5):
            n=(3**a+1)//2
            ref=self.rows[n]
            self.assertEqual(tuple(cp.er.mod(3*3**a*ref[W],9) for W in ("P","Q")),
                             (6,8) if a%2==0 else (1,3))

    def test_sideband_identity(self):
        for p,ell in ((11,41),(13,47),(19,63)):
            self.assertGreater(cp.dft_control(p,ell)["checks"],0)

    def test_actual_log_block_holdout(self):
        z=cp.macro(self.rows,350)
        self.assertGreater(z["K"],1)
        self.assertLessEqual(z["collision"][2],9*z["collision"][0])

    def test_nonbirth_shadow_holdout(self):
        z=cp.nonbirth(self.rows,23,248,False)
        self.assertGreater(z["edits"],0)
        self.assertGreater(z["births"],0)
        self.assertEqual((16**248*z["A"]).denominator,1)

    def test_bernoulli_covariance(self):
        for s,t in ((F(2,7),F(3,5)),(F(1,8),F(7,8)),(F(),F(1,2))):
            L=math.lcm(s.denominator,t.denominator)
            v=sum((int(F(2*j+1,2*L)>=1-s)-s)*(int(F(2*j+1,2*L)>=1-t)-t)
                  for j in range(L))/L
            self.assertEqual(v,min(s,t)-s*t)

if __name__=="__main__":
    unittest.main()
