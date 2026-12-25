import importlib.util
from fractions import Fraction as F
from pathlib import Path
import unittest

p=Path(__file__).resolve().parents[1]/"research/2026-12-24/principia_coercivitatis_selectivae/probe.py"
spec=importlib.util.spec_from_file_location("cs_probe",p)
cs=importlib.util.module_from_spec(spec)
spec.loader.exec_module(cs)


class SelectiveCoercivity(unittest.TestCase):
    def test_contact_seam_classification(self):
        self.assertEqual(cs.contacts(F(-1,16),F(1,16),F(1,16)),(1,1))
        self.assertEqual(cs.contacts(F(1,16),F(2,16),F(1,16)),(0,1))
        self.assertEqual(cs.contacts(F(2,16),F(3,16),F(1,16)),(0,0))
        self.assertEqual(cs.contacts(F(15,16),F(17,16),F(1,16)),(1,1))

    def test_native_signed_refinement(self):
        # fresh aperture values beyond manuscript development windows
        for J in (130,259,1027):
            c1,c2=cs.correction(J)
            r=cs.forcing(J+1)
            lo,hi=cs.tail_interval(J,7)
            self.assertLessEqual(r*(1-c1)/15,lo)
            self.assertLessEqual(hi,r*min(F(1),1-c1+c2)/15)

    def test_oriented_quadratic_nonvacuous_control(self):
        result=cs.controls()
        self.assertLess(result["nonvacuous_exact_cohort"]["exact_bound"],1)
        self.assertGreater(result["locked_delta"],F(19,10))

    def test_branch_modes_retained(self):
        # A complete uniform joint law vs one occupied cell, future bins length 1.
        good,_=cs.modes([1]*256,1)
        bad,ledger=cs.modes([10]+[0]*255,1)
        self.assertEqual(good,0)
        self.assertGreater(bad,0)
        self.assertGreater(ledger[0]["unprojected"],0)

    def test_fresh_native_late_window(self):
        data=cs.native(137,3)
        self.assertEqual(len(data["rows"]),137)
        self.assertGreater(data["crt_checks"],100)
        self.assertLessEqual(data["max_interval_width"],F(64,137**2))
        self.assertLessEqual(sum(data["minus"]),data["true_contacts"])
        self.assertLessEqual(data["true_contacts"],sum(data["plus"]))

    def test_matched_seed_lock(self):
        data=cs.native(129,2,True)
        self.assertEqual(data["plus"],list(range(129)))
        self.assertEqual(data["plus"],data["minus"])
        self.assertEqual(data["true_contacts"],129*128//2)
        self.assertGreater(data["moments"]["upper"]["bins"]["0"]["M"],1)


if __name__=="__main__":
    unittest.main()
