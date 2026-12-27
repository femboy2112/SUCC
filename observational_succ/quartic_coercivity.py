"""Source-marked quartic coercivity: exact rational lifts, not quotient potentials.

All bounds are conditional on declared source/occupation hypotheses. Native
Gamma/Talisman transport supplied lanes; they do not generate an unseen orbit.
See research/2026-12-27/principia_coercivitatis_quarticae.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from collections import Counter

from .klein_collatz import WordMark, decode_carry, gamma_port
from .ascensio_observers import first_birth, talisman_history, talisman_turn
from .crossing_suffix import survivors
from .cucc import actual_word

R = Q(1051, 1000)
GAP_GAIN = Q(3**12, 2**19)
PRIMES = (5, 7, 11)


def _int(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError("integer outside domain")


def _odd(x):
    _int(x, 1)
    if x % 2 != 1:
        raise ValueError("positive odd source required")


def _v(n, p):
    if not n:
        raise ValueError("zero has infinite valuation")
    d = 0
    while n % p == 0:
        n //= p
        d += 1
    return d


def _ceil(q):
    q = Q(q)
    return -(-q.numerator // q.denominator)


def _crt(a, m, b, n):
    if gcd(m, n) != 1:
        raise ValueError("coprime banks required")
    return (a + m*((b-a)*pow(m, -1, n) % n)) % (m*n)


def expanded(word):
    """Accelerated chronological valuation word -> marked shortcut arrow."""
    if type(word) is not tuple or any(type(a) is not int or a < 1 for a in word):
        raise ValueError("positive valuation word required")
    return WordMark(tuple(b for a in word for b in (1,) + (0,)*(a-1)))


@dataclass(frozen=True)
class Lift:
    source: int
    word: tuple[int, ...]
    state: int
    ticks: int
    carry: int

    def __post_init__(self):
        _odd(self.source)
        _odd(self.state)
        mark = expanded(self.word)
        if self.ticks != sum(self.word) or self.carry != mark.carry:
            raise ValueError("missing or reordered carry")
        if 2**self.ticks*self.state != 3**len(self.word)*self.source+self.carry:
            raise ValueError("invalid affine source identity")
        if actual_word(self.source, len(self.word)) != (self.word, self.state):
            raise ValueError("not the stated selected-source history")

    @property
    def altitude(self):
        return Q(3**len(self.word)*self.source, 2**self.ticks)

    @property
    def tilt(self):
        return Q(self.state)/self.altitude

    @property
    def crossing(self):
        return 2**self.ticks > 3**len(self.word)


def lifted_history(source, steps):
    """Literal selected orbit; incremental affine/carry records, all exact."""
    _odd(source)
    _int(steps)
    x, word, m, c = source, (), 0, 0
    out = [Lift(source, word, x, m, c)]
    for _ in range(steps):
        a = _v(3*x+1, 2)
        c = 3*c+2**m
        m += a
        word += (a,)
        x = (3*x+1)//2**a
        out.append(Lift(source, word, x, m, c))
    return tuple(out)


def occupation_receipt(history, ceiling, altitude_limit):
    """Conditional exact tilt budget, requires prefix from one source.

    A last cut consumes no outgoing charge. The ceiling is strict; the
    result is NOT an assertion that the supplied ceiling holds universally.
    """
    ceiling, altitude_limit = Q(ceiling), Q(altitude_limit)
    if not history or ceiling <= 1 or altitude_limit <= 0:
        raise ValueError("positive altitude and strict tilt ceiling required")
    if tuple(history) != lifted_history(history[0].source, len(history)-1):
        raise ValueError("nonconsecutive or mixed-source history")
    if history[-1].tilt >= ceiling:
        raise ValueError("ceiling not met")
    charges = tuple(1/(3*r.altitude) for r in history[:-1])
    if sum(charges, Q(0)) != history[-1].tilt-1:
        raise AssertionError("geometric charge identity")
    count = sum(r.altitude <= altitude_limit for r in history[:-1])
    cap = _ceil(3*altitude_limit*(ceiling-1))-1
    if count > cap:
        raise AssertionError("occupation ceiling")
    return count, cap, sum(charges, Q(0))


def crossing_upper(source, ceiling=R):
    _odd(source)
    ceiling = Q(ceiling)
    if ceiling <= 1:
        raise ValueError("strict band above source required")
    return _ceil(ceiling*source)-1


@dataclass(frozen=True)
class Bank:
    powers: tuple[tuple[int, int], ...]

    def __post_init__(self):
        if (type(self.powers) is not tuple or not self.powers or
                tuple(sorted({p for p, _ in self.powers})) != tuple(p for p, _ in self.powers) or
                any(p not in PRIMES or type(d) is not int or d < 1 for p, d in self.powers)):
            raise ValueError("canonically ordered 5/7/11 prime powers required")

    @property
    def modulus(self):
        m = 1
        for p,d in self.powers:
            m *= p**d
        return m

    @property
    def epoch(self):
        return max(first_birth(p,d) for p,d in self.powers)

    def residues(self, n):
        if type(n) is not int:
            raise ValueError("integer payload required")
        return tuple(n % p**d for p,d in self.powers)

    def sew(self, residues):
        if len(residues) != len(self.powers):
            raise ValueError("missing prime report")
        x, m = 0, 1
        for (p,d), r in zip(self.powers,residues):
            q = p**d
            if type(r) is not int or not 0 <= r < q:
                raise ValueError("noncanonical residue")
            x = _crt(x,m,r,q)
            m *= q
        return x


def balanced_bank(source, ceiling=R):
    """Each prime power >= cuberoot(H+1), product > H (odd band capacity)."""
    H = (crossing_upper(source,ceiling)-source)//2
    lo, hi = 0, 1
    while hi**3 <= H:
        hi *= 2
    while hi-lo > 1:
        m = (lo+hi)//2
        if m**3 <= H: lo = m
        else: hi = m
    powers = []
    for p in PRIMES:
        d = 1
        while p**d < hi:
            d += 1
        powers.append((p,d))
    return Bank(tuple(powers)), hi


def deepest_triad(epoch):
    """Every depth admitted by the native 5/7/11 clocks at an epoch."""
    _int(epoch,4)
    powers=[]
    for p in PRIMES:
        d=1
        while first_birth(p,d+1)<=epoch:
            d+=1
        powers.append((p,d))
    return Bank(tuple(powers))


def earliest_triad(source, ceiling=R):
    """Minimal epoch for a full triad resolving the whole odd crossing band."""
    H=(crossing_upper(source,ceiling)-source)//2
    upper,_=balanced_bank(source,ceiling)
    lo,hi=3,upper.epoch
    while hi-lo>1:
        m=(hi+lo)//2
        if deepest_triad(m).modulus>H:hi=m
        else:lo=m
    return hi,deepest_triad(hi)


def seven_bank(source, ceiling=R):
    H = (crossing_upper(source,ceiling)-source)//2
    d = 1
    while 7**d <= H:
        d += 1
    return Bank(((7,d),))


def recover_endpoint(source, bank, residues, ceiling=R):
    """Unique odd endpoint under the declared source-relative band."""
    bound = crossing_upper(source,ceiling)
    H = (bound-source)//2
    M = bank.modulus
    if M <= H:
        raise ValueError("unpaid odd-band precision")
    h = ((bank.sew(residues)-source)*pow(2,-1,M)) % M
    if h > H:
        raise ValueError("residue has no odd lift in the band")
    return source+2*h


def recover_mark(source, m, k, bank, residues, ceiling=R):
    """Recover full word/carry from rank and bounded endpoint, then replay."""
    _int(m)
    _int(k)
    if k > m or 2**m <= 3**k:
        raise ValueError("strict crossing rank required")
    y = recover_endpoint(source,bank,residues,ceiling)
    c = 2**m*y-3**k*source
    mark = decode_carry(m,k,c)
    # All accelerated cut words start odd and consist of k complete letters.
    if not mark.bits or mark.bits[0] != 1:
        raise ValueError("odd accelerated source mark required")
    indices = [j for j,b in enumerate(mark.bits) if b] + [m]
    word = tuple(b-a for a,b in zip(indices,indices[1:]))
    if len(word) != k:
        raise ValueError("rank does not fit accelerated word")
    return Lift(source,word,y,m,c)


def paid_read(bank, epoch, payloads):
    """Use actual TL historical offset once; pairs of literal turns."""
    _int(epoch)
    if epoch < bank.epoch:
        raise ValueError("unpaid Talisman bank")
    if any(type(x) is not int for x in payloads):
        raise ValueError("integer payloads required")
    offset, conductor = talisman_history(epoch)[-1]
    moduli = tuple(p**d for p,d in bank.powers)
    if any(conductor % d for d in moduli):
        raise AssertionError("birth schedule disagrees with native conductor")
    rows = []
    for payload in payloads:
        row = tuple(((talisman_turn(offset+payload,d)-talisman_turn(offset,d))%1)*d for d in moduli)
        if any(r.denominator != 1 for r in row):
            raise AssertionError("nonintegral turn")
        rows.append(tuple(map(int,row)))
    return tuple(rows)


def paid_gamma_roundtrip(bank, epoch, payloads, order):
    """Full chronological tape; fixed paid bank, no future-source inference."""
    if type(order) is not int or not payloads:
        raise ValueError("integral Gamma order and nonempty tape required")
    M = bank.modulus
    transformed = gamma_port(tuple(payloads),order,M)
    reports = paid_read(bank,epoch,transformed)
    recovered = gamma_port(tuple(bank.sew(row) for row in reports),-order,M)
    if recovered != tuple(v % M for v in payloads):
        raise AssertionError("Gamma/Talisman square does not commute")
    return tuple(bank.residues(v) for v in recovered)


def crossing_run_bound(j, ceiling=R):
    """Earliest POSSIBLE initial strict rank of j consecutive minimal gaps."""
    _int(j)
    ceiling = Q(ceiling)
    if not 1 < ceiling <= R:
        raise ValueError("declared band")
    if GAP_GAIN**j >= ceiling:
        return None
    # For the range admitted at R (0..3), finite certified scan. Rather
    # than claim a general first hit for arbitrary smaller ceilings, return
    # the first in the declared search window or report untested.
    for i in range(1,112):
        h = 3**i
        m = h.bit_length()
        if 1/ceiling < Q(h,2**m) < 1/GAP_GAIN**j:
            return i,m
    raise ValueError("no qualifying rank within certified window")


def reverse_competitor(residue, depth, threshold=R):
    """Find a positive-odd inverse word with gain >= threshold, if any.

    Residue of endpoint modulo 3**depth suffices for all depths <= depth.
    The branch-and-bound uses maximum possible gain (all remaining a=1).
    Return chronological word, not a fictitious selected-source occurrence.
    """
    _int(depth)
    _int(residue)
    threshold = Q(threshold)
    if residue >= 3**depth or threshold <= 1:
        raise ValueError("canonical terminal residue and strict gain required")
    p,q = threshold.numerator,threshold.denominator
    powers = tuple(3**i for i in range(depth+1))
    def visit(r,n,m):
        if q*powers[n] >= p << m:
            return ()
        if n==depth or r%3==0:
            return None
        a = 1 if r%3==2 else 2
        while q*powers[depth] >= p<<(m+a+depth-n-1):
            v = visit((((r<<a)-1)//3)%powers[depth-n-1],n+1,m+a)
            if v is not None:
                return v+(a,)
            a += 2
        return None
    return visit(residue,0,0)


def inverse_word(target, word):
    _odd(target)
    expanded(word)
    x = target
    for a in reversed(word):
        x,rem = divmod((x<<a)-1,3)
        if rem or x<1 or x%2==0:
            raise ValueError("illegal literal inverse")
    if actual_word(x,len(word)) != (word,target):
        raise AssertionError("inverse replay")
    return x


def pair_table():
    """Full ASC-F6 x ASC-F6 certificate (362404 pairs, optional slow probe)."""
    words = tuple(sorted(survivors()))
    carries = tuple(expanded(w).carry for w in words)
    G,P = 3**12,2**19
    M = G*G
    inv = pow(P*P,-1,M)
    rejected, accepted_seams = Counter(),Counter()
    repeated = 0
    first_rejection, first_survival = None,None
    for i,c in enumerate(carries):
        for j,d in enumerate(carries):
            r = (G*c+P*d)*inv%M
            witness = reverse_competitor(r,24)
            if witness is not None:
                rejected[len(witness),sum(witness)] += 1
                if first_rejection is None:
                    first_rejection = i,j,witness
            else:
                accepted_seams[c%7,d%7] += 1
                repeated += i==j
                if first_survival is None:
                    first_survival = i,j
    return {"individual":len(words),"excluded":sum(rejected.values()),
            "surviving":sum(accepted_seams.values()),
            "witness_ranks":[[n,m,count] for (n,m),count in sorted(rejected.items())],
            "surviving_seam_pairs":[[a,b,count] for (a,b),count in sorted(accepted_seams.items())],
            "identical_words_surviving":repeated,
            "first_rejection":first_rejection,"first_survival":first_survival}


def repeat_debt(source, word):
    """Exact maximum legal repetitions; None = exact positive fixed point.

    The terminal odd bit is essential. Full ordered word necessary; a
    positive gain cannot return to its own positive fixed point.
    """
    _odd(source)
    if not word:
        raise ValueError("nonempty word required")
    A,C,_,B = expanded(word).matrix
    defect = (B-A)*source-C
    return None if defect==0 else (_v(defect,2)-1)//(B.bit_length()-1)


def seam_gap(word, start, depth=1):
    """Exact 7-adic transport, including translation, for an accelerated word."""
    _int(depth,1)
    _int(start)
    M = 7**depth
    if start >= M:
        raise ValueError("canonical seam state")
    A,C,_,B = expanded(word).matrix
    return (A*start+C)*pow(B,-1,M)%M


def repeated_gap_seam_depth(source, word, repeats):
    """Exact v7 of displacement of repeated (12,19) block (formal/lawful).

    Formal value has a 2-power denominator; no legality is inferred here.
    """
    _odd(source)
    _int(repeats,1)
    if len(word)!=12 or sum(word)!=19:
        raise ValueError("minimal (12,19) gap required")
    A,C,_,B = expanded(word).matrix
    v = _v((A-B)*source+C,7)
    return v if repeats%3 else v+1+_v(repeats//3,7)


@dataclass(frozen=True)
class Progression:
    first:int
    last:int
    step:int

    @property
    def count(self):
        return 0 if self.last<self.first else 1+(self.last-self.first)//self.step


def block_candidates(source,word,cut_indices,bank=None,seam_residues=None,ceiling=R):
    """Exact local candidate initial crossing band; NOT an actual prefix.

    All accelerated cuts stay >= the SAME selected floor source. Specified
    cut_indices also stay < ceiling*source; optional good-prime initial
    evidence has full common bank modulus. Prior selected path is not supplied.
    """
    _odd(source)
    expanded(word)
    if 0 not in cut_indices or any(type(i) is not int or not 0<=i<=len(word) for i in cut_indices):
        raise ValueError("require initial marked crossing and valid cut indices")
    if (bank is None) != (seam_residues is None):
        raise ValueError("complete optional bank input required")
    low,high = source,crossing_upper(source,ceiling)
    A,C,B = 1,0,1
    for i,a in enumerate(word,1):
        A,C,B = 3*A,3*C+B,B<<a
        low = max(low,_ceil(Q(B*source-C,A)))
        if i in cut_indices:
            high = min(high,(B*crossing_upper(source,ceiling)-C)//A)
    mod = 2*B
    r = (B-C)*pow(A,-1,mod)%mod
    if bank is not None:
        r = _crt(r,mod,bank.sew(seam_residues),bank.modulus)
        mod *= bank.modulus
    return Progression(r+mod*_ceil(Q(low-r,mod)),r+mod*((high-r)//mod),mod)
