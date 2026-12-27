"""Finite hostile controls for the ASC-F7 displacement proof."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from unittest import TestCase

from observational_succ.ascensio_frontiers import binary_deck_lags, deck_block_error


def _literal_derivative(i):
    # Differentiate the geometric expansions of the four signed poles.
    return sum(Q((i+1)*16**j*c*(-8)**(i+1), (-8*j-d)**(i+2))
               for j in range(2)
               for c, d in ((4, 7), (-2, 4), (-1, 3), (-1, 2)))


def _clock(x, modulus):
    # The infinite binary sum terminates modulo the declared precision.
    y, scale = 0, 1
    while scale < modulus:
        num = 120*x*x - 89*x + 16
        den = (2*x-1)*(4*x-1)*(8*x-7)*(8*x-3)
        y += scale * num * pow(den, -1, modulus)
        scale *= 16
        x -= 1
    return y % modulus


def _apply(word, x, bits):
    """Evaluate powers by bit lifting the actual clock, without jet truncation."""
    mod = 1 << bits
    for i, exponent in reversed(word):
        target = (_clock(x+i, mod) + exponent) % mod
        y = 0
        for j in range(bits):
            if (_clock(y, mod) ^ target) & (1 << j):
                y += 1 << j
        if _clock(y, mod) != target:
            raise ArithmeticError("clock inverse failed")
        x = (y-i) % mod
    return x


def _inverse(word):
    return tuple((i, -e) for i, e in reversed(word))


def _split(kind, m):
    a, b, gain = {"A": ("A", "B", 0), "C": ("B", "C", 0), "B": ("A", "C", 1)}[kind]
    u = (m-gain)//2
    return (a, u), (b, m-gain-u)


def _word(kind, m):
    if m <= 24:
        if kind == "A":
            return ((0, 1 << m),)
        if kind == "B":
            return ((1, 1 << (m-3)), (0, -(1 << (m-3))))
        return tuple((i, c << (m-5)) for i, c in enumerate((1, 10, -3)))
    a, b = (_word(*part) for part in _split(kind, m))
    return a + b + _inverse(a) + _inverse(b)


@lru_cache(maxsize=None)
def _length(kind, m):
    if m <= 24:
        return sum(abs(c) for _, c in _word(kind, m))
    return 2*sum(_length(*part) for part in _split(kind, m))


class DeckJetTests(TestCase):
    def test_literal_signed_poles_and_shifted_jets(self):
        derivative = []
        for i in range(16):
            x = _literal_derivative(i)
            derivative.append(x.numerator * pow(x.denominator, -1, 128) % 128)
        self.assertEqual(derivative, [91, 84, 44, 32, 80, 64, 64] + [0]*9)
        v = [83, 12, 36, 64, 32]
        for j in range(16):
            self.assertEqual(sum(a*derivative[j-i] for i, a in enumerate(v) if i <= j) % 128,
                             int(j == 0))
        shifted = [[sum(v[j]*comb(j, i)*d**(j-i) for j in range(i, 5))
                    for i in range(5)] for d in range(3)]
        self.assertEqual([(b-a) % 128 for a, b, _ in zip(*shifted)], [16, 8, 0, 0, 0])
        self.assertEqual([(a+10*b-3*c) % 128 for a, b, c in zip(*shifted)],
                         [64, 0, 32, 0, 0])

    def test_clock_lift_and_seed_commutators(self):
        for n, lag in enumerate(binary_deck_lags(7)):
            self.assertEqual(_apply(((0, 1),), n, 7), (n+lag) % 128)
        for m in (12, 25, 26, 51):
            for kind in "ABC":
                word = _word(kind, m)
                self.assertEqual(sum(abs(e) for _, e in word), _length(kind, m))
                for x in (0, 1, 6, 19):
                    target = (x + (1 << m) * (1 if kind == "A" else x)) % (1 << (m+1))
                    self.assertEqual(_apply(word, x, m+1), target)
                if m > 24:
                    # For F(x)=x all three generators coincide. The entire
                    # commutator would be invisible even in the A direction.
                    self.assertEqual(sum(e for _, e in word), 0)

    def test_length_and_real_bound(self):
        total = 4095
        for k in range(12, 1025):
            self.assertLessEqual(total, (1 << 14)*k**3)
            for kind in "ABC":
                self.assertLessEqual(_length(kind, k), (1 << 15)*(k-1)**2)
            total += _length("A", k)
        self.assertLessEqual(Q(64**3, 2**64), Q(1, 2**30))
        # Check the telescoping generator estimate on a literal small block.
        from observational_succ.bbp_natural_carrier import orbit_prefix
        from observational_succ.duck_bbp_fourier import circle_distance

        k = 6
        size = 1 << k
        lags = binary_deck_lags(k)
        f = tuple(s.rational/16 % 1 for s in orbit_prefix(size+1)[1:])
        for i in range(3):
            cost = sum(circle_distance(f[(n+3) % size], f[(n+3+lags[(n+1+i) % size]) % size])
                       for n in range(size))/size
            self.assertLessEqual(cost, 16**(3-i)*deck_block_error(k)
                                 + Q(2*(16**(3-i)-1), 15*size))
