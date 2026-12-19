import unittest
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,Counter
import probe as p

class RieszPascal(unittest.TestCase):
    def test_exact_riesz_and_kernel(self):
        for L in range(1,6):
            self.assertEqual(p.polynomial_check(32,12,1,L),5**L)
            p.factor_check(32,12,1,L,F(3,37),F(7,41))
        self.assertEqual(p.polynomial_check(4,6,-3,4,F(1,3)),625)

    def test_exact_signed_mask_split(self):
        # Independent group algebra: near + far = full; a prime mean
        # deletes exactly the unmatched-bin terms, retaining both signs.
        rows=[(4+4*i,7+6*i,0,1) for i in range(5)]
        at=lambda n:F(n*n+1,41)
        for g in p.bank(4,6,1,2):
            atms,r,nondeg=p.bins_certificate(rows,at,g,1,5)
            full,match,near,far=[defaultdict(F) for _ in range(4)]
            for i,(s,q,l) in enumerate(atms):
                for j,(t,z,k) in enumerate(atms):
                    r=(q-z)%1;w=F(s*t)
                    full[r]+=w
                    if l==k:match[r]+=w
                    elif abs(i//2-j//2)<=1:near[r]+=w
                    else:far[r]+=w
            for q in full.keys()|match.keys()|near.keys()|far.keys():
                self.assertEqual(full[q]-match[q],near[q]+far[q])
            p.direct_parseval(atms,5)

    def test_period_five_coherent_but_relative_zero(self):
        for lo,hi in ((92,365),(547,821),(821,3281)):
            rows=p.rw.cohort(lo,hi,(3,2))
            self.assertEqual(p.coh.steps(rows),(32,12))
            self.assertTrue(all((M-N)%5==1 for N,M,*_ in rows))
            # Full five-edge block occupies every periodic phase on both legs.
            x=F(8*16**4,16**5-1)
            self.assertEqual(Counter((16**(N-1)*x)%1 for N,M,*_ in rows[:5]),
                             Counter((16**(M-1)*x)%1 for N,M,*_ in rows[:5]))
            self.assertTrue(all((16**(N-1)*x)%1!=(16**(M-1)*x)%1
                                for N,M,*_ in rows[:5]))

    def test_signed_green_seams(self):
        def G(x):u=x%1;return u*u-u+F(1,6)
        def k(x):u=x%1;return 2*u-1+(u==0)
        def seam(u,z):
            u%=1
            return abs(z) if u==0 else 2*max(F(0),-u-z,u+z-1)
        sets=[([F(9,10),F(1,10),F(1,10),F(4,5)],[F(2,5),F(-1,4),F(0),F(1,8)]),
              ([F(0),F(0),F(1,6),F(5,6)],[F(1,8),F(-1,8),F(1,3),F(-1,3)])]
        a=[F(-1,2),F(-1,2),F(1,2),F(1,2)]
        def J(q):
            return sum(a[i]*a[j]*G(q[j]-q[i]) for i,j in product(range(4),repeat=2))
        for q,f in sets:
            rho=[sum(a[i]*k(q[j]-q[i]) for i in range(4))/2 for j in range(4)]
            L=sum(a[i]*a[j]*seam(q[j]-q[i],f[j]-f[i])
                  for i,j in product(range(4),repeat=2))
            self.assertEqual(J([u+v for u,v in zip(q,f)])-J(q),
                4*sum(a[j]*f[j]*rho[j] for j in range(4))-2*sum(a[j]*f[j] for j in range(4))**2-L)

    def test_source_receipt(self):
        r=p.receipt()
        self.assertEqual(r["authenticated_clocks"],850)
        self.assertEqual(len(r["bank_cases"]),8)
        self.assertEqual(len(r["mahler_cuts"]),18)
        self.assertTrue(any(x["cofactor_error_squared_below_one"] for x in r["bank_cases"]))
        self.assertTrue(any(not x["cofactor_error_squared_below_one"] for x in r["bank_cases"]))
        for x in r["bank_cases"]:
            self.assertLessEqual(F(x["occupancy_mean_energy_upper"]),F(x["degree_mean_energy_upper"]))
        # Repeat exact source receipt against committed JSON.
        import json
        from pathlib import Path
        if Path("receipt.json").exists():
            self.assertEqual(json.dumps(r,indent=2)+"\n",Path("receipt.json").read_text())

if __name__=="__main__":
    unittest.main()
