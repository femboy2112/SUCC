from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_periodi_causalis/probe.py"
spec=spec_from_file_location("causal_period_selection",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class CausalPeriodSelection(unittest.TestCase):
    def test_native_quotient_and_phase_maps(self):
        d=probe.quotient_checks()
        self.assertEqual(d["translated_report_cases"],1400)
        self.assertEqual(d["phase_transport_cases"],4229)
        self.assertEqual(d["same_label_phase_mutant_mismatches"],3801)
        self.assertEqual(d["current_only_alias"],[1,5])
    def test_prime_power_births(self):
        d=probe.birth_checks()
        self.assertEqual(d["tested_apertures"],255)
        self.assertIn([4,2],d["prime_power_births"])
        self.assertNotIn([6,6],d["prime_power_births"])
        self.assertEqual(d["unreduced_power_mutant_mismatches"],16)
        self.assertEqual(d["all_divisor_factor_mutant_mismatches"],201)
    def test_discrete_green_and_continuum_kernel(self):
        d=probe.cycle_checks()
        self.assertEqual(d["exact_poisson_cases"],3340)
        self.assertEqual(d["kernel_interpolation_cases"],16700)
        self.assertEqual(d["green_pullback_cases"],12980)
        self.assertEqual(d["unchanged_rescale_mutant_mismatches"],12780)
    def test_reciprocal_energy_and_phase_transport(self):
        d=probe.pairing_checks()
        self.assertEqual(d["reciprocal_pairing_cases"],40)
        self.assertEqual(d["chronological_packet_cases"],880)
        self.assertEqual(d["deck_packet_cases"],160)
        self.assertEqual(d["associative_phase_cases"],4400)
    def test_source_aperture(self):
        d=probe.aperture_checks()
        self.assertEqual(d["exact_TV_cases"],12800)
        self.assertEqual(d["undersampled_apertures"],3160)
        self.assertEqual(d["complete_period_apertures"],762)
    def test_rank_one_and_beats(self):
        d=probe.refinement_checks()
        self.assertEqual(d["rational_certificates"],1830)
        self.assertEqual(d["pell_cases"],27)
        self.assertEqual(abs(d["pell_last"]["norm"]),1)
    def test_arbitrarily_high_local_jet_mutants(self):
        d=probe.jet_checks()
        self.assertEqual(d["positive_jet_countermodels"],15)
        self.assertEqual(d["exact_moment_matches"],135)
        self.assertEqual(d["first_controls"][0]["first_unmatched_even_moment"],"-1/500")

if __name__=="__main__":
    unittest.main()
