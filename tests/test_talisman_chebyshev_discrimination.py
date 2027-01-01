import unittest
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_chebyshev_discrimination import (
    sheet_step, lag_sheets, harmonic_rank, two_step_seam, native_fold,
    half_distance, cosine_equal, wrong_seed_prefix, inverse_fibre,
)
from observational_succ.duck_bbp import lifted_orbit

class ChebyshevDiscrimination(unittest.TestCase):
    def test_mirror_sheet_exact_full_cells(self):
        turns=tuple({F(i,q) for q in range(1,13) for i in range(q)})
        for b in (2,3,16):
            for x,t in product(turns,repeat=2):
                a=sheet_step(x,t,b)
                self.assertEqual(a["split"],not cosine_equal(a["left"],a["right"]))
                self.assertEqual(a["split"],bool(half_distance(t)*half_distance(b*x)))
                self.assertLessEqual(a["gap_lower"],a["gap_upper"])
                if a["coalesced"]:self.assertEqual(a["left_phase"],a["right_phase"])
        self.assertTrue(sheet_step(F(1,7),F(1,9))["split"])
        self.assertFalse(sheet_step(F(1,32),F(1,9))["split"])
        self.assertFalse(sheet_step(F(1,7),F(1,2))["split"])

    def test_delayed_visible_and_absorbed_pairs(self):
        a=lag_sheets(F(1,7),(0,0,F(1,9)))
        self.assertEqual([r["split"] for r in a],[False,False,True])
        b=lag_sheets(F(1,32),(F(1,9),F(2,7),F(1,4)))
        self.assertTrue(all(r["coalesced"] and not r["split"] for r in b))
        # A late cumulative twist may cancel even if both individual twists are nontrivial.
        c=lag_sheets(F(1,7),(F(1,5),F(-16,5)))
        self.assertEqual([r["split"] for r in c],[True,False])

    def test_inverse_discriminative_growth(self):
        for k in (1,2,3):
            b=16**k
            for beta in (F(0),F(1,2),F(1,7)):
                r=inverse_fibre(beta,F(2,9),b)
                self.assertEqual(r["count"],b*(1 if beta in (0,F(1,2)) else 2))
                self.assertEqual(r["extra_bits"],4*k+(beta==F(1,7)))

    def test_exact_virtual_rank(self):
        for q in range(1,40):
            for p in range(q):
                r=harmonic_rank(F(p,q),100)
                self.assertEqual(r["rank"],sum(half_distance(h*F(p,q))!=0 for h in range(1,101)))
        self.assertEqual(harmonic_rank(F(1,4),100)["rank"],50)
        self.assertEqual(harmonic_rank(F(1,2),100)["rank"],0)

    def test_two_step_seam(self):
        a=two_step_seam(F(1,7),F(1,9))
        self.assertTrue(a["nonzero"])
        self.assertEqual(dict(a["signed_laurent"]),
                         {(-1,-1):F(1,4),(-1,1):F(-1,4),(1,-1):F(-1,4),(1,1):F(1,4)})
        # The first quarter-turn is erased by a radix-16 multiplication;
        # a nonreal twist alone does not guarantee every harmonic seam.
        self.assertFalse(two_step_seam(F(1,4),F(1,9))["nonzero"])
        self.assertTrue(two_step_seam(F(1,4),F(1,4),b=3)["nonzero"])

    def test_wrong_seed_identical_twists(self):
        for N in (8,16,64):
            w=wrong_seed_prefix(N)
            actual=native_fold(N,4)
            self.assertNotEqual(w["initial"],0)
            self.assertEqual(w["rows"][-1]["state"],0)
            for row in w["rows"][1:]:
                a=actual[row["clock"]-1]
                self.assertEqual(a["sheet"]["twist"],row["forcing"])
                self.assertEqual(harmonic_rank(row["forcing"],4),a["rank"])
                self.assertLessEqual(abs(row["state"]),F(47,225*(row["clock"]+1)**2))

    def test_literal_bbp_and_rank_strength_firewall(self):
        rows=native_fold(64,64)
        self.assertEqual(rows[-1]["state_after"],lifted_orbit(64))
        self.assertTrue(rows[0]["sheet"]["coalesced"])
        self.assertFalse(rows[0]["sheet"]["split"])
        for row in rows[1:]:
            self.assertEqual(row["sheet"]["split"],row["state_before"].denominator!=1)
        # At late n every low harmonic can be nonzero, despite vanishing
        # analytic strength as n grows. Exact rational upper bound on turns.
        for r in rows[15:]:
            if 2*64*r["sheet"]["twist"]<1:
                self.assertEqual(r["rank"]["rank"],64)

if __name__=="__main__": unittest.main()
