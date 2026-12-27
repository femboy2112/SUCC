"""Exact and interval controls for coupled cyclotomic observation."""
import unittest
import json
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from math import gcd,lcm
from collections import Counter

P0=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_holonomiae_arithmeticae/probe.py"
SPEC=spec_from_file_location("holonomia",P0)
P=module_from_spec(SPEC);SPEC.loader.exec_module(P)

class Holonomy(unittest.TestCase):
    def test_crt_shared_base_not_free_product(self):
        for x in (F(-193,77),F(127,13),F(71,2)):
            g=x%1; w=P.CV.floor(x)
            self.assertEqual(P.fuse(g,[(16,w%16),(27,w%27),(25,w%25)]),P.cover(x,16*27*25))
            self.assertEqual(P.cover(x,8)*8%1,g)
        self.assertNotEqual(P.cover(F(2,7),3),P.cover(F(2,7),9))

    def test_finite_fold_kernel(self):
        for q in (1,2,4,8,16,27,32,48,81,125,144):
            for w in (-5,0,1,77):
                hits=[z for z in range(q) if 16*z%q==16*w%q]
                self.assertEqual(len(hits),gcd(16,q))
                self.assertIn(w%q,hits)
        # q=3 deck map is bijective but base circle multiplication has 16 roots.
        self.assertEqual(len({16*F(k,16)%1 for k in range(16)}),1)

    def test_native_cover_and_birth_amplification_holdout(self):
        r=P.native_cover_window(1,495,12,(2,3,9,16,64,125))
        self.assertTrue(any(e["e"]==0 for e in r["edge_marks"]))
        self.assertTrue(r["birth_amplification"])
        self.assertTrue(all(v["p_exponent"]==v["a"]+1 for v in r["birth_amplification"]))

    def test_sparse_common_frame(self):
        r=P.common_frame(3,120,30)
        self.assertGreaterEqual(r["order"],30)
        self.assertEqual(len(set(r["addresses"])),30)
        self.assertTrue(r["conditional_fibre_offdiag_zero"])
        self.assertTrue(r["primitive_unit_offdiag_zero"])

    def test_joint_cover_each_local_factor_aliases(self):
        r=P.common_frame(1,64,24,True)
        qs=[p for p,_ in r["chosen"]]
        self.assertGreater(len(qs),1)
        self.assertEqual(len(set(r["addresses"])),24)
        for p in qs:self.assertLess(len({a%p for a in r["addresses"]}),24)

    def test_projective_non_diagonal_prefix(self):
        xs=[P.crt([0,1],[2**a,3**a]) for a in range(1,10)]
        self.assertTrue(all(xs[i+1]%6**(i+1)==xs[i] for i in range(8)))
        self.assertTrue(all(x%2**(i+1)==0 and x%3**(i+1)==1 for i,x in enumerate(xs)))

    def test_all_sector_uniform_formula(self):
        for m,q in ((1,7),(4,6),(7,5),(9,9)):
            r=F(15,16); x=[F(j,m) for j in range(m)]
            for a,(lo,hi) in enumerate(P.sector(x,r,q)):
                want=P.uniform_sector(m,q,a,r)
                self.assertLessEqual(lo,want);self.assertGreaterEqual(hi,want)

    def test_general_crt_refinement_and_push(self):
        for q in (3,4,5,8,9,12):
            v=[(F(a),F(a)) for a in range(q)]
            w=P.push(v)
            self.assertEqual(P.sum_intervals(v),P.sum_intervals(w))
            if q%2:self.assertEqual(sorted(w),sorted(v))
            else:self.assertTrue(all(w[a]==(0,0) for a in range(q) if a%gcd(16,q)))

    def test_native_signed_sector_transport_holdout(self):
        r=P.sect_transport(3,171,7,5,F(19,20))
        self.assertLessEqual(F(r["l1_transport_error_upper"]),F(r["proved_bound_lower"]))

    def test_periodic_primitive_sector_counterexample(self):
        x=[F(i,15) for i in range(15)]
        self.assertEqual(Counter(16*v%1 for v in x),Counter(x))
        for h in (3,5,15):
            v=P.sector(x,F(15,16),h)
            for a in range(1,h):self.assertLessEqual(v[a][0],0)
        self.assertEqual({(15*v)%1 for v in x},{0})

    def test_cyclotomic_conductor_and_mobius_selector(self):
        def mobius(n):
            sign=1
            for p in range(2,n+1):
                if n%p==0:
                    n//=p;sign=-sign
                    if n%p==0:return 0
            return sign
        for q in (1,4,9,12,15,27,60):
            div=[d for d in range(1,q+1) if q%d==0]
            counts=Counter(q//gcd(a,q) for a in range(q))
            for d in div:
                self.assertEqual(counts[d],sum(gcd(a,d)==1 for a in range(d)))
            for h in range(-2*q,2*q+1):
                self.assertEqual(sum(mobius(d) for d in div if h%d==0),int(gcd(h,q)==1))

    def test_primitive_bank_counting_gate(self):
        primes=[3,5,7,11,13,17,19,23]
        H=1000
        # Every h<=H has fewer than 7 of these distinct prime divisors
        # since 3^7>1000; exact positive weights, no Fourier assumption.
        budget=6
        w={h:F((h%13)+1,17) for h in range(1,H+1) if h%16}
        total=sum(w.values())
        avg=sum(sum(v for h,v in w.items() if h%p) for p in primes)/len(primes)
        self.assertGreaterEqual(avg,F(len(primes)-budget,len(primes))*total)

    def test_wrong_seed_same_frame(self):
        r=P.controls()
        self.assertTrue(r["wrong_seed_fibre"]["same_frame_orthogonality"])
        self.assertTrue(r["same_force_wrong_seed"]["zero_winding"])
        self.assertEqual(len(r["non_diagonal_compatible_deck_prefix"]),8)
        json.dumps(r)

if __name__=="__main__":unittest.main()
