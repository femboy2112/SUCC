"""Main XXIX controls for typed arrows, support and source clocks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy
import unittest

from observational_succ.cucc import actual_step, actual_word, word_seed
from observational_succ.cucc_instruction import (
    basis_word, collatz_branches, inverse_word, pushforward,
)
from observational_succ.cucc_vacuum import chi2_table

PACKETS = Path(__file__).resolve().parents[1] / "research" / "2026-12-11"


class BoundaryTests(unittest.TestCase):
    def test_replay_each_arrow_at_every_atom(self):
        law = {3: Q(1, 2), 10: Q(1, 2)}
        self.assertEqual(pushforward(law, map(iter, collatz_branches())), {5: 1})
        self.assertEqual(pushforward({3: 1, 10: -1}, iter(collatz_branches())), {})
        self.assertEqual(pushforward({1: 1, 2: 1}, collatz_branches(True)), {})
        with self.assertRaises(ValueError):
            pushforward({2: 1}, iter([(), ()]))

    def test_syntax_independent_of_state(self):
        for bad in (("unknown", 0), ("succ", False), ("up", 2.0), ("down", 4)):
            word = (("pred", 0), bad)
            with self.assertRaises(ValueError):
                basis_word(1, word)
            with self.assertRaises(ValueError):
                inverse_word(word)
            with self.assertRaises(ValueError):
                pushforward({}, [word])

    def test_probability_domain(self):
        for t in ((), ((),), ((0,),), ((-1, 2),), ((1,), (0, 0)), ((1.0,),)):
            with self.assertRaises(ValueError):
                chi2_table(t)
        self.assertEqual(chi2_table(((1, 0),)), 1)
        self.assertEqual(chi2_table(((Q(1, 2), Q(1, 2)),)), 0)

    def test_cyclic_pairs_against_modular_indexing(self):
        defect = runpy.run_path(str(PACKETS / "principia_anuli/anuli_core.py"))["block_product_defect"]
        for n in range(1, 6):
            for x in product(range(2), repeat=n):
                for k in range(1, 9):
                    blocks = [tuple(x[(i+j) % n] for j in range(k)) for i in range(n)]
                    pairs = Counter((v, blocks[(i+k) % n]) for i, v in enumerate(blocks))
                    m = Counter(blocks)
                    bad = sum(n*pairs[u, v] != m[u]*m[v] for u in m for v in m)
                    self.assertEqual(defect(x, k), (bad, n))
        with self.assertRaises(ValueError):
            defect([0], 1, cyclic=False)

    def test_invalid_rails(self):
        lab = runpy.run_path(str(PACKETS / "principia_portarum/portarum_core.py"))
        self.assertEqual(lab["best_window_success"]((0, 1), 3), 1)
        self.assertEqual(lab["best_window_success"]((0, 1), 0), Q(1, 2))
        with self.assertRaises(ValueError):
            lab["best_window_success"]((0, 1), 2, False)
        for h, b in ((1, 1), (0, 2), (5, -1)):
            with self.assertRaises(ValueError):
                lab["rail_coordinates"](h, b)
        with self.assertRaises(ValueError):
            lab["mult_order"](16, 4)
        self.assertEqual(lab["rail_coordinates"](-48, 2), (-3, 4))

    def test_converse_reduction_including_even_targets(self):
        for n in range(1, 4100):
            if n % 3:
                k, = [j for j in range(1, 7) if (n << j) % 9 == 1]
                m = ((n << k) - 1) // 3
                self.assertEqual(m % 6, 3)
                y = 3*m + 1
                for _ in range(k):
                    self.assertEqual(y % 2, 0)
                    y //= 2
                self.assertEqual(y, n)

    def test_large_first_hit_words_do_not_bound_universal_search(self):
        for k in (2, 4, 6, 8, 10):
            exponent = 3**(k-1)
            q, remainder = divmod((1 << exponent) + 1, 3**k)
            self.assertEqual((remainder, q % 3), (0, 1))
            seed = (q << k) - 1
            self.assertEqual(seed % 12, 3)
            word = (1,)*(k-1) + (exponent + 1,)
            self.assertEqual(actual_word(seed, k), (word, 1))
            self.assertEqual(word_seed(word), seed)
            self.assertGreater(actual_word(seed, k-1)[1], 1)
            self.assertEqual(actual_step(1), (2, 1))
