import unittest
from fractions import Fraction as F
from itertools import product
from math import prod
from probe import (raw_conductor,isolated,pole,history,word_rows,action,
    transport,winding_count,tv_bound,tail_receipt,do,hi,ar,pl)


class Closure(unittest.TestCase):
    def test_raw_conductor(self):
        for N in range(1,81):
            D=raw_conductor(N)
            self.assertEqual(D%2,1)
            for n in range(1,N+1):
                self.assertEqual((D*pl.r(n)).denominator,1)

    def test_actual_global_ledger(self):
        for B in (4,8,16,32):
            D,A,a,k,w,m,raw,cofactor=history(B)
            self.assertEqual(a,A%16**B)
            self.assertEqual(w,(a-k)*pow(D,-1,16**B)%16**B)
            self.assertEqual(w,m%16**B)
            self.assertEqual(m,cofactor[-1]//1)
            self.assertEqual(a,sum(int(D*pl.r(j))*16**(2*B-j)
                                    for j in range(B+1,2*B+1))%16**B)
            for p in isolated(2*B):
                j,c=pole(p)
                self.assertNotEqual(A%p,0)
                self.assertEqual(A%p,(D//p)*c*pow(16,2*B-j,p)%p)

    def test_virtual_flux(self):
        N=24
        raw=[F()]
        for j in range(1,N+1):
            raw.append(16*raw[-1]+pl.r(j))
        x=raw[N]/16**N
        for n in range(1,N):
            t=sum((pl.r(j)/16**(j-n) for j in range(n+1,N+1)),F())
            prev=sum((pl.r(j)/16**(j-(n-1)) for j in range(n,N+1)),F())
            self.assertEqual(t-16*prev,-pl.r(n))
            self.assertEqual((raw[n]+t)/16**n,x)
            self.assertLessEqual(t,F(1,15*(n+1)**2))
            u0=raw[n-1]/16**(n-1);v0=prev/16**(n-1)
            flux=pl.r(n)/16**n
            self.assertEqual(2*u0*flux+flux**2-2*v0*flux+flux**2+
                             2*flux*(v0-u0)-2*flux**2,0)

    def test_true_word_transport(self):
        for B in (4,8,16,32):
            d=transport(B,history(B))
            self.assertLessEqual(d['actual_transfer_error_upper_ppb'],
                                 d['rigorous_transfer_bound_upper_ppb'])

    def test_unit_crt_count(self):
        for R,D0,ps,k0,a in product((4,16,64),(1,9),((5,7),(5,7,11)),(0,1),(0,3)):
            if k0>=D0:
                continue
            M=prod(ps); D=D0*M
            counts=[0]*R
            for j in range(M):
                k=k0+D0*j
                if all(k%p for p in ps):
                    counts[(a-k)*pow(D,-1,R)%R]+=1
            phi=prod(p-1 for p in ps)
            self.assertEqual(sum(counts),phi)
            self.assertEqual(counts,[winding_count(R,D0,ps,k0,a,v) for v in range(R)])
            self.assertLessEqual(F(1,2)*sum(abs(F(c,phi)-F(1,R)) for c in counts),
                                 tv_bound(R,ps))

    def test_uniform_word_trace(self):
        # Independent complete enumeration on every one/two hex word.
        for B in (1,2):
            mean=sum((action(word_rows(B,w)) for w in range(16**B)),F())/16**B
            self.assertEqual(mean,F(B+1,2*B*B))

    def test_even_grid_pair_means(self):
        for r,d,s,t in product(range(1,4),range(3),(1,2,4,8),(1,2,4,8)):
            if r<=d or (d==0 and s==t):
                continue
            M=16**r
            from math import gcd
            h=s-t*16**d
            self.assertEqual((M//gcd(M,h))%2,0)
            # Direct exact kernel mean on the reduced grid.
            g=M//gcd(M,h)
            l=sum((F(1,4)-min(F(j,g),1-F(j,g)) for j in range(g)),F())/g
            self.assertEqual(l,0)

    def test_hostile_global_screen(self):
        for B in (16,32,64):
            raw=history(B); D,A,a,k,w,m,_,_=raw
            ps,M=ar.bank(B)
            y=ar.shadow_y(B,M)
            marks=ar.crt_marks(B,y,ps,M)
            ar.verify_shadow(B,y,ps,M)
            alt=history(B,marks)
            self.assertEqual(alt[2],a)
            self.assertTrue(all((alt[1]-A)%p==0 for p in isolated(2*B)))
            self.assertNotEqual(alt[3],k)
            self.assertNotEqual(alt[4],w)
            d=transport(B,alt)
            self.assertLessEqual(d['actual_transfer_error_upper_ppb'],
                                 d['rigorous_transfer_bound_upper_ppb'])

    def test_virtual_tail_certificates(self):
        for n in (16,32,64,128,256):
            lo,up=tail_receipt(n,8)
            self.assertLessEqual(lo,up)
            x=sum((pl.r(n+j)/16**j for j in range(1,20)),F())*n*n
            self.assertLessEqual(F(lo,10**9),x)
            self.assertLessEqual(x,F(up,10**9))

    def test_low_word_projection(self):
        # Complete small example, conditioning on a fixed primary label.
        ps=(5,7,11); D=prod(ps); R=16; a=3
        for pfix in ps:
            S=tuple(p for p in ps if p!=pfix)
            for k0 in range(1,pfix):
                counts=[winding_count(R,pfix,S,k0,a,v) for v in range(R)]
                base=prod(p-1 for p in S)
                mu=sum((F(c,base)*action(word_rows(1,v)) for v,c in enumerate(counts)),F())
                self.assertLessEqual(abs(mu-F(1)),4*tv_bound(R,S))


if __name__=='__main__':
    unittest.main()
