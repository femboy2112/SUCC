from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_metricae_causalis/probe.py"
spec=spec_from_file_location("causal_metric_action",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class CausalMetricAction(unittest.TestCase):
    def test_minimal_perpendicular_reports_and_interaction(self):
        d=probe.report_checks()
        self.assertEqual(d["crt_basis_checks"],6)
        self.assertEqual(d["joint_interaction_norm"],"2/3")
        self.assertEqual(d["nonperpendicular_covariance"],"1/9")
    def test_metric_sewing_and_nonscalar_countermodel(self):
        d=probe.metric_checks()
        self.assertEqual(d["metric_transport_checks"],105)
        self.assertEqual(d["spectral_countermodel_ratio"],2)
    def test_mixed_source_minimal_dual_action_and_boundary(self):
        d=probe.sheet_checks()
        self.assertEqual(d["mixed_source_cases"],25)
        self.assertEqual(d["boundary_sewings"],45)
        self.assertEqual(d["floating_origin_cases"],10)
        self.assertEqual([d["persistent_history_cost"],d["innovation_cost"],d["floating_cost"]],[3,1,0])
    def test_log_time_partition_and_native_adjacency_probe(self):
        d=probe.frontier_checks()
        self.assertEqual(d["exact_log_partition_paths"],26)
        self.assertEqual(d["lcm_crosschecks"],99)
        self.assertEqual(d["native_births_through_100000"],9700)
        self.assertEqual(d["bounded_pair_diagnostics"]["3"]["last"],((8,2),(9,3)))
    def test_affine_area_and_left_hold_countermodel(self):
        d=probe.interpolation_checks()
        self.assertEqual(d["affine_cell_checks"],147)
        self.assertEqual(d["late_binary_weights"][-1]["left"],"1/8")
        self.assertEqual(d["late_binary_weights"][-1]["affine"],"1/8072")
if __name__=="__main__":
    unittest.main()
