import unittest
from fractions import Fraction as F
from pathlib import Path
import importlib.util
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_aperturae_ancestralis/aperture.py"
s=importlib.util.spec_from_file_location("aa",P);C=importlib.util.module_from_spec(s);s.loader.exec_module(C)

class Aperture(unittest.TestCase):
    def test_exact_signed_augmented_deep_delivery(self):
        for p in C.P:
            for n in range(1,100):
                for d in C.augmented_delivery(n,p,3,p):
                    self.assertEqual((d["new"]-d["old"]).denominator,1)
                    self.assertEqual(C.local_mod(d["exact"]-d["new"],p,3),0)
    def test_actual_deep_bank_and_phase_split(self):
        depth={p:2 for p in C.P};cuts={p:p for p in C.P}
        rs=C.augmented_bank(32,80,depth,cuts)
        for row in rs:
            self.assertEqual(row["raw"],row["complement"]+sum(row["augmented"].values()))
            for p in depth:
                a=row["augmented"][p]
                self.assertEqual(a%1,row["old"][p]%1)
                x=C.clock_label(a,p,2,8,16**5)
                self.assertEqual(x["cell"],8*x["integer_residue"]+x["phase_bin"])
                self.assertEqual(x["phase"],(16**5*row["old"][p])%1)
    def test_signed_clock_negative(self):
        for a in (F(-112,19), F(-1,19**2),F(0),F(25,7)):
            z=C.clock_label(a,19,2,2,16)
            self.assertEqual(z["integer_residue"],C.floor(16*a)%19**2)
    def test_epoch_actual_no_force(self):
        rs=C.augmented_bank(1,96,{19:2},{19:19**2})
        for a,b in zip(rs,rs[1:]):
            if a["epoch"]==b["epoch"]:
                self.assertEqual(b["augmented"][19],16*a["augmented"][19])
    def test_literal_prime_support(self):
        for u in (1,8,64,128,256):
            r=C.prime_support(u)
            self.assertGreater(r["bits"],0)
    def test_long_ancestry_circle_counter(self):
        r=C.restart(160,64,4,12,"circle")
        self.assertEqual(r["earliest"],96)
        self.assertEqual(r["checked_rows"],224)
        self.assertEqual(r["abs_matches"],224)
        self.assertLess(7*r["uniform_error"],r["primitive_lower"])
        self.assertEqual(r["predecessor_rejected_at"],95)
    def test_bounded_unwrapped_counter(self):
        r=C.restart(160,32,4,24,"absolute")
        self.assertEqual(r["integer_wrap"],0)
        self.assertLess(7*r["uniform_error"],r["primitive_lower"])
        self.assertEqual(r["abs_matches"],192)
    def test_capacity_fails_at_small_scale(self):
        r=C.restart(160,80,4,12,"circle")
        self.assertGreater(7*r["uniform_error"],r["primitive_lower"])
    def test_absolute_coboundary_and_angular_word(self):
        x=C.DC.journal(32,4)
        for s in range(29):
            r=C.exact_boundary_identity(x,s,4,4)
            self.assertEqual(r["absolute_boundary"],0)
            self.assertEqual(r["angular_boundary"],C.DC.word_from_endpoints(x,s,4,4)["word"])
    def test_foreign_observer_frame(self):
        r=C.restart(160,64,4,12,"circle")
        x=C.classify_restart(r)
        self.assertEqual(x["v2"],-4*96)
        self.assertEqual(x["earliest"],96)
        self.assertGreaterEqual(x["v19"],4)
        self.assertEqual(C.frame_label(F(1,16**2),2)["earliest"],2)
        self.assertEqual(C.frame_label(F(0),0)["earliest"],0)
        self.assertEqual(C.frame_label(F(3,1),0)["earliest"],0)
        y=C.frame_transport_check(16)
        self.assertEqual(y["path_checks"],16*17)
    def test_finite_cell_discrepancy(self):
        d={19:1};rs=C.augmented_bank(16,64,d,{19:19})
        q=C.finite_product_cells(rs,d)
        self.assertTrue(0<=q["l1"]<=2)
if __name__=="__main__":unittest.main()
