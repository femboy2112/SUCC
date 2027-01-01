"""Exact modular-curve address model for the shortened Collatz clock.

See research/2026-12-27/principia_quarticae_causalis/README.md.
All computations use integer/Fraction arithmetic. The modular curves and their
maps are justified in the manuscript, not inferred from a graph rendering.
A finite CRT witness is not an attestation of a selected integer.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from .black_sun_collatz import shortcut_step
from .cucc import Context
from .ascensio_observers import gamma, first_birth, talisman_history, talisman_turn


def _integer(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError("integer below required bound")


def _word(bits):
    if type(bits) is not tuple or any(type(b) is not int or b not in (0, 1) for b in bits):
        raise ValueError("immutable chronological binary word required")


def tower_modulus(depth: int) -> int:
    _integer(depth)
    return 7 * 6**depth


def cusp_address(seed: int, depth: int) -> int:
    _integer(seed, 1)
    return seed % tower_modulus(depth)


def refined_step(r: int, fine: int, coarse: int) -> int:
    """A paid cusp report at fine >= 2*coarse determines the next coarse report."""
    _integer(fine, 1)
    _integer(coarse, 1)
    _integer(r)
    if r >= fine or fine % (2 * coarse):
        raise ValueError("canonical residue and one paid binary digit required")
    return ((1 + 2 * (r & 1)) * r + (r & 1)) // 2 % coarse


def literal_history(seed: int, steps: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    _integer(seed, 1)
    _integer(steps)
    states, bits = [seed], []
    for _ in range(steps):
        bits.append(states[-1] & 1)
        states.append(shortcut_step(states[-1]))
    return tuple(states), tuple(bits)


@dataclass(frozen=True)
class WordMark:
    bits: tuple[int, ...]

    def __post_init__(self):
        _word(self.bits)

    @property
    def matrix(self) -> tuple[int, int, int, int]:
        """Chronological product A_last ... A_first; full signed-free carry."""
        a, b, d = 1, 0, 1
        for bit in self.bits:
            a, b, d = (1 + 2*bit)*a, (1 + 2*bit)*b + bit*d, 2*d
        return a, b, 0, d

    @property
    def carry(self) -> int:
        return self.matrix[1]

    def then(self, later: WordMark) -> WordMark:
        return WordMark(self.bits + later.bits)

    def conjugate_basis_certificate(self) -> bool:
        """6 A E_ij A^-1 and 6 A^-1 E_ij A integral for elementary branches."""
        for bit in self.bits:
            a, b, _, d = WordMark((bit,)).matrix
            A = ((Q(a), Q(b)), (Q(0), Q(d)))
            inverse = ((1/Q(a), -Q(b, a*d)), (Q(0), 1/Q(d)))
            for U, V in ((A, inverse), (inverse, A)):
                for i in range(2):
                    for j in range(2):
                        for r in range(2):
                            for s in range(2):
                                if (6*U[r][i]*V[j][s]).denominator != 1:
                                    return False
        return True


def _crt(a: int, m: int, b: int, n: int) -> int:
    if gcd(m, n) != 1:
        raise ValueError("coprime private banks required")
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n) if n != 1 else a % m


def _strip(n: int, primes: tuple[int, ...]) -> int:
    for p in primes:
        while n % p == 0:
            n //= p
    return n


@dataclass(frozen=True)
class PrimeSeam:
    """Finite bank: primes below 7, 7-power seam, primes above 7.

    The low bank pays one factor of 2 per tick. The word is public and marked.
    This is a finite congruence source, not the identity of an actual seed.
    """
    low: int
    seam: int
    high: int

    def __post_init__(self):
        for v in (self.low, self.seam, self.high):
            _integer(v, 1)
        if (_strip(self.low, (2, 3, 5)) != 1 or self.seam < 7 or
                _strip(self.seam, (7,)) != 1 or gcd(self.high, 210) != 1):
            raise ValueError("bank factors must belong to their declared sectors")

    @property
    def modulus(self):
        return self.low*self.seam*self.high


@dataclass(frozen=True)
class SectorReport:
    context: Context
    bank: PrimeSeam
    side: str
    word: tuple[int, ...]
    private: tuple[int, ...]
    shared: tuple[int, ...]

    def __post_init__(self):
        if not isinstance(self.context, Context) or not isinstance(self.bank, PrimeSeam):
            raise ValueError("native context and prime bank required")
        _word(self.word)
        if self.side not in ("low", "high") or type(self.private) is not tuple or type(self.shared) is not tuple:
            raise ValueError("typed immutable sector tapes required")
        if len(self.private) != len(self.word)+1 or len(self.shared) != len(self.private):
            raise ValueError("one state per chronological endpoint required")
        if self.bank.low % 2**len(self.word):
            raise ValueError("low bank lacks binary precision")
        for i, (x, z) in enumerate(zip(self.private, self.shared)):
            m = self.bank.low//2**i if self.side == "low" else self.bank.high
            if type(x) is not int or not 0 <= x < m or type(z) is not int or not 0 <= z < self.bank.seam:
                raise ValueError("noncanonical residue")
            if i == len(self.word):
                continue
            bit = self.word[i]
            if self.side == "low":
                if bit != x % 2:
                    raise ValueError("hidden/illegal parity word")
                y = ((1+2*bit)*x+bit)//2 % (m//2)
            else:
                y = ((1+2*bit)*x+bit)*pow(2, -1, m) % m if m != 1 else 0
            w = ((1+2*bit)*z+bit)*pow(2, -1, self.bank.seam) % self.bank.seam
            if self.private[i+1] != y or self.shared[i+1] != w:
                raise ValueError("transport/carry mismatch")


def report(seed: int, steps: int, bank: PrimeSeam, context: Context, side: str) -> SectorReport:
    _integer(steps)
    if not isinstance(bank, PrimeSeam) or side not in ("low", "high") or bank.low % 2**steps:
        raise ValueError("typed bank, side and paid binary depth required")
    states, word = literal_history(seed, steps)
    return SectorReport(context, bank, side, word,
                        tuple(x % (bank.low//2**i if side == "low" else bank.high)
                              for i, x in enumerate(states)),
                        tuple(x % bank.seam for x in states))


def sew_reports(left: SectorReport, right: SectorReport) -> int:
    """Canonical positive representative of the unique compatible seed class.

    The context, word and entire seam tape are required. Returns a possible
    witness, not an alleged actual occurrence of the supplied source.
    """
    if (left.side != "low" or right.side != "high" or left.context != right.context
            or left.bank != right.bank or left.word != right.word or left.shared != right.shared):
        raise ValueError("incompatible history seam")
    b = left.bank
    r = _crt(left.private[0], b.low, left.shared[0], b.seam)
    r = _crt(r, b.low*b.seam, right.private[0], b.high)
    x = r or b.modulus
    if (report(x, len(left.word), b, left.context, "low") != left or
            report(x, len(left.word), b, left.context, "high") != right):
        raise AssertionError("the finite CRT witness failed literal replay")
    return x


def affine_word_mod(mark: WordMark, m: int) -> tuple[int, int]:
    """Slope, translation of marked affine map at an odd conductor."""
    _integer(m, 3)
    if m % 2 == 0:
        raise ValueError("division by 2 requires a unit")
    a, b, _, d = mark.matrix
    inv = pow(d, -1, m)
    return a*inv % m, b*inv % m


def affine_group_mod(m: int) -> frozenset[tuple[int, int]]:
    """Image of formal branch products (NOT all words legal on a fixed seed)."""
    _integer(m, 5)
    if gcd(m, 6) != 1:
        raise ValueError("good-prime conductor required")
    half = pow(2, -1, m)
    generators = ((half, 0), (3*half % m, half))
    seen, pending = {(1, 0)}, [(1, 0)]
    while pending:
        a, b = pending.pop()
        for c, d in generators:
            g = (c*a % m, (c*b+d) % m)
            if g not in seen:
                seen.add(g)
                pending.append(g)
    return frozenset(seen)


def seven_log_two(depth: int) -> int:
    """Unique u mod 6*7^(depth-1) with 3**u == 2 mod 7**depth."""
    _integer(depth, 1)
    u, order, mod = 2, 6, 7
    for _ in range(1, depth):
        mod *= 7
        u, = (u+t*order for t in range(7) if pow(3, u+t*order, mod) == 2)
        order *= 7
    return u


def borwein_deficit(m: int) -> Q:
    _integer(m, 2)
    return Q(m, 4)*max(Q(0), Q(1, m)-Q(1, 6))**3


def canonical_vertex(a: int, c: int) -> tuple[int, int]:
    a, c = a % 7, c % 7
    if (a, c) == (0, 0):
        raise ValueError("nonzero vector required")
    return min((a, c), ((-a) % 7, (-c) % 7))


def farey_map():
    """Klein {3,7} map: vectors up to sign (not projective scaling)."""
    vertices = sorted({canonical_vertex(a, c) for a in range(7) for c in range(7)
                       if a or c})
    def adjacent(u, v):
        return (u[0]*v[1]-u[1]*v[0]) % 7 in (1, 6)
    edges = tuple((u, v) for u, v in combinations(vertices, 2) if adjacent(u, v))
    faces = tuple((u, v, w) for u, v, w in combinations(vertices, 3)
                  if adjacent(u, v) and adjacent(v, w) and adjacent(w, u))
    return tuple(vertices), edges, faces


def inverse_tree(depth: int) -> tuple[tuple[tuple[int, ...], ...], tuple[tuple[int, int, int, int], ...]]:
    """BFS from 1, trim first-hit cycle. Edges are (child,parent,bit,depth)."""
    _integer(depth)
    levels, edges, seen = [(1,)], [], {1}
    for t in range(1, depth+1):
        level = []
        for y in levels[-1]:
            options = [(2*y, 0)]
            if (2*y-1) % 3 == 0:
                options.append(((2*y-1)//3, 1))
            for x, bit in options:
                if x > 0 and x not in seen:
                    seen.add(x)
                    level.append(x)
                    edges.append((x, y, bit, t))
        levels.append(tuple(level))
    return tuple(levels), tuple(edges)


def gamma_port(values: tuple[int, ...], order: int, modulus: int) -> tuple[int, ...]:
    """Native forward rho=16 Gamma on an integer lane with constant precision."""
    if type(order) is not int or any(type(v) is not int for v in values):
        raise ValueError("integral shape and payload required")
    _integer(modulus, 1)
    out = gamma(values, order, 16)
    if any(x.denominator != 1 for x in out):
        raise AssertionError("integral shape failed")
    return tuple(int(x) % modulus for x in out)


def talisman_port(epoch: int, prime: int, depth: int, payload: int) -> int:
    """Actual scaled TL admission and paired turn of a supplied integer payload."""
    if type(payload) is not int or first_birth(prime, depth) > epoch:
        raise ValueError("unpaid port or noninteger payload")
    offset, conductor = talisman_history(epoch)[-1]
    mod = prime**depth
    if conductor % mod:
        raise AssertionError("historical conductor missing admitted port")
    difference = (talisman_turn(offset+payload, mod) - talisman_turn(offset, mod)) % 1
    value = difference*mod
    if value.denominator != 1:
        raise AssertionError("nonintegral paired turn")
    return int(value)


def quadratic_sign(a: int, p: int) -> int:
    """Nonzero quadratic sign at one of the three declared prime clocks."""
    if p not in (5, 7, 11) or type(a) is not int or a % p == 0:
        raise ValueError("unit at a declared 5/7/11 port required")
    return 1 if pow(a, (p-1)//2, p) == 1 else -1


def slope_triad(m: int, k: int) -> tuple[int, int, int]:
    """Literal signed quadratic reports of 3**k / 2**m at (5,7,11)."""
    if type(m) is not int or type(k) is not int:
        raise ValueError("integer signed ranks required")
    return tuple(quadratic_sign(pow(3,k,p)*pow(2,-m,p),p) for p in (5,7,11))


def carry_interval(m: int, k: int) -> tuple[int, int]:
    """Exact min/max over length-m words with k ones; not a cycle test."""
    _integer(m)
    _integer(k)
    if k > m:
        raise ValueError("unrealizable rank")
    lo = 3**k-2**k
    return lo, 2**(m-k)*lo


def decode_carry(m: int, k: int, carry: int) -> WordMark:
    """Recover all bit positions from ranks and full integer carry; reject ghosts."""
    lo, hi = carry_interval(m,k)
    if type(carry) is not int or not lo <= carry <= hi:
        raise ValueError("carry outside rank interval")
    bits = [0]*m
    last = -1
    tail = carry
    for remaining in range(k-1,-1,-1):
        if tail <= 0:
            raise ValueError("missing carry atom")
        j = (tail & -tail).bit_length()-1
        if not last < j < m:
            raise ValueError("invalid chronological position")
        bits[j]=1
        tail -= 2**j*3**remaining
        last = j
    if tail:
        raise ValueError("unspent carry")
    mark = WordMark(tuple(bits))
    if mark.carry != carry:
        raise ValueError("carry replay failed")
    return mark


def recover_carry(m: int, k: int, residue: int, modulus: int) -> WordMark:
    """Bounded lift from a residue; no hidden-word reconstruction without precision."""
    lo,hi = carry_interval(m,k)
    _integer(modulus,1)
    _integer(residue)
    if residue >= modulus or modulus <= hi-lo:
        raise ValueError("noncanonical residue or insufficient unwrapping precision")
    c = lo+(residue-lo)%modulus
    return decode_carry(m,k,c)
