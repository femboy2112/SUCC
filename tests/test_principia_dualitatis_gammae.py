"""Regression and hostile controls for native finite-analytic Gamma transport."""
import unittest
from fractions import Fraction as F
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from collections import Counter

P0=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_dualitatis_gammae/probe.py"
SPEC=spec_from_file_location("dualitatis",P0)
P=module_from_spec(SPEC)
SPEC.loader.exec_module(P)

class AnalyticTransport(unittest.TestCase):
    def test_order_group_signed_word(self):
        x=list(map(F,[7,-3,0,2,0,-11,5]))
        for s,u in [(F(2,3),F(-5,7)),(-4,8),(0,1),(F(-1,2),F(3,2))]:
            self.assertEqual(P.order_vec(P.order_vec(x,s),u),P.order_vec(x,s+u))
            self.assertEqual(P.order_vec(P.order_vec(x,s),-s),x)
        self.assertEqual(P.order_vec(x,0),x)

    def test_negative_tower_and_mutation_nullspace(self):
        x=[F(2,3),F(-3,7),F(4,11),F(0),F(9)]
        values=[P.chart(x,-n) for n in range(len(x))]
        self.assertEqual(P.negative_decode(values),P.coefficient_word(x))
        mutant=x[:]; mutant[0]+=1
        self.assertEqual([P.chart(mutant,-n) for n in range(4)],values[:4])
        self.assertNotEqual(P.chart(mutant,-4),values[4])
        self.assertNotEqual(P.chart(mutant,1),P.chart(x,1))

    def test_endpoint_only_alias(self):
        # Same original order value, distinct two-event words.
        self.assertEqual(P.chart([F(1),F(0)],1),P.chart([F(0),F(16)],1))
        self.assertNotEqual(P.chart([F(1),F(0)],0),P.chart([F(0),F(16)],0))

    def test_cut_weights_and_deck_holdout(self):
        r=P.native_window(3,171,12)
        self.assertTrue(r["birth_packets"])
        self.assertTrue(r["old_packets"])
        self.assertEqual(len(r["negative_values"]),12)
        for p in r["birth_packets"]:
            self.assertEqual(Counter(p["jet"]),Counter(range(p["p"])))

    def test_plateau_native_holdout(self):
        r=P.native_window(1,495,12)
        self.assertTrue(any(e["e"]==0 for e in r["edge_marks"]))
        self.assertTrue(r["birth_packets"])
        self.assertTrue(r["old_packets"])

    def test_first_birth_selected_sign_and_jet(self):
        n=P.AP.Native(2,100)
        q=P.first_birth_packets(n,79,17)
        self.assertTrue(q)
        for v in q:
            self.assertEqual(v["selected_order_one_primary"],(-15*v["beta"])%v["p"])
            self.assertNotEqual(v["slope"],0)
            self.assertEqual(set(v["jet"]),set(range(v["p"])))

    def test_exact_forcing_wrong_seed_with_plateau(self):
        r=P.exact_force_lock(1,495,12,137)
        self.assertTrue(r["zero_winding"])
        self.assertTrue(r["old_odd_primaries_preserved"])
        self.assertTrue(r["all_order_coefficients_equal"])
        self.assertIn("0",r["shared_forces"])

    def test_wrong_seed_does_not_claim_early_residual(self):
        with self.assertRaises(AssertionError):
            P.exact_force_lock(1,29,13,80)

    def test_analytic_order_aperture_holdout(self):
        r=P.aperture(4,180,30,3,[F(-7,3),0,1,F(5,2)])
        self.assertLessEqual(r["winding_collisions"],r["deformed_near_collisions"])
        self.assertLessEqual(r["deformed_near_collisions"],r["reverse_factor"]*r["winding_collisions"])

    def test_factorial_prime_guard(self):
        # A denominator prime may be introduced by rational analytic order;
        # integer order is safe but the F_p polynomial needs p>degree.
        self.assertEqual(P.C(F(1,5),1),F(1,5))
        r=P.native_window(1,64,8)
        self.assertTrue(all(p["p"]>7 for p in r["birth_packets"]))

if __name__=="__main__":
    unittest.main()
