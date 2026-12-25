from fractions import Fraction as Q
from pathlib import Path
import importlib.util
import sys
import unittest
import json

P=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_vacui_arithmetici"
sp=importlib.util.spec_from_file_location("vacuum",P/"vacuum.py")
V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)

class VacuiArithmetici(unittest.TestCase):
    def test_native_endpoint_frame(self):
        for j in (0,1,9,31,80,145):
            r=V.endpoint_box(j,12)
            self.assertEqual(r["refinement_offset"],Q(15,16))
            self.assertLess(r["refinement_ratio"],Q(1,16))
            a,b=r["normalized_upper_gap_range"]
            self.assertGreater(a,0);self.assertLessEqual(a,b)
            self.assertLessEqual(b,Q(16,15*(8*j+1)))
            self.assertEqual([x["weight"] for x in r["signed_lane_remainders"]],[4,-2,-1,-1])

    def test_inverse_geometric_moments(self):
        self.assertEqual(V.geom_moment(0),1)
        self.assertEqual(V.geom_moment(1),Q(8,15))
        self.assertEqual(V.geom_moment(2),Q(64*17,225))
        for j in (0,1,7,29,91):
            e=V.endpoint_box(j,18);a,b=e["normalized_upper_gap_range"]
            for p in range(5):
                g=V.gauge(j,p);c,d=g["xi_range"]
                self.assertLessEqual(max(1-b,c),min(1-a,d))
                self.assertLessEqual(g["normalized_error_cap"],g["analytic_error_cap"])

    def test_signed_poles_not_erased(self):
        for j in (0,13,91):
            r=V.lane_condition(j)
            self.assertEqual(sum(r["forces"]),r["aggregate"])
            self.assertEqual(sum(r["masses"]),r["aggregate_mass"])
            self.assertGreater(r["source_condition"],1)
            self.assertGreater(r["gamma_condition"],1)

    def test_adelic_unit_and_clock_recurrence(self):
        for j in range(80):
            r=V.adelic(j,6)
            self.assertEqual(r["v2_force"],0);self.assertEqual(r["v2_raw"],0)
            self.assertLessEqual(r["gamma_force"],r["real_force_cap"])
            self.assertEqual(r["raw_next"],16*r["raw"]-r["gamma_force"])
            self.assertEqual(V.v2(V.upper(j)),-4*j)

    def test_critical_motion_and_phase_gauge(self):
        for k in (1,2,5):
            for j in (1,9,23,63,127):
                r=V.critical_motion(0,k,j)
                self.assertIn(r["J1"]-r["J"],(0,1))
                self.assertLessEqual(-r["frame_correction"],r["correction_cap"])
                self.assertGreaterEqual(r["lambda_turn"],1)

    def test_selected_one_cut_error(self):
        for s,N,k in ((0,9,1),(7,13,2),(31,11,5),(100,8,2)):
            r=V.boundary_energy(s,N,k)
            self.assertLessEqual(r["boundary_error"],r["universal_cap"])
            self.assertLessEqual(r["selected_range"][0],r["selected_range"][1])
            for row in r["rows"]:
                for p in row["pairs"]:
                    self.assertEqual(p["binary_order"],16**p["dyadic_depth"])
                    if p["coherent_row_binary_residue"] is not None:
                        self.assertEqual(p["coherent_row_binary_residue"],p["crt"]["r2"])

    def test_refined_one_cut_error(self):
        for s,N,k in ((0,8,1),(23,10,3)):
            for p in range(4):
                r=V.refined_energy(s,N,k,p)
                self.assertLessEqual(r["reference_error"],r["analytic_global_cap"])
                self.assertLessEqual(r["selected_range"][0],r["selected_range"][1])
        r=[V.refined_energy(31,8,2,p)["reference_error"] for p in range(4)]
        self.assertTrue(all(a>b for a,b in zip(r,r[1:])))

    def test_branch_identity_and_virtual_fibers(self):
        for x in (Q(0),Q(1,32),Q(-9,17),Q(1,256),Q(327,1024)):
            b=V.branch_moments(x)
            self.assertEqual((b["variance_excess"]+b["mixed_debt"])/256,V.C.kernel(x))
            r=V.fiber_vacuum(x)
            self.assertEqual(r["mean_kernel"],0)
        r=V.boundary_energy(7,12,2)
        for row in r["rows"]:
            for p in row["pairs"]:
                if p["dyadic_depth"]>=2:
                    z=V.fiber_vacuum(p["phase"],p["crt"])
                    self.assertTrue(all(x["binary_order"]==p["binary_order"] for x in z["siblings"]))

    def test_native_branch_moment_decomposition(self):
        for s,N,k in ((0,9,1),(13,12,3)):
            r=V.boundary_energy(s,N,k,low_depth=3)
            b=V.branch_debt(r)
            self.assertEqual(b["diagonal"]+b["variance_excess"]+b["mixed_debt"],r["boundary_energy"])
            self.assertEqual(b["high_variance"]+b["high_mixed"],r["high_signed"])
            self.assertEqual(b["low_variance"]+b["low_mixed"],r["near_signed"])

    def test_virtual_frame_regimes(self):
        slow=V.virtual_field(1,20,4);fast=V.virtual_field(16**8,2,4)
        q=15*16**30;j=V.C.critical(q);critical=V.virtual_field(q,j,32)
        self.assertLess(slow["constant_residual_norm_squared_cap"],Q(1,100))
        self.assertLess(fast["fixed_band_mass_cap"],Q(1,100))
        self.assertGreaterEqual(critical["nearest_band_mass_lower"],Q(1,4))
        self.assertEqual(critical["unit_norm"],1)

    def test_locked_binary_order_countermodel(self):
        r=V.locked_binary(0,24,1,4)
        self.assertGreater(r["count"],0)
        self.assertGreater(r["average_kernel"],V.K0-Q(1,100))
        for x in r["rows"]:self.assertEqual(V.v2(x["turn"]),-4*x["depth"])

    def test_white_covariance_not_independence(self):
        a,_=V.C.aperture(28);r=V.vacuum_covariance(a,1,17,-3,(1,2,4))
        self.assertEqual(r["unit_character_energy"],1)
        self.assertEqual([x["original_character"] for x in r["offlag_covariance"]],[-3*(16**k-1) for k in (1,2,4)])
        self.assertIn("no independence",r["deterministic_relation"])

    def test_receipt_replay(self):
        sys.path.insert(0,str(P))
        try:
            spec=importlib.util.spec_from_file_location("vacprobe",P/"probe.py")
            m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
            self.assertEqual(m.run(),json.loads((P/"receipt.json").read_text()))
        finally:sys.path.pop(0)

if __name__=="__main__":unittest.main()
