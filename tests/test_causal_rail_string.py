from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
import unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-17/principia_filorum_causalium/probe.py"
spec=spec_from_file_location("causal_rail_string_probe",P)
probe=module_from_spec(spec)
spec.loader.exec_module(probe)

class CausalRailString(unittest.TestCase):
    def test_signed_reciprocal_swap(self):
        d=probe.swap_checks()
        self.assertEqual(d["full_split_signature"],[2,2])
        self.assertEqual(d["reciprocal_boosts"],12)
        self.assertEqual(d["overlap_cases"][2]["metric_det"],"0")
        self.assertEqual(d["activation"][0]["radical_dimension"],4)
        self.assertEqual(d["activation"][1]["signature"],[1,1])
    def test_curvature_sewing_and_gauge(self):
        self.assertEqual(len(probe.curvature_checks()["rectangular_sewings"]),6)
    def test_null_lift_and_finite_dimension_controls(self):
        d=probe.lift_and_sew_checks()
        self.assertEqual(d["sewn_cells"],9)
        self.assertEqual(d["null_closed_nonsewn_defect"],[0,-1,-1])
        self.assertEqual(d["curved_metric_sample_ranks"],[2,3,4,5,6,7])
    def test_rotating_one_time_example(self):
        self.assertEqual(probe.rotating_example_checks()["rotating_null_pairs"],48)
    def test_variational_density_and_checkerboard(self):
        d=probe.action_checks()
        self.assertEqual(d["metric_density_covariance_cases"],16)
        self.assertNotEqual(d["checkerboard_cell_defect"],0)
    def test_witt_poisson_and_quantum_obstruction(self):
        d=probe.oscillator_checks()
        self.assertEqual(d["exact_poisson_mode_cases"],49)
        self.assertNotEqual(d["cutoff_counterexample"]["bracket"],d["cutoff_counterexample"]["witt_rhs"])
        self.assertEqual(d["central_contraction_sums"],32)
        self.assertEqual(d["jacobi_and_cocycle_cases"],343)

if __name__=="__main__":unittest.main()
