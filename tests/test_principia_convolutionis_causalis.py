import sys, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_convolutionis_causalis'))
import convolution as c

class CarryTests(unittest.TestCase):
    def test_convolution_and_decode(self):
        for n in range(1,6):
            for w in product(range(1,5),repeat=n):
                l,A,C,_,_=c.mark(w)
                self.assertEqual(c.explicit(w),C)
                self.assertEqual(c.decode(l,A,C),w)
                for j in range(n+1):
                    u,v=w[:j],w[j:]
                    _,Au,Cu,_,_=c.mark(u)
                    self.assertEqual(C,3**len(v)*Cu+2**Au*c.mark(v)[2])
        self.assertEqual(c.mark((1,2))[2],c.mark((1,9))[2])
        self.assertNotEqual(c.mark((1,2))[2],c.mark((2,1))[2])
        with self.assertRaises(ValueError):c.decode(3,4,18)

    def test_integer_sewing(self):
        ws=[(),(1,),(2,),(3,),(1,1),(2,1),(1,2),(3,1,4)]
        for u,v in product(ws,repeat=2):
            self.assertEqual(c.glue(u,v),c.lattice(u+v))
            x,dx,z,dz=c.glue(u,v)
            for t in range(3):
                w,xs=c.itinerary(x+dx*t,len(u+v))
                self.assertEqual(w,u+v)
                self.assertEqual(xs[-1],z+dz*t)
        self.assertEqual(c.glue((1,1),(2,)),(7,32,13,54))

    def test_gamma_endpoints(self):
        for w in [(),(1,1,2),(3,1,5,2),(4,)*7]:
            X,p,f=c.endpoints(w)
            self.assertEqual(c.order(1,3,p),X)
            self.assertEqual(c.order(1,F(1,3),f,False),X)
            for s in [F(1,2),F(-3,2),F(2)]:
                self.assertEqual(c.order(-s,3,c.order(s,3,X)),X)
                self.assertEqual(c.order(s,3,X),c.order(s+1,3,p))
                self.assertEqual(c.order(s,F(1,3),X,False),c.order(s+1,F(1,3),f,False))
            f[-1]+=1
            self.assertEqual([a-b for a,b in zip(c.order(1,F(1,3),f,False),X)],
                             [F(1,3**(len(w)-j)) for j in range(len(w)+1)])

    def test_cut_defect(self):
        for w in [(),(1,),(1,1,2),(3,1,5,2),(4,)*8]:
            for q,s in product([F(1,2),F(1,3),F(1,16)],[F(1,2),F(1),F(3)]):
                a,b,d=c.cut_defect(w,s,q)
                self.assertEqual(a,c.mark(w)[2])
                self.assertEqual(b-a,d)
                self.assertEqual(d>0,bool(w))

    def test_actual_talisman(self):
        from observational_succ.duck_bbp import forcing
        for j,R,D,K,lanes in c.talisman_rows(20):
            self.assertEqual(sum(lanes),15*forcing(j))
            self.assertTrue(D%sum(lanes).denominator==0)
            for w in [(1,1,2),(3,2),(2,1,4,3)]:
                for h in [F(1,K),F(-3,7),F(5,24),F(1,2)]:
                    self.assertEqual(c.turn(c.apply(w,R),h),c.pullback_turn(w,R,h))
                    u,v=w[:1],w[1:]
                    self.assertEqual(c.apply(w,R),c.apply(v,c.apply(u,R)))
                m=c.margin(w,c.cylinder(w)[0])
                self.assertEqual(c.masked_report(R,m,D),F(m,D)%1)

    def test_signed_aperture(self):
        for H in range(1,20):
            for d in range(-H,H+1):
                self.assertEqual(c.signed_decode(d%(2*H+1),2*H+1,H),d)
            with self.assertRaises(ValueError):c.signed_decode(H,2*H,H)
            self.assertEqual(F(H,2*H)%1,F(-H,2*H)%1)

    def test_margin_and_extrema(self):
        for n in range(1,6):
            for w in product(range(1,5),repeat=n):
                l,A,C,_,_=c.mark(w)
                lo,hi=c.extremes(l,A)
                self.assertLessEqual(lo,C);self.assertLessEqual(C,hi)
                self.assertEqual(c.mark((1,)*(n-1)+(A-n+1,))[2],lo)
                self.assertEqual(c.mark((A-n+1,)+(1,)*(n-1))[2],hi)
                x=c.cylinder(w)[0]
                self.assertEqual(c.margin(w,x),c.margin_convolution(w,x))
                self.assertEqual(c.margin(w,x),2**A*(x-c.apply(w,x)))
        w,xs=c.itinerary(165,17)
        self.assertEqual(xs[-1],167)
        self.assertGreater(2**sum(w),3**len(w))
        self.assertLess(c.margin(w,165),0)

    def test_gamma_binary_law_and_runway(self):
        for n in range(1,6):
            for A in range(n,12):
                ws=[w for w in product(range(1,A-n+2),repeat=n) if sum(w)==A]
                self.assertEqual(sum((F(1,2**A) for w in ws),F()),c.binary_shape_mass(n,A))
            for w in [(1,)*n,(2,)*n]:
                _,_,_,_,_=c.mark(w)
                x=c.cylinder(w)[0]
                self.assertEqual(c.itinerary(x,n)[0],w)
        for n in range(1,100):
            x=2**(n+1)-1; w,xs=c.itinerary(x,n)
            self.assertEqual(w,(1,)*n);self.assertTrue(all(y>=x for y in xs))
        for n in range(4,101,4):
            self.assertLessEqual(c.low_sum_mass(n,7*n//4),F(823543,884736)**(n//4))

if __name__=='__main__':unittest.main()
