"""Exact standalone certificates for the 7/11 BBP–Collatz bridge."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
import json
import random
import unittest

COEFF = {1: 4, 4: -2, 5: -1, 6: -1}
P = (7, 11)

def vp(n, p):
    if n == 0:
        raise ValueError("zero has infinite valuation")
    n = abs(n)
    a = 0
    while n % p == 0:
        a += 1
        n //= p
    return a

def odd_step(n):
    if n <= 0 or n % 2 != 1:
        raise ValueError("positive odd domain")
    m = 3*n+1
    a = vp(m, 2)
    return m//2**a, a

def literal(n):
    m = 3*n+1
    a = 0
    while m % 2 == 0:
        m //= 2
        a += 1
    return m, a

def row(k):
    return sum((Q(c, 8*k+j) for j,c in COEFF.items()), Q(0))

def native_row(k):
    x = k+1
    return Q(120*x*x-89*x+16, (2*x-1)*(4*x-1)*(8*x-7)*(8*x-3))

def charts(n):
    """(k,j,scale) in actual positive-index BBP denominator coordinates."""
    if n <= 0 or n % 2 != 1:
        raise ValueError("positive odd domain")
    primary = ((n-1)//2, 4, 4)
    sec = ((n-3)//4, 6, 2) if n%4 == 3 else (n//8, n%8, 1)
    return primary, sec

def rebase(k, j, scale):
    d = 8*k+j
    if k < 0 or j not in COEFF or scale <= 0 or d % scale:
        raise ValueError("invalid chart")
    n = d//scale
    if (k,j,scale) not in charts(n):
        raise ValueError("noncanonical chart")
    return n

def weighted_term(k,j):
    return Q(COEFF[j], 16**k*(8*k+j))

def signed_block(n):
    mid,a = odd_step(n)
    end,b = odd_step(mid)
    if (a,b) == (1,2):
        return end,-1
    if (a,b) == (2,1):
        return end,1
    raise ValueError("not a mixed block")

def source_cylinder(signs):
    # 9^k m0 + carry = 8^k*m_k, where both m0 and m_k are odd.
    k = len(signs)
    carry = sum(e*9**(k-1-j)*8**j for j,e in enumerate(signs))
    mod = 2*8**k
    m = ((8**k-carry)*pow(9**k,-1,mod)) % mod
    return (m-6)%mod,mod,carry

def leg(x,p):
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x,(p-1)//2,p)==1 else -1

def pole_port(d,p):
    v = vp(d,p)
    return v,(d//p**v)%p

def qval(r,p):
    return vp(r.numerator,p)-vp(r.denominator,p)

def crt_clock():
    # all coordinates of C2 x C2 x C15, with exact CRT orientations.
    return {pow(43,e,77)*pow(34,f,77)*pow(16,t,77)%77:(e,f,t)
            for e,f,t in product(range(2),range(2),range(15))}

def native_triangle(n):
    if n % 8 != 7 or n <= 0:
        raise ValueError("triangle domain")
    s=(n-3)//4
    t=(3*n-5)//8
    dst,a=odd_step(n)
    return s,t,dst,a,Q(1,3*n*(3*n+1))

class Bridge(unittest.TestCase):
    def test_source_and_mutations(self):
        for k in range(1000):
            self.assertEqual(row(k),native_row(k))
        self.assertNotEqual(row(1),native_row(2))
        self.assertNotEqual(row(0),sum((Q(c, j+1) for j,c in COEFF.items()),Q(0)))
        self.assertEqual(row(1),Q(4,9)-Q(2,12)-Q(1,13)-Q(1,14))
        self.assertEqual(row(2),Q(4,17)-Q(2,20)-Q(1,21)-Q(1,22))

    def test_chart_full_and_holdout(self):
        rng=random.Random(7711)
        for n in list(range(1,4096,2))+[rng.getrandbits(200)|1 for _ in range(512)]:
            dst,a=odd_step(n)
            self.assertEqual((dst,a),literal(n))
            for k,j,s in charts(n):
                self.assertEqual(rebase(k,j,s),n)
                self.assertEqual(8*k+j,s*n)
            k=(n-1)//2
            l=(dst-1)//2
            self.assertEqual(2**(a+1)*l,6*k+4-2**a)
            self.assertEqual(rebase(*charts(dst)[0]),dst)
            self.assertEqual(2**a*dst,3*n+1)
        with self.assertRaises(ValueError):
            rebase(1,6,4)

    def test_triangle(self):
        for n in range(7,32768,8):
            s,t,dst,a,gap=native_triangle(n)
            self.assertEqual(a,1)
            self.assertEqual(8*s+6,2*n)
            self.assertEqual(8*t+5,3*n)
            self.assertEqual(8*t+6,2*dst)
            self.assertEqual(t,(3*s+1)//2)
            self.assertEqual(gap,Q(COEFF[6],8*t+6)-Q(COEFF[5],8*t+5))
            self.assertEqual(Q(COEFF[5],8*t+5),Q(2,3)*Q(COEFF[6],8*s+6))
        self.assertEqual(native_triangle(7),(1,2,11,1,Q(1,462)))
        self.assertEqual(weighted_term(2,6)-weighted_term(2,5),Q(1,118272))
        self.assertEqual(odd_step(11),(17,1))
        self.assertEqual(charts(17)[1],(2,1,1))
        with self.assertRaises(ValueError):
            native_triangle(11)

    def test_signed_cylinders(self):
        for k in range(1,9):
            for signs in product((-1,1),repeat=k):
                seed,mod,carry=source_cylinder(signs)
                for n in (seed,seed+mod,seed+17*mod):
                    t=n
                    for e in signs:
                        t,f=signed_block(t)
                        self.assertEqual(e,f)
                    self.assertEqual(8**k*(t+6),9**k*(n+6)+carry)
        self.assertEqual(source_cylinder((-1,))[:2],(11,16))
        self.assertEqual(source_cylinder((1,))[:2],(9,16))
        self.assertEqual([odd_step(n)[1] for n in (9,7,11,17)],[2,1,1,2])
        # Pure or periodic signs lead to rational offset between -1 and 1.
        for k in range(1,11):
            for signs in product((-1,1),repeat=k):
                c=sum(e*9**(k-1-j)*8**j for j,e in enumerate(signs))
                m=Q(-c,9**k-8**k)
                self.assertLessEqual(abs(m),1)

    def test_crt_and_carry(self):
        clock=crt_clock()
        self.assertEqual(len(clock),60)
        self.assertEqual(set(clock),{x for x in range(77) if gcd(x,77)==1})
        self.assertEqual((pow(2,15,77),pow(3,15,77)),(43,34))
        self.assertEqual(43*34%77,76)
        for x,(e,f,t) in clock.items():
            self.assertEqual((leg(x,7),leg(x,11)),((-1)**f,(-1)**e))
            self.assertEqual(clock[(16*x)%77],(e,f,(t+1)%15))
        self.assertEqual({pow(16,t,77) for t in range(15)}, {x for x in clock if leg(x,7)==leg(x,11)==1})
        for n in range(1,32768,2):
            dst,a=odd_step(n)
            self.assertEqual(dst%77,((3*n+1)*pow(2,-a,77))%77)
            for p in P:
                self.assertEqual(vp(dst,p),vp(3*n+1,p))
                if gcd(n,p)==1:
                    u=(1+pow(3*n,-1,p))%p
                    self.assertEqual(leg(dst,p),leg(2,p)**a*leg(3,p)*leg(n,p)*leg(u,p))
        self.assertEqual([pole_port(d,p)[0] for d in (14,21,22) for p in P],[1,0,1,0,0,1])

    def test_row_non_cancellation(self):
        for k in range(4000):
            r=row(k)
            for p in P:
                ds=[8*k+j for j in COEFF if (8*k+j)%p==0]
                self.assertLessEqual(len(ds),1)
                if ds:
                    self.assertEqual(qval(r,p),-vp(ds[0],p))
        self.assertEqual((qval(row(2),7),qval(row(2),11)),(-1,-1))

    def test_alias_root_and_finite_aperture(self):
        self.assertEqual(1%77,155%77)
        self.assertNotEqual(odd_step(1)[0]%77,odd_step(155)[0]%77)
        for L in range(1,65):
            x=1+77*2**(2*L+1)
            for j in range(L):
                self.assertEqual(x%77,1)
                self.assertGreater(x,1)
                self.assertEqual(odd_step(x)[1],2)
                x=odd_step(x)[0]
            self.assertEqual(x%77,1)
            self.assertGreater(x,1)

def receipt():
    clock=crt_clock()
    return {
        "source_rows": {str(k):str(row(k)) for k in (0,1,2)},
        "orbit_9": [9,7,11,17,13,5,1],
        "triangle": {"n":7,"source_k":1,"destination_k":2,"denominators":[14,21,22],"gap":"1/462","weighted_gap":"1/118272"},
        "pole_ports": {str(d):{str(p):pole_port(d,p) for p in P} for d in (14,21,22)},
        "clock": {"unit_count":len(clock),"radix_order":15,"r2":43,"r3":34,"both":76,
                  "sector_sizes":{str((e,f)):sum((a,b)==(e,f) for a,b,t in clock.values()) for e,f in product(range(2),repeat=2)}},
        "scope":{"row_identity":1000,"chart_seed_grid":2048,"chart_200_bit_holdout":512,
                 "triangles":4096,"signed_words":510,"signed_replays":1530,"periodic_words":2046,
                 "modular_seed_grid":16384,"row_pole_grid":4000,"lag_alias_lengths":64}
    }

if __name__=="__main__":
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(Bridge)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps(receipt(),indent=2,sort_keys=True))
