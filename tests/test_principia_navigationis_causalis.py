import importlib.util
from pathlib import Path
from fractions import Fraction as F
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_navigationis_causalis/navigation.py"
sp=importlib.util.spec_from_file_location("navigation",P)
N=importlib.util.module_from_spec(sp);sp.loader.exec_module(N)

class TestNavigationis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=N.journal(390)
    def test_raw_carry_and_literal_source(self):
        for r in self.rows[1:]:
            self.assertEqual(r["H"]*r["raw"],r["m"]+r["theta"])
            self.assertEqual(r["raw"]%1,(r["k"]+r["theta"])/r["H"])
            self.assertEqual(r["force"],N.SRC.forcing(r["n"]))
        self.assertTrue(any(r["birth"]>1 for r in self.rows))
        self.assertTrue(any(not r["event"] for r in self.rows[1:]))
    def test_independent_primary_reconstruction(self):
        for n in (3,7,23,64,127):
            x=N.residual_ports(n,self.rows)
            self.assertEqual(x["theta"],self.rows[n]["theta"])
    def test_actual_block_partition_and_word(self):
        good=0
        for params in ((64,24,2,1),(192,24,3,-3),(320,24,5,7)):
            x=N.shell(self.rows,*params);good+=x["good"]
            self.assertEqual(x["good"]+x["bad"],x["count"])
            self.assertEqual(x["missing_mass"],F(x["bad"],x["count"]))
            self.assertEqual(sum(x["word_histogram"].values()),x["good"])
            self.assertEqual(x["word_energy"][0]-x["word_ideal"],x["word_discrepancy"][0])
            self.assertLessEqual(x["good_energy"][1],x["all_energy"][1])
        self.assertGreater(good,0)
    def test_uniform_fiber_with_alias_control(self):
        for H,L,h,want in ((17,3,1,F(5,9)),(19,3,1,F(1,3)),(15,3,1,F(1))):
            self.assertEqual(N.fiber_energy(H,L,h)["exact"],want)
    def test_small_nonbirth_shadow_and_carry(self):
        z=N.mutation(158,19,19)
        self.assertLess(z["edit"]["cap"],F(1,10**10))
        self.assertLess(abs(z["edit"]["delta"]),F(1,10**20))
        self.assertGreater(z["edit"]["conductor_price"],10**10)
        self.assertGreaterEqual(z["edit"]["conductor_price"],z["edit"]["price_lower"])
        self.assertTrue(z["all_anchors_equal"] and z["all_birth_digits_equal"])
        self.assertEqual(z["changed_carries"],[158])
        self.assertGreater(sum(len(r["primes"]) for r in z["protected_prime_checks"]),0)
        self.assertGreater(z["mutant_completed_energy"][0],F(99,100))
        self.assertGreater(z["mutant_short_cofactor"]["energy"][0],F(99,100))
        # Long-block cofactor cannot silently drop exponentially amplified tail.
        self.assertLess(z["mutant"]["energy"][1],F(1,2))
    def test_two_edits_and_fresh_harmonic(self):
        x=N.mutation(38,4,4)
        y=N.mutation(158,19,19,-3,prior={38:x["edit"]["delta"]})
        self.assertTrue(y["all_anchors_equal"])
        self.assertTrue(y["all_birth_digits_equal"])
        self.assertGreater(y["mutant_completed_energy"][0],F(99,100))
    def test_native_gamma_head_event_split(self):
        z=N.bridge_gate(64,12,3,4,1,2)
        self.assertEqual(z["good"]["count"]+z["bad"]["count"],12)
        self.assertEqual(z["good"]["tail_debt"]+z["bad"]["tail_debt"],N.F(257,1536)*z["tail"])
    def test_declared_birth_rejected(self):
        with self.assertRaises(ValueError):N.choose_edit(self.rows,2,1,2)
if __name__=="__main__":unittest.main()
