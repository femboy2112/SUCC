"""Exact tests of the BBP one-deck boundary and source-lifting controls."""
import importlib.util
import sys
import unittest
from pathlib import Path
from fractions import Fraction as Q

P=Path(__file__).resolve().parents[1]/"research/2026-12-21/principia_turris_radicalis/probe.py"
spec=importlib.util.spec_from_file_location("turris_radicalis_probe",P)
p=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=p
spec.loader.exec_module(p)

class TurrisTests(unittest.TestCase):
    def test_reflected_primitive_identity(self):
        for d in (7,13,19,32):
            for n in range(-4*d,4*d):
                x=Q(n,d)
                self.assertEqual(p.reflected_kernel(x),p.reflected_log_derivative(x))

    def test_origin_high_aperture_and_isometry(self):
        for k in (1,3,9,17,53,129,513,1024):
            self.assertEqual(p.f_residue(0,k),0)
        for k in (1,2,3,5,7,9):
            self.assertEqual({p.f_residue(n,k) for n in range(1<<k)},set(range(1<<k)))

    def test_bilateral_exact_history(self):
        U=p.signed_history(-73,89)
        self.assertEqual(U[-1],Q(-1,21))
        for n in U:
            self.assertEqual(p.r(n),p.reduced(n))
            self.assertEqual(p.residue(U[n],127),p.f_residue(n,127))
            if n<0:
                self.assertLess(U[n],0)
            if n>0:
                self.assertGreater(U[n]-U[n-1],1)
        self.assertLess(abs(U[-73]),Q(1,16))

    def test_character_fills(self):
        for h in (1,-1,2,-3,15,16,256,-4096,16**10*7):
            for j in range(11):
                q=Q(h,16**j)
                self.assertEqual(p.evaluate_filling(q),{q:1})
        for q in (Q(0),Q(1,3),Q(16,5)):
            with self.assertRaises(ValueError):
                p.character_fill(q)

    def test_simple_lift(self):
        for n in range(-97,97):
            z=p.f_residue(n,4)
            self.assertEqual(z,(2*(n%2)-n)%16)
            k=n+1 if n%2==0 else n-3
            self.assertEqual((p.f_residue(k,4)-z)%16,1)
            self.assertEqual(k+1 if k%2==0 else k-3,n-2)

    def test_exact_candidate_lift_and_negative_control(self):
        rows=p.lift_receipt(256,(4,5,7,8))
        for row in rows:
            self.assertEqual(row["local_increment"],256)
            self.assertLess(row["deck_error_at_most_1_4"],256)
        for k in (4,6,8):
            P=p.clock_permutation(k,512)
            self.assertEqual(set(P),set(range(512)))
        with self.assertRaises(ValueError):
            p.clock_permutation(4,17)

    def test_counterfeit_with_fresh_prefix_and_bank(self):
        result=p.counterfeit(13,44,(2,3,13,17,19))
        self.assertTrue(result["exact_prefix"])
        self.assertTrue(result["all_forcing_positive_decreasing"])
        self.assertTrue(result["last_real_phase_within_1_16"])
        self.assertEqual(result["local_state_checks"],155)
        self.assertEqual(result["changed_later_forcing_steps"],31)
        self.assertEqual(Q(result["dyadic_alpha"]).denominator.bit_count(),1)

    def test_expansivity_finite_guard(self):
        # Only an exact finite check of the algebra: if successive signed
        # differences lie in the radius, they must be related by scaling.
        for j in range(-10,11):
            d=Q(j,3000)
            nxt=p.circle_distance(16*d,1)
            self.assertEqual(nxt,abs(16*d))

if __name__=="__main__":
    unittest.main()
