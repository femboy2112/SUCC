"""Exact source, shadow, finite-grid and mutation controls."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import unittest

from observational_succ.duck_bbp import tail_interval, lifted_orbit
from observational_succ.talisman_overlap import Overlap, certified_bank, charge
from observational_succ.talisman_extension import (
    corrected_word, cylinder_count, floor, historical_conductor, hot_grid_bound,
    disjoint_extension_bound,
    literal_force_lock, shifted_cells, transport_support,
)


class ExtensionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = Overlap.replay(certified_bank(1024))

    def test_nested_future_and_transport(self):
        o = self.o
        for n in range(o.start, o.start+15):
            u = F(o.scaled[n], o.D)
            lo, hi = tail_interval(n, 5)
            v, w = tail_interval(n+1, 4)
            u1 = F(o.scaled[n+1], o.D)
            self.assertEqual(16*(u+lo), u1+v)
            self.assertEqual(16*(u+hi), u1+w)
            lo2, hi2 = tail_interval(n, 6)
            self.assertTrue(lo < lo2 < hi2 <= hi)
            code = corrected_word(o, n, 5, 8)
            self.assertIsNotNone(code)
            self.assertEqual(code % 16**4, corrected_word(o, n+1, 4, 8))
            a = floor(u+lo)
            b = floor(u1+v)
            digit = b-16*a
            self.assertEqual(code//16**4, digit)
            self.assertEqual(u, lifted_orbit(n))

    def test_grid_count_matches_direct_grid_including_seams(self):
        for L, off in product(range(1, 20), (F(0), F(1, 7), F(-3, 5))):
            grid = [(off+F(i,L))%1 for i in range(L)]
            for j,k in product(range(9),repeat=2):
                if j > k:
                    continue
                lo,hi=F(j,8),F(k,8)
                c=cylinder_count(L,off,lo,hi)
                self.assertEqual(c,sum(lo <= t < hi for t in grid))
                width=L*(hi-lo)
                self.assertTrue(abs(c-width)<1 or c==width)

    def test_literal_force_lock_retains_historical_alphabet_and_all_carry(self):
        o=self.o; M=256; h=1024//8
        r=literal_force_lock(o,M,h)
        self.assertEqual(r.D_entry,historical_conductor(o,o.start))
        self.assertEqual(r.L_entry,r.D_entry//o.Q)
        self.assertEqual(gcd(r.L_entry,o.Q),1)
        self.assertNotEqual(r.delta,0)
        self.assertEqual((r.delta*r.L_entry).denominator,1)
        self.assertEqual(floor(F(r.scaled[0],o.D)),o.row(o.start).winding)
        for i,v in enumerate(r.scaled):
            n=o.start+i
            self.assertEqual(v%o.Q,o.scaled[n]%o.Q)
            self.assertEqual(F(v-o.scaled[n],o.D),16**i*r.delta)
            self.assertEqual((F(v,o.D)*historical_conductor(o,n)).denominator,1)
            if i<=h:
                self.assertEqual(M*(v%o.D)//o.D,M-1)
                self.assertTrue(0<1-F(v%o.D,o.D)<r.bound)
            if i:
                self.assertEqual(v,16*r.scaled[i-1]+o.D*o.force(n))
                z,b=divmod(r.scaled[i-1],o.Q)
                z1,b1=divmod(v,o.Q)
                self.assertEqual(b1,16*b-o.Q*o.overflow(n-1))
                self.assertEqual(z1,16*z+o.complement_force(n-1)+o.overflow(n-1))
        c=charge(o,M,scaled=r.scaled)
        self.assertGreaterEqual(sum(j==M-1 for j in c.bins),h+1)
        self.assertNotEqual(o.scaled[o.start],r.scaled[0])
        # Tampering with one unit of complement breaks exact literal force
        # even though it preserves the observed prime bank residue.
        mutated=list(r.scaled);mutated[1]+=o.Q
        self.assertEqual(mutated[1]%o.Q,r.scaled[1]%o.Q)
        self.assertNotEqual(mutated[1],16*mutated[0]+o.D*o.force(o.start+1))

    def test_rational_shift_support_and_mutation(self):
        o=self.o; M=16
        before=shifted_cells(o,M,F(0))
        for delta in (F(1,7),F(-3,13),F(1,16),F(0)):
            after=shifted_cells(o,M,delta)
            shifts=tuple((16**i*delta)%1 for i in range(o.N))
            self.assertEqual(after,tuple(floor(M*(F(o.scaled[n],o.D)+shifts[i]))%M
                        for i,n in enumerate(range(o.start,o.end+1))))
            f,g=transport_support(before,after,M,shifts)
            self.assertLessEqual(max(f,g),2*len(set(shifts)))
            corrupt=list(after); corrupt[-1]=(before[-1]+floor(M*shifts[-1])+4)%M
            with self.assertRaises(ValueError):
                transport_support(before,tuple(corrupt),M,shifts)

    def test_hot_grid_bound_against_direct_count(self):
        for L,M,q in ((7,2,3),(37,4,2),(257,4,3),(1031,16,2)):
            for offset in (F(0),F(1,19),F(-3,7)):
                for K in (0,1,M//2,M):
                    J=set(range(K))
                    counts=[]
                    for i in range(L):
                        x=(offset+F(i,L))%1
                        visits=0
                        for _ in range(q):
                            digit=floor(M*x)
                            visits+=digit in J
                            x=M*x-digit
                        counts.append(visits)
                    for t in range(q+1):
                        self.assertLessEqual(sum(v>=t for v in counts),
                                             hot_grid_bound(L,M,q,K,t))
        self.assertEqual(hot_grid_bound(16**4,16,4,1,4),1)
        self.assertEqual(hot_grid_bound(16**4,16,4,0,1),0)

    def test_disjoint_marks_one_grid_and_overlap_guard(self):
        for L in (17,257,4099):
            offset=F(1,19)
            marks=((0,1,2),(2,1,3))
            actual=0
            for i in range(L):
                x=(offset+F(i,L))%1
                actual+=floor(16*x)<2 and floor(16**3*x)%16<3
            self.assertLessEqual(actual,disjoint_extension_bound(L,marks))
        self.assertEqual(disjoint_extension_bound(16**3,marks),2*16*3)
        with self.assertRaises(ValueError):
            disjoint_extension_bound(257,((0,2,1),(1,1,1)))

    def test_domain_and_ambiguous_interval(self):
        o=self.o
        with self.assertRaises(ValueError):
            literal_force_lock(o,16**o.D.bit_length(),1)
        self.assertIsNone(corrected_word(o,o.start,20,0))
        self.assertEqual(corrected_word(o,o.start,0,2),0)


if __name__=="__main__":
    unittest.main()
