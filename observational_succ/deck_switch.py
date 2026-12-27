"""Two adjacent projections of the original BBP chronology (ASC-F5).

All cost and variance calculations are exact. Time indices in the public
permutation are 1..2**bits, including the final representative of zero.
"""
from dataclasses import dataclass
from fractions import Fraction as Q

from .ascensio_frontiers import binary_deck_lags
from .bbp_natural_carrier import orbit_prefix
from .duck_bbp_fourier import circle_distance


def deck_permutation(bits: int) -> tuple[int, ...]:
    """J_k(n) at slot n-1, for a complete binary block."""
    lags = binary_deck_lags(bits)
    size = len(lags)
    return tuple(1 + (i + lags[(i + 1) % size]) % size for i in range(size))


@dataclass(frozen=True)
class Switch:
    lower_cost: Q
    full_cost: Q
    discrepancy: Q
    no_switch: Q
    second_moment: Q
    steps: int

    @property
    def upper_bound(self) -> Q:
        return self.steps * (self.lower_cost + 2 * self.full_cost) + self.no_switch / 2


def switch_certificate(bits: int, steps: int) -> Switch:
    """Return the raw two-depth quantities of ASC-F5 on the signed source.

    Exponential in bits. For each lower start, record all steps even
    after the first change of half, as required for the second moment.
    """
    if type(bits) is not int or bits < 4 or type(steps) is not int or steps < 1:
        raise ValueError("need integer bits >= 4 and a positive integer step count")
    n = 1 << bits
    lower, full = deck_permutation(bits), deck_permutation(bits + 1)
    u = tuple(state.rational / 16 % 1 for state in orbit_prefix(2 * n + 1)[1:])

    def cost(perm):
        return sum(circle_distance(u[j - 1], u[i] + Q(1, 16))
                   for i, j in enumerate(perm)) / len(perm)

    squares = missed = 0
    for start in range(1, n + 1):
        j, score = start, 1
        for _ in range(steps):
            j = full[j - 1]
            score += 1 if j <= n else -1
        missed += score == steps + 1
        squares += score * score
    gap = sum(circle_distance(u[i], u[i+n]) for i in range(n)) / n
    return Switch(cost(lower), cost(full), gap, Q(missed, n),
                  Q(squares, n * (steps + 1)**2), steps)
