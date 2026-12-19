"""Finite source transport, interval and calibration regressions."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction as Q
from math import comb
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_frobenii_scaling_site"
SPEC=importlib.util.spec_from_file_location("scaling_site_probe",PACKET/"probe.py")
P=importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name]=P
SPEC.loader.exec_module(P)


class ScalingSiteTests(unittest.TestCase):
    def test_receipt(self):
        # JSON conversion preserves mark keys serialized as strings.
        self.assertEqual(json.loads(json.dumps(P.run())),json.loads((PACKET/"probe.json").read_text()))

    def test_interval_controls(self):
        for n in range(2,36):
            a=P.I.of(n).sqrt()
            self.assertLessEqual(a.lo*a.lo,n*P.S*P.S)
            self.assertGreaterEqual(a.hi*a.hi,n*P.S*P.S)
        for x in [Q(-3,2),Q(-1,3),Q(0),Q(1,7),Q(2)]:
            v=P.exponential(x)*P.exponential(-x)
            self.assertLessEqual(v.lo,P.S)
            self.assertGreaterEqual(v.hi,P.S)

    def test_discrete_green_recurrence_independent(self):
        for h,a in [(Q(1,4),Q(1,2)),(Q(1,32),Q(17,2)),(Q(1,128),Q(99,2))]:
            b=2+a*a*h*h
            d=P.I.of(b*b-4).sqrt()
            rho=2/(P.I.of(b)+d)
            def G(k):
                return P.I.of(h*h)/d*rho**abs(k)
            for k in range(-4,5):
                v=b*G(k)-G(k-1)-G(k+1)-h*h*(k==0)
                self.assertLessEqual(v.lo,0)
                self.assertGreaterEqual(v.hi,0)
                self.assertLess(v.absupper(),Q(1,10**10))

    def test_independent_polynomial_correlation_and_sign(self):
        c=[1,0,-3,0,3,0,-1]
        for t in (Q(0),Q(1,4),Q(1,2),Q(3,2),Q(2)):
            shifted=[sum(c[k]*comb(k,j)*t**(k-j) for k in range(j,7)) for j in range(7)]
            prod=[Q(0)]*13
            for i,a in enumerate(c):
                for j,b in enumerate(shifted):
                    prod[i+j]+=a*b
            corr=sum(v*((1-t)**(k+1)-(-1)**(k+1))/Q(k+1) for k,v in enumerate(prod))
            self.assertEqual(corr,sum(v*t**k for k,v in enumerate(P.CORR)))
        value=P.continuum_pin()["value"]
        self.assertGreater(Q(value[0]),0)

    def test_linear_trace_mass_and_first_moment(self):
        h=Q(1,128)
        ell=P.logint(2);w=ell*P.invsqrt(2)
        x=ell/h;j=x.lo//P.S
        bank=P.source_contacts_linear(h,j+1)
        mass=bank[j]+bank[j+1]
        center=h*(j*bank[j]+(j+1)*bank[j+1])
        for got,expected in [(mass,w),(center,ell*w)]:
            self.assertFalse(got.hi<expected.lo or expected.hi<got.lo)

    def test_rounding_and_prime_support(self):
        h=Q(1,128)
        M=P.round_log(6,h)
        bank,marks,_=P.source_contacts(h,M)
        self.assertNotIn([6,1],marks.get(M,[]))
        self.assertIn([2,2],marks[2*P.round_log(2,h)])
        # Same marked prime weights at different resolution, no mistaking
        # finite cycle subdivision for its primitive log length.
        bank2,marks2,_=P.source_contacts(h/2,P.round_log(6,h/2))
        for p in (2,3):
            x=bank[P.round_log(p,h)]
            y=bank2[P.round_log(p,h/2)]
            self.assertEqual(x,y)


if __name__=="__main__":
    unittest.main()
