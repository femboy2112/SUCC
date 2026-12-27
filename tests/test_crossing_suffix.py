"""ASC-F6. Independent forward support and actual inverse-tree controls."""

from itertools import combinations
from math import comb
from unittest import TestCase

from observational_succ import cucc
from observational_succ.crossing_suffix import (
    exclusion_witness, gap_words, local_seed, shadow_certificate, survivors,
)


def _forward_support():
    # Independent of residue reversal. Positions of all partial sums,
    # including the total, encode every word whose gain can clear the cap.
    support = [set() for _ in range(13)]
    for n in range(1, 13):
        bound = (1000 * 3**n // 1051).bit_length()-1
        for cuts in combinations(range(1, bound+1), n):
            carry = sum(3**(n-i-1) << b for i, b in enumerate((0,) + cuts[:-1]))
            support[n].add(carry * pow(2, -cuts[-1], 3**n) % 3**n)
    return support


def _check_ancestors(target, floor, steps):
    # Any accelerated step from t grows to at most 2*t. Thus from an
    # ancestor < floor there can be no visit >= floor*2**remaining.
    if target < floor:
        raise AssertionError("smaller actual ancestor", target, floor)
    if steps:
        a = 1
        while (target << a)-1 < (3*floor << (steps-1)):
            source, rem = divmod((target << a)-1, 3)
            if not rem:
                if cucc.actual_step(source) != (a, target):
                    raise AssertionError("unlawful step", source, a, target)
                _check_ancestors(source, floor, steps-1)
            a += 1


class CrossingSuffixTests(TestCase):
    def test_forward_support_and_actual_exclusions(self):
        support = _forward_support()
        words = set(gap_words())
        self.assertEqual(len(words), comb(18, 11))
        remaining, residues = set(), set()
        for w in words:
            total = sum(3**(11-i) << sum(w[:i]) for i in range(12))
            # Independent binary cylinder followed by actual execution.
            seed = ((2**19-total)*pow(3**12, -1, 2**20) % 2**20) + 2**70
            actual, z = cucc.actual_word(seed, 12)
            self.assertEqual(actual, w)
            self.assertLess(1000*z, 1051*seed)
            witness = exclusion_witness(w)
            self.assertEqual(witness is not None,
                             any(z % 3**n in support[n] for n in range(1, 13)))
            if witness is None:
                remaining.add(w)
                residues.add(z % 3**12)
            else:
                source = z
                for a in reversed(witness):
                    source, rem = divmod((source << a)-1, 3)
                    self.assertEqual(rem, 0)
                self.assertEqual(cucc.actual_word(source, len(witness)), (witness, z))
                self.assertLess(source, seed)
                self.assertLessEqual(len(witness), 12)
                self.assertGreaterEqual(1000*3**len(witness), 1051 << sum(witness))
        self.assertEqual(remaining, survivors())
        self.assertEqual((len(remaining), len(residues)), (602, 602))

    def test_nonunit_is_a_legitimate_competitor(self):
        w = (1,)*9 + (2, 3, 5)
        self.assertEqual(exclusion_witness(w), (1,))
        actual, z = cucc.actual_word(cucc.word_seed(w), 12)
        self.assertEqual(actual, w)
        self.assertEqual(z % 9, 5)
        source = (2*z-1)//3
        self.assertEqual(source % 3, 0)
        self.assertEqual(cucc.actual_step(source), (1, z))

    def test_shadow_certificate(self):
        counts = [shadow_certificate(w) for w in survivors()]
        self.assertEqual(tuple(map(sum, zip(*counts))), (155773, 104416))

    def test_local_realizations_and_direct_ancestor_search(self):
        for w in survivors():
            seed = local_seed(w, 2)
            self.assertGreater(seed, 2**70)
            self.assertEqual(seed % 9, 1)
            target = seed
            for k in range(13):
                _check_ancestors(target, seed, k+2)
                if k < 12:
                    a, target = cucc.actual_step(target)
                    self.assertEqual(a, w[k])
            self.assertLess(1000*target, 1051*seed)
        for lag in (0, 1, 64):
            a, b = (local_seed(w, lag, i) for i in (0, 1))
            self.assertEqual(b-a, 2**20 * 3**max(2, lag))
            self.assertEqual(a % 3**max(2, lag), 1)

    def test_invalid_inputs(self):
        for word in ((1,)*12, (1,)*10 + (True, 8), (0,)*11 + (19,), [1]*11 + [8]):
            with self.assertRaises(ValueError):
                exclusion_witness(word)
        with self.assertRaises(ValueError):
            shadow_certificate((1,)*11 + (8,))
        with self.assertRaises(ValueError):
            local_seed((1,)*11 + (8,), 1)
        for lag in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                local_seed(next(iter(survivors())), lag)
