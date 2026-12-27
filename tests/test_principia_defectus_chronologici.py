import unittest
import importlib.util
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parents[1]/"research/2026-12-26/principia_defectus_chronologici/defect.py"
s=importlib.util.spec_from_file_location("dc",P); C=importlib.util.module_from_spec(s);s.loader.exec_module(C)

class Defect(unittest.TestCase):
    def test_two_three_five_carry(self):
        for c in range(-1000,1001):
            d=C.absolute_clock(c);self.assertEqual(d["defect_injection"],c%19)
            self.assertEqual(d["clock10"],(5*d["binary"]+6*d["quinary"])%10)
            self.assertEqual(C.absolute_clock(c+20)["defect_injection"],(c+1)%19)
            self.assertEqual(C.absolute_clock(c+380)["defect_injection"],c%19)
    def test_two_nine_cycles(self):
        self.assertTrue(C.field_code(0)["zero"])
        for d in range(1,19):
            a=C.field_code(d);z=C.field_code(16*d)
            self.assertEqual(a["sign"],z["sign"])
            self.assertEqual(z["cycle9"],(a["cycle9"]+1)%9)
            self.assertEqual(C.field_code(-d)["sign"],1-a["sign"])
    def test_extra_digit_and_integer_shift(self):
        for z in (F(27,19**2),F(17,19*5),F(-72,19**3*13),F(19*5+2,11)):
            D=C.T.depth(z,19);x=C.charge19(z,D);y=C.charge19(z+1,D)
            self.assertEqual(x["charge"],y["charge"])
            self.assertEqual(y["next_digit"],(x["next_digit"]+1)%19)
            self.assertEqual(C.mod19(x["complement"]-z.__floor__()),C.mod19(y["complement"]-(z+1).__floor__()))
    def test_canonical_point_correction(self):
        for n in (0,19,37):
            for u in (F(19,3),F(4,7),F(-31,2)):
                z=C.defect_point(n,u,3)
                self.assertEqual(z["defect"],C.mod19(u))
                self.assertEqual((z["formal19"]-n)%19**3,C.mod19(u,3))
        with self.assertRaises(ValueError): C.defect_point(1,F(1,19))
    def test_both_native_channels(self):
        x=C.journal(48,2)
        for row in x["ledger"][1:]:
            for W,d in row["records"].items():
                self.assertEqual((d["absolute"]["defect"]-d["angular"]["defect"])%(19**2),d["winding"]%(19**2))
                self.assertEqual(d["absolute_point"]["defect"],d["absolute"]["defect"]%19)
            p=row["records"]["P"]
            self.assertEqual(p["transition"],p["transition_residue"])
            self.assertTrue(0<=p["analytic_transition"]["digit"]<16)
    def test_same_force_defect_vs_phase(self):
        U=F(1,5)
        s=F(19,7)
        a=C.same_force_compare(U,s)
        self.assertEqual(a["absolute_difference"],0)
        self.assertNotEqual(a["angular_difference"],0)
        m=C.same_force_compare(U,F(19))
        self.assertEqual((m["absolute_difference"],m["angular_difference"],m["phase_difference"]),(0,0,0))
        z=C.same_force_compare(U,F(1))
        self.assertEqual((z["absolute_difference"],z["angular_difference"],z["phase_difference"]),(1,0,0))
    def test_foreign_restart_control(self):
        for k in (1,2,4):
            r=C.foreign_restart(96,12,k)
            self.assertEqual(r["absolute_matches"],96)
            self.assertTrue(r["predecessor_rejected"])
            self.assertLess(7*r["error"],r["lower"])
            self.assertLess(r["angular_matches"],96)
            self.assertEqual(C.comparison_apertures(r["differences"],3,k)["mismatch"],96-r["angular_matches"])
    def test_completed_word_endpoints(self):
        x=C.journal(32,4)
        for L in range(1,5):
            k=C.required_depth(L)
            for n in range(33-L):
                y=C.word_from_endpoints(x,n,L,k)
                self.assertEqual(y["word"],y["direct"])
                self.assertLessEqual(C.raw_cone(x,n,L)["width"],F(1,16**L))
        t=C.word_target(9,1)
        self.assertEqual(t["first_r_extra"],1)
        self.assertEqual(t["increment"],F(1,16**9))
        with self.assertRaises(ValueError):C.word_from_endpoints(x,0,2,1)
    def test_positive_analytic_seam_control(self):
        r=C.seam_control()
        self.assertEqual([z["completed"] for z in r[:2]],[0,1])
    def test_phase_only_angular_transport(self):
        x=C.journal(24)
        for i in range(1,len(x["ledger"])):
            a=x["ledger"][i-1]["records"]["P"];d=x["ledger"][i]["records"]["P"]
            v=(16*a["angular"]["defect"]+C.mod19(d["integral_force"])+sum(d["carries"])-d["angular"]["defect"])%19
            self.assertLessEqual(v,16)
            self.assertEqual(v,d["transition"])
            self.assertEqual(d["analytic_transition"]["digit"],v+d["analytic_transition"]["seam"]-16*d["analytic_transition"]["old_seam"])
if __name__=="__main__":unittest.main()
