import json
import unittest
from fractions import Fraction as F
from pathlib import Path
import probe

class LorentzRadialis(unittest.TestCase):
    def test_receipt(self):
        actual=json.dumps(probe.receipt(),indent=2)+"\n"
        self.assertEqual(actual,Path(__file__).with_name("receipt.json").read_text())

    def test_different_frame_and_radical(self):
        self.assertTrue(probe.projection_check(7,1,2))
        # For p=3, both rate powers are 1; no invented new direction.
        self.assertFalse(probe.projection_check(3,1,2))

    def test_split_boost_and_lost_mark(self):
        x=(F(3,7),F(-5,9));p=(F(7,5),F(11,13))
        for A,C in [(4,6),(32,12)]:
            d=(16**A,16**C)
            xp=tuple(t*z for t,z in zip(d,x))
            pp=tuple(z/t for t,z in zip(d,p))
            self.assertEqual(sum(a*b for a,b in zip(x,p)),
                             sum(a*b for a,b in zip(xp,pp)))
        # Same unmarked bin, distinct boosted bin: unmarked transport fails.
        self.assertNotEqual(pow(16,1,7),pow(16,2,7))
        a,b=(1,0),(0,1)
        self.assertEqual(sum(a)%7,sum(b)%7)
        self.assertNotEqual((2*a[0]+4*a[1])%7,(2*b[0]+4*b[1])%7)

if __name__=="__main__":
    unittest.main()
