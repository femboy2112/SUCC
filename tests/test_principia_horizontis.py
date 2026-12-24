import importlib.util
from pathlib import Path
from fractions import Fraction as Q
import unittest

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_horizontis/probe.py"
spec=importlib.util.spec_from_file_location("horizon_probe",path)
h=importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)


class HorizonTests(unittest.TestCase):
    def test_native_jet(self):
        j=h.jet_in_u(7)
        self.assertEqual(j[:4],[0,1,-2,4])
        prod=h.mul(j,[1,2,0,2,-1])
        self.assertEqual(prod[:8],[0,1,0,0,0,0,0,0])

    def test_gram_moments(self):
        for f in h.basis(3):
            for g in h.basis(3):
                self.assertEqual(h.gram(f,g,3),h.moment(h.mul(h.mul(f,g),h.power_one_minus(4))))

    def test_zero_seed_and_rational_period(self):
        target=h.native_period_dyadic()
        for n,k in ((0,0),(1,1),(3,3),(6,4),(8,7)):
            a=h.polynomial_audit(n,k,target)
            self.assertFalse(a["next_pulse_equal"])

    def test_independent_rival_and_targets(self):
        for target in (Q(0),Q(1,8),Q(19,97)):
            a=h.rival(4,2,target)
            self.assertEqual(h.moment(a),target)
            self.assertEqual([h.pulse(a,j) for j in range(1,5)],[h.front.force(j) for j in range(1,5)])
            self.assertEqual([h.jet_coeff(a,j) for j in range(3)],h.jet_in_u(2))

    def test_rival_mutation(self):
        a=h.rival(4,2,Q(1,8))
        # This mutation retains the full declared jet but corrupts period/history.
        b=h.add(a,h.power_one_minus(3))
        self.assertEqual([h.jet_coeff(b,j) for j in range(3)],h.jet_in_u(2))
        self.assertNotEqual(h.moment(b),Q(1,8))
        self.assertNotEqual(h.pulse(b,1),h.front.force(1))

    def test_two_endpoint_jet(self):
        a=h.rival(5,4,Q(1,8),lower=3)
        self.assertEqual(a[:4],h.jet_at_zero(3))
        self.assertEqual([h.jet_coeff(a,k) for k in range(5)],h.jet_in_u(4))
        self.assertEqual([h.pulse(a,j) for j in range(1,6)],[h.front.force(j) for j in range(1,6)])
        self.assertEqual(h.moment(a),Q(1,8))

    def test_certified_weighted_close_rival(self):
        a,target,bound,M,bits=h.close_rival(2,2,2)
        self.assertLessEqual(bound,Q(1,32))
        self.assertEqual(a[:3],h.jet_at_zero(2))
        self.assertEqual([h.jet_coeff(a,j) for j in range(3)],h.jet_in_u(2))
        self.assertEqual(h.moment(a),target)
        self.assertEqual([h.pulse(a,j) for j in (1,2)],[h.front.force(j) for j in (1,2)])
        self.assertEqual(target.denominator & (target.denominator-1),0)

    def test_precision_ties(self):
        self.assertEqual(h.round_binary(Q(9,8),3),1)
        self.assertEqual(h.round_binary(Q(11,8),3),Q(3,2))
        self.assertEqual(h.round_binary(Q(-11,8),3),Q(-3,2))

    def test_boundary_arbitrary_residual(self):
        for p in (3,8,53):
            carrier=Q(2**(p+2))
            for r in (Q(-1,3),Q(0),Q(1,3),Q(15,16)):
                self.assertEqual(h.round_binary(carrier+r,p),carrier)
                self.assertEqual(carrier+r-carrier,r)

    def test_native_precision_horizon(self):
        a=h.precision_audit()
        self.assertEqual(a["first_guaranteed_grid_integer"],15)
        self.assertEqual(a["first_binary64_overflow"],258)
        self.assertGreater(a["nonzero_native_binary_labels_erased"],200)

    def test_scale_resolves_phases(self):
        U,_=h.front.native(45)
        for n in range(1,46):
            x=U[n]/16
            for extra in (0,8,16):
                p=4*n+extra
                w=h.round_binary(x,p)
                self.assertLessEqual(h.dist(x-w),h.pow2(-extra-7))


if __name__=="__main__":
    unittest.main()
