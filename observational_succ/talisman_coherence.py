"""Structural recognition versus marginal statistical pressure.

All claims concern finite, marked arithmetic charts. No selected limit.
The empirical measure is uniform on occurrence marks, not a random source.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd

from observational_succ.duck_bbp import forcing
from observational_succ.talisman_tensor import glue, Report
from observational_succ.talisman_history import atom, refine
from observational_succ.talisman_logarithm import (
    conditional_log_pressure, normalized_kernel, log_energy,
)


@dataclass(frozen=True)
class Split:
    statistical: F
    structural: F
    unresolved: F
    capacity: F
    context_counts: tuple
    refined_counts: tuple


def split(parent, child, structure, m=16, q=F(1, 16), H=8):
    """Same marks, conserved quadratic variance; not a causal forecast.

    S may be known before the observation, hindsight, or even the answer.
    The caller must establish which it is. No independence is assumed.
    """
    W, Y, S = tuple(parent), tuple(child), tuple(structure)
    if not Y or not len(W) == len(Y) == len(S):
        raise ValueError("unmatched occurrence marks")
    if any(type(y) is not int or not 0 <= y < m for y in Y):
        raise ValueError("child outside chart")
    counts, refined = defaultdict(Counter), defaultdict(Counter)
    for w, y, s in zip(W, Y, S):
        counts[w][y] += 1
        refined[w, s][y] += 1
    N = len(Y)
    p0 = conditional_log_pressure(W, Y, m, q, H)
    p1 = conditional_log_pressure(zip(W, S), Y, m, q, H)
    K = normalized_kernel(m, q, H)[0]
    # Independently compute the release and unresolved variance from dipoles.
    k = normalized_kernel(m, q, H)
    gain, residual = F(0), F(0)
    row_potentials = {}
    for (w, s), c in refined.items():
        n, t = sum(c.values()), sum(counts[w].values())
        if len(c) == 1:
            # Exact expansion of F(delta_i-p); reuse common parent potential.
            # Essential for large injective locator controls.
            if w not in row_potentials:
                pot = tuple(sum(F(b,t)*k[(i-j)%m] for j,b in counts[w].items())
                            for i in range(m))
                ene = sum(F(b,t)*pot[i] for i,b in counts[w].items())
                row_potentials[w] = pot, ene
            pot, ene = row_potentials[w]
            gain += F(n,N)*(K-2*pot[next(iter(c))]+ene)
        else:
            x = tuple(F(c[i], n) - F(counts[w][i], t) for i in range(m))
            gain += F(n, N)*log_energy(x, q, H)
            for i, a in c.items():
                for j, b in c.items():
                    residual += F(a*b, N*n)*(K-k[(i-j) % m])
    assert gain == p1-p0 and residual == K-p1
    assert min(p0, gain, residual) >= 0 and p0+gain+residual == K
    assert (residual == 0) == all(len(c) == 1 for c in refined.values())
    return Split(p0, gain, residual, K,
                 tuple((w, tuple(sorted(c.items()))) for w, c in counts.items()),
                 tuple((ws, tuple(sorted(c.items()))) for ws, c in refined.items()))


def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m), 0<=i<n, via Euclidean descent.

    Works for signed a,b; no candidate enumeration.
    """
    if n < 0 or m <= 0:
        raise ValueError("invalid floor-sum domain")
    total = 0
    while True:
        u, a = divmod(a, m)
        v, b = divmod(b, m)
        total += u*n*(n-1)//2 + v*n
        top = a*n+b
        if top < m:
            return total
        n, b = divmod(top, m)
        a, m = m, a


def below(n, modulus, a, b, t):
    """Number of marked i with (a*i+b) % modulus < t."""
    if not 0 <= t <= modulus:
        raise ValueError("threshold outside residue chart")
    return n + floor_sum(n, modulus, a, b) - floor_sum(n, modulus, a, b+modulus-t)


@dataclass(frozen=True)
class Family:
    first: int
    step: int
    count: int

    def __post_init__(self):
        if self.step < 1 or self.count < 1:
            raise ValueError("nonempty finite arithmetic progression required")

    @property
    def last(self):
        return self.first+self.step*(self.count-1)

    def contains(self, x):
        return self.first <= x <= self.last and (x-self.first) % self.step == 0

    def restrict(self, *reports):
        """Intersection, not empirical fitting; empty is a contradiction."""
        base = Report(self.first, self.last, self.first % self.step, self.step)
        g = glue((base,)+reports)
        if g is None:
            raise ValueError("inconsistent arithmetic reports")
        return Family(*g)

    def affine(self, a, b):
        """Injective positive integer affine map with all winding."""
        if type(a) is not int or type(b) is not int or a < 1:
            raise ValueError("positive integer affine slope required")
        return Family(a*self.first+b, a*self.step, self.count)


@dataclass(frozen=True)
class Recognition:
    family: Family
    D: int
    depth: int
    radix: int
    counts: tuple
    recognized: int | None


