from fractions import Fraction as F
from itertools import product
import random
import unittest
from observational_succ.talisman_selector_coercivity import *
from observational_succ.duck_bbp import forcing, source_tail_budget, tail_interval

class SelectorCoercivity(unittest.TestCase):
    def test_jensen_and_exact_defect(self):
        for L in range(1,12):
            for M in range(1,12):
                x=[F(i,L) for i in range(L)]
                self.assertEqual(compression(x,M),F(M,M+1))
                self.assertEqual(defect(x,M),0)
                y=[F((i*i+1)%13,13) for i in range(L)]
                a=compression(y,M)
                self.assertEqual(a,F(M,M+1)*(1+defect(y,M)))
                self.assertTrue(F(M,M+1)<=a<=M)
    def test_exhaustive_translated_apertures(self):
        for L,M in ((3,2),(4,2),(3,5),(5,2)):
            for x in product([F(i,5) for i in range(5)],repeat=L):
                bound=charge_bound(compression(x,M),L,M)
                for s in (F(0),F(1,19),F(1,5)):
                    self.assertLessEqual(offdiag(x,M,s),bound)
    def test_rank_enclosures(self):
        rng=random.Random(51503)
        for L,M in ((1,3),(8,2),(24,8),(32,128),(64,16)):
            for _ in range(12):
                x=[F(rng.randrange(501),501) for _ in range(L)]
                for bits in (3,10,48):
                    lo,hi,marks=interval_score([int(v*(1<<bits)) for v in x],M,bits)
                    self.assertTrue(lo<=compression(x,M)<=hi)
                    self.assertEqual(len(marks),L)
                    self.assertTrue(all(a<=b and u<=v for _,_,a,b,u,v in marks))
    def test_common_seam_wrap_and_reordering(self):
        rng=random.Random(113)
        d=F(1,2000)
        for L,M in ((5,3),(24,8),(40,64)):
            x=[F(rng.randrange(2001),2001) for _ in range(L)]
            x[:3]=[F(0),F(1,4000),F(3999,4000)]
            y=[(v+F(rng.randrange(-2,3),4000))%1 for v in x]
            f=tail_factor(L,M,d)
            a,b=compression(x,M),compression(y,M)
            self.assertTrue(a/f<=b<=a*f)
            self.assertEqual(a,compression([(v+F(11,17))%1 for v in x],M))
    def test_non_equivalence(self):
        # One point on each side of alternate seams; each bin has q
        # duplicate points, no excessive unshifted occupancy.
        for M in (8,32,128):
            q=3; L=q*M; eps=F(1,M**3*100)
            x=[v for j in range(1,M,2)
                 for v in [F(j,M)-eps]*q+[F(j,M)+eps]*q]
            self.assertEqual(offdiag(x,M),F(q-1,q))
            self.assertGreater(compression(x,M),F(M,3))
    def test_four_pole_drift(self):
        for B,L in ((2,7),(16,4),(32,8),(256,16)):
            a,b=tail_interval(B,20)
            c,d=tail_interval(B+L-1,20)
            self.assertLessEqual(b-c,four_pole_tail_drift(B,L))
            self.assertGreaterEqual(a-d,0)
    def test_native_tail_transfer(self):
        B,L,M=32,8,16;u=F(0);x=[];y=[]
        for n in range(1,B+L):
            u=16*u+forcing(n)
            if n>=B:
                x.append(u%1)
                a,b=tail_interval(n,12)
                self.assertLessEqual(b,source_tail_budget(B))
                y.append((u+a)%1)
        f=tail_factor(L,M,source_tail_budget(B))
        self.assertTrue(compression(x,M)/f<=compression(y,M)<=compression(x,M)*f)

if __name__=="__main__":unittest.main()
