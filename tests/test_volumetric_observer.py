"""Exact volume/source regression; scipy sweep is optional/exploratory."""
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
import importlib.util
import json
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_observatoris_volumetrici"
spec=importlib.util.spec_from_file_location("volumetric_certificate",PACKET/"certificate.py")
C=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=C
spec.loader.exec_module(C)


def direct_overlap(m,u):
    # Independent product f(x)f(x+u), integrate over [-1,1-u].
    p=[F(0)]*(2*m+1)
    for k in range(m+1):
        p[2*k]=F((-1)**k*comb(m,k))
    q=[sum(p[k]*comb(k,j)*u**(k-j) for k in range(j,len(p))) for j in range(len(p))]
    return sum(a*b*((1-u)**(i+j+1)-(-1)**(i+j+1))/F(i+j+1)
               for i,a in enumerate(p) for j,b in enumerate(q))


class VolumetricObserverTests(unittest.TestCase):
    def test_receipt(self):
        self.assertEqual(json.loads(json.dumps(C.run())),json.loads((PACKET/"certificate.json").read_text()))

    def test_centered_polynomial_independent(self):
        for m in (1,2,3,4,6):
            p=C.polynomial(m)
            for v in (F(0),F(1,8),F(1,3),F(1,2),F(7,8),F(1)):
                val=sum(c*v**i for i,c in enumerate(p))
                self.assertEqual(val,direct_overlap(m,2*v)/direct_overlap(m,F(0)))
            self.assertEqual(p[0],1)
            self.assertEqual(p[1],0)
            if m>=1:
                self.assertEqual(-p[2]/2,F(m*(4*m+1),2*(2*m-1)))

    def test_boundary_jet(self):
        for m in range(1,7):
            p=C.polynomial(m)
            for j in range(2*m+1):
                self.assertEqual(sum(c*comb(i,j) for i,c in enumerate(p) if i>=j),0)
            self.assertNotEqual(sum(c*comb(i,2*m+1) for i,c in enumerate(p) if i>=2*m+1),0)

    def test_chebyshev_shape(self):
        for u in [F(-1),F(-2,3),F(-1,4),F(0),F(1,3),F(1)]:
            T=[F(1),u]
            for j in range(2,7):
                T.append(2*u*T[-1]-T[-2])
            self.assertEqual(u**3,(3*u+T[3])/4)
            self.assertEqual((1-u*u)**3,(10-15*T[2]+6*T[4]-T[6])/32)

    def test_fiber_mixed_moment(self):
        # Uniform unit 3-simplex: monomial integral = product(a_i!)/(3+sum a_i)!.
        def E(*powers):
            prod=1
            for p in powers:prod*=factorial(p)
            return F(factorial(3)*prod,factorial(3+sum(powers)))
        self.assertEqual(E(1,0,0),F(1,4))
        self.assertEqual(E(1,1,0)-E(1,0,0)*E(0,1,0),F(-1,80))
        self.assertEqual(F(1,4)**2-F(1,4)*F(1,4),0)
        for m in range(1,9):
            n=m+1
            diag=F(2,n*(n+1))-F(1,n*n)
            off=F(1,n*(n+1))-F(1,n*n)
            self.assertEqual(diag+m*off,0)
            self.assertEqual(off/diag,F(-1,m))
            self.assertEqual(diag-off,F(1,n*(n+1)))

    def test_pisot_trace_exact(self):
        # arithmetic in Q(phi), phi^2=phi+1. Trace a+b phi is 2a+b.
        a,b=1,0
        L=[2,1]
        for _ in range(2,32):L.append(L[-1]+L[-2])
        for n in range(32):
            self.assertEqual(2*a+b,L[n])
            a,b=b,a+b

    def test_aperture_null(self):
        # For R=.5, log6 lies beyond the contact horizon; exact log enclosure.
        self.assertGreater(C.P.logint(6).lo,C.S)
        v=C.poly_eval(C.polynomial(3),C.I.of(1))
        self.assertLessEqual(v.lo,0)
        self.assertGreaterEqual(v.hi,0)
        self.assertLess(v.absupper(),F(1,10**20))
