import itertools
import random
import unittest
from fractions import Fraction
from observational_succ.comparationis import (
    vp, precision_ledger, mul, one, ghost, native, inverse,
    factor_coordinates, from_factors, ghost_by_factors, split_prime,
    layer_factors, section_carry, bounded_lift, crt,
)

class ComparationisTests(unittest.TestCase):
    def test_precision_ledger_exhaustive(self):
        for p in (2,3,5):
            for k in range(5):
                for d in range(1,24):
                    reports={}
                    for j in range(p**k):
                        a=precision_ledger(j,d,p,k)
                        self.assertEqual(a.restore(),j)
                        reports.setdefault(a.visible,set()).add(a.carry)
                    s=min(k,vp(2*d,p))
                    self.assertEqual(len(reports),p**(k-s))
                    self.assertTrue(all(len(c)==p**s for c in reports.values()))

    def test_factor_ghost_independent_random(self):
        rng=random.Random(20270101)
        for m in (2,3,4,5,8,9,25,35):
            for _ in range(60):
                u=(1,)+tuple(rng.randrange(m) for _ in range(18))
                a=factor_coordinates(u,m)
                self.assertEqual(from_factors(a,m),u)
                self.assertEqual(ghost_by_factors(a,m),ghost(u,m))
                self.assertEqual(mul(u,inverse(u,m),m),one(18))

    def test_exact_null_kernel_exhaustive(self):
        for p,n in ((2,8),(3,5),(5,4)):
            for a in itertools.product(range(p),repeat=n):
                u=(1,)+a; e=ghost(u,p)
                self.assertEqual(e==(0,)*(n+1),
                                 all(u[d]==0 for d in range(1,n+1) if d%p))
                v,h=split_prime(u,p)
                self.assertEqual(mul(v,h,p),u)
                self.assertEqual(ghost(h,p),(0,)*(n+1))
                self.assertEqual(ghost(v,p),e)
                self.assertEqual(split_prime(v,p),(v,one(n)))

    def test_same_ghost_iff_hidden_ratio(self):
        rng=random.Random(202712)
        for p in (2,3,5,7):
            for _ in range(100):
                u=(1,)+tuple(rng.randrange(p) for _ in range(12))
                w=(1,)+tuple(rng.randrange(p) for _ in range(12))
                v,h=split_prime(u,p); z,k=split_prime(w,p)
                self.assertEqual(ghost(u,p)==ghost(w,p),v==z)
                self.assertEqual(ghost(mul(u,inverse(w,p),p),p)==(0,)*13,v==z)
                layer=one(12)
                for b in layer_factors(u,p).values(): layer=mul(layer,b,p)
                self.assertEqual(layer,u)

    def test_carry_cocycle_and_identity(self):
        rng=random.Random(0)
        for p in (2,3,5,7):
            for _ in range(80):
                v,w,z=[split_prime((1,)+tuple(rng.randrange(p) for _ in range(16)),p)[0] for _ in range(3)]
                vw,c=section_carry(v,w,p); wz,d=section_carry(w,z,p)
                left,e=section_carry(vw,z,p); right,f=section_carry(v,wz,p)
                self.assertEqual(left,right)
                self.assertEqual(mul(c,e,p),mul(d,f,p))
                self.assertEqual(mul(left,mul(c,e,p),p),mul(mul(v,w,p),z,p))

    def test_literal_frobenius_carry(self):
        for p in (2,3,5,7):
            n=2*p+1; a=(0,1)+(0,)*(n-1)
            v=from_factors(a,p); w=one(n)
            for _ in range(p): w=mul(w,v,p)
            b=[0]*(n+1); b[p]=1
            self.assertEqual(w,from_factors(tuple(b),p))
            self.assertNotEqual(w,one(n))
            self.assertEqual(ghost(w,p),(0,)*(n+1))
            self.assertEqual(split_prime(w,p),(one(n),w))

    def test_prime_power_null_kernel(self):
        rng=random.Random(65)
        for p in (2,3,5):
            for k in (1,2,3):
                m=p**k; n=25
                for _ in range(20):
                    u=(1,)+tuple(rng.randrange(p**min(k,vp(d,p)))*p**max(0,k-vp(d,p))
                                 for d in range(1,n+1))
                    self.assertEqual(ghost(u,m),(0,)*(n+1))
                    for d in (1,2,p):
                        v=list(u); v[d]=(v[d]+1)%m
                        self.assertEqual(ghost(v,m)==(0,)*(n+1),d%m==0)

    def test_factor_two_blindness_and_integral_log_boundary(self):
        u=(1,1,0,0,0)
        self.assertNotEqual(ghost(u,2),(0,)*5)
        self.assertEqual(native(u,2),(0,)*5)
        self.assertEqual(ghost(u,4)[1],1)
        self.assertEqual(native(u,4)[1],2)
        # Integer unit (1-t)^(-1) has j_p=1/p, not integral.
        for p in (2,3,5,7):
            self.assertEqual(ghost((1,)*(p+1),p)[p],1)
            with self.assertRaises(ValueError): precision_ledger(Fraction(1,p),p,p,2)
        with self.assertRaises(ValueError): ghost((1,0.5),2)
        with self.assertRaises(ValueError): from_factors((0,Fraction(1,2)),2)

    def test_crt_common_source_and_absent_bounded_witness(self):
        for n in range(-100,101):
            self.assertEqual(bounded_lift(((8,n%8),(9,n%9),(5,n%5)),100),n)
        x,m=crt(((2,1),(3,2)))
        self.assertEqual((x,m),(5,6))
        self.assertNotEqual(x,x+m)
        with self.assertRaises(ValueError): bounded_lift(((2,1),(3,2)),4)
        with self.assertRaises(ValueError): bounded_lift(((5,2),(7,3)),2)

if __name__=='__main__': unittest.main()
