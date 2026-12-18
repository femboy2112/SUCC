import unittest
from fractions import Fraction as F
from itertools import product
from probe import *


class Relative(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw,cls.corr,cls.anchor=sew(850)

    def test_source_triangle(self):
        for N in range(1,851):
            u=self.raw[N]
            x,e=pi_lift(N,u)
            z=self.corr[N+1]/16
            self.assertEqual(z-u,(cr.force(N+1)-self.anchor[N+1])/16)
            self.assertLess(x+e-z,F(1,40*N*N))
            self.assertGreaterEqual(x-z,0)
            self.assertLess(abs(p(z)-p(u)),F(23,20*N*N))
            self.assertLessEqual(abs(p(z)-p(x))+46*e,F(23,20*N*N))
            self.assertEqual(p(z),vc.gram(z,z))

    def test_native_crt_rectangle(self):
        for N in range(1,250):
            M=cr.step(N,"C")
            a,g=split(self.raw[N])
            d,b,*_=ar.from_clock(N,self.raw[N])
            self.assertEqual(a,F(b,3**d))
            self.assertEqual(g.denominator%2,1)
            self.assertEqual((a+g-self.raw[N])%1,0)
            t,c,m=rectangle(self.raw[N],self.raw[M])
            self.assertEqual(t+c,p(self.raw[M])-p(self.raw[N]))
        self.assertEqual(rectangle(self.raw[2],self.raw[3])[2],F(12772,36465))

    def test_finite_local_mutation(self):
        U=self.raw[16]
        for bits in (5,10):
            us=[U+F(2**bits*m,101) for m in range(101)]
            self.assertTrue(all(vc.residue(u,bits)==vc.residue(U,bits) for u in us))
            self.assertTrue(all(split(u)[0]==split(U)[0] for u in us))
            self.assertEqual(len({u%1 for u in us}),101)
            self.assertTrue(len({p(u) for u in us})>20)
            self.assertTrue(all(u!=U for u in us[1:]))

    def test_exact_path_transfer_and_abel(self):
        for N,steps in ((2,2),(8,5),(16,10),(49,25),(1,10)):
            for ell in (1,2,3,4):
                ns=path(N,steps+ell-1)
                if max(ns)>850: continue
                rows=edges(ns,ell)
                result=cert(rows,ell,self.raw,self.corr)
                w=[r[3] for r in rows]
                P=[p(self.corr[n+1]/16)-F(29,14) for n in ns[:steps+1]]
                rhs=w[-1]*P[-1]-w[0]*P[0]+sum((a-b)*v for a,b,v in zip(w,w[1:],P[1:]))
                self.assertEqual(rhs,result["actual"])
                self.assertLessEqual(abs(rhs),F(27,14)*(w[0]+w[-1]+sum(abs(a-b) for a,b in zip(w,w[1:]))))
                if N==1 or ell==1: self.assertEqual(rhs,0)

    def test_sign_controls(self):
        for N,steps,sign in ((2,2,-1),(8,5,1)):
            W=cert(edges(path(N,steps+1),2),2,self.raw,self.corr)["actual"]
            self.assertGreater(sign*W,0)

    def test_cohort_parallax(self):
        for a in range(3,7):
            q=3**a
            cuts=[(q+1)//4,(3*q+7)//8] if a%2 else [(q+7)//8,(q+1)//2,(5*q+3)//8,(3*q+1)//4]
            for lo,hi in zip(cuts,cuts[1:]):
                for word in product(range(1,4),repeat=2):
                    rows=cohort(lo,hi,word)
                    brute=[N for N in range(lo,hi) if cr.marked_walk(2*N-1,2)[0]==word]
                    self.assertEqual([r[0] for r in rows],brute)
                    if not rows: continue
                    H=sum(word); s=H-word[0]
                    for j,(N,M,K,w) in enumerate(rows):
                        self.assertEqual((N,M,K,w),(rows[0][0]+2**H*j,rows[0][1]+3*2**s*j,rows[0][2]+9*j,2**s-1))
                        d,b,*_=ar.from_clock(N,self.raw[N])
                        self.assertEqual(ar.active_window(d,b),(a,lo,hi))
                    if max(max(r[:3]) for r in rows)<=850:
                        self.assertTrue(cert(rows,2,self.raw,self.corr)["distinct"])

    def test_coprime_decimation_hostile_driver(self):
        # A periodic alien base-16 signal; not a mutation of native BBP.
        s=2; h=1; period=3*2**s
        x=F(1,16**period-1)
        src=[p(x*16**(2**(s+h)*j)) for j in range(3)]
        img=[p(x*16**(3*2**s*j)) for j in range(3)]
        self.assertEqual(len(set(img)),1)
        self.assertEqual(len(set(src)),3)
        self.assertNotEqual(sum(src),sum(img))

    def test_cauchy_bound_and_exact_large_gap(self):
        for h in (3,8,12,20):
            # Odd k such that 3k+1 has exactly h low zero bits.
            k=(2**h-1)*pow(3,-1,2**(h+1))%2**(h+1)
            if not k: k+=2**(h+1)
            N=(k+1)//2
            self.assertEqual(cr.mark(N)[0],h)
            for ell in (2,5):
                for S,M,K,w in edges(path(N,ell),ell):
                    self.assertLessEqual(w*F(2*K-1,2*M-1),4**(ell-1))
        self.assertLessEqual(bound(cohort(1,100,(1,1)),2),F(207,10)*4)


if __name__ == "__main__":
    unittest.main()
