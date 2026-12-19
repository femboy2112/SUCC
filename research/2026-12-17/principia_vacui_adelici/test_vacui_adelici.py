import unittest
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import lcm
from probe import (sew,unsew,cofactor,integer_history,poly,pl,
                   raw_null,null_primary_check,block_receipt,height_check)


class Vacuum(unittest.TestCase):
    def test_exact_bijection_and_gauge(self):
        for H,d,R,c,step in ((1,3,1,3,1),(3,1,16,-7,3),(3,3,16,29,2),(5,7,1,-4,5),(9,5,16,177,3)):
            K=H*d
            seen=set()
            for x,j,l in product(range(R*H),range(d),range(16)):
                y=sew(H,d,R,c,x,j,l,step)
                self.assertEqual(unsew(H,d,R,c,y,step),(x,j,l))
                self.assertNotIn(y,seen)
                seen.add(y)
            self.assertEqual(len(seen),16*R*K)
            for k,j in product(range(H),range(d)):
                ys={sew(H,d,R,c,k+H*u,j,l,step)
                    for u,l in product(range(R),range(16))}
                kn=cofactor(H,d,c,k,j,step)
                self.assertEqual(ys,{kn+K*u for u in range(16*R)})

    def test_actual_births_and_selected_inverse(self):
        rows=list(integer_history(128))
        self.assertEqual([n for n,H,K,*_ in rows if K//H==3],[1,5,14,41,122])
        for n,H,K,c,X,Y,W in rows:
            self.assertEqual((Y-c)%(16*(K//H)),0)

    def test_pascal_dimensions(self):
        for radices in ((2,3),(2,2,3),(2,3,3,5),(3,3,3)):
            counts=Counter(sum(j!=0 for j in a)
                           for a in product(*(range(p) for p in radices)))
            self.assertEqual(poly(radices),[counts[i] for i in range(len(radices)+1)])
        self.assertEqual(poly([2]*4+[3]),[1,6,14,16,9,2])

    def test_null_not_galois_invariant(self):
        B=16
        rows=raw_null(B)
        null_primary_check(B)
        for j,p,c in pl.births(B):
            P,Q=rows[j]
            self.assertEqual(pl.primary(P-Q,p),c%p)
            for u in range(2,p):
                shift=F((u-1)*(c%p),p)
                self.assertNotEqual(pl.primary(P+shift-Q,p),c%p)
            # A common integer frame shift leaves the exact raw null intact.
            self.assertEqual((P+7)-(Q+7),P-Q)

    def test_authentic_common_coset(self):
        rows=raw_null(16)
        for j in (1,5,14,17):
            g=lcm(3,2*j-1)
            e=F(1,g)
            H=1
            for n,(P,Q) in enumerate(rows):
                if n==0:
                    continue
                H=lcm(H,3,2*n-1)
                if n<j:
                    continue
                shift=16**(n-j)*e
                self.assertEqual((P+shift)-(Q+shift),P-Q)
                self.assertEqual(((P+shift)*H)%1,(P*H)%1)
                self.assertEqual((H*(P+shift))//1-(H*P)//1,H*shift)

    def test_vacuum_force_price(self):
        for n,H,K,*_ in integer_history(32):
            d=K//H
            if n<4 or d==1:
                continue
            a=lcm(3,2*n-1)*pl.r(n)
            self.assertLess(2*a,F(9,10))
            j=list(range(-(d//2),d//2+1))
            E=lambda k:k*k+2*a*k
            self.assertEqual(sum((E(k) for k in j),F())/d,F(d*d-1,12))
            for k in j:
                self.assertTrue(all(E(k)<E(k+d*i) for i in (-2,-1,1,2)))

    def test_shadow_height(self):
        for B in (8,16,32):
            r=height_check(B)
            self.assertGreaterEqual(r['v2'],16)
            self.assertGreaterEqual(r['v3'],4)
            self.assertGreaterEqual(r['seed_den_bits'],r['required_den_bits_lower'])

    def test_block_bound(self):
        for B in (16,32):
            r=block_receipt(B)
            self.assertEqual(r['bad_exposure_bound_ppb'],0)
            self.assertGreater(r['block_variance_bound_ppb'],0)

    def test_high_order_martingale_oracle(self):
        # Complete synthetic three-birth bank: independent enumeration of
        # all 48 label vectors and all prefix-conditioned block means.
        ps=(3,5,7)
        labels=list(product(*(range(1,p) for p in ps)))
        B=4
        fields={}
        for u in labels:
            xs=[F(n,13)+sum((F(u[j-1]*pow(16,n-j,ps[j-1]),ps[j-1])
                             for j in range(1,n+1)),F()) for n in range(B)]
            blocks=[]
            for m in range(1,B):
                v=F()
                for n in range(m):
                    bank=ps[n:m]
                    x=xs[n]-xs[m]
                    low=sum((pl.anova(x,bank,A) for A in pl.subset(bank)
                             if len(A)<=len(bank)//2),F())
                    v+=pl.k(x)-low
                blocks.append(2*v*(B-m)/B**3)
            fields[u]=blocks
        N=len(labels)
        self.assertEqual(sum((sum(v) for v in fields.values()),F()),0)
        means={}
        for j in range(3):
            prefixes={u[:j] for u in labels}
            for prefix in prefixes:
                vals=[fields[u][j] for u in labels if u[:j]==prefix]
                means[j,prefix]=sum(vals,F())/len(vals)
        centered={u:[fields[u][j]-means[j,u[:j]] for j in range(3)] for u in labels}
        for j in range(3):
            for k in range(j):
                self.assertEqual(sum((v[j]*v[k] for v in centered.values()),F()),0)
        second=sum((sum(v)**2 for v in centered.values()),F())/N
        self.assertEqual(second,sum((sum(v[j]**2 for v in centered.values())/N
                                     for j in range(3)),F()))
        C=F(1,4)+max(pl.low_bound(ps[n:m],(m-n)//2)
                     for m in range(1,B) for n in range(m))
        weights=[F(2*(B-m)*m,B**3) for m in range(1,B)]
        self.assertLessEqual(second,C*C*sum(w*w for w in weights))
        D=sum((max(abs(v) for (i,_),v in means.items() if i==j)
               for j in range(3)),F())
        raw_second=sum((sum(v)**2 for v in fields.values()),F())/N
        self.assertLessEqual(raw_second,2*(C*C*sum(w*w for w in weights)+D*D))

    def test_gauge_is_not_mixing(self):
        # Each gauge lift of a fixed cofactor gives the same winding.
        H,d,R,c,k,j=9,3,16,20,2,1
        K=H*d
        w={(c+j-sew(H,d,R,c,k+H*u,j,l)%K)*pow(K,-1,16)%16
           for u,l in product(range(R),range(16))}
        self.assertEqual(len(w),1)


if __name__=='__main__':
    unittest.main()