def recognize(family, D, depth, radix=16):
    """Universal child certificate over ALL possible unwrapped integers.

    Context = the family, D, depth, and radix, with fixed forward query.
    This is logical recognition conditional on model membership, not source
    authentication or a probability law over possible inputs.
    """
    if D < 1 or depth < 0 or radix < 2:
        raise ValueError("invalid child chart")
    a, b = radix**depth*family.step, radix**depth*family.first
    cuts = tuple((D*j+radix-1)//radix for j in range(radix+1))
    cumulative = tuple(below(family.count, D, a, b, t) for t in cuts)
    counts = tuple(v-u for u,v in zip(cumulative,cumulative[1:]))
    assert sum(counts) == family.count and min(counts) >= 0
    known = next((i for i,c in enumerate(counts) if c == family.count), None)
    return Recognition(family, D, depth, radix, counts, known)


@dataclass(frozen=True)
class Balance:
    period: int
    cycles: int
    remainder: int
    coordinate_bound: F
    family_pressure: F
    pressure_bound: F
    recognition: Recognition


def affine_balance(family, D, depth, radix=16, q=F(1,16), H=8):
    """Exact balanced-progression lemma, NOT an actual-source occupation law.

    Uniform counting on the candidates is an explicit comparator only.
    """
    r = recognize(family, D, depth, radix)
    T = D//gcd(radix**depth*family.step, D)
    cycles, leftover = divmod(family.count, T)
    bound = (F(0) if T % radix == 0 else F(1,T)) + F(leftover,family.count)
    x = tuple(F(c,family.count)-F(1,radix) for c in r.counts)
    assert max(map(abs,x)) <= bound
    K = normalized_kernel(radix,q,H)[0]
    pressure = log_energy(x,q,H)
    upper = min(K,K*(radix*bound)**2)
    assert pressure <= upper
    return Balance(T,cycles,leftover,bound,pressure,upper,r)

def refine_recognition(previous, *reports):
    """Recognition is absorbing at the SAME query under true restriction."""
    new = recognize(previous.family.restrict(*reports),
                    previous.D, previous.depth, previous.radix)
    if previous.recognized is not None:
        assert new.recognized == previous.recognized
    return new


def exact_origin(o):
    """Independent zero-origin affine derivation of the literal entry."""
    u = F(0)
    for n in range(1, o.start+1):
        u = 16*u + forcing(n)
    z = u*o.D
    if z.denominator != 1:
        raise ArithmeticError("unpaid entry denominator")
    return int(z)


@dataclass(frozen=True)
class NativeStep:
    clock: int
    before: Family
    signed_scaled: tuple
    after: Family


def native_families(o, entry):
    """Transport an anchor family, retaining every signed tap separately.

    Does NOT use observed later child digits or refit from the true tape.
    Input membership/authenticity is a separate proof.
    """
    rows = [entry]
    journal = []
    for n in range(o.start+1, o.end+1):
        lanes = tuple(o.D*x for x in o.taps[n])
        b = sum(lanes)
        if b.denominator != 1:
            raise ArithmeticError("unpaid combined scaled force")
        assert b == o.Q*o.complement_force(n-1)
        after = rows[-1].affine(16, int(b))
        journal.append(NativeStep(n, rows[-1], lanes, after))
        rows.append(after)
    return tuple(rows), tuple(journal)


def native_predictions(o, family_rows, depth):
    """Exact raw radix predictions, with full mixed-radix mark at singleton.

    No terminal completion claim: completed chronology requires MT separately.
    """
    if len(family_rows) != o.N or depth < 1:
        raise ValueError("unmatched native family")
    result = []
    for f in family_rows:
        recs = tuple(recognize(f, o.D, j) for j in range(depth))
        trace = []
        if f.count == 1:
            a = atom(f.first, o.L, o.Q)
            for rec in recs:
                r = refine(a, o.L, o.Q)
                assert rec.recognized == r.digit
                trace.append((a, r))
                a = r.child
        result.append((recs, tuple(trace)))
    return tuple(result)


def cyclic_words(digits, depth, radix=16):
    """Periodic control ONLY; never use this to wrap BBP history."""
    digits = tuple(digits)
    if not digits or depth < 1 or any(not 0<=x<radix for x in digits):
        raise ValueError("invalid synthetic control")
    return tuple(tuple(digits[(i+j)%len(digits)] for j in range(depth))
                 for i in range(len(digits)))


def debruijn(radix, order):
    """Construct a cyclic de Bruijn word via the Lyndon necklace recursion."""
    if radix < 2 or order < 1:
        raise ValueError("invalid word order")
    a = [0]*(radix*order+1)
    out = []
    def visit(t, p):
        if t > order:
            if order % p == 0:
                out.extend(a[1:p+1])
        else:
            a[t] = a[t-p]
            visit(t+1,p)
            for j in range(a[t-p]+1,radix):
                a[t] = j
                visit(t+1,t)
    visit(1,1)
    assert len(out) == radix**order
    return tuple(out)
