"""Source-marked affine transport on the dense RationalSChart for S = (2, 3).

A Transport is an arrow of the action groupoid. A MarkedPath retains the raw
chronology, even formal inverse pairs. Only replay checks forward legality.
Matching external evidence requires a separate test on the same source.
Mathematical statements and limits are in docs/ascensio/AFFINE.md.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q

from . import cucc
from .diagonal_adele_zeta import valuation
from .tate_lattice_descent import RationalSChart, s_integer

S = (2, 3)
Word = tuple[int, ...]
Report = tuple[str, int, int, int, int]


def _word(word: Word) -> None:
    if type(word) is not tuple or any(type(a) is not int or not a for a in word):
        raise ValueError("signed nonzero valuation labels required")


def _chart(point: RationalSChart) -> None:
    if not isinstance(point, RationalSChart) or point.primes != S:
        raise ValueError("a lifted (2, 3) chart is required")


def diagonal(x: int | Q, source_id: str, epoch: int) -> RationalSChart:
    """Keep the lift. In particular do not canonicalize an integer seed."""
    return RationalSChart(S, x, (x, x), source_id, epoch)


def converse(word: Word) -> Word:
    _word(word)
    return tuple(-a for a in reversed(word))


def substitute(word: Word) -> Word:
    """CA-02 on positive letters, extended to formal inverses in reverse order."""
    _word(word)
    result = []
    for a in word:
        block = (2,) + (1,) * (abs(a) - 1)
        result.extend(block if a > 0 else converse(block))
    return tuple(result)


@dataclass(frozen=True)
class Affine23:
    """Unique signed coordinates for x ↦ (3**n x + C) / 2**V."""

    n: int = 0
    V: int = 0
    C: Q = Q()

    def __post_init__(self) -> None:
        if type(self.n) is not int or type(self.V) is not int:
            raise ValueError("unwrapped integral exponents required")
        if type(self.C) not in (int, Q) or not s_integer(self.C, S):
            raise ValueError("carry outside Z[1/6]")
        object.__setattr__(self, "C", Q(self.C))

    @property
    def affine(self) -> cucc.Affine:
        scale = Q(2)**self.V
        return cucc.Affine(Q(3)**self.n / scale, self.C / scale)

    def then(self, later: Affine23) -> Affine23:
        return Affine23(self.n + later.n, self.V + later.V,
                        Q(3)**later.n * self.C + Q(2)**self.V * later.C)

    def inverse(self) -> Affine23:
        return Affine23(-self.n, -self.V, -self.C / (Q(3)**self.n * Q(2)**self.V))

    @classmethod
    def word(cls, labels: Word) -> Affine23:
        """A negative label -a denotes the formal inverse of T_a."""
        _word(labels)
        action = cls()
        for a in labels:
            step = cls(1, abs(a), 1)
            action = action.then(step if a > 0 else step.inverse())
        return action

    @classmethod
    def parity(cls, bits: tuple[int, ...]) -> Affine23:
        """Shortened Oily-Macaroni chart, allowing cuts inside odd-step blocks."""
        if type(bits) is not tuple or any(type(b) is not int or b not in (0, 1) for b in bits):
            raise ValueError("exact parity tape required")
        action = cls()
        for b in bits:
            action = action.then(cls(b, 1, b))
        return action

    @property
    def longitudes(self) -> tuple[int, int]:
        """Unwrapped CA-04 phase exponents for original and substituted ranks."""
        return 3*self.V + 2*self.n, 5*self.V + 3*self.n

    @property
    def moduli(self) -> tuple[Q, Q, Q]:
        """Haar scale factors in real, binary, ternary order."""
        return self.affine.slope, Q(2)**self.V, Q(3)**(-self.n)


@dataclass(frozen=True)
class Transport:
    """Lifted action groupoid arrow in one fixed source and epoch."""

    start: RationalSChart
    action: Affine23 = Affine23()

    def __post_init__(self) -> None:
        _chart(self.start)
        if not isinstance(self.action, Affine23):
            raise ValueError("exact affine action required")

    @property
    def end(self) -> RationalSChart:
        a = self.action.affine
        return self.start.scale(a.slope, require_automorphism=True).diagonal_shift(a.offset)

    def then(self, later: Transport) -> Transport:
        if self.end != later.start:
            raise ValueError("different lifted endpoint, source or epoch")
        return Transport(self.start, self.action.then(later.action))

    def inverse(self) -> Transport:
        return Transport(self.end, self.action.inverse())

    @property
    def deck_shift(self) -> Q:
        """Endpoint gauge change, including the section correction."""
        return self.end.gauge() - self.action.affine.slope * self.start.gauge()


@dataclass(frozen=True)
class MarkedPath:
    """A formal path. Concatenation retains all letters, including backtracks."""

    start: RationalSChart
    labels: Word = ()

    def __post_init__(self) -> None:
        _chart(self.start)
        _word(self.labels)

    @property
    def transport(self) -> Transport:
        return Transport(self.start, Affine23.word(self.labels))

    def then(self, later: MarkedPath) -> MarkedPath:
        if self.transport.end != later.start:
            raise ValueError("different lifted endpoint, source or epoch")
        return MarkedPath(self.start, self.labels + later.labels)

    def converse(self) -> MarkedPath:
        return MarkedPath(self.transport.end, converse(self.labels))

    def replay(self) -> tuple[RationalSChart, ...]:
        """Validate every step from a positive odd diagonal seed."""
        x = self.start.arch
        if (self.start.loc != (x, x) or x.denominator != 1
                or x <= 0 or x.numerator % 2 == 0):
            raise ValueError("a lifted positive odd integer is required")
        y = int(x)
        states = [self.start]
        for label in self.labels:
            a, y = cucc.actual_step(y)
            if a != label:
                raise ValueError("label is not the exact forward valuation")
            states.append(diagonal(y, self.start.source_id, self.start.epoch))
        return tuple(states)

    def matches(self, record: tuple[RationalSChart, ...]) -> bool:
        """Compare with supplied observations. Authenticity is external."""
        return self.replay() == record

    def primitive_cost(self, initial: int | Q) -> tuple[Q, int, int]:
        """AX7, alternative carry primitive along this permissible window.

        Return its terminal value, terminal binary denominator depth and
        initial ternary denominator depth. No historical admission is implied.
        """
        self.replay()
        if type(initial) not in (int, Q) or not s_integer(initial, S) or initial == self.start.arch:
            raise ValueError("a distinct Z[1/6] initial value is required")
        terminal = self.transport.action.affine(initial)
        return terminal, valuation(terminal.denominator, 2), valuation(initial.denominator, 3)

    def reports(self) -> tuple[Report, Report]:
        """CA-05 lawful joint reports. Include the empty odd-state identity."""
        end = self.replay()[-1]
        g = self.transport.action
        L, L1 = g.longitudes
        q, U = divmod(int(self.start.arch)//2, 2**g.V)
        r, W = divmod(int(end.arch)//2, 3**g.n)
        if q != r:
            raise ArithmeticError("the common payload changed")
        key = self.start.source_id, self.start.epoch
        return (*key, L, U, q), (*key, L1, W, q)

    @classmethod
    def from_reports(cls, forward: Report, reciprocal: Report) -> MarkedPath:
        """Partial inverse on the exact arithmetic image, via independent replay."""
        for row in (forward, reciprocal):
            if (type(row) is not tuple or len(row) != 5
                    or any(type(v) is not int or v < 0 for v in row[1:])):
                raise ValueError("unwrapped nonnegative report required")
        source, epoch, L, U, q = forward
        _, _, L1, W, r = reciprocal
        V, n = 2*L1 - 3*L, 5*L - 3*L1
        if (forward[:2] != reciprocal[:2] or q != r or not 0 <= n <= V
                or (n == 0 and V != 0) or U >= 2**V or W >= 3**n):
            raise ValueError("incompatible context, payload, ranks or addresses")
        seed = 2*(q * 2**V + U) + 1
        start = diagonal(seed, source, epoch)
        labels, _ = cucc.actual_word(seed, n)
        path = cls(start, labels)
        if path.reports() != (forward, reciprocal):
            raise ValueError("outside the joint arithmetic image")
        return path


def odometer_split(values: tuple[int | Q, ...]) -> tuple[Q, tuple[Q, ...]]:
    """Average and minimum-action current of a locally constant unit-step tape.

    The period must divide a power of 6. The returned j satisfies
    j[i] - j[i-1] = values[i] - average with cyclic indexing.
    """
    if (type(values) is not tuple or not values or not s_integer(Q(1, len(values)), S)
            or any(type(v) not in (int, Q) or not s_integer(v, S) for v in values)):
        raise ValueError("Z[1/6] values on a nonempty 2,3-smooth period required")
    mean = sum(values, Q()) / len(values)
    total = Q()
    partial = []
    for value in values:
        total += value - mean
        partial.append(total)
    center = sum(partial, Q()) / len(values)
    return mean, tuple(v - center for v in partial)
