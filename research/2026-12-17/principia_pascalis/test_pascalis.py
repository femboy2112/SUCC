"""Independent cyclic polynomial check of the twisted phase normalization."""
import unittest
from fractions import Fraction as F
from probe import Checks, green, source


def fifteen(zs):
    # Evaluate ξ/(1-ξ) by (1-ξ) sum j ξ^j = -16 at nontrivial roots.
    events = sorted((16*z%1, int(16*z)) for z in zs)
    coeff = [-sum((i-w-1)%16 for _,w in events) for i in range(16)]
    a = last = F()
    for t,w in events+[(F(1),0)]:
        # Sum over nontrivial characters, remove the constant character.
        a += (t-last)*(16*sum(x*x for x in coeff)-sum(coeff)**2)
        coeff[w] += 16
        last = t
    return a/(128*(16*len(zs))**2)


class Phases(unittest.TestCase):
    def test_all_characters(self):
        rows = list(source(256))
        for B in (8,16,32,64,128):
            z = [v for _,v,_ in rows[B:2*B]]
            self.assertEqual(fifteen(z),green(z)-green([16*v%1 for v in z])/256)

    def test_seam_and_ties(self):
        z = [F(0),F(0),F(1,16),F(15,16),F(1,7)]
        self.assertEqual(fifteen(z),green(z)-green([16*v%1 for v in z])/256)
        self.assertEqual(fifteen([F(j,16) for j in range(16)]),0)
