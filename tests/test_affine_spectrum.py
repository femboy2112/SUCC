from fractions import Fraction as Q
from itertools import product
import unittest

from observational_succ.affine_spectrum import Frequency, fixed_count
from observational_succ.marked_affine import Affine23, diagonal
from observational_succ.tate_lattice_descent import RationalSChart


class RegularChart(unittest.TestCase):
    def test_unit_shell_and_regular_intertwiner(self):
        group = [Affine23.word(w) for w in [(), (1,), (-3, 2), (1, -2, 1)]]
        for r, a, b in product([-11, 0, Q(3, 5)], [3, Q(-1, 8)], [Q(1, 9), -18]):
            x = RationalSChart((2, 3), r, (a, b), "dual", 11)
            z = Frequency.split(x)
            self.assertEqual(z.join(), x)
            self.assertEqual(len(z.slots(z.cell)), 2)
            for g, h in product(group, repeat=2):
                phase, y = z.pull(g)
                self.assertEqual(y.join(), x.scale(g.affine.slope))
                self.assertEqual(phase, x.character_phase(-g.affine.offset))
                phase2, w = y.pull(h)
                self.assertEqual(z.pull(h.then(g)), ((phase+phase2) % 1, w))

    def test_every_cell_has_countably_repeated_slots(self):
        cell = diagonal(0, "dual", 0)
        for k, i in product(range(-6, 7), (0, 1)):
            z = Frequency(cell, k, i, Q(3, 8))
            self.assertEqual(Frequency.split(z.join()), z)
        with self.assertRaises(ValueError):
            Frequency.split(cell)
        with self.assertRaises(ValueError):
            Frequency(cell, 1, 0, 5)

    def test_joint_trace_against_literal_modular_replay(self):
        for m in (5, 7, 11, 13, 25, 143):
            for word in product((1, -1, 2, -3), repeat=3):
                def act(x):
                    for a in word:
                        if a > 0:
                            x = (3*x+1)*pow(2, -a, m) % m
                        else:
                            x = (2**(-a)*x-1)*pow(3, -1, m) % m
                    return x
                self.assertEqual(fixed_count(Affine23.word(word), m),
                                 sum(x == act(x) for x in range(m)))
        with self.assertRaises(ValueError):
            fixed_count(Affine23(), 6)
