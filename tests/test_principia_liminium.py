"""Adversarial exact endpoint and prime sewing checks; no conjecture tests."""
import importlib.util
import sys
import unittest
from pathlib import Path
from fractions import Fraction as Q

P=Path(__file__).resolve().parents[1]/"research/2026-12-21/principia_liminium/probe.py"
spec=importlib.util.spec_from_file_location("liminium_probe",P)
p=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=p
spec.loader.exec_module(p)

class LiminiumTests(unittest.TestCase):
    def test_unit_higher_boundary_and_zero_origin(self):
        for n in (0,1,3,17,199,10**6):
            self.assertEqual(p.boundary(n,1),-1)
            self.assertEqual(p.boundary(n,2),-16*n-4)
            self.assertEqual(p.boundary(n,0),Q(-1,4) if n==0 else 0)
            if n>=2:
                for j in range(1,16):
                    self.assertEqual(p.boundary(n,j).denominator,1)

    def test_pell_and_analytic_differential_commutator(self):
        a=p.series([Q(1)],[Q(1),Q(-2),Q(),Q(-2),Q(-1)],65)
        self.assertEqual(a,p.pell_coeffs(65))
        for n in (0,1,13,29):
            poly=p.shift(p.P,8*n)
            for j in (0,1,2,5,9,12):
                for x in (0,1):
                    self.assertEqual(p.jet(n+1,j,x),
                                     16*p.jet(n,j,x)-p.evaluate(p.derivative(poly,j),x))
            self.assertEqual(p.evaluate(p.derivative(poly,1),1)-
                             p.evaluate(p.derivative(poly,1),0),-15)

    def test_absolute_partial_fraction(self):
        for d in (3,5,19):
            for n in range(-8,9):
                t=Q(n,d)
                self.assertEqual((1-t)/p.evaluate(p.D,t),
                    t/(4*(t*t-2))-(t-2)/(4*(t*t-2*t+2)))

    def test_gauge_and_completed_phase(self):
        U=p.ledger(40)
        for c in (Q(0),Q(2,3)):
            a=[c]+[Q((-1)**n*n,3) for n in range(1,41)]
            V=Q()
            for n in range(1,41):
                V=16*V+p.r(n)+a[n]-16*a[n-1]
                self.assertEqual(V,U[n]+a[n]-16**n*c)
                self.assertEqual(V-a[n],U[n]-16**n*c)

    def test_fold_and_coupled_parameter_parity(self):
        # Exact rational parameter endpoint, first curvature given by
        # integrating the polynomial p_n and differentiating its boundary.
        for n in (1,3,8,22):
            first=sum(16**(n-1-j)*p.evaluate(p.shift(p.P,8*j),1) for j in range(n))
            second=sum(16**(n-1-j)*p.evaluate(p.derivative(p.shift(p.P,8*j),1),1)
                       for j in range(n))
            self.assertEqual(first,0)
            self.assertEqual(second,-(16**n-1))
        for n in range(2,34):
            orig=p.z(p.r(n))
            for x in range(32):
                value=p.z(p.param_force(n,Q(x,3)))
                self.assertEqual(value%2,n%2 if x%2 else 0)
                if value==(orig+1)%16:
                    self.assertEqual(n%16,3)
        for t in p.fold_receipt((8,19),15):
            self.assertTrue(t["error_lt_1_256"])
        self.assertEqual(p.fold_receipt((19,),15)[0]["binary_increment"],1)
        self.assertNotEqual(p.fold_receipt((8,),15)[0]["binary_increment"],1)
        self.assertTrue(p.fold_receipt((11,),1)[0]["error_lt_1_256"])

    def test_endpoint_pairs_and_prime_components(self):
        U=p.ledger(160)
        for n,m in ((9,16),(13,38),(79,133),(133,79),(11,10)):
            B=p.interval_B(U,n,m)
            self.assertEqual(B,U[m]-Q(16)**(m-n)*U[n])
        n,m=10,11
        self.assertEqual([p.z(U[n]),p.z(U[m])],[6,7])
        self.assertEqual(p.primary(U[n],17),Q(5,17))
        self.assertEqual(p.primary(U[m],17),Q(5,17))
        self.assertEqual(p.primary(p.interval_B(U,n,m),17),Q(10,17))
        err=(U[m]-U[n]-1)%16
        self.assertTrue(3<min(err,16-err)<4)
        # Primary CRT sum reconstructs a finite mixed-denominator rational.
        for q in (Q(23,3**2*5*17),Q(-12,5**3*7*17**2)):
            self.assertEqual(sum(p.primary(q,t) for t in (3,5,7,17))%1,q%1)

    def test_primary_activation_and_fresh_crt(self):
        U=p.ledger(340)
        times=[n for n in range(1,341) if n%17 in (3,9,11,13)]
        seen=set()
        for n in times:
            self.assertFalse({n-1,n}&seen)
            seen|={n-1,n}
            self.assertTrue(any(p.primary(U[k],17) for k in (n-1,n)))
        c=p.pole_crt((17,257,65537),(3,2,1),13,1777)
        n=c["time"]
        self.assertEqual(n%8192,1777)
        for a,q in zip(c["depths"],c["bank"]):
            self.assertEqual(p.vp(p.r(n),q),-a)

    def test_counterfeit_holdout(self):
        got=p.counterfeit_receipt(5,5)
        self.assertTrue(got["positive_H_lower_gt_0"])
        self.assertTrue(got["later_force_changed"])
        self.assertEqual(got["endpoint_matches"],12)
        again=p.counterfeit_receipt(0,0)
        self.assertTrue(again["positive_H_lower_gt_0"])
        self.assertTrue(again["later_force_changed"])

if __name__=="__main__":
    unittest.main()
