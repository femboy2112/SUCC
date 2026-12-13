"""CUCC: finite source-marked correspondence and exact Collatz calibration.

No physical access, universal descent or BBP cancellation is implied.  The
source mark is a declared contract, not authentication of an external world.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from typing import Hashable, Mapping


@dataclass(frozen=True)
class Context:
    source: str
    version: str
    basis: str

    def __post_init__(self):
        if any(not isinstance(s, str) or not s for s in
               (self.source, self.version, self.basis)):
            raise ValueError('source, version and basis required')


@dataclass(frozen=True)
class CouplingSheet:
    context: Context
    # Each actual/declared carrier mark occurs exactly once.
    rows: tuple[tuple[Hashable, Hashable, Hashable], ...]

    def __post_init__(self):
        if not isinstance(self.context, Context) or type(self.rows) is not tuple or not self.rows:
            raise ValueError('nonempty immutable source table required')
        if any(type(r) is not tuple or len(r) != 3 for r in self.rows):
            raise ValueError('rows must be (world, SUCC, FUCC)')
        if len({w for w, _, _ in self.rows}) != len(self.rows):
            raise ValueError('duplicate world marks')
        hash(self.rows)

    @property
    def edges(self):
        return frozenset((s, f) for _, s, f in self.rows)

    def joint(self, context: Context, weights: Mapping):
        if context != self.context or set(weights) != {w for w, _, _ in self.rows}:
            raise ValueError('wrong context or incomplete carrier law')
        if any(type(v) not in (int, Q) or v < 0 for v in weights.values()):
            raise ValueError('exact nonnegative probabilities required')
        if sum(weights.values(), Q(0)) != 1:
            raise ValueError('law must be normalized')
        result = dict.fromkeys(self.edges, Q(0))
        for w, s, f in self.rows:
            result[s, f] += Q(weights[w])
        return result

    def cycle_rank(self):
        """Dimension of signed joint changes invisible to both marginals."""
        parent = {}
        def find(v):
            parent.setdefault(v, v)
            while parent[v] != v:
                v = parent[v]
            return v
        for s, f in self.edges:
            parent[find((0, s))] = find((1, f))
        c = len({find(v) for v in parent})
        return len(self.edges) - len(parent) + c

    def signed_marginals(self, law: Mapping):
        if set(law) != self.edges or any(type(v) not in (int, Q) for v in law.values()):
            raise ValueError('complete exact edge array required')
        left, right = defaultdict(Q), defaultdict(Q)
        for (s, f), v in law.items():
            left[s] += v
            right[f] += v
        return dict(left), dict(right)

    def invisible(self, difference: Mapping):
        return all(v == 0 for m in self.signed_marginals(difference) for v in m.values())


@dataclass(frozen=True)
class Affine:
    slope: Q
    offset: Q

    def __post_init__(self):
        if any(type(v) not in (int, Q) for v in (self.slope, self.offset)) or self.slope <= 0:
            raise ValueError('positive exact affine map required')
        object.__setattr__(self, 'slope', Q(self.slope))
        object.__setattr__(self, 'offset', Q(self.offset))

    def __call__(self, x):
        if type(x) not in (int, Q):
            raise ValueError('exact rational input required')
        return self.slope*x + self.offset

    def after(self, earlier: Affine):
        return Affine(self.slope*earlier.slope, self(earlier.offset))

    def inverse(self):
        return Affine(1/self.slope, -self.offset/self.slope)


def branch(a):
    if type(a) is not int or a < 1:
        raise ValueError('positive integral valuation required')
    return Affine(Q(3, 2**a), Q(1, 2**a))


def word_map(word):
    result = Affine(Q(1), Q(0))
    for a in word:
        result = branch(a).after(result)
    return result


def residue(q, depth):
    if type(depth) is not int or depth < 0 or type(q) not in (int, Q):
        raise ValueError('exact ternary aperture required')
    q, modulus = Q(q), 3**depth
    if q.denominator % 3 == 0:
        raise ValueError('nonintegral ternary input')
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def word_seed(word):
    """Unique positive odd representative mod 2**(K+1) for an exact word."""
    word = tuple(word)
    A = word_map(word)
    K, m = sum(word), len(word)
    modulus = 2**(K+1)
    C = A.offset * 2**K
    if C.denominator != 1:
        raise ArithmeticError('nonintegral numerator')
    return ((2**K-int(C))*pow(3**m, -1, modulus)) % modulus


def actual_step(x):
    if type(x) is not int or x < 1 or x % 2 == 0:
        raise ValueError('positive odd seed required')
    y = 3*x+1
    a = (y & -y).bit_length()-1
    return a, y >> a


def actual_word(x, length):
    if type(length) is not int or length < 0:
        raise ValueError('nonnegative word length required')
    if type(x) is not int or x < 1 or x % 2 == 0:
        raise ValueError('positive odd seed required')
    w = []
    for _ in range(length):
        a, x = actual_step(x)
        w.append(a)
    return tuple(w), x


def recover_prefix(endpoint, suffix, prefix_depth):
    """Recover prefix offset mod 3**prefix_depth from the marked suffix."""
    if type(prefix_depth) is not int or prefix_depth < 0:
        raise ValueError('nonnegative integral prefix depth required')
    suffix = tuple(suffix)
    A = word_map(suffix)
    total = 3**(prefix_depth + len(suffix))
    if type(endpoint) is not int or not 0 <= endpoint < total:
        raise ValueError('endpoint outside declared aperture')
    diff = (endpoint-residue(A.offset, prefix_depth+len(suffix))) % total
    scale = 3**len(suffix)
    if diff % scale:
        raise ValueError('incompatible suffix')
    return (diff//scale * 2**sum(suffix)) % (3**prefix_depth)
