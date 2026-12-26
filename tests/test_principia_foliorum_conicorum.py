"""Exact sheet reciprocity, marked aperture constants, nonlinear atlas controls."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("foliorum_probe",P/"foliorum_probe.py")
S=importlib.util.module_from_spec(spec);spec.loader.exec_module(S)


class TestFoliorumConicorum(unittest.TestCase):
    def test_sheet_exact_characteristic_coordinates(self):
        for X,L in ((F(1),F(3,4)),(F(7),F(6)),(F(23,7),F(19,7))):
            rho,s2,a2=S.exact_sheet_identity(X,L)
            self.assertEqual(s2-a2,rho)
            self.assertGreater(rho,0)
            self.assertEqual(s2+a2,1)

    def test_actual_sheet_certificates(self):
        for n in (1,8,32,128,512):
            r=S.sheet_brackets(n)
            self.assertGreater(r["K"][0],0)
            self.assertGreater(r["rho"][0],0)
            self.assertGreater(r["s"][0],r["a"][1])
            self.assertGreater(r["delta"][0],0)

    def test_overlap_asymptote(self):
        B=4096;r=S.sheet_brackets(B)
        self.assertLess(abs(B*B*r["rho"][1]-S.C.D/2),F(1,1000))
        self.assertLess(r["rho"][1],F(1,10**6))

    def test_symmetric_amplitude_limit(self):
        lo,hi=S.square_root_interval(F(1,2))
        r=S.sheet_brackets(4096)
        self.assertGreater(r["s"][0],hi)
        self.assertLess(r["a"][1],lo)
        self.assertLess(r["s"][1]-lo,F(1,10**7))

    def test_nontrivial_metric_control(self):
        for c in (F(-1,2),F(0),F(1,2)):
            # Normalized symmetric overlap squared for invariant Gram [[1,c],[c,1]].
            self.assertEqual((1+c)**2/(2*(1+c)),(1+c)/2)
        self.assertNotEqual((1+F(1,2))/2,F(1,2))

    def test_silver_stereographic_equation(self):
        lo,hi=S.square_root_interval(F(2))
        a,b=lo-1,hi-1
        self.assertLessEqual(a*a+2*a,1)
        self.assertGreaterEqual(b*b+2*b,1)
        # Exchange formula tested on rational t and exact Cartesian coordinates.
        for t in (F(0),F(1,3),F(3,4),F(1)):
            x=(1-t*t)/(1+t*t);y=2*t/(1+t*t)
            v=(1-t)/(1+t)
            self.assertEqual(x/(1+y),v)
            self.assertEqual((1-v)/(1+v),t)
            self.assertEqual(x*x+y*y,1)

    def test_metric_pair_ledger(self):
        r=S.paired_ledger(65536,128)
        a,b=map(F,r["native_limit_interval"])
        self.assertGreater(a,F(12989,100000))
        self.assertLess(b,F(12990,100000))
        self.assertGreater(b,a)

    def test_gamma_bracket_and_ternary_gap(self):
        g0,g1=S.gamma_bounds()
        a,b=S.square_root_interval(F(1,3))
        self.assertGreater(a-g1,F(13460,10**8))
        self.assertLess(b-g0,F(13461,10**8))
        self.assertLess(g1-g0,F(1,10**9))

    def test_literal_lane_masses(self):
        lengths=[2*(F(7,8)-F(1,2)),F(7,8)-F(3,8),F(7,8)-F(1,4)]
        self.assertEqual([v/sum(lengths) for v in lengths], [F(2,5),F(4,15),F(1,3)])
        self.assertEqual(S.mass_prefix((5,5,5),F(1,3)),F(1,3))
        self.assertEqual(S.mass_prefix((15,),F(0)),F(15,16))
        self.assertEqual(S.mass_prefix((0,),F(1)),F(1,16))

    def test_complete_digit_atlas(self):
        r=S.aperture_probe()
        self.assertEqual(r["digit_set"],[0,4,5,6,9,10,11,15])
        self.assertEqual(r["finite_prefix_complement_checks"],4680)
        self.assertTrue(r["endpoint_alias_preserved"])

    def test_balanced_mark_mass_gap(self):
        for d in S.DIGITS:
            self.assertFalse(F(d,16)<=F(1,2)<=F(d+1,16))
        self.assertEqual(S.mass_prefix((6,),F(1)),F(7,16))
        self.assertEqual(S.mass_prefix((9,)),F(9,16))

    def test_aperture_alias_not_equal_mark(self):
        self.assertEqual(S.mass_prefix((4,),F(1)),S.mass_prefix((5,),F(0)))
        self.assertNotEqual(S.DIGITS[4],S.DIGITS[5])

    def test_nearest_gamma_aperture_certified_gap(self):
        r=S.nearest_gamma_aperture()
        self.assertEqual(r["gamma_squared_prefix"],"554B2")
        self.assertEqual(r["lower_mass"],"349361/1048576")
        self.assertEqual(r["upper_mass"],"87341/262144")
        self.assertEqual(r["nearest"],"lower")
        a,b=map(F,r["lower_minus_gamma_interval"])
        c,d=map(F,r["upper_minus_gamma_interval"])
        self.assertLess(b,0);self.assertGreater(c,0)
        self.assertLess(-a,c)

    def test_inverse_return_roots(self):
        for lags in ((2,3),(1,3),(1,2,3),(1,2,3,4)):
            a,b=S.inverse_return(lags)
            self.assertLessEqual(sum(a**j for j in lags),1)
            self.assertGreaterEqual(sum(b**j for j in lags),1)
            self.assertLess(b-a,F(1,10**30))

    def test_constant_families_certified_sign(self):
        rows=S.constant_atlas()["entries"]
        self.assertGreaterEqual(len(rows),30)
        vals={x["constant"]:x["sign"] for x in rows}
        self.assertEqual(vals["inverse metallic 1"],"positive")
        self.assertEqual(vals["inverse metallic 2"],"negative")
        self.assertEqual(vals["inverse plastic"],"positive")
        self.assertEqual(vals["inverse tribonacci"],"negative")
        self.assertEqual(vals["sqrt(5/15)"],"positive")

    def test_conic_derivative_recurrence(self):
        x=F(16);a=S.C.MU;d=S.C.D;z=x-a;Q=z*z-d
        self.assertEqual(S.conic_derivative(x,a,d,0),S.C.conic(x))
        self.assertEqual(S.conic_derivative(x,a,d,1),-z/(2*Q**2))
        self.assertEqual(S.conic_derivative(x,a,d,2),(3*z*z+d)/(2*Q**3))

    def test_far_leaf_conductor_and_curvature(self):
        r=S.far_leaf_probe()
        self.assertTrue(r["positive_sign"])
        self.assertGreater(F(r["real_leaf_curvature_interval"][0]),0)
        for port in r["prime_conductors"].values():
            self.assertLess(port["after_all_differences"],port["before"])

    def test_near_twisted_primary_lag_exact(self):
        r=S.twisted_primary_lag_probe()
        self.assertGreater(r["exact_joint_twisted_lag_rows"],0)
        self.assertTrue(r["quadratic_difference_linear"])

    def test_adaptive_atlas_receiver_projection(self):
        for B,bank in ((128,(3,)),(256,(3,5))):
            r=S.dictionary_probe(B,bank)
            self.assertGreater(r["dictionary_gram_lower_numeric"],0)
            self.assertLessEqual(r["source_projection_norm"],r["source_projection_bound"]+1e-10)
            self.assertAlmostEqual(r["remaining_real"],r["centered_real"]+r["factored_real"])
            self.assertLessEqual(r["rank_deleted_abs"],r["rank_bound"]+1e-10)

    def test_even_compensated_lock_survives(self):
        r=S.dictionary_probe(256,(3,5))
        self.assertGreater(r["compensated_lock_real"],.99)
        self.assertAlmostEqual(r["even_lock_real"],r["compensated_lock_real"])
        self.assertAlmostEqual(r["odd_lift_abs"],0)


if __name__=="__main__": unittest.main()
