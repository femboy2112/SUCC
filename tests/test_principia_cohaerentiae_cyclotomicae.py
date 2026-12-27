import importlib.util
import unittest
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-25/principia_cohaerentiae_cyclotomicae"
# The 2026-11-04 observer bridge has an unrelated module named coherence.
# Load this packet by file even when the bridge is already in sys.modules.
_spec = importlib.util.spec_from_file_location("ascensio_cyclotomic_coherence", P / "coherence.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)

class Coherence(unittest.TestCase):
    def test_tori(self):
        r=C.twelfth_field()
        self.assertEqual(len(r["norm11"]),12)
        self.assertEqual(len(r["split13"]),12)
        self.assertEqual(r["primitive_roots13"],[2,6,7,11])
    def test_13_return(self):
        self.assertEqual(C.T.count(C.T.TAL,13),16)
        self.assertEqual(C.T.count(C.T.GOLD,13),21)
        self.assertEqual(C.T.val(C.T.formal_parameter(C.golden_return13()),13),1)
        self.assertEqual(C.T.finite_sheet_counts(13),52)
    def test_native_13(self):
        for n in (1,17,63):
            self.assertEqual(C.T.differential_series(n,13,14),C.T.differential_series(n,13,14,True))
            for a in (0,1,23,169):
                x=C.encode13(n,7,a)
                y=C.encode13(n,3,a%13**3)
                self.assertEqual(x["native_disk"]%13**3,y["native_disk"])
                self.assertEqual(x["golden_t"]%13**4,y["golden_t"])
    def test_full_carry(self):
        _,_,_,v,l=C.triple_ledger(43)
        for z in l:
            n=z["n"];p=z["parent"]
            for W in ("P","Q"):
                a=z["marks13"][W]
                self.assertEqual(a["raw"],a["integer_carry"]*13**a["depth"]+a["charge"])
                self.assertEqual(z["complement"][W]+F(a["charge"],13**a["depth"])+sum(F(p["marks"][q][W]["charge"],q**p["marks"][q]["depth"]) for q in (5,11)),v[n][W])
    def test_signed_ports(self):
        _,_,_,v=C.T.C.recover(80)
        for r in C.signed_lane_ports(20,80,{5:5,11:11,13:13}):
            self.assertEqual(r["raw"],v[r["n"]]["P"])
            self.assertEqual(r["raw"],r["complement"]+sum(r["ports"].values()))
    def test_depth_scan(self):
        _,_,_,v=C.T.C.recover(128)
        for p in C.P:
            x,e=C.epoch_scan(p,128,5)
            self.assertEqual(x,[C.T.depth(z["P"],p) for z in v[1:]])
    def test_13_epochs(self):
        self.assertTrue(C.epoch_certificate(13,8192,5))
    def test_complete_orbit(self):
        self.assertEqual(C.S,{5:2,11:1,13:1})
        for p in C.P:
            for a in (1,2,3):
                r=C.complete_orbit(p,a)
                self.assertLessEqual(r["dft_square_bound"],r["conductor"])
    def test_vdc_three_branches(self):
        ds=({5:4,11:3,13:2},{5:10,11:6,13:1},{5:10,11:6,13:6})
        self.assertEqual([C.vdc_controls(2**24,d)["plan"]["case"] for d in ds],[0,1,2])
    def test_pole_mutation(self):
        r=C.primitive_matrix()
        self.assertEqual(r["energy"],F(65,12))
        self.assertEqual(r["mutation_energy"],F(28,9))
    def test_primitive_gap(self):
        w=[F(1,12)]*12
        self.assertEqual(C.gap(12,1,w),F(5,4914))
        self.assertGreater(C.gap(24,5,w),0)
        # primitive-only domain, allowed ternary rotation does not obey gap
        with self.assertRaises(ValueError):C.gap(12,4,w)
        self.assertEqual(C.gap(12,1,[F(1),F(0),F(0)]),0)
    def test_selected_phase_receipt(self):
        z=C.selected_gap_receipts()
        self.assertEqual(len(z),12)
        for r in z:self.assertLessEqual(r["energy_box"][1]+r["energy_error"],1-r["gap"])
    def test_matching_ternary_control(self):
        # exact completed radix phase t=0:1/45; ratio advances by 1/3 every tick
        # 16^n/45 - n/3 differs from 1/45 by an integer.
        self.assertTrue(all((F(16**n,45)-F(n,3)-F(1,45)).denominator==1 for n in range(16)))
    def test_actual_crew_gap(self):
        for w in (4,8,16):
            r=C.crew_gap(w)
            self.assertEqual(r["retained"]+r["tail"],1)
            self.assertGreater(r["raw_gap12"],0)
    def test_periodic_control(self):
        for q in (12,24):
            z=C.periodic_counter(q)
            self.assertGreater(z["coefficient_modulus_lower"],0)
            self.assertEqual((16**q-1)*z["seed"],1)
    def test_13_chart_negative(self):
        # Four roots are base-field scalar at 13; native sqrt(73) is not.
        self.assertFalse(any((r*r-73)%13==0 for r in range(13)))
        self.assertEqual(len(C.twelfth_field()["primitive_roots13"]),4)
if __name__=="__main__":unittest.main()
