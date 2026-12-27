"""ASC-F9. Prefix cost and ternary contact controls, all with exact integers."""

from collections import Counter
from fractions import Fraction as Q
from unittest import TestCase

from observational_succ.crossing_suffix import local_seed, survivors
from observational_succ.cucc import actual_word, word_seed


def _cheap_root_inputs(length):
    # For gain >= (3/4)^length, positivity of the carry forces
    # 3^length * seed < 4^length. Include all positive odd candidates.
    for seed in range(1, (4**length-1)//3**length+1, 2):
        word, target = actual_word(seed, length)
        if target == 1 and sum(word) <= 2*length:
            yield seed, sum(word)


class CrossingPrefixTests(TestCase):
    def test_exact_first_reserve_failure(self):
        for n in range(1, 22):
            pairs = list(_cheap_root_inputs(n))
            self.assertEqual(min(cost for _, cost in pairs), 2*n)
            if n <= 17:
                self.assertEqual(pairs, [(1, 2*n)])
        self.assertEqual([p for p in _cheap_root_inputs(22) if p[1] < 44], [(251, 43)])
        # The same exception occurs on arbitrarily high translated inputs.
        w, _ = actual_word(251, 22)
        for q in (1, 2**40, 3**31):
            y = 251 + 2**44*q
            self.assertEqual(actual_word(y, 22), (w, 1+2*3**22*q))

    def test_terminal_trits_and_shadow(self):
        counts = Counter()
        for w in survivors():
            y = word_seed(w) + 2**70
            actual, z = actual_word(y, 12)
            self.assertEqual(actual, w)
            # One representative suffices because every other endpoint
            # differs by a multiple of 3**12.
            r = next(i for i in range(12) if (z-1) % 3**(i+1))
            counts[r] += 1
            if r == 7:
                self.assertEqual(w, (1,)*5 + (2,)*7)
            for length in range(1, r+1):
                suffix = w[-length:]
                before = actual_word(y, 12-length)[1]
                shadow = 1
                for a in reversed(suffix):
                    shadow, rem = divmod((shadow << a)-1, 3)
                    self.assertEqual(rem, 0)
                self.assertEqual(actual_word(shadow, length), (suffix, 1))
                self.assertEqual((before-shadow)*3**length, (z-1) << sum(suffix))
                self.assertGreaterEqual(sum(suffix), 2*length)
        self.assertEqual(counts, dict(enumerate((130, 291, 118, 38, 18, 6, 1), 1)))

    def test_large_contact_costs_a_prefix(self):
        for w in survivors():
            y = local_seed(w, 12)
            self.assertEqual((y-1) % 3**12, 0)
            # Root loops supply a real predecessor but at a large price.
            before = 1 + 4**12*((y-1)//3**12)
            self.assertEqual(actual_word(before, 12), ((2,)*12, y))
            self.assertGreater(Q(before, y), Q(1051, 1000))
