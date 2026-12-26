import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'research/2026-12-26/principia_fractalis_adelici'))
import cycle_aperture as c
class TestCycleAperture(unittest.TestCase):
    def test_minimal_prime_windows(self):
        for p,w in c.EXAMPLES.items():
            n,A,C,d,x=c.fixed_data(w)
            self.assertTrue(c.above_floor(w))
            self.assertEqual(min(c.f.odd_factors(x.denominator)),p)
            self.assertFalse(any(2**B>3**j and (2**B-3**j)%p==0 for j in range(1,n) for B in range(j,2*j)))
        self.assertEqual(c.fixed_data(c.EXAMPLES[29])[-1],F(5113,4843))
        self.assertFalse(c.native_witness(c.EXAMPLES[29],23)['obstructs_integrality'])
        self.assertTrue(c.native_witness(c.EXAMPLES[29],29)['obstructs_integrality'])
    def test_prime_cofinal(self):
        for p in [5,7,11,13,17,19,23,29,31]:
            for e in [1,2]:
                w=c.cofinal_word(p,e)
                self.assertTrue(c.above_floor(w))
                self.assertEqual(c.fixed_data(w)[-1].denominator%p**e,0)
