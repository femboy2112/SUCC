"""Exact source grades, localized reference ridge, absolute-origin adversary."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("absolutae_probe",P/"absolutae_probe.py")
A=importlib.util.module_from_spec(spec);spec.loader.exec_module(A)


class TestCompensationisAbsolutae(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.x=A.exact_probe(128,1)
        cls.neg=A.exact_probe(256,-1)
        cls.div=A.exact_probe(512,5)
        cls.r=A.ridge_probe(128)
        cls.holdout=A.ridge_probe(1024,1)
        cls.seed=A.seed_control(256)

    def test_conic_quinary_residue(self):
        for n in range(-25,26):
            self.assertEqual(A.C.conic(n),F(64,(16*n-9)**2-73))
            self.assertNotEqual(A.C.conic(n).denominator%5,0)

    def test_grade_cyclotomic_crt(self):
        for r in (self.x,self.neg,self.div):
            self.assertGreater(r["exact_crt_checks"],0)
            self.assertEqual(r["neutral_rows"],0)
            self.assertTrue(r["5_integral_conic"])

    def test_grade_group_law(self):
        for Aexp,s in ((4,2),(5,3),(6,3)):
            N=5**(Aexp-s)
            for r in range(N):
                for u in (0,1,N-1):
                    self.assertEqual(((1+5**s*r)*(1+5**s*u)-
                                      (1+5**s*((r+u)%N)))%5**Aexp,0)

    def test_literal_birth_lag_and_negative_harmonic(self):
        for r in (self.x,self.neg,self.div):
            self.assertGreater(r["literal_births"],0)
            self.assertGreater(r["epoch_collision_checks"],0)
            self.assertTrue(r["birth_transport_exact"])

    def test_inverse_mutation_detected(self):
        for r in (self.x,self.neg,self.div):
            self.assertTrue(r["inverse_injection_detected"])
            self.assertTrue(r["zero_grade_mutation_detected"])

    def test_bernoulli_orbit_formula(self):
        for n in (1,5,25,125):
            self.assertEqual(sum(A.O.dist(F(j,n)) for j in range(n))/n,F(n*n-1,4*n*n))
            self.assertEqual(sum(A.O.odd(F(j,n)) for j in range(n))/n,F(1,8*n*n))

    def test_gamma_shared_label_age(self):
        for r in (self.x,self.neg,self.div):
            self.assertGreater(r["exact_gamma_distinct_age_rows"],0)
            self.assertGreater(F(r["gamma_omitted_mass"]),0)

    def test_grouped_projection_and_fejer(self):
        for r in (self.r,self.holdout):
            self.assertAlmostEqual(r["average_cap_ridge_mass_numeric"],
                                   r["grouped_projection_mass_numeric"],places=11)
            self.assertLessEqual(r["average_cap_ridge_mass_numeric"],
                                 r["fejer_upper_numeric"]+1e-10)

    def test_neutral_grade_exclusion(self):
        for r in (self.r,self.holdout):
            self.assertEqual(r["neutral_input_projection_norm2_numeric"],0)
            self.assertLess(r["homogeneous_inverse_grade_norm2_numeric"],1e-18)

    def test_local_kernel_nonvacuous_holdout(self):
        self.assertGreater(self.holdout["close_collision_checks"],0)
        self.assertGreater(self.holdout["good_rows"],0)
        self.assertGreater(self.holdout["charged_rows"],0)
        self.assertLessEqual(self.holdout["restricted_kernel_row_sum_numeric"],
                             self.holdout["row_sum_bound_numeric"]+1e-10)

    def test_same_force_absolute_seed_and_identity(self):
        s=self.seed
        self.assertTrue(s["same_force_exact"])
        self.assertTrue(s["seed_denominator_prime_to_15"])
        self.assertTrue(s["all_native_3_5_depths_preserved"])
        self.assertTrue(s["not_zero_origin"])
        self.assertGreater(s["identity_unfiltered_ridge_mass_numeric"],.9999)
        self.assertGreater(s["identity_en_filtered_ridge_mass_numeric"],.5)
        self.assertGreater(s["identity_unfiltered_ridge_mass_numeric"],
                           s["average_unfiltered_ridge_mass_numeric"])

    def test_numerics_not_cofinal(self):
        for r in (self.r,self.holdout,self.seed):
            self.assertTrue(r["calibration_only"])


if __name__=="__main__":unittest.main()
