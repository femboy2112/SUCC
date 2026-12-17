import unittest
from fractions import Fraction as F
from itertools import product
from math import lcm
from probe import (pa, k, literal, births, primary, mean_units, brute_units,
                   bound, subset, anova, low_bound, remove, action, shadow, r)


class LongRange(unittest.TestCase):
    def test_kernel(self):
        for u,v in product(range(16), repeat=2):
            a,b=F(u,16),F(v,16)
            self.assertEqual(pa.inner(pa.current(a),pa.current(b)),
                 sum(k(i*a-j*b) for i,j in product((1,2,4,8),repeat=2)))
        z=literal(8)[1][8:16]
        self.assertEqual(sum(map(sum,action(z))),pa.history(z)/8**3)

    def test_full_births(self):
        B=32
        raw,z=literal(B)
        for t,p,c in births(B):
            for n in range(B,2*B):
                self.assertEqual(primary(raw[n],p),
                                 0 if n<t else c*pow(16,n-t,p)%p)
            self.assertEqual(z[t],list(pa.source(2*B))[t][1])

    def test_projection(self):
        for ps in ((3,),(3,5),(3,5,7)):
            for q in (F(1,11),F(1,2),F(2,17)):
                x=q+sum(F(1,p) for p in ps)
                self.assertEqual(mean_units(x,ps),brute_units(x,ps))
                self.assertLessEqual(abs(mean_units(x,ps)),bound(ps))
                vals={A:anova(x,ps,A) for A in subset(ps)}
                self.assertEqual(sum(vals.values()),k(x))
                for d in range(len(ps)+1):
                    v=sum(q for A,q in vals.items() if len(A)<=d)
                    self.assertLessEqual(abs(v),low_bound(ps,d))

    def test_actual_pair_projection(self):
        raw,_=literal(16)
        ps=tuple(p for t,p,c in births(16))[:2]
        self.assertEqual(len(ps),2)
        x=2*raw[16]-8*raw[31]
        self.assertTrue(all(primary(x,p) for p in ps))
        self.assertEqual(mean_units(x,ps),brute_units(x,ps))
        self.assertLessEqual(abs(mean_units(x,ps)),bound(ps))

    def test_two_clock_force(self):
        B=32
        raw,z=literal(B)
        H=1
        a=[F()]
        for t in range(1,2*B+1):
            H=lcm(H,3,2*t-1)
            a.append((raw[t]*H%1)/H)
        for i,j in product((1,2,4,8),repeat=2):
            for n,m in ((B,B+1),(B,2*B-2),(B+2,B+3)):
                # Direct source angle lift; no cosine folding erases orientation.
                self.assertEqual((i*raw[n+1]-j*raw[m+1] -
                                  16*(i*raw[n]-j*raw[m]))%1,
                                  (i*r(n+1)-j*r(m+1))%1)
                exact=(i*r(n+2)-j*r(m+2))/16+i*(a[n+1]-a[n+2]/16)-j*(a[m+1]-a[m+2]/16)
                self.assertEqual((i*z[n+1]-j*z[m+1] -
                                  16*(i*z[n]-j*z[m]))%1,exact%1)

    def test_growing_rational_bank(self):
        # At this B, B^(-9/4)=16^-9 and L0=4 exactly.
        B=16**4
        delta=F(1,100000*16**9)
        c=delta/64
        centers=[F(p,q) for q in range(1,41) for p in range(q)]
        for f,sgn in product((F(0),F(1,2),F(1,3),F(23,37)),(-1,1)):
            x=f-sgn*c
            for j in range(1,5):
                x=(16*x+sgn*delta)%1
                self.assertTrue(all(abs((x-y+F(1,2))%1-F(1,2))>c for y in centers))
            # Null mutation: deleting the drift leaves an exact rational contact.
            self.assertIn(16*f%1,centers)

    def test_shadow(self):
        B=32
        s=shadow(B)
        self.assertGreater(s,0)
        raw,z=literal(B,s)
        authentic=literal(B)[0]
        for t,p,c in births(B):
            self.assertEqual(primary(raw[-2],p),primary(authentic[-2],p))
        self.assertGreater(sum(map(sum,action(z[B:2*B],B//4))),F(1,2))


if __name__=='__main__':
    unittest.main()
