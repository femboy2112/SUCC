import importlib.util
from pathlib import Path
from fractions import Fraction as F
import unittest
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_quietis_causalis/quiet.py"
s=importlib.util.spec_from_file_location("quiet",P);Q=importlib.util.module_from_spec(s);s.loader.exec_module(Q)
class TestQuietis(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nav=Q.N.journal(260)
    def test_exact_null_decoder_and_raw_parent(self):
        rows=Q.talisman(260)
        for t in range(2,261):
            a,b=rows[t-1],self.nav[t]
            self.assertEqual((a["H"],a["theta"],a["k"]),(b["H"],b["theta"],b["k"]))
    def test_original_shadow_excluded_by_local_support(self):
        for p in ((38,4,4),(158,19,19),(638,79,79)):
            x=Q.shadow_admission(*p)
            self.assertFalse(x["common_offset_in_local_lattice"])
            self.assertTrue(x["single_edit_changes_null"])
            self.assertLess(x["price"],x["local_min_price"])
        self.assertEqual(x["reduced_g"],425)
    def test_chronological_polar_heat_ledger(self):
        z=[(F(1),F()),(F(2,3),F(1,5)),(F(-1,2),F(1,2)),(F(0),F(-1))]
        g=Q.circle_gamma(4,6)
        rr=Q.conv(Q.reverse(g),g)
        gg=Q.circle_gamma(4,3)
        self.assertEqual(Q.conv(gg,gg),g)
        self.assertEqual(rr,Q.conv(Q.conv(Q.reverse(gg),gg),Q.conv(Q.reverse(gg),gg)))
        x=Q.ledger(z,g)
        self.assertEqual(x["walking"],x["relative_energy"])
        self.assertEqual(x["initial"],x["walking"]+x["hidden"])
    def test_actual_fleet_and_unwrapped_bounds(self):
        a=Q.actual_report(self.nav,192,10,-3,8,5)
        for k in ("one","fleet"):
            self.assertLessEqual(a[k]["absolute_cyclic_box"][0],a[k]["absolute_cyclic_box"][1])
            self.assertGreaterEqual(a[k]["walking"],a[k]["root"])
    def test_order_label_hidden_variance(self):
        z=Q.phasor_midpoints(self.nav,64,8,1)[0]
        a=Q.order_ledger(z,4)
        self.assertGreater(a["between_shape_hidden"],0)
        self.assertEqual(a["initial"],a["within_shape_hidden"]+a["between_shape_hidden"]+a["walking"])
    def test_fleet_exact_shift_variation(self):
        for M in (4,8,16):
            a=Q.fleet_monotone(M,M+3)
            self.assertLessEqual(a["exact_shift_l1"],a["cap"])
            self.assertGreater(a["remaining"],0)
    def test_motionless_lock_has_nonzero_root(self):
        a=Q.controls()
        self.assertEqual(a[-1]["lock"]["speed"],0)
        self.assertEqual(a[-1]["lock"]["walking"],1)
        self.assertLess(a[-1]["rotor"]["walking"],a[0]["rotor"]["walking"])
    def test_joint_charges_not_independent_heat(self):
        a=Q.charge_check(self.nav,64,[16,-1],[0,1])
        b=Q.charge_check(self.nav,192,[1,1,-1],[0,1,2])
        self.assertEqual(a["charge"],0)
        self.assertEqual(b["charge"],-239)
        Q.D.intersect(a["target_enclosure"],Q.D.ONE)
    def test_actual_coupled_attention_walk_heat(self):
        a=Q.coupled_head_report(64,8,3,4,1,12)
        self.assertEqual(a["ledger"]["walking"],a["ledger"]["relative_energy"])
        self.assertGreater(a["source_tail"],0)
        self.assertGreaterEqual(a["ledger"]["walking"],a["ledger"]["root"])
if __name__=="__main__":unittest.main()
