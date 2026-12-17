"""Native arithmetic incidence and continuum Schur certificates."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json
import sys
import unittest

PACKET=Path(__file__).resolve().parents[1]/"research/2026-12-16/principia_causalis_variationalis"
spec=importlib.util.spec_from_file_location("native_variational_probe",PACKET/"probe.py")
P=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=P
spec.loader.exec_module(P)


def rank(A):
    A=[[F(x) for x in row] for row in A];r=0
    if not A:return 0
    for k in range(len(A[0])):
        i=next((i for i in range(r,len(A)) if A[i][k]),None)
        if i is None:continue
        A[r],A[i]=A[i],A[r]
        d=A[r][k]
        A[r]=[x/d for x in A[r]]
        for i in range(r+1,len(A)):
            d=A[i][k]
            A[i]=[x-d*y for x,y in zip(A[i],A[r])]
        r+=1
        if r==len(A):break
    return r


class CausalVariationalisTests(unittest.TestCase):
    def test_receipt_except_optional_factor(self):
        stored=json.loads((PACKET/"probe.json").read_text())
        stored.pop("continuum_prime_crossing")
        stored.pop("extended_continuum_crossing")
        self.assertEqual(json.loads(json.dumps(P.run(include_patch=False))),stored)

    def test_continuum_crossing(self):
        try:
            import numpy
        except ImportError:
            self.skipTest("optional numpy candidate generator and exact bounded integer contraction")
        r=P.continuum_patch()
        self.assertEqual(r["actual_source_marks"],[2])
        self.assertEqual(r["continuum_lower"],"1/20000")
        self.assertGreater(F(r["shifted_Schur_margin"][0]),0)
        self.assertGreater(F(r["Galerkin_certified_lower"][0]),F(44,100000))
        # Do not require bitwise reproducibility of floating candidate factor.
        self.assertLess(F(r["exact_integer_residual"][1]),F(2,100000))

    def test_extended_crossing(self):
        try:
            import numpy
        except ImportError:
            self.skipTest("optional numpy candidate generator and exact bounded integer contraction")
        r=P.continuum_patch(extended=True)
        self.assertEqual(r["actual_source_marks"],[2])
        self.assertEqual(r["continuum_lower"],"1/20000")
        self.assertTrue(r["parity_factorization"])
        self.assertGreater(F(r["shifted_Schur_margin"][0]),0)
        self.assertGreater(F(r["Galerkin_certified_lower"][0]),F(21,100000))
        self.assertLess(F(r["exact_integer_residual"][1]),F(4,100000))

    def test_negative_factor_is_refused(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("optional numpy candidate generator")
        with self.assertRaises(np.linalg.LinAlgError):
            P.exact_toeplitz_lower([P.I.of(1),P.I.of(2)],F(0))

    def test_current_variational_price_and_cycle(self):
        # Two paths ground->2->6 and ground->3->6, unequal but swapped weights.
        B=[[1,0,0],[-1,0,1],[0,1,0],[0,-1,1]]
        w=[F(2),F(3),F(3),F(2)]
        j=[F(1,2)]*4
        b=[sum(B[i][k]*j[i] for i in range(4)) for k in range(3)]
        self.assertEqual(b,[0,0,1])
        x=[F(1,4),F(1,6),F(5,12)]
        self.assertEqual([w[i]*sum(B[i][k]*x[k] for k in range(3)) for i in range(4)],j)
        self.assertEqual(sum(t*t/a for t,a in zip(j,w)),F(5,12))
        c=[1,1,-1,-1]
        self.assertEqual([sum(B[i][k]*c[i] for i in range(4)) for k in range(3)],[0,0,0])
        for t in [F(-3,2),F(0),F(1,5),F(5)]:
            self.assertEqual(sum((s+t*r)**2/a for s,r,a in zip(j,c,w)),F(5,12)+F(5,3)*t*t)
        sigma=[[F(3,5)*a*b for b in c] for a in c]
        self.assertEqual(rank(sigma),1)
        self.assertTrue(all(sum(B[i][k]*sigma[i][j] for i in range(4))==0 for k in range(3) for j in range(4)))

    def test_parallel_covariance_retains_contrast(self):
        # parallel grounded edges weights 9 and 16, total=25, unit collective=(3/5,4/5).
        D=[3,4]
        M=sum(d*d for d in D)
        self.assertEqual(M,25)
        Pcyc=[[F(int(i==j))-F(D[i]*D[j],M) for j in range(2)] for i in range(2)]
        e=[F(3,5),F(4,5)];c=[F(-4,5),F(3,5)]
        self.assertEqual([sum(Pcyc[i][j]*e[j] for j in range(2)) for i in range(2)],[0,0])
        self.assertEqual([sum(Pcyc[i][j]*c[j] for j in range(2)) for i in range(2)],c)
        self.assertEqual(rank(Pcyc),1)
        self.assertEqual(F(1)-F(25,M),0) # collective-only cycle projector vanishes

    def test_cube_rank_independently(self):
        for d in range(1,5):
            n=2**d;B=[]
            for i in range(n):
                for k in range(d):
                    if i&(1<<k):continue
                    row=[0]*n
                    row[i]=-1;row[i+(1<<k)]=1
                    B.append(row)
            self.assertEqual(rank(B),n-1)
            self.assertEqual(len(B)-rank(B),1+(d-2)*2**(d-1) if d>=2 else 0)

    def test_parity_capacity_hostile(self):
        # A positive M does not settle the mass or rank-one signed update.
        I=P.I.of
        self.assertEqual(P.interval_inertia([[I(2),I(0)],[I(0),I(3)]]),[2,0,0])
        self.assertEqual(P.interval_inertia([[I(-1),I(0)],[I(0),I(1)]]),[1,1,0])
        self.assertEqual(P.interval_inertia([[I(1),I(0)],[I(0),I(1)]]),[2,0,0])
        self.assertIsNone(P.interval_inertia([[I(0),I(1)],[I(1),I(0)]]))

if __name__=="__main__":
    unittest.main()
