"""Exact golden/Gaussian carry, birth hierarchy, shared period regression."""
from fractions import Fraction as F
from pathlib import Path
from math import gcd,lcm
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("aureae_probe",P/"aureae_probe.py")
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)


class TestCorrespondentiaeAureae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local=A.local_rings()
        cls.born=A.born_probe(512,-1,2)
        cls.depth=A.depth_probe(32768)
        cls.descent=A.descent_probe(8192)
        cls.hold=A.modular_born(65536)[0]
        cls.seed=A.hostile(256)

    def test_golden_ramified_vs_gaussian(self):
        self.assertEqual(A.root_i5(2),7)
        row=self.local["lifts"][0]
        self.assertEqual(tuple(row["golden_gaussian_unit"]),(1,1))
        self.assertEqual(row["ratio5_order"],10)
        self.assertNotEqual(tuple(row["ratio5"]),(4,0))

    def test_exact_joint_discrepancy_order_and_sign(self):
        for row in self.local["lifts"]:
            k=row["k"]
            self.assertEqual(row["ratio5_order"],2*5**k)
            self.assertEqual(row["ratio11_order"],11**(k-1))
            self.assertEqual(row["same_clock_joint_order"],2*5**k*11**(k-1))
            self.assertEqual(gcd(row["ratio5_order"],row["ratio11_order"]),1)

    def test_full_resolution_reconstructs_clock(self):
        k=2;M=5**k;N=11**k
        r=self.local["lifts"][1]
        T=r["same_clock_joint_order"]
        labels={(A.power(tuple(r["ratio5"]),j,5,M),pow(r["ratio11"],j,N)) for j in range(T)}
        self.assertEqual(len(labels),T)
        self.assertEqual(A.power(tuple(r["ratio5"]),T,5,M),(1,0))
        self.assertEqual(pow(r["ratio11"],T,N),1)

    def test_gaussian_curve_order_one_defect(self):
        C=F(self.local["C"])
        for p in (5,11):
            self.assertEqual(A.vp(C.numerator,p),1)
            self.assertNotEqual((-2*C.numerator*pow(C.denominator,-1,p*p))%(p*p),0)

    def test_native_11_top_digit_not_always_present(self):
        self.assertGreater(self.depth["bad_counts"][-1]["bad"],0)
        self.assertGreater(self.depth["exact_fraction_checks"],200)

    def test_nested_depth_loss_actual_bad_parents(self):
        self.assertGreater(self.descent["bad_parents"],0)
        self.assertLessEqual(F(self.descent["max_bad_child_fraction"]),F(11,12))
        self.assertGreater(F(self.descent["max_bad_child_fraction"]),0)

    def test_shared_period_mutation(self):
        Q5,Q11=125,121
        T5,T11=25,55
        T=lcm(T5,T11)
        self.assertNotEqual(T,T5*T11)
        labels={(pow(16,t,Q5),pow(16,t,Q11)) for t in range(T)}
        self.assertEqual(len(labels),T)
        for r in range(5):
            a={pow(16,5*t+r,Q5) for t in range(T//5)}
            b={pow(16,5*t+r,Q11) for t in range(T//5)}
            self.assertEqual(len(a)*len(b),T//5)

    def test_dft_and_shallow_boundary(self):
        for args in ((25,11,1,1),(125,11,2,3),(25,121,2,1),(125,121,2,3)):
            row=A.spectral_probe(*args)
            self.assertLessEqual(row["max_dft_numeric"],row["bound"]+1e-7)
            if args[0]>25 or args[1]>11:self.assertLess(row["dc_numeric"],1e-8)
            else:self.assertAlmostEqual(row["dc_numeric"],1.0)

    def test_exact_literal_join_and_epoch_returns(self):
        self.assertGreater(self.born["exact_return_checks"],300)
        self.assertGreater(self.born["lag_checks"],0)

    def test_modular_vs_rational_ports(self):
        B=128
        X5,X11,*_=A.port_fixture(B)
        rec,qs=A.modular_born(B)
        for (a,b),x,y in zip(qs,X5,X11):
            self.assertEqual(F(a,rec["moduli"][5]),x%1)
            self.assertEqual(F(b,rec["moduli"][11]),y%1)

    def test_large_selected_clock_probe(self):
        self.assertLess(self.hold["selected_clock_projection_numeric"],.25)
        self.assertEqual(self.hold["inverse_mean_moduli_numeric"]["1,1"],1.0)
        self.assertTrue(self.hold["calibration_only"])

    def test_hostile_same_force_all_three_primary_preserved(self):
        self.assertTrue(self.seed["all_3_5_11_primary_marks_preserved"])
        self.assertTrue(self.seed["ancestor_rejects"])
        self.assertLess(self.seed["error_upper"],2/256**2)


if __name__=="__main__":unittest.main()
