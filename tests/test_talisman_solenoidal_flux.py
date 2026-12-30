import unittest
from fractions import Fraction as F
from math import gcd
from random import Random
from observational_succ.talisman_solenoidal_flux import (
    eisenstein_label,representative,lift_children,scalar_transport,character_descends,
    mixed_label,occupancy_cap,primary_complement,filtration,decompose,bilinear,sq,
    shell_bound,root_upper,native_flux,partition,project,ternary_fourier,e_norm,rotate,affine_leakage,weighted_affine)
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power

def direct_beta_divide(a,b):
    # (1-omega)(x+y omega)=(x+y)+(-x+2y)omega.
    if (a+b)%3:return None
    return ((2*a-b)//3,(a+b)//3)

def divisible(p,m):
    for _ in range(m):
        q=direct_beta_divide(*p)
        if q is None:return False
        p=q
    return True

class SolenoidalFlux(unittest.TestCase):
    def test_ternary_exact(self):
        self.assertEqual(ternary_fourier(((1,0),(0,1),(-1,-1))),((0,0),(1,0),(0,0)))
        self.assertEqual(ternary_fourier(((1,0),)*3),((1,0),(0,0),(0,0)))
        rng=Random(831)
        for _ in range(70):
            v=tuple(tuple(F(rng.randrange(-8,9),rng.randrange(1,8)) for _ in range(2)) for j in range(3))
            self.assertEqual(sum(map(e_norm,ternary_fourier(v))),sum(map(e_norm,v))/3)
    def test_weighted_affine(self):
        # Unit signs: mean zero but an order-one affine slope, no source claim.
        N=40
        w=((F(1),F(0)),)*(N//2)+((F(-1),F(0)),)*(N//2)
        r=weighted_affine(w,F(0),100000,0,1,N,(tuple(range(N)),))
        self.assertEqual(r["mean"],(0,0))
        self.assertGreater(r["slope"][0],F(3,4))
        self.assertLess(r["upper"],F(1,10000))
        # Exact large-scale schedule; no floating power approximation.
        for B in (2**20,2**40,2**80):
            L=integer_power(B,9,20); t=power_age(B,41,20);K=integer_power(B,2,5)
            d1,d2=affine_leakage(B,t,K,L)
            self.assertLessEqual(K*d2,1)
            self.assertLessEqual(d1*integer_power(B,1,5),1)
    def test_twist_trace_independent_ternary(self):
        values=((1,0),(0,1),(-1,-1))
        P=((0,0),(1,0),(2,0));cells=filtration(P,3,1,1)
        for labels in ((0,1,2),(0,0,2)):
            totals=None
            for s in range(3):
                w=tuple(rotate(x,s*b) for x,b in zip(values,labels))
                rows=decompose(w,cells,3,0)
                energies=tuple(sum(e_norm(p) for p in r[0])/3 for r in rows)
                if totals is None:totals=list(energies)
                else:totals=[a+b for a,b in zip(totals,energies)]
            avg=tuple(a/3 for a in totals)
            ranks=tuple(r[2] for r in rows)
            if len(set(labels))==3:self.assertEqual(avg,tuple(F(r,3) for r in ranks))
            else:self.assertTrue(all(a<=min(1,F(2*r,3)) for a,r in zip(avg,ranks)))
            self.assertEqual(sum(avg),1)
    def test_cosets(self):
        rng=Random(29)
        for m in range(8):
            for _ in range(200):
                p=tuple(rng.randrange(-90,91) for _ in range(2))
                q=tuple(rng.randrange(-90,91) for _ in range(2))
                a,b=eisenstein_label(p,m),eisenstein_label(q,m)
                self.assertEqual(a==b,divisible((p[0]-q[0],p[1]-q[1]),m))
                self.assertEqual(a,eisenstein_label(representative(a,m),m))
                self.assertIn(eisenstein_label(p,m+1),lift_children(a,m))
    def test_affine_and_scalar_gauge(self):
        for m in range(7):
            for a in range(-7,8):
                p=(a,2*a-3);q=eisenstein_label(p,m)
                self.assertEqual(scalar_transport(q,m,16,(3,-4)),eisenstein_label((16*p[0]+3,16*p[1]-4),m))
                # Multiplying by 3 shifts beta-depth exactly two.
                self.assertEqual(eisenstein_label(p,m)==eisenstein_label((4,5),m),
                    eisenstein_label(tuple(3*x for x in p),m+2)==eisenstein_label((12,15),m+2))
    def test_character_descent(self):
        for D in (9,15,45,105,224):
            for h in (1,3,16,35,144):
                for m in range(7):
                    for d in (1,5,7,35):
                        q=3**(m//2)
                        generators=((q,0),(0,q)) if not m%2 else ((q,-q),(q,2*q))
                        want=all(h*d*(a+b)%D==0 for a,b in generators)
                        self.assertEqual(want,character_descends(D,h,m,d))
        self.assertEqual(eisenstein_label((0,0),7),eisenstein_label((81,0),7))
        self.assertNotEqual(81%5,0)
    def test_occupancy(self):
        for v in range(4):
            for m in range(6):
                q=3**((m+1)//2)
                labels={eisenstein_label((a*3**v,b),m) for a in range(q) for b in range(q)}
                self.assertEqual(len(labels),occupancy_cap(m,v))
    def test_exact_polynomial_shells(self):
        rng=Random(41)
        for N in (7,13,27):
            P=tuple((rng.randrange(50),rng.randrange(50)) for _ in range(N))
            cells=filtration(P,8,3,5)
            w=tuple((F(rng.randrange(-7,8),5),F(rng.randrange(-7,8),9)) for _ in P)
            z=tuple((F(rng.randrange(-7,8),4),F(rng.randrange(-7,8),3)) for _ in P)
            W=decompose(w,cells,8);Z=decompose(z,cells,8)
            for i,x in enumerate(W):
                for j,y in enumerate(Z):
                    if i!=j:self.assertEqual(bilinear(x[0],y[0]),(0,0))
            self.assertEqual(tuple(sum(bilinear(x[0],y[0])[c] for x,y in zip(W,Z)) for c in (0,1)),bilinear(w,z))
    def test_hidden_product_and_weighted_occupancy(self):
        p=((0,0),(1,0),(1,0),(1,0))
        cells=filtration(p,4,1,1)
        w=((F(1),F(0)),)+((F(-1),F(0)),)*3
        W=decompose(w,cells,4,0)
        self.assertEqual(W[0][1],F(1,4));self.assertEqual(W[1][1],F(3,4))
        self.assertEqual(bilinear(w,w),(1,0))
        self.assertNotEqual(F(1,4),F(1,9)) # equal-sheet mean is not occupied mean
    def test_nonconsecutive_polynomial(self):
        cells=((0,3,6),(1,2,4,5));x=tuple((F(j*j),F(j)) for j in range(7))
        p,r,marks=project(x,cells,2,7)
        self.assertEqual(x,p);self.assertEqual(r,6)
        with self.assertRaises(ValueError):project(x,((0,1),),2,7)
    def test_rounding(self):
        for x in (F(0),F(2),F(5,13),F(1009,6001)):
            r=root_upper(x);self.assertGreaterEqual(r*r,x)
    def test_native(self):
        o=Overlap.replay(certified_bank(512));B=o.start;N=min(27,B);t=power_age(B,41,20)
        L=integer_power(B,9,20)
        tape=source_states(o)
        deck=primary_complement(o,tape)
        self.assertEqual(sum(deck.pairs[0]),tape[0])
        self.assertEqual(deck.origin[1][0],0)
        self.assertFalse(character_descends(deck.D,1,100))
        self.assertTrue(character_descends(deck.D,1,2*deck.v,deck.d))
        val=native_flux(o,B,N,t,2,L,scaled=tape)
        self.assertEqual(sum(val["rank_increments"]),N)
        self.assertEqual(val["modes"][0]["origin_bands"][-1],(0,0))
        for a in val["modes"]:self.assertLessEqual(a["upper"],a["coarse_upper"])
        corrupt=list(tape);corrupt[2]+=o.Q
        with self.assertRaises(ValueError):primary_complement(o,corrupt)
    def test_native_wrong_entry(self):
        o=Overlap.replay(certified_bank(768));B=o.start;N=min(30,B);t=power_age(B,41,20)
        lock=literal_force_lock(o,16,N-1+t)
        a=native_flux(o,B,N,t,2,integer_power(B,9,20),scaled=lock.scaled)
        self.assertNotEqual(a["deck"].origin[1][0],0)
        self.assertGreater(a["actual"][0],F(18,10))
        self.assertTrue(all(r["origin_bands"][-1]==(0,0) for r in a["modes"]))

if __name__=="__main__":unittest.main()
