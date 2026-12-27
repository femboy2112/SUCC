"""Explicit finite chart for AS-5, in the affine action of AS-1 and AS-2."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd

from .marked_affine import Affine23


def _positive(value):
    if type(value) is not int or value < 1:
        raise ValueError("positive integer required")


def chart_threshold(radius: int) -> int:
    """A strict sufficient bound on the modulus for the prescribed anchor."""
    _positive(radius)
    q = 6**(4*radius)
    b = 2*radius*q
    return (2*b*q+1)*q + 2*b*q


def exceptional_count_bound(radius: int) -> int:
    """Upper bound on the number of unusable anchors, possibly vacuous."""
    _positive(radius)
    n = 4*radius
    b = 2*radius*6**n
    return (2*b+1) * (n+2**(n+1)-1) * (n+(3**(n+1)-1)//2)


def _mod(value: Q, modulus: int) -> int:
    return value.numerator*pow(value.denominator, -1, modulus) % modulus


@dataclass(frozen=True)
class SpectralWindow:
    """Coordinates of g^(-1) in the full permutation representation.

    This realizes the finite part of the regular action around one address.
    It is a representation chart, never a forward Collatz execution.
    """
    radius: int
    modulus: int

    def __post_init__(self):
        _positive(self.modulus)
        if gcd(self.modulus, 6) != 1 or self.modulus <= chart_threshold(self.radius):
            raise ValueError("need a modulus prime to six above the chart threshold")

    @property
    def anchor(self) -> int:
        q = 6**(4*self.radius)
        return (4*self.radius*q*q+1)*pow(6, -2*self.radius, self.modulus) % self.modulus

    def address(self, g: Affine23) -> int:
        """Image of g inverse at the anchor. Reject elements outside F_(2r)."""
        n = 2*self.radius
        if not isinstance(g, Affine23) or abs(g.n) > n or abs(g.V) > n:
            raise ValueError("outside the slope range")
        action = g.affine
        k = action.offset*6**n
        if k.denominator != 1 or abs(k) > n*36**n:
            raise ValueError("outside the translation grid")
        return _mod((self.anchor - action.offset)/action.slope, self.modulus)

    def error_cap(self, first_moment: Q) -> Q:
        """Hausdorff upper bound given a certified word-length first moment."""
        if type(first_moment) not in (int, Q) or first_moment < 0:
            raise ValueError("nonnegative rational moment required")
        return 2*Q(first_moment)/self.radius
