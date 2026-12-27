"""Finite checks for the random words of ASC-F8. See docs/ascensio/MIXING.md."""
from functools import lru_cache
from itertools import combinations
from unittest import TestCase

from tests.test_deck_jets import _apply, _inverse, _length, _word


def _children(kind, d, b):
    left, right, shift = {
        "A": ("A", "B", 0), "B": ("A", "C", 1), "C": ("B", "C", 0)
    }[kind]
    budget = d-1-shift
    m = (budget + b//2)//2
    return (left, m), (right, budget-m)


def _bracket(u, v):
    return u + v + _inverse(u) + _inverse(v)


def _family(kind, d, b, z, *, fixed_left=True):
    """Low parameter bits go left. Use the actual powers of the three P_i."""
    if b == 1:
        return _word(kind, d) if z else ()
    (x, m), (y, n) = _children(kind, d, b)
    a = b//2
    u, v = _word(x, m) if fixed_left else (), _word(y, n)
    first = _family(x, m+1, a, z % (1 << a)) + u
    second = _family(y, n+1+a, a, z >> a) + v
    return _bracket(first, second) + _inverse(_bracket(u, v))


@lru_cache(maxsize=None)
def _max_length(kind, d, b):
    if b == 1:
        return _length(kind, d)
    (x, m), (y, n) = _children(kind, d, b)
    assert min(m, n) >= 12
    a = b//2
    assert min(m+1, n+1+a) >= 16*a
    return (4*(_length(x, m) + _length(y, n))
            + 2*(_max_length(x, m+1, a) + _max_length(y, n+1+a, a)))


class DeckMixingTests(TestCase):
    def test_every_parameter_and_the_missing_leader(self):
        for kind in "ABC":
            d, b = 32, 2
            start = 0 if kind == "A" else 1
            words = [_family(kind, d, b, z) for z in range(4)]
            costs = [sum(abs(e) for _, e in word) for word in words]
            self.assertEqual(max(costs), _max_length(kind, d, b))
            out = [_apply(w, start, d+b) for w in words]
            self.assertEqual(set(out), {start+(j << d) for j in range(4)})
            for i, j in combinations(range(4), 2):
                gap = out[j]-out[i]
                self.assertEqual(gap & -gap, ((j-i) & (i-j)) << d)
        # With no fixed left leader a high-bit change against a zero
        # low parameter is a commutator with the identity.
        bad = _family("A", 32, 2, 2, fixed_left=False)
        self.assertEqual(_apply(bad, 7, 34), 7)

    def test_two_recursive_levels(self):
        # A high parameter bit travels through two right branches.
        w = _family("A", 64, 4, 8)
        self.assertEqual(_apply(w, 6, 68), 6+(8 << 64))

    def test_length_all_scales(self):
        total = (1 << 16)-1
        for r in range(4, 18):
            size = 1 << r
            b = size >> max(4, r.bit_length())
            for d in range(size, 2*size, b):
                self.assertGreaterEqual(d, 16*b)
                cost = _max_length("A", d, b)
                self.assertLessEqual(cost, 196*(1 << 15)*size**2*(r+1))
                total += cost
                self.assertLessEqual(total, (1 << 26)*d**2*(r+1)**2)
