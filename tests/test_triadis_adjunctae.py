"""Standalone exact TA controls; no dependency on fitted nontrivial zero locations."""
import importlib.util
from pathlib import Path
import unittest

path = Path(__file__).resolve().parents[1] / "research" / "2026-12-17" / "principia_triadis_adjunctae" / "probe.py"
spec = importlib.util.spec_from_file_location("triadis_probe", path)
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)


class TriadisAdjunctaeTests(unittest.TestCase):
    def test_parameter_and_character_transports(self):
        self.assertEqual(probe.parameter_probe(), 28)
        self.assertEqual(probe.character_probe()["actual_real_windings"], 294)

    def test_native_metric_and_integer_compression(self):
        self.assertEqual(probe.valuation_probe()["shift_conjugations"], 1421)

    def test_stationarity_and_trace_only_counterfeit(self):
        receipt = probe.gram_trace_probe()
        self.assertEqual(receipt["stationary_gram_entries"], 2800)
        self.assertTrue(receipt["indefinite_gram_mutation"])

    def test_two_prime_clock_and_diagnostic(self):
        self.assertEqual(probe.clock_probe()["integer_power_pairs"], 1680)


if __name__ == "__main__":
    unittest.main()
