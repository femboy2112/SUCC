from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_automatorum_causalium/probe.py"
spec=spec_from_file_location("holographic_causal_automata",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class HolographicCausalAutomata(unittest.TestCase):
    def test_endpoint_integral_brute_and_phase_ring(self):
        d=probe.transfer_checks()
        self.assertEqual(d["automata_cases"],160)
        self.assertEqual(d["endpoint_cases"],444)
        self.assertEqual(d["brute_paths_compared"],19128)
        self.assertEqual(d["bridge_row_cases"],1176)
    def test_endpoint_minimum_and_restricted_legality(self):
        # separate, inexpensive independent common-grid brute check
        qs,Ks=probe.fixed_grid((2,3,2),2)
        ws=[probe.step_weights(q,probe.F(1,2)) for q in qs[1:]]
        v,counts,mins,mincounts=probe.brute(qs,Ks,ws)
        self.assertEqual(mins,[0,1])
        self.assertEqual(mincounts,[1,1])
        self.assertEqual(counts,[qs[1]*qs[2]]*2)
        legal=probe.forward(qs,Ks,ws,gate=lambda j,s,s1,d:d==0)
        self.assertEqual(legal,[1,0])
    def test_minimum_resolvable_gap_and_positive_fourier(self):
        d=probe.gap_checks()
        self.assertEqual(d["gap_cases"],234)
        self.assertEqual(d["sharp_bound_cases"],142)
        self.assertEqual(d["positive_circulant_cases"],66)
    def test_entropy_failure_and_conditional_repair(self):
        d=probe.entropy_checks()
        self.assertEqual(d["bounded_beta_cases"],15)
        self.assertEqual(d["constant_scaled_beta_cases"],15)
        self.assertEqual(d["high_confidence_schedules"],15)
        self.assertEqual(d["summable_schedules"],15)
        self.assertEqual(len(d["critical_window_controls"]),4)
    def test_exact_sheet_path_sum_and_nonflat_square(self):
        d=probe.sheet_checks()
        self.assertEqual(d["route_weights"],[["1065/1024","291/512"],["19/16","25/32"]])
        self.assertEqual(d["normalized_aligned_endpoint"],["355/549","38/63"])
        self.assertEqual(d["sheet_cases"],6)
        self.assertEqual(d["explicit_route_count"],28)

if __name__=="__main__":
    unittest.main()
