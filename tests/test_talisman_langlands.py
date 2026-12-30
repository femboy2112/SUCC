import unittest
from itertools import combinations
from fractions import Fraction as F
from math import gcd,lcm
from collections import Counter
from observational_succ.talisman_langlands import *
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_congruence_exhaustion import translated_words, native_fiber, lock_entry, collision_counts
from observational_succ.talisman_origin_rigidity import choose_sparse_origin, flat_source, raw_word
from observational_succ.talisman_overlap import certified_bank

class LanglandsBridgeTests(unittest.TestCase):
    def test_character_coefficients_and_weighted_lanes(self):
        for n in range(1,513):self.assertEqual(coefficient(n),character_coefficient(n))
        for N in (1,4,11):
            for s in (-1,0,1,2,3):
                for t in (F(1),F(2,3)):
                    self.assertEqual(weighted_lanes(N,s,t),direct_lanes(N,s,t))
        # Distinguish the radix weight from the unweighted spectrum.
        self.assertNotEqual(sum(weighted_lanes(4,1,F(1))),sum(weighted_lanes(4,1,F(1,2))))

    def test_frobenius_labels(self):
        for p in range(3,150,2):
            if not prime(p):continue
            L=order16(p)
            # Independent cycle census and power-map image.
            self.assertEqual(L,len({pow(16,j,p) for j in range(p-1)}))
            for k in range(1,p):
                if (p-1)%k:continue
                self.assertEqual(splitting_label(p,k),16%p in {pow(a,k,p) for a in range(1,p)})
            for d in (1,2,3,7,19,L,L*p,2*L):
                self.assertEqual(prime_power_return(p,d)[2],vp(16**d-1,p))
                self.assertEqual(return_clock(p,d)[-1],d%L==0)
            for k,j in ((2,3),(4,6),(5,7)):
                self.assertEqual(splitting_label(p,lcm(k,j)) if lcm(k,j)%p else False,
                                 (p-1)%lcm(k,j)==0 and splitting_label(p,k) and splitting_label(p,j))
        with self.assertRaises(ValueError):splitting_label(7,7)
        with self.assertRaises(ValueError):splitting_label(7,14)

    def test_exact_prefix_charge_and_bound(self):
        W=[0,1,1,4,7,8,15,15]*4
        for delta in (F(0),F(1,2),[F(1),F(0),F(1,3),F(1,5)]):
            r=prefix_budget(W,8,16,F(1),delta)
            self.assertEqual(r['energy'],F(16,32*8)*sum(
                sum(v*v for v in Counter(W[i:i+8]).values()) for i in range(0,32,8)))
            self.assertEqual(1+sum(row[2] for row in r['rows']),r['energy'])
            self.assertLessEqual(r['energy'],r['bound'])
        U=prefix_budget(tuple(range(16))*2,16,16)
        self.assertEqual(U['energy'],1);self.assertEqual(U['bad_budget'],0)
        Z=prefix_budget([0]*32,16,16)
        self.assertEqual(Z['energy'],16);self.assertGreater(Z['bad_budget'],0)

    def test_sparse_code_rank_and_mutation(self):
        for d,t in ((4,4),(8,4),(17,4),(32,4),(20,3)):
            C=sparse_columns(d,t)
            for j in range(1,t+1):
                for sub in combinations(C,j):
                    a=0
                    for v in sub:a^=v
                    self.assertNotEqual(a,0)
        C=sparse_columns(32,4)
        self.assertEqual(len(C),32)
        self.assertLess(stage_parameters(32,4)[2],1<<32)
        self.assertTrue(any(moment_errors([coded_word(i,(1,1,2,4)) for i in range(8)],4,2)))
        with self.assertRaises(ValueError):sparse_columns(4,5)

    def test_debruijn_pairs_and_sliding_moments(self):
        for S in (1,2,3,5,17):
            self.assertEqual(Counter((pair_symbol(S,i),pair_symbol(S,i+1)) for i in range(S*S)),
                             Counter({(a,b):1 for a in range(S) for b in range(S)}))
        for d in (4,8):
            _,S,P=stage_parameters(d,4)
            W=tuple(stage_word(d,4,i) for i in range(P))
            self.assertEqual(moment_errors(W,d,4),(F(0),)*4)
            # Explicit q moments (not merely bit means).
            coeff=tuple(range(1,d+1));n=sum(v*v for v in coeff)
            q=[sum(a*(-1 if w>>j&1 else 1) for j,a in enumerate(coeff)) for w in W]
            self.assertEqual(F(sum(q),P),0)
            self.assertEqual(F(sum(v*v for v in q),P),n)
            self.assertEqual(F(sum(v**4 for v in q),P),3*n*n-2*sum(a**4 for a in coeff))

    def test_full_prefix_quotient_and_seam(self):
        for a in range(-21,35):
            w=raw_word(3,137,a,256)
            for j in range(9):
                for c in (w.quotient,w.quotient+1):
                    q,r,s,p,seam=coarsen_word(w,j,c)
                    self.assertEqual((q,r),divmod((1<<j)*a,137))
                    self.assertEqual(w.quotient,q*(256>>j)+s)
                    self.assertEqual(seam,c//(256>>j)-q)

    def test_one_chronological_charged_origin(self):
        src=ChargedOrigin(4,0x1234,4,True)
        for depth in (8,33,19,65,257):
            lo,hi=src.interval(depth)
            val=0
            for j in range(1,depth+1):val=16*val+src.digit(j)
            self.assertEqual(lo,F(val,16**depth))
            self.assertEqual(hi-lo,F(1,16**depth))
        for n in (31,63,127,255):
            w=src.word(n,256)
            self.assertEqual(w,16*src.digit(n+1)+src.digit(n+2))

    def test_anchored_lock_native_charge_and_flat_code(self):
        B,L,K=epoch(8);M=word_aperture(K);T=conductor_tower(780)
        D,E,S,P,Q=native_fiber(T,B,K,L,certified_bank(4*B))
        x,k,err,cap,lock=lock_entry(T,B,S,M)
        native=translated_words(T,B,M)
        for W in (native,lock):
            r=prefix_budget((w.residue for w in W),L,M)
            self.assertEqual(r['energy'],collision_counts(W,L,2)['charge'])
        self.assertEqual(prefix_budget([w.residue for w in lock],L,M)['energy'],M)
        seed=choose_sparse_origin(T,128)
        target=ChargedOrigin(seed.prefix_depth,seed.prefix,4)
        _,flat=flat_source(T,128,220,target)
        self.assertTrue(any(v.correction for v in flat))
        for v in flat:
            self.assertEqual(v.D,T[v.n].D)
            self.assertGreater(v.modified_force,0)
        self.assertNotEqual(flat[-1].scaled,T[220].scaled)

if __name__=="__main__":unittest.main()
