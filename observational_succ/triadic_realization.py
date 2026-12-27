"""Exact rational charts for PRINCIPIA TRINITATIS TRIADICAE.

The completion is Q_3[t]/(t^3-t-1), not the product ring Q_3^3.
Marks, availability, ordered words and exact source membership are not
inferred from equal residues. See the research packet for proofs.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import lcm

from .ascensio_observers import first_birth, gamma, gamma_window, talisman_history
from .cucc import word_seed
from .marked_affine import Affine23, MarkedPath, diagonal


def exact(x):
    if type(x) not in (int, Q):
        raise ValueError("exact rational required")
    return Q(x)


@dataclass(frozen=True)
class Cubic:
    """Rational subfield of the unramified cubic chart; t^3=t+1."""
    a: Q = Q(0)
    b: Q = Q(0)
    c: Q = Q(0)

    def __post_init__(self):
        for name in ("a", "b", "c"):
            object.__setattr__(self, name, exact(getattr(self, name)))

    @property
    def coordinates(self):
        return self.a, self.b, self.c

    def __add__(self, other):
        if not isinstance(other, Cubic):
            return NotImplemented
        return Cubic(*(x+y for x, y in zip(self.coordinates, other.coordinates)))

    def scale(self, scalar):
        return Cubic(*(exact(scalar)*x for x in self.coordinates))

    def __mul__(self, other):
        if not isinstance(other, Cubic):
            return NotImplemented
        p = [Q(0)]*5
        for i, x in enumerate(self.coordinates):
            for j, y in enumerate(other.coordinates):
                p[i+j] += x*y
        # t^4=t^2+t; t^3=t+1.
        return Cubic(p[0]+p[3], p[1]+p[3]+p[4], p[2]+p[4])

    def residue(self, depth):
        if type(depth) is not int or depth < 0:
            raise ValueError("nonnegative precision required")
        m = 3**depth
        if any(x.denominator % 3 == 0 for x in self.coordinates):
            raise ValueError("nonintegral coordinate; retain a clearing scale")
        return Cubic(*(x.numerator*pow(x.denominator, -1, m) % m
                       for x in self.coordinates))


def clear_tape(tape):
    """Exact positive common scale, charged to the whole supplied tape."""
    tape = tuple(tape)
    d = lcm(*(x.denominator for z in tape for x in z.coordinates))
    return d, tuple(z.scale(d) for z in tape)


def pack_affine(action):
    return Cubic(action.n, action.V, action.C)


def unpack_affine(z):
    n, v, c = z.coordinates
    if n.denominator != 1 or v.denominator != 1:
        raise ValueError("unwrapped ranks must be integers")
    return Affine23(int(n), int(v), c)


def compose_affine(first, last):
    """Transport the authentic carry law, not field multiplication."""
    return pack_affine(unpack_affine(first).then(unpack_affine(last)))


@dataclass(frozen=True)
class PackedPath:
    """Two matched reports plus exact redundant carry; source mark external."""
    source: str
    epoch: int
    forward: Cubic
    reciprocal: Cubic
    affine: Cubic

    @classmethod
    def from_path(cls, path):
        s, f = path.reports()  # native legal path validation
        return cls(s[0], s[1], Cubic(*s[2:]), Cubic(*f[2:]),
                   pack_affine(Affine23.word(path.labels)))

    def decode(self):
        rows = []
        for z in (self.forward, self.reciprocal):
            vals = z.coordinates
            if any(x.denominator != 1 for x in vals):
                raise ValueError("exact integral report required")
            rows.append((self.source, self.epoch, *map(int, vals)))
        path = MarkedPath.from_reports(*rows)
        if self.affine != pack_affine(Affine23.word(path.labels)):
            raise ValueError("carry or rank disagreement with common witness")
        return path


def cubic_gamma(tape, order, rho, *, future=False):
    """Same chronological Gamma on all three coordinates, exact arithmetic."""
    tape = tuple(tape)
    if not tape or type(future) is not bool:
        raise ValueError("nonempty tape and boolean direction required")
    s, r = exact(order), exact(rho)
    a = [Q(1)]
    for k in range(1, len(tape)):
        a.append(a[-1]*r*(s+k-1)/k)
    if future:
        tape = tape[::-1]
    y = []
    for i in range(len(tape)):
        z = Cubic()
        for k in range(i+1):
            z += tape[i-k].scale(a[k])
        y.append(z)
    return tuple(reversed(y)) if future else tuple(y)


@dataclass(frozen=True)
class PackedGamma:
    start: int
    tape: tuple
    signed_lanes: tuple  # all four GC-01 lanes, not their sum

    @classmethod
    def native(cls, start, steps):
        w = gamma_window(start, steps)
        return cls(start, tuple(Cubic(*r) for r in zip(w.past, w.future, w.states)),
                   w.lanes)

    def verify(self):
        if not self.tape:
            raise ValueError("empty Gamma window")
        w = gamma_window(self.start, len(self.tape)-1)
        past, future, state = tuple(zip(*(z.coordinates for z in self.tape)))
        if self.signed_lanes != w.lanes or (past, future, state) != (
                w.past, w.future, w.states):
            raise ValueError("not the authenticated zero-origin/full-lane window")
        if gamma(past, 1, 16) != state or gamma(future, 1, Q(1, 16), future=True) != state:
            raise ArithmeticError("Gamma reciprocal coherence failed")
        return state


def depth3(n):
    if type(n) is not int or n <= 0:
        raise ValueError("positive integer required")
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e


def tl_depths(epoch):
    return tuple(depth3(d) for _, d in talisman_history(epoch))


def unit_period(depth):
    if type(depth) is not int or depth < 1:
        raise ValueError("positive ternary precision required")
    return 2*3**(depth-1)


def exponent_class(x, y, depth):
    """Recover a mod ord_(3^depth)(2) from adjacent state residues."""
    period = unit_period(depth)
    if type(x) is not int or type(y) is not int or y % 3 == 0:
        raise ValueError("integer residue inputs and ternary-unit endpoint required")
    m = 3**depth
    unit = (3*x+1)*pow(y, -1, m) % m
    a, stride = (0 if unit % 3 == 1 else 1), 2
    for k in range(2, depth+1):
        mod = 3**k
        a = next(a+j*stride for j in range(3)
                 if pow(2, a+j*stride, mod) == unit % mod)
        stride *= 3
    return a % period, period


def earliest_exponent_epoch(bound):
    """Worst-case sufficient/necessary TL admission with both paid masks."""
    if type(bound) is not int or bound < 1:
        raise ValueError("positive exponent cap required")
    if bound == 1:
        return 0, 0  # the singleton cap already identifies the word
    d = 1
    while unit_period(d) < bound:
        d += 1
    return first_birth(3, d), d


def decode_bounded_exponent(x, y, depth, bound):
    a, p = exponent_class(x, y, depth)
    if type(bound) is not int or not 1 <= bound <= p:
        raise ValueError("declared bound exceeds unambiguous aperture")
    a = a or p
    if a > bound:
        raise ValueError("no exponent within declared bound")
    return a


def legal_ternary_seed(word, residue, depth):
    """CRT: native binary word cylinder plus prescribed ternary seed."""
    if type(word) is not tuple or not word or any(type(a) is not int or a < 1 for a in word):
        raise ValueError("positive nonempty word required")
    unit_period(depth)
    m, b = 3**depth, 2**(sum(word)+1)
    base = word_seed(word)
    seed = base + b*((residue-base)*pow(b, -1, m) % m)
    path = MarkedPath(diagonal(seed, "TRIADIC CRT comparison", 0), word)
    path.replay()  # never equate ambient word with its legal domain
    return path


def cycle_candidate(word):
    """Every positive word has one Q_3 (indeed rational) fixed point.
    A positive integer candidate is checked against the native replay.
    """
    if type(word) is not tuple or not word or any(type(a) is not int or a < 1 for a in word):
        raise ValueError("positive nonempty word required")
    g = Affine23.word(word)
    x = g.C/(2**g.V-3**g.n)
    legal = x > 0 and x.denominator == 1
    if legal:
        path = MarkedPath(diagonal(x, "TRIADIC cycle comparison", 0), word)
        if path.replay()[-1].arch != x:
            raise ArithmeticError("positive integer fixed point did not replay")
    return x, legal


def exponent_from_talisman(epoch, depth, left_turn, right_turn):
    """Decode two supplied TL-02 paired mask differences at an admitted depth.
    Does not certify that the masks were acquired or share a Collatz occurrence.
    """
    m = 3**depth if type(depth) is int and depth >= 1 else 0
    if not m or type(epoch) is not int or epoch < 0 or first_birth(3, depth) > epoch:
        raise ValueError("ternary port not admitted")
    if talisman_history(epoch)[-1][1] % m:
        raise ValueError("conductor does not admit this port")
    turns = tuple(map(exact, (left_turn, right_turn)))
    if any(not 0 <= t < 1 or (m*t).denominator != 1 for t in turns):
        raise ValueError("normalized exact grid turns required")
    return exponent_class(*(int(m*t) for t in turns), depth)


def word_gamma_depth(word, input_depths, output_depths, order, rho=16, *, future=False):
    """Sharp fixed-word seed precision for Gamma at 3 (integer-seed domain).
    Returns (supplied seed depth, required seed depth). Rational Gamma shapes
    are allowed: poles are included in the required precision.
    """
    if type(word) is not tuple or any(type(a) is not int or a < 1 for a in word):
        raise ValueError("positive valuation word required")
    if any(len(d) != len(word)+1 or any(type(e) is not int or e < 0 for e in d)
           for d in (input_depths,output_depths)):
        raise ValueError("state depths must match the entire word")
    if type(future) is not bool:
        raise ValueError("boolean direction required")
    v, slopes = 0, [Q(1)]
    for i,a in enumerate(word,1):
        v += a
        slopes.append(Q(3**i,2**v))
    supplied = max(0, *(d-i for i,d in enumerate(input_depths)))
    lam = gamma(slopes,order,rho,future=future)
    need = max(0, *(b-depth3(abs(x.numerator))+depth3(x.denominator)
                    for x,b in zip(lam,output_depths) if x))
    return supplied, need


def word_gamma_witness(word, input_depths, output_depths, order, rho=16, *, future=False):
    """Sharp fixed-word collision if report kernel is not preserved.
    Empty word is allowed here, unlike the positive-cycle comparisons.
    """
    supplied, need = word_gamma_depth(word,input_depths,output_depths,order,rho,
                                     future=future)
    if supplied >= need:
        raise ValueError("no collision on this fixed word at these depths")
    base = word_seed(word) if word else 1
    delta = 2**(sum(word)+1)*3**supplied
    return tuple(MarkedPath(diagonal(seed,"TRIADIC fixed-word Gamma",0),word)
                 for seed in (base,base+delta))


def asymmetric_exponent_class(x, left_depth, y, right_depth):
    """The left mask costs one fewer ternary digit than the right mask."""
    if any(type(d) is not int or d < 0 for d in (left_depth,right_depth)):
        raise ValueError("nonnegative mask depths required")
    d = min(left_depth+1,right_depth)
    return exponent_class(x,y,d) if d else (0,1)


def asymmetric_collision(left_depth, right_depth, a=1):
    """Sharp ambiguity on legal one-step paths, including unequal depths."""
    if any(type(d) is not int or d < 0 for d in (left_depth,right_depth)):
        raise ValueError("nonnegative mask depths required")
    if type(a) is not int or a < 1:
        raise ValueError("positive valuation required")
    d = min(left_depth+1,right_depth)
    period = unit_period(d) if d else 1
    k = max(1,left_depth,right_depth)
    x = 7
    # When left precision is the bottleneck, compensate so the whole
    # right mask agrees, not only its first d digits.
    y = (2**period*(3*x+1)-1)//3 if right_depth > d else x
    return legal_ternary_seed((a,),x,k), legal_ternary_seed((a+period,),y,k)
