import random
import unittest
from fractions import Fraction as Q
from nexus import *


class TestNexus(unittest.TestCase):
    def check(self,L):
        self.assertEqual(mm(L.transform,L.a),L.rref)
        self.assertEqual(mm(L.inverse,L.transform),eye(len(L.b)))
        self.assertEqual(L.reconstruct(),L.b)
        for k in L.kernel:
            self.assertEqual(mv(L.a,k),(0,)*len(L.b))
        for c in L.certificates:
            self.assertEqual(mv(tuple(zip(*L.a)),c),(0,)*len(L.a[0]))
            self.assertNotEqual(sum(x*y for x,y in zip(c,L.b)),0)
        if L.particular is not None:
            self.assertEqual(mv(L.a,L.particular),L.b)

    def test_joint_not_local(self):
        ps = [(mat([[u,0],[0,1]]),mat([[u,w],[0,1]])) for u,w in [(2,0),(3,0),(5,1)]]
        for p in ps:
            self.assertIsNotNone(comparison([p]).particular)
        L = comparison(ps)
        self.check(L)
        self.assertIsNone(L.particular)
        self.assertTrue(L.certificates)

    def test_galois_obstruction(self):
        # Periods imply B_12=1 and E_12=0; Galois forces B_12=0.
        ps = [(mat([[u,0],[0,1]]),mat([[u,u],[0,1]])) for u in (2,3)]
        g = [(mat([[2,0],[0,1]]),mat([[2,0],[0,1]]))]
        self.assertIsNotNone(comparison(ps).particular)
        L = comparison(ps,g)
        self.check(L)
        self.assertIsNone(L.particular)

    def test_generated(self):
        rng = random.Random(71122)
        for n in (2,3,4):
            h=n*(n-1)//2
            for _ in range(24):
                rand=lambda: Q(rng.randint(-4,4),rng.randint(1,4))
                B,E=gauge(n,[rand() for _ in range(h)]),gauge(n,[rand() for _ in range(h)])
                def triangular():
                    return mat([[rand() if i<j else rng.choice((1,2,3)) if i==j else 0
                                 for j in range(n)] for i in range(n)])
                p=[triangular() for _ in range(2)]
                g=[triangular()]
                L=comparison([(a,mm(mm(invg(E),a),B)) for a in p],
                             [(a,mm(mm(invg(B),a),B)) for a in g])
                self.check(L)
                self.assertIsNotNone(L.particular)
                h0=tuple(B[i][j] for i in range(n) for j in range(i+1,n))
                h1=tuple(E[i][j] for i in range(n) for j in range(i+1,n))
                self.assertEqual(mv(L.a,h0+h1),L.b)

    def test_mixed_carry(self):
        a,b=gauge(3,[1,0,0]),gauge(3,[0,0,1])
        ab,ba=mm(a,b),mm(b,a)
        self.assertEqual(ab[0][1],ba[0][1])
        self.assertEqual(ab[1][2],ba[1][2])
        self.assertEqual(ab[0][2]-ba[0][2],1)
        self.assertEqual(mm(mm(mm(a,b),invg(a)),invg(b)),gauge(3,[0,1,0]))

    def test_rank_trace(self):
        a=[[1,-1,1],[-1,1,1]]
        self.assertEqual(len(eliminate(a,[0,0],3).pivots),2)
        self.assertEqual(len(eliminate([r[:2] for r in a],[0,0],2).pivots),1)

    def test_germs(self):
        rng=random.Random(2222)
        for _ in range(120):
            h=(Q(0),)+tuple(Q(rng.randint(-5,5),rng.randint(1,7)) for _ in range(6))
            u=exp(h)
            x,y=cheb(u)
            self.assertEqual(log(u),h)
            self.assertEqual(tuple(a+b for a,b in zip(x,y)),u)
            self.assertEqual(tuple(a-b for a,b in zip(x,y)),inverse(u))
            self.assertEqual(x[2],h[1]**2/2)
            self.assertEqual(y[1],h[1])
            for m in (-3,-1,0,2,5):
                self.assertEqual(transport(x,y,m),cheb(exp(tuple(m*c for c in h))))
            self.assertEqual(cheb(inverse(u))[0],x)

    def test_integral_carry(self):
        for p in (2,3,7,11):
            n=2*p
            v=(1,)*(n+1)
            w=powmod_unit(v,p,p)
            self.assertEqual(w,tuple(int(k%p==0) for k in range(n+1)))
            self.assertEqual(ghost_mod(w,p),(0,)*(n+1))
            self.assertNotEqual(w,(1,)+(0,)*n)
            self.assertEqual(w[p],1)
            if p==2:
                # Unscaled X and Y both collapse to the same report.
                inv=(1,1)+(0,)*(n-1)
                x=tuple((a+b)%p for a,b in zip(v,inv))
                y=tuple((a-b)%p for a,b in zip(v,inv))
                self.assertEqual(x,y)

    def test_zero_window(self):
        L=comparison([(mat([[2]]),mat([[3]]))])
        self.check(L)
        self.assertIsNone(L.particular)


if __name__=="__main__":
    unittest.main()
