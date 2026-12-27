"""Source/Bernoulli intertwiner, parity budget and compensation depth controls."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import unittest

P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_scalae"
spec=importlib.util.spec_from_file_location("olei_probe",P/"olei_probe.py")
O=importlib.util.module_from_spec(spec);spec.loader.exec_module(O)


class TestOleiBernoulliani(unittest.TestCase):
    def test_literal_density_boundary(self):
        r=O.source_probe()
        self.assertEqual(r["density"],["0","0","8/15","16/15","32/15","32/15","32/15","0"])
        self.assertEqual(r["derivative_jumps"],["0","0","8/15","8/15","16/15","0","0","-32/15"])

    def test_three_quarters(self):
        r=O.source_probe()
        self.assertEqual(r["analytic_mass"],r["antipodal_gap"])
        self.assertEqual(F(r["future_age_mass"]),F(r["analytic_mass"])**2)
        self.assertEqual(O.green(0)-O.green(F(1,2)),F(1,4))
        self.assertEqual(O.green(F(1,2)),-F(1,12))

    def test_exact_sobolev_transducer(self):
        r=O.source_probe()
        self.assertEqual(F(r["charge_energy"]),2*F(15,8)**2*F(r["density_l2"]))
        self.assertEqual(F(r["odd_charge_energy"]),2*F(15,8)**2*F(r["odd_density_l2"]))
        self.assertEqual(F(r["odd_charge_energy"])+F(r["even_charge_energy"]),F(r["charge_energy"]))

    def test_exact_density_energies(self):
        r=O.source_probe()
        self.assertEqual(r["density_energy"],"3289/86400")
        self.assertEqual(r["odd_density_energy"],"3/80")
        self.assertEqual(r["even_density_energy"],"49/86400")

    def test_sharp_zero_sum_lane_gram(self):
        r=O.lane_probe()
        self.assertEqual(r["zero_sum_integer_checks"],729)
        self.assertEqual(r["sharp_constant"],"(5-sqrt(17))/32")
        self.assertGreater(F(r["sharp_interval"][0]),F(1,40))

    def test_lane_null_control(self):
        self.assertEqual(O.energy(O.X,(1,0,1,0),O.odd),0)
        self.assertGreater(O.energy(O.X,(1,0,-1,0),O.odd),0)
        self.assertEqual(O.energy([F(0),F(1,2),F(1,4),F(3,4)],[1,1,-1,-1],O.odd),0)

    def test_metric_and_rational_edit(self):
        r=O.metric_probe()
        self.assertEqual(r["grid_point_checks"],125)
        self.assertEqual(O.energy([F(0),F(1,255)],[1,-1],O.odd),F(1,255))
        self.assertEqual(O.energy([F(1),F(0)],[1,-1],O.odd),0)

    def test_bernoulli_ledger(self):
        r=O.ledger_probe(65536,32)
        a,b=map(F,r["limit_interval"])
        self.assertLess(a,b)
        self.assertLess(b,0)
        self.assertGreater(a,-F(328,1000))
        self.assertLess(b,-F(327,1000))
        self.assertLess(F(r["curvature_correction_interval"][1]),0)
        self.assertGreater(F(r["finite_mass_interval"][0]),F(1,4))

    def test_raw_and_completed_parity_budget(self):
        for B in (8,16,32):
            r=O.parity_probe(B)
            self.assertTrue(r["raw_exact_four_rail_identity"])
            self.assertTrue(r["exact_raw_endpoint_kick_bound"])
            self.assertTrue(r["exact_complete_orbit_endpoint_bound"])

    def test_odd_grid_floor(self):
        for q in (3,5,7,9,15):
            pts=[F(i,q) for i in range(q)]
            self.assertEqual(O.prob_energy(pts,O.odd),F(1,8*q*q))
            self.assertGreater(O.prob_energy(pts[:-1]+[pts[0]],O.odd),F(1,8*q*q))

    def test_one_parity_inadequate(self):
        pts=[F(0),F(1,2)]
        self.assertEqual(O.prob_energy(pts,O.odd),0)
        self.assertGreater(O.prob_energy(pts),0)
        self.assertGreater(O.prob_energy([2*x for x in pts],O.odd),0)

    def test_literal_partial_compensation(self):
        r=O.compensation_probe(128)
        rows=r["comparators"]
        self.assertEqual(rows[1]["effective_conductors"]["3"],[1])
        self.assertGreater(min(rows[1]["effective_conductors"]["5"]),1)
        self.assertEqual(rows[2]["effective_conductors"]["5"],[1])
        self.assertGreater(min(rows[2]["effective_conductors"]["3"]),1)
        for x in rows:self.assertGreater(x["exact_epoch_lag_rows"],0)

    def test_full_compensation_hostile_lock(self):
        r=O.compensation_probe(256)
        row=r["comparators"][-1]
        self.assertEqual(row["effective_conductors"],{"3":[1],"5":[1]})
        self.assertGreater(row["matched_conic_pairing_abs_numeric"],.99999)
        self.assertTrue(r["calibration_only_numeric_phasors"])

    def test_small_product_twisted_completion_controls(self):
        r=O.compensation_probe(128)
        for x in r["small_product_twist_controls"]:
            self.assertTrue(x["twisted_dft_reconstruction"])


if __name__=="__main__":unittest.main()
