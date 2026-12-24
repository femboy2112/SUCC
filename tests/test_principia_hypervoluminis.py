import importlib.util
import unittest
from pathlib import Path
from itertools import product
from fractions import Fraction

path=Path(__file__).resolve().parents[1]/"research/2026-12-22/principia_hypervoluminis/probe.py"
spec=importlib.util.spec_from_file_location("hypervoluminis_probe",path)
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)

class HypervoluminisTests(unittest.TestCase):
    def test_product_interactions(self):
        S=list(product(range(2),range(3),range(4)))
        self.assertEqual(p.subset_ranks(S,(2,3,4)),[1,7,18,24])
    def test_pairwise_orthogonal_not_complete(self):
        S=[x for x in product((0,1),repeat=3) if sum(x)%2==0]
        self.assertEqual(p.subset_ranks(S,(2,)*3),[1,4,4,4])
    def test_graph_cycle_rank(self):
        self.assertEqual(p.marginal_graph(3,3,list(product(range(3),repeat=2)))["invisible_cycle_rank"],4)
        self.assertEqual(p.marginal_graph(2,2,[(0,0),(1,1)])["invisible_cycle_rank"],0)
    def test_complex_quadrature(self):
        self.assertEqual(p.gram_receipt()[0]["complex_span"],1)
        self.assertEqual(p.gram_receipt()[0]["real_span"],2)
        self.assertEqual(p.pauli_receipt()["jordan_lie_rank"],4)
    def test_schur_volume(self):
        r=p.schur_receipt()
        self.assertEqual(Fraction(r["joint_volume_squared"]),Fraction(r["previous_volume_squared"])*Fraction(r["new_volume_squared"]))
        self.assertEqual(r["realified_det"],r["complex_gram_det"]**2)
    def test_weyl_axes_and_between(self):
        self.assertEqual(p.transform_rows(3),{"d":8,"orthogonal_operator_rank":64,"axis_rank":15,"mixed_rank":49})
    def test_common_vs_independent_shift(self):
        self.assertEqual(p.orbit_ranks([1,2,3,4],[3,0,1,2])["two_sided_rank"],9)
        self.assertEqual(p.orbit_ranks([1,2,3,4],[3,0,1,2])["common_shift_rank"],4)
    def test_shared_clock_specialized_basis(self):
        fs=[[(-1)**((h&x).bit_count()%2) for x in range(8)] for h in (1,2,4)]
        self.assertEqual([p.shared_clock_algebra(fs[:i])["algebra_dimension"] for i in (1,2,3)],[16,32,64])
        self.assertEqual(p.relative_loop_receipt()["phase_cocycle_and_reverse_checks"],128)
    def test_axial_holonomy_failure(self):
        self.assertEqual(Fraction(p.phase_holonomy_control()["min_chord_squared"]),Fraction(8,7))
    def test_native_fresh_higher_harmonic_holdout(self):
        r=p.coherent_native((9,25),16,61,2,11)
        self.assertEqual(r["full_fourier_rank_each"],15)
        self.assertEqual(r["two_sided_CUCC_dimension"],225)
        self.assertTrue(r["exact_carry_match_obstructed"])
    def test_receipt(self):
        self.assertEqual(len(p.replay()["native"]),4)
