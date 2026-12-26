"""Exact conic moments, tail and mutation controls, finite mixed ridge."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("conicae_probe",P/"conicae_probe.py")
C=importlib.util.module_from_spec(spec);spec.loader.exec_module(C)


class TestConicaeCausalis(unittest.TestCase):
    def test_source_mixture_moments(self):
        self.assertEqual([C.y_moment(k) for k in range(5)],
                         [F(1),F(9,16),F(79,192),F(525,2048),F(4591,20480)])

    def test_independent_signed_expansion(self):
        self.assertEqual(C.signed_coefficient(1),0)
        for m in range(2,12):
            self.assertEqual(C.signed_coefficient(m),F(m-1,4)*C.y_moment(m-2))

    def test_variance_skew_and_conic(self):
        self.assertEqual(C.centered_moment(2),F(73,768))
        self.assertEqual(C.centered_moment(3),F(-21,256))
        self.assertEqual(C.centered_moment(4),F(42001,327680))
        self.assertEqual(C.D,3*C.centered_moment(2))
        self.assertEqual(C.KAPPA,C.D/2)

    def test_exact_pair_integral_identity(self):
        # A finite two-mark positive mixture, distinct support.
        x=F(2);y=F(1,4);z=F(-1)
        a,b=1/(x-y),1/(x-z)
        m=lambda k:(a**k+b**k)/2
        self.assertEqual(m(2)*m(4)-m(3)**2,(a*b*b-b*a*a)**2/4)
        self.assertGreater(m(2)*m(4)-m(3)**2,0)
        self.assertEqual(a*a*a**4-(a**3)**2,0)

    def test_actual_strict_curvature_exact_brackets(self):
        for x in (1,2,5,16,64,512):
            m2,m3,m4=(C.m_bounds(x,k) for k in (2,3,4))
            self.assertGreater(m2[0]*m4[0],m3[1]**2)
            self.assertGreater(m3[0]**2,m2[1]**3)
            self.assertGreater(C.delta_bounds(x)[0],0)

    def test_positive_tail_bounds_nesting(self):
        for x in (1,5,100,10000):
            lo,hi=C.source_bounds(x,12)
            a,b=C.source_bounds(x,20)
            self.assertLess(lo,a);self.assertLess(b,hi)

    def test_explicit_gamma_defect_bound(self):
        for x in (5,8,16,64,256,4096):
            lo,hi=C.delta_bounds(x)
            self.assertGreaterEqual(lo,C.KAPPA/x-F(1,x*x))
            self.assertLessEqual(hi,C.KAPPA/x+F(1,x*x))

    def test_nonzero_squared_conic_tail(self):
        a,b=C.signed_squared_defect(4096)
        self.assertGreater(a,0)
        self.assertLess(abs(4096*b-F(21,64)),F(1,1000))

    def test_exact_projective_conic_and_rational_circle(self):
        for u,v in ((1,0),(0,1),(3,5),(-7,2)):
            X=F(u*u)+C.D*v*v;Y=F(u*u)-C.D*v*v;Z=F(2*u*v)
            self.assertEqual(X*X-Y*Y,C.D*Z*Z)
            a,b,c=u*u-v*v,2*u*v,u*u+v*v
            self.assertEqual(a*a+b*b,c*c)
            if Z:
                self.assertEqual((X+Y)/Z,F(u,v))

    def test_single_pole_zero_debt_not_native(self):
        for x in (2,100):
            s=1/(4*(F(x)-C.MU)**2)
            self.assertEqual(1/(4*s),(F(x)-C.MU)**2)
            self.assertNotEqual(s,C.conic(x))

    def test_gamma_product_and_finite_part(self):
        r=C.gamma_probe(65536,64)
        a,b=map(F,r["correction_interval"])
        self.assertLess(max(abs(a),abs(b)),F(1,4672))
        for z,expected in ((1,F(1)),(2,F(1,2))):
            a,b=map(F,r["gamma_product_intervals"][str(z)])
            self.assertLess(abs(a-expected),F(1,16))
            self.assertGreaterEqual(b,a)

    def test_log_and_rational_sqrt_brackets(self):
        a,b=C.log_bounds(129);self.assertLess(a,b)
        lo,hi=C.sqrt_bounds(F(73,256))
        self.assertLessEqual(lo**2,F(73,256));self.assertGreater(hi**2,F(73,256))
        a,b=map(F,C.interval_decimal(F(-1,3),F(1,3),4))
        self.assertLessEqual(a,F(-1,3));self.assertGreaterEqual(b,F(1,3))

    def test_conic_phase_identifiability_fixture(self):
        for B in (128,256):
            r=C.phase_rigidity_probe(B)
            self.assertLess(F(r["max_conic_turn_error_upper"]),F(1,1000))
            self.assertGreater(r["authentic_conic_coherence"],r["zero_offset_coherence"])
            self.assertGreater(r["authentic_conic_coherence"],r["wrong_shift_coherence"])

    def test_sparse_shadow_two_clock_detector(self):
        r=C.shadow_probe()
        self.assertGreater(r["edits"],0)
        self.assertTrue(r["all_adjacent_witnesses"])
        self.assertGreater(F(r["minimum_pair_squared_clock_defect_lower"]),0)

    def test_future_edit_hides_one_clock_not_two(self):
        # Synthetic exact recurrence control, not a denominator-faithful BBP rival.
        d=F(1,100000)
        delta={10:d,11:-16*d}
        eps=lambda n:sum((v/F(16**(k-n)) for k,v in delta.items() if k>=n),F(0))
        self.assertEqual(eps(10),0)
        self.assertNotEqual(eps(11),0)
        self.assertEqual(eps(10)-eps(11)/16,d)

    def test_quadratic_twist_difference_is_linear(self):
        f=lambda n:F(3,19)*n*n+F(7,13)*n-F(2,5)
        for n in (5,50):
            self.assertEqual(C.RN.finite_diff(f,n,(3,5)),2*F(3,19)*3*5)
            self.assertEqual(C.RN.finite_diff(f,n,(3,5,7)),0)

    def test_global_ridge_lock_and_orthogonal_control(self):
        Dvec=[C.CP.char(F(i*i,17)) for i in range(32)]
        lock=[x.conjugate() for x in Dvec]
        hit=C.global_project(lock,Dvec,2)
        self.assertLess(C.AP.rms([x-y for x,y in zip(lock,hit)]),1e-10)
        outside=[x*C.CP.char(F(7*i,32)) for i,x in enumerate(lock)]
        self.assertLess(C.AP.rms(C.global_project(outside,Dvec,2)),1e-10)

    def test_global_conic_actual_mixed_covariance(self):
        for B,bank in ((128,(3,)),(256,(3,5))):
            r=C.global_ridge_probe(B,bank)
            self.assertAlmostEqual(r["matched_real"],r["centered_real"]+r["factored_real"])
            self.assertLessEqual(r["rank_deleted_abs"],r["rank_bound"]+1e-10)
            self.assertLessEqual(r["outside_abs"],r["outside_bound"]+1e-10)
            self.assertAlmostEqual(r["coherent_conic_lock_norm"],1)


if __name__=="__main__": unittest.main()
