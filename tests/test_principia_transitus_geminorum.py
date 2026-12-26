"""Exact Collatz blocks, primary resonance, symbolic twin switch and BBP carry."""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("transitus_probe",P/"transitus_probe.py")
T=importlib.util.module_from_spec(spec);spec.loader.exec_module(T)

class Transitus(unittest.TestCase):
    def test_unit_exchange_and_return(self):
        r=T.main_integer(4095)
        self.assertEqual(r["odd_starts"],2048)
        self.assertGreater(r["equal_ternary_valuation_cases"],0)
        self.assertEqual(r["strict_extra_carry_example"]["C"],23)

    def test_binary_to_ternary_order(self):
        for r in range(1,8):
            m=3**r;P=2*3**(r-1)
            self.assertEqual(pow(2,P,m),1)
            self.assertNotEqual(pow(2,P//2,m),1)
            if r>1:self.assertNotEqual(pow(2,P//3,m),1)

    def test_return_word_composition(self):
        self.assertEqual(T.word_checks(),2187)

    def test_inverse_catalogue_and_unbounded_carry(self):
        r=T.carry_controls()
        self.assertEqual(r["inverse_catalogue_checks"],20480)
        self.assertEqual(len(r["arbitrary_carry_controls"]),20)
        self.assertEqual(max(v["extra"] for v in r["arbitrary_carry_controls"]),16)

    def test_reference_stationary_law(self):
        for r in range(1,5):
            a=T.reference_stationary(r)
            self.assertEqual(F(a["mass_v3_at_least_1"]),F(2,3))
            self.assertEqual(a["support"],2*3**(r-1))
        self.assertEqual(F(T.reference_stationary(2)["mass_C_0"]),F(22,63))

    def test_twin_actual_selected_and_refutation(self):
        rec=T.pair_checks()
        self.assertEqual(rec["crt_future_past_cells"],340)
        pairs=rec["twin_switch_sequence"]
        self.assertEqual([a["k"] for a in pairs[:5]],[1,2,3,5,8])
        self.assertFalse(pairs[4]["prime_pair"])
        self.assertEqual(pairs[4]["pair"],[47,49])

    def test_cantor_future_past_exact_and_non_surjectivity(self):
        for d in range(1,7):
            past={T.pair_past_residue(w) for w in product((0,1),repeat=d)}
            self.assertEqual(len(past),2**d)
            self.assertIn(0,past);self.assertIn(3**d-1,past)
            self.assertNotIn(1,past)
            if d>1:
                old={T.pair_past_residue(w) for w in product((0,1),repeat=d-1)}
                self.assertEqual({r%3**(d-1) for r in past},old)

    def test_full_bbp_chronological_carry(self):
        self.assertEqual(T.bbp_carry(),64)

    def test_nonintegral_constant_word_control(self):
        C=F(3,5)
        self.assertEqual(F(3,8)*C+F(3,8),C)
        for d in range(1,5):
            r,m=T.input_residue(((2,1),)*d)
            self.assertEqual(r,3*pow(5,-1,m)%m)

if __name__=="__main__":unittest.main()
