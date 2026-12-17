from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_memoriae_causalis/probe.py"
spec=spec_from_file_location("historical_hodge_rigidity",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class HistoricalHodgeRigidity(unittest.TestCase):
    def test_authentic_prime_power_clock_and_orthogonal_native_ramp(self):
        d=probe.conductor_checks()
        self.assertEqual(d["divisor_birth_checks"],99)
        self.assertEqual(d["ramp_birth_checks"],12)
        self.assertIn([81,3],d["strict_births_through_100"])
        self.assertNotIn([12,12],d["strict_births_through_100"])
    def test_signed_history_gram_and_neutral_loop(self):
        d=probe.history_checks()
        self.assertEqual(d["schedule_cases"],16)
        self.assertEqual(d["histories"],196)
        self.assertEqual(d["neutral_loop_B"],"1")
        self.assertEqual(d["neutral_loop_H"],"1/16")
        self.assertEqual(d["mutation_B"],"2")
    def test_retrospective_partition_and_exponential_moment(self):
        d=probe.retrospective_checks()
        self.assertEqual(d["exact_partition_paths"],16)
        self.assertEqual(d["geometric_envelopes"],63)
        self.assertEqual(d["late_binary_defect_B"],"2")
        self.assertTrue(all(p["mgf_le_half_product"] for p in d["partitions"]))
    def test_exact_endpoint_aliasing_vs_full_source_equivalence(self):
        F=probe.F
        x=(F(1),F(-1))
        e=probe.difference(x)
        self.assertEqual(probe.inverse_difference(e),x)
        c=[x,probe.scale(probe.lift(x,6),-1)]
        B,H,xs=probe.actions(c,[1,2,6])
        self.assertEqual(xs[1],(F(0),)*6)
        self.assertEqual(xs[0],x)
        self.assertEqual(B,1)
        self.assertEqual(H,F(1,4))

if __name__=="__main__":
    unittest.main()
