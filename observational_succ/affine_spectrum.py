"""Dense frequency charts and finite trace controls for docs/ascensio/SPECTRUM.md."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd

from .diagonal_adele_zeta import valuation
from .marked_affine import Affine23, S
from .tate_lattice_descent import RationalSChart, s_unit


@dataclass(frozen=True)
class Frequency:
    """The unit shell, split into a quotient coordinate and countable sheets."""
    cell: RationalSChart
    sheet: int
    slot: int
    dilation: Q

    def __post_init__(self):
        if (not isinstance(self.cell, RationalSChart) or self.cell.primes != S
                or self.cell.gauge() != 0 or type(self.sheet) is not int
                or type(self.slot) is not int or self.slot not in (0, 1)
                or type(self.dilation) not in (int, Q) or self.dilation <= 0
                or not s_unit(Q(self.dilation), S)):
            raise ValueError("a canonical cell, integral sheet, slot and positive unit required")
        object.__setattr__(self, "dilation", Q(self.dilation))

    @staticmethod
    def slots(cell: RationalSChart) -> tuple[int, ...]:
        return tuple(i for i in range(6)
                     if all((x.numerator + i*x.denominator) % p
                            for p, x in zip(S, cell.loc)))

    @classmethod
    def split(cls, x: RationalSChart) -> Frequency:
        if x.primes != S or not all(x.loc):
            raise ValueError("outside the conull two-unit chart")
        v = Q(2)**(-valuation(x.loc[0], 2)) * Q(3)**(-valuation(x.loc[1], 3))
        y = x.scale(v, require_automorphism=True)
        cell = y.canonical()
        shift = y.gauge()
        if shift.denominator != 1:
            raise ArithmeticError("unit shell has nonintegral lattice coordinate")
        sheet, residue = divmod(int(shift), 6)
        return cls(cell, sheet, cls.slots(cell).index(residue), v)

    def join(self) -> RationalSChart:
        residue = self.slots(self.cell)[self.slot]
        y = self.cell.diagonal_shift(6*self.sheet + residue)
        return y.scale(1/self.dilation, require_automorphism=True)

    def pull(self, g: Affine23) -> tuple[Q, Frequency]:
        """Fourier-side action on functions. Return multiplier in turns and argument."""
        a = g.affine
        phase = self.cell.character_phase(-a.offset / self.dilation)
        return phase, Frequency(self.cell, self.sheet, self.slot, self.dilation / a.slope)


def fixed_count(g: Affine23, modulus: int) -> int:
    """Unnormalized permutation trace in the full finite common-history action."""
    if type(modulus) is not int or modulus < 2 or gcd(modulus, 6) != 1:
        raise ValueError("modulus must be prime to six and greater than one")
    a = g.affine
    d = gcd(modulus, (a.slope-1).numerator)
    return d if a.offset.numerator % d == 0 else 0
