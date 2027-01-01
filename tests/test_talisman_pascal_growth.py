from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import unittest
from observational_succ.talisman_pascal_growth import (
    radix_polynomial,integer_zero_cut,root_trace,cyclo_eval,parity_mark,
    seed_for_bits,parity_replay,integer_parity_cohort,growth,ladder,pair_lags,
    native_pair,return_profile,native_ladder,completed_bands,
)
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_existential import origin_ledger


class PascalGrowthTests(unittest.TestCase):
    def test_integer_dirac_radix_factorization_and_zero(self):
        self.assertEqual(radix_polynomial((3,2,5)),(1,)*30)
        for M in (2,4,8,16,32):
            J,W,zeros,weighted=integer_zero_cut(M)
            self.assertEqual(len(zeros),M-1)
            self.assertTrue(all(not any(r) for r in zeros))
            self.assertTrue(all(any(r) for r in weighted))
            self.assertEqual(cyclo_eval(J,0,M)[0],M)

    def test_exact_cyclotomic_trace(self):
        rng=Random(9532)
        for m in (2,4,8,16,32):
            for _ in range(10):
                c=tuple(rng.randrange(-10,20) for _ in range(m))
                trace,rows=root_trace(c,m)
                self.assertEqual(trace,sum((x-y)**2 for i,x in enumerate(c) for y in c[i+1:]))
                self.assertEqual(len(rows),m-1)

    def test_pcp_seams_and_integer_bijection(self):
        for A in range(1,9):
            seen=set()
            for bits in product((0,1),repeat=A):
                n,mark=seed_for_bits(bits);seen.add(n)
                for cut in (0,A//2,A):
                    self.assertEqual(parity_mark(bits[:cut]).then(parity_mark(bits[cut:])),mark)
                self.assertEqual(parity_replay(n,A)[0],bits)
                self.assertEqual(parity_replay(n+2**A,A)[0],bits)
            self.assertEqual(seen,set(range(2**A)))
            rank,journal,period=integer_parity_cohort(-31,2**A,A)
            self.assertEqual(rank,tuple(comb(A,k) for k in range(A+1)))
            self.assertEqual(sum(c*c for c in rank),comb(2*A,A))
        self.assertNotEqual(parity_mark((0,1)),parity_mark((1,0)))

    def test_incomplete_cohort_retains_remainder(self):
        rank,journal,period=integer_parity_cohort(13,37,4)
        self.assertEqual(period,(2,5))
        self.assertEqual(len(journal),37)
        self.assertEqual(sum(rank[k]-2*comb(4,k) for k in range(5)),5)

    def test_distinct_growth_metrics(self):
        p=growth((0,)*16,range(16))
        self.assertEqual((p.mass_excess,p.square_excess,p.collision_factor),(0,0,1))
        q=growth((0,)*16,(7,)*16)
        self.assertEqual((q.mass_excess,q.square_excess,q.collision_factor),(15,15,16))
        # Large deterministic fiber and balanced small one separate mass and squared weights.
        W=(0,)*64+(1,)*16;Y=(3,)*64+tuple(range(16))
        r=growth(W,Y)
        self.assertEqual(r.mass_excess,12)
        self.assertGreater(r.square_excess,r.mass_excess)

    def test_exact_pair_lag_decomposition(self):
        rng=Random(412)
        for m in (2,4,16):
            for N in (1,9,39):
                W=tuple(rng.randrange(4) for _ in range(N))
                Y=tuple(rng.randrange(m) for _ in W)
                g=growth(W,Y,m=m)
                l=pair_lags(W,Y,tuple(range(1,min(5,N))),m=m)
                self.assertEqual(l.mass_excess,g.mass_excess)
                self.assertEqual(l.diagonal,g.diagonal)
                self.assertEqual(l.diagonal+l.exception_value+l.remaining,g.mass_excess)
                self.assertLessEqual(abs(l.exception_value),l.exception_bound)

    def test_root_order_band_vs_prefix(self):
        # Nonperiodic overlapping tape.
        digits=(1,3,2,7,4,1,1,0,9,2,5,7,1,6)
        d=3;words=tuple(256*a+16*b+c for a,b,c in zip(digits,digits[1:],digits[2:]))
        b=completed_bands(words,d);g=ladder(words,d)
        self.assertEqual(b[-1].fine_energy,16**d*g[-1].child_collision)
        self.assertEqual(sum(x.new_band+x.boundary for x in b),b[-1].fine_energy-1)
        invalid=(words[0],words[1]^16)+words[2:]
        with self.assertRaises(ValueError):completed_bands(invalid,d)

    def test_native_literal_and_wrong_entry(self):
        o=Overlap.replay(certified_bank(1024));d=2
        actual=source_states(o);lock=literal_force_lock(o,16**d,128)
        seam,_=seam_control(o)
        for vals in (actual,lock.scaled,seam):
            H,done,T,raw,completed=native_ladder(o,d,vals)
            self.assertEqual(len(T),o.N)
            B=completed_bands(done.completed,d)
            self.assertEqual(B[-1].fine_energy,16**d*completed[-1].child_collision)
            for h in (1,3):
                pair=native_pair(o,o.start,h,vals)
                self.assertEqual(pair[4],vals[h]-vals[0])
                self.assertEqual(tuple((p,order,r==0) for p,order,x,y,r in pair[9]),return_profile(o,h))
            W=H.words[1];Y=tuple(b-16*a for a,b in zip(W,H.words[2]))
            l=pair_lags(W,Y,(1,2,3))
            self.assertEqual(l.mass_excess,raw[1].mass_excess)
            impulse=origin_ledger(o,vals)[1]
            self.assertEqual(bool(impulse[0]),vals!=actual)
            self.assertFalse(any(impulse[1:]))


if __name__=="__main__":unittest.main()
