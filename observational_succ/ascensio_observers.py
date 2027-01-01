"""Exact finite interfaces to the marked observer constructions.

See docs/ascensio/OBSERVERS.md for proofs and domains. The operational category,
world marks and original-zero arithmetic engine are the existing SUCC ones.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from math import gcd
from typing import Hashable, Mapping

from .cucc import Context, CouplingSheet, word_seed
from .integer_bbp_carrier import forcing_pair, source_states
from .marked_affine import MarkedPath, diagonal
from .noncommuting_proof_transport import FiniteCarrier, Instrument
from .operational_yoneda_descent import BeliefGame, ObservationPathCategory
from .residue_one_arch import prime


def _exact(x: int | Q) -> Q:
    if type(x) not in (int, Q):
        raise ValueError("exact rational required")
    return Q(x)


@dataclass(frozen=True)
class FiberRefinement:
    """One old report and its target classes, with all marked histories."""

    report: tuple[Hashable, ...]
    classes: tuple[tuple[Hashable, tuple[Hashable, ...]], ...]

    @property
    def collision(self) -> tuple[Hashable, Hashable] | None:
        if len(self.classes) == 1:
            return None
        return self.classes[0][1][0], self.classes[1][1][0]


@dataclass(frozen=True)
class JointFamily:
    """Nonempty marked carrier, possibly empty family of deterministic readouts."""

    context: Context
    names: tuple[str, ...]
    rows: tuple[tuple[Hashable, tuple[Hashable, ...]], ...]

    def __post_init__(self):
        if not isinstance(self.context, Context) or type(self.names) is not tuple:
            raise ValueError("marked context and tuple of column names required")
        if any(type(n) is not str or not n for n in self.names) or len(set(self.names)) != len(self.names):
            raise ValueError("nonempty distinct observation names required")
        if type(self.rows) is not tuple or not self.rows or any(
            type(r) is not tuple or len(r) != 2 or type(r[1]) is not tuple
            or len(r[1]) != len(self.names) for r in self.rows
        ):
            raise ValueError("one complete immutable tuple of observations per world required")
        hash(self.rows)
        if len(dict(self.rows)) != len(self.rows):
            raise ValueError("duplicate world")

    @property
    def image(self):
        return frozenset(v for _, v in self.rows)

    def lifts(self, report: tuple[Hashable, ...]) -> tuple[Hashable, ...]:
        """Witnesses for the joint report on this marked source."""
        if type(report) is not tuple or len(report) != len(self.names):
            raise ValueError("joint report must match the observation columns")
        return tuple(world for world, values in self.rows if values == report)

    def refine(self, target: Mapping[Hashable, Hashable]) -> tuple[FiberRefinement, ...]:
        """Enumerate the exact target split of each old report.

        The index of a target class is an auxiliary symbol decoded using the
        old report. The largest class count is the required alphabet size
        for a helper with access to the realized world.
        """
        if target.keys() != dict(self.rows).keys():
            raise ValueError("wrong target domain")
        splits: dict[tuple[Hashable, ...], dict[Hashable, list[Hashable]]] = {}
        for world, report in self.rows:
            bucket = splits.setdefault(report, {})
            bucket.setdefault(target[world], []).append(world)
        return tuple(
            FiberRefinement(report, tuple((value, tuple(worlds)) for value, worlds in bucket.items()))
            for report, bucket in splits.items()
        )

    def restrict(self, *names: str) -> JointFamily:
        indices = tuple(self.names.index(n) for n in names)
        return JointFamily(self.context, names, tuple(
            (w, tuple(v[j] for j in indices)) for w, v in self.rows
        ))

    def pair(self, left: str, right: str) -> CouplingSheet:
        return CouplingSheet(self.context, tuple(
            (w, x, y) for w, (x, y) in self.restrict(left, right).rows
        ))

    def join(self, other: JointFamily) -> JointFamily:
        """Join disjoint column sets on a common marked domain before taking images."""
        data = dict(other.rows)
        if self.context != other.context or dict(self.rows).keys() != data.keys():
            raise ValueError("source, version, basis and worlds must agree")
        return JointFamily(self.context, self.names + other.names,
                           tuple((w, v + data[w]) for w, v in self.rows))

    def descend(self, target: Mapping) -> dict:
        """Unique factor through the realized image, or a collision."""
        if target.keys() != dict(self.rows).keys():
            raise ValueError("wrong target domain")
        out = {}
        for w, v in self.rows:
            if v in out and out[v] != target[w]:
                raise ValueError("target varies within an observational fiber")
            out[v] = target[w]
        return out

    def paths(self, target: Mapping, target_id: str, horizon: int) -> ObservationPathCategory:
        """Bounded operational spine for repeatable, non-disturbing reads.

        Public integer labels per column are assigned in first occurrence order.
        Target labels belong to the belief game, never to the action outputs.
        """
        if target.keys() != dict(self.rows).keys():
            raise ValueError("wrong target domain")
        states = tuple(range(len(self.rows)))
        actions = []
        for j, name in enumerate(self.names):
            labels = {}
            outputs = tuple(labels.setdefault(v[j], len(labels)) for _, v in self.rows)
            actions.append(Instrument(name, outputs, states, (True,) * len(states)))
        field = FiniteCarrier(len(states), tuple(actions),
                              repr((self.context.source, self.context.version)), self.context.basis)
        game = BeliefGame.build(field, states, tuple(target[w] for w, _ in self.rows),
                                target_id=target_id)
        return ObservationPathCategory(game, horizon)


def _coefficients(n, order, rho):
    s, r = _exact(order), _exact(rho)
    terms = [Q(1)]
    for k in range(1, n):
        terms.append(terms[-1] * r * (s + k - 1) / k)
    return terms


def gamma(values, order: int | Q, rho: int | Q, *, future=False) -> tuple[Q, ...]:
    """Unnormalized chronological (I - rho L)^(-order) on one lifted lane."""
    x = tuple(map(_exact, values))
    if not x or type(future) is not bool:
        raise ValueError("nonempty history and boolean direction required")
    terms = _coefficients(len(x), order, rho)
    if future:
        x = x[::-1]
    y = tuple(sum(terms[k] * x[i-k] for k in range(i+1)) for i in range(len(x)))
    return y[::-1] if future else y


@dataclass(frozen=True)
class GammaWindow:
    """GC-01 upper reference with its four separate signed difference lanes."""

    start: int
    states: tuple[Q, ...]
    lanes: tuple[tuple[Q, ...], ...]

    @property
    def past(self):
        return (self.states[0],) + tuple(-sum(row) for row in self.lanes)

    @property
    def future(self):
        return tuple(sum(row) / 16 for row in self.lanes) + (self.states[-1],)


def gamma_window(start: int, steps: int) -> GammaWindow:
    """Recompute from U_0=0. Last upper reference uses forcing through start+steps+1."""
    if any(type(n) is not int or n < 0 for n in (start, steps)):
        raise ValueError("nonnegative clock and step count required")
    states = tuple(Q(x.numerator, x.conductor) + Q(*forcing_pair(x.n + 1)) / 15
                   for x in source_states(start + steps)[start:])
    lanes = tuple(tuple(
        Q(c, 15) * (Q(1, 8*j + d) - Q(1, 8*j + d + 8))
        for c, d in ((4, 1), (-2, 4), (-1, 5), (-1, 6))
    ) for j in range(start, start + steps))
    return GammaWindow(start, states, lanes)


def _valuation(n: int, p: int) -> int:
    if not n:
        raise ValueError("zero has infinite valuation")
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def _check_schedule(depths, p):
    if not prime(p) or not depths or any(type(d) is not int or d < 0 for d in depths):
        raise ValueError("prime and nonnegative depths required")
    if any(b < a for a, b in zip(depths, depths[1:])):
        raise ValueError("historical apertures cannot shrink")


def gamma_input_depths(depths: tuple[int, ...], p: int, order: int | Q,
                       rho: int | Q = 16, *, future=False) -> tuple[int, ...]:
    """Least independent input p-depths to determine the specified output residues."""
    _check_schedule(depths, p)
    terms = _coefficients(len(depths), order, rho)
    if type(future) is not bool or any(a.denominator % p == 0 for a in terms):
        raise ValueError("boolean direction and locally integral coefficients required")
    losses = {k: _valuation(a.numerator, p) for k, a in enumerate(terms) if a}
    d = depths[::-1] if future else depths
    required = tuple(max(d[i] - losses[i-j] for i in range(j, len(d)) if i-j in losses)
                     for j in range(len(d)))
    return required[::-1] if future else required


def gamma_shape_depth(depths: tuple[int, ...], p: int) -> int:
    """Integral past orders descend exactly on p^return_value Z, for p-unit rho."""
    _check_schedule(depths, p)
    return max((depths[i] - depths[j] + _valuation(i-j, p)
                for i in range(len(depths)) for j in range(i) if depths[i] > depths[j]),
               default=0)


def first_birth(p: int, depth: int = 1, *, scaled: bool = True) -> int:
    """First p^depth in historical TL conductor (or raw U conductor if unscaled)."""
    if not prime(p) or p == 2 or type(depth) is not int or depth < 1 or type(scaled) is not bool:
        raise ValueError("odd prime, positive depth and boolean scaling required")
    q = p ** (depth + int(scaled and p in (3, 5)))
    if q % 8 == 1:
        return (q + 7) // 8
    if q % 8 == 5:
        return (q + 3) // 8
    return (2*q + 2) // 8


def talisman_turn(x: int | Q, d: int) -> Q:
    """TL-02 turn p_d(iota(x)) for the unwrapped odd-denominator rational lift."""
    x = _exact(x)
    if type(d) is not int or d < 1 or x.denominator % 2 == 0:
        raise ValueError("positive conductor and odd denominator required")
    binary = d & -d
    odd = d // binary
    z = odd * (x.numerator * pow(odd * x.denominator, -1, binary) % binary)
    return ((x - z) / d) % 1


def talisman_history(epoch: int) -> tuple[tuple[Q, int], ...]:
    """Authentic (R_n, D_n) including origin. Use the historical denominator."""
    return tuple((15*Q(s.numerator, s.conductor), s.conductor // gcd(15, s.conductor))
                 for s in source_states(epoch))


def masked_family(epoch: int, bank: tuple[tuple[int, int], ...],
                  lanes: Mapping[Hashable, int]) -> JointFamily:
    """Simulate paid paired comparisons on a declared table of integer operands.

    The epoch is replayed once. Each column uses two exact turns per operand.
    Audit keys (world, operand) prevent joining different interventions under
    one name. The observer sees only the turn differences.
    """
    r, conductor = talisman_history(epoch)[-1]
    moduli = []
    for p, k in bank:
        if first_birth(p, k) > epoch or conductor % (p**k):
            raise ValueError("requested conductor has not been admitted")
        moduli.append(p**k)
    if any(type(x) is not int for x in lanes.values()):
        raise ValueError("integer masks required")
    context = Context("TL-01 original zero", f"epoch {epoch}", "TL-02 paired turns")
    return JointFamily(context, tuple(map(str, moduli)), tuple(
        ((w, x), tuple((talisman_turn(r+x, d) - talisman_turn(r, d)) % 1 for d in moduli))
        for w, x in lanes.items()
    ))


def affine_orders(m: int) -> tuple[int, int, int]:
    """Return ord_m(2), order of 3 modulo <2>, and common-history affine size.

    Explicit subgroup enumeration intended for finite calibration banks.
    """
    if type(m) is not int or m < 2 or gcd(m, 6) != 1:
        raise ValueError("modulus > 1 coprime to 6 required")
    powers = set()
    x = 1
    while x not in powers:
        powers.add(x)
        x = 2*x % m
    x, j = 3 % m, 1
    while x not in powers:
        x = 3*x % m
        j += 1
    return len(powers), j, m * len(powers) * j


def decode_signed(reports: tuple[tuple[int, Q], ...], bound: int) -> int:
    """Pure CRT decoding given (odd modulus, masked turn) pairs and a true bound.

    This does not certify provenance, historical admission or the bound.
    """
    if type(bound) is not int or bound < 0:
        raise ValueError("nonnegative integral bound required")
    x, m = 0, 1
    for d, turn in reports:
        turn = _exact(turn)
        if (type(d) is not int or d < 3 or d % 2 == 0 or gcd(m, d) != 1 or
                not 0 <= turn < 1 or d % turn.denominator):
            raise ValueError("coprime odd moduli and matching normalized turns required")
        x += m * ((int(d * turn) - x) * pow(m, -1, d) % d)
        m *= d
    if m <= 2*bound:
        raise ValueError("aperture insufficient for the whole signed interval")
    if x > m // 2:
        x -= m
    if abs(x) > bound:
        raise ValueError("residue incompatible with claimed bound")
    return x


def first_separation(x: int, y: int, places: tuple[int, ...]) -> tuple[int, tuple[tuple[int, int], ...]]:
    """Earliest historical TL epoch and all first separating powers on a finite menu."""
    if type(x) is not int or type(y) is not int or x == y:
        raise ValueError("distinct exact integer operands required")
    if not places or any(not prime(p) or p == 2 for p in places):
        raise ValueError("nonempty odd prime menu required")
    powers = tuple((p, _valuation(x-y, p) + 1) for p in sorted(set(places)))
    birth = min(first_birth(*q) for q in powers)
    return birth, tuple(q for q in powers if first_birth(*q) == birth)


def _realize_at(word, index, residue, modulus, ternary=1, initial=0):
    """Intersect an odd word cylinder with one prime-to-six state congruence."""
    seed_residue = residue
    for a in reversed(word[:index]):
        seed_residue = (pow(2, a, modulus)*seed_residue - 1) * pow(3, -1, modulus) % modulus
    seed_residue += modulus * ((initial-seed_residue) * pow(modulus, -1, ternary) % ternary)
    modulus *= ternary
    binary = 2**(sum(word)+1)
    base = word_seed(word)
    seed = base + binary * ((seed_residue-base) * pow(binary, -1, modulus) % modulus)
    return MarkedPath(diagonal(seed, "AO-4 lawful cylinder", 0), word)


def _ternary_orders(depths, n):
    _check_schedule(depths, 3)
    if len(depths) != n or any(b > a+1 for a, b in zip(depths, depths[1:])):
        raise ValueError("matching ternary schedule with at most one new digit per tick required")
    return tuple(2*3**(d-1) if d else 1 for d in depths)


def _gain(p, order, cap):
    residue = (pow(2, order, p**cap)-1) % (p**cap)
    return _valuation(residue, p) if residue else cap


def effective_depths(p: int, depths: tuple[int, ...], ternary: tuple[int, ...]) -> tuple[int, ...]:
    """Exact extra precision forced on lawful state differences by ternary reports."""
    _check_schedule(depths, p)
    if p < 5:
        raise ValueError("prime >= 5 required")
    orders = _ternary_orders(ternary, len(depths))
    return tuple(max(d, _gain(p, order, depths[-1]))
                 for d, order in zip(depths, orders[1:])) + (depths[-1],)


def joint_column(p: int, steps: int, index: int, depth: int, modulus: int,
                 *, ternary: tuple[int, ...] = (), max_bits: int = 4096
                 ) -> tuple[MarkedPath, MarkedPath]:
    """Witness a first failing column on a joint bank.

    Include every prime-to-six precision in modulus. At p the difference has
    valuation depth through index, then vanishes modulo the whole p-part.
    Optional ternary reports require the effective depth from AO-4.
    """
    if (not prime(p) or p < 5 or type(modulus) is not int or modulus <= 1
            or gcd(modulus, 6) != 1
            or any(type(n) is not int for n in (steps, index, depth, max_bits))
            or not 0 <= index <= steps or not 0 <= depth < _valuation(modulus, p)):
        raise ValueError("valid window and prime-to-six bank with sufficient p-depth required")
    if steps+1 > max_bits or (ternary and max(ternary) > max_bits):
        raise ValueError("window or precision exceeds budget")
    orders = _ternary_orders(ternary, steps+1) if ternary else ()
    power = orders[index+1] if orders and index < steps else 1
    if index < steps and steps+1+power > max_bits:
        raise ValueError("binary cylinder exceeds budget")
    gain = _gain(p, power, depth+1)
    if gain > depth:
        raise ValueError("ternary observation rules out this difference")
    local = p**_valuation(modulus, p)
    rest = modulus // local
    offset = p**(depth-gain) * rest * pow(rest, -1, local)
    z = offset - pow(3, -1, modulus)
    delta = (pow(2, power, modulus)-1)*offset
    word = (1,) * steps
    changed = word if index == steps else word[:index] + (1+power,) + word[index+1:]
    ternary_modulus = 3**ternary[-1] if ternary else 1
    return (_realize_at(word, index, z, modulus, ternary_modulus),
            _realize_at(changed, index, z + delta, modulus, ternary_modulus))


def ternary_column(index: int, depths: tuple[int, ...], modulus: int,
                   *, max_bits: int = 4096) -> tuple[MarkedPath, MarkedPath]:
    """Latest failing ternary column, with all prime-to-six lanes fixed."""
    if (type(index) is not int or not 0 <= index < len(depths)
            or type(modulus) is not int or modulus < 1 or gcd(modulus, 6) != 1
            or type(max_bits) is not int or len(depths) > max_bits or max(depths) > max_bits):
        raise ValueError("valid index, budget and prime-to-six modulus required")
    power = _ternary_orders(depths, len(depths))[index]
    ternary = 3**(depths[-1]+1)
    word = (1,) * (len(depths)-1)
    if index == 0:
        return (_realize_at(word, 0, 0, modulus, ternary),
                _realize_at(word, 0, 0, modulus, ternary, 3**depths[0]))
    if len(depths)+power > max_bits:
        raise ValueError("binary cylinder exceeds budget")
    changed = word[:index-1] + (1+power,) + word[index:]
    neutral = -pow(3, -1, modulus)
    return (_realize_at(word, index-1, neutral, modulus, ternary),
            _realize_at(changed, index-1, neutral, modulus, ternary))


def isolate_column(p: int, steps: int, index: int, depth: int, precision: int,
                   *, max_bits: int = 4096) -> tuple[MarkedPath, MarkedPath]:
    """Two permissible Collatz paths agreeing mod p^precision except at index.

    The difference there has valuation depth. Positive depth uses a non-Wieferich
    prime. The binary cylinder grows exponentially in depth, so bound its width.
    """
    if (not prime(p) or p < 5
            or any(type(n) is not int for n in (steps, index, depth, precision, max_bits))
            or not 0 <= index <= steps or not 0 <= depth < precision or max_bits < 1):
        raise ValueError("prime >= 5, valid window, depth and precision required")
    if max(steps + 1, precision) > max_bits:
        raise ValueError("window or precision exceeds budget")
    t = 2
    if depth:
        if pow(2, p-1, p*p) == 1:
            raise ValueError("positive depth needs a non-Wieferich prime")
        t = affine_orders(p)[0] * p**(depth-1)
    if steps + 1 + max(int(index > 0), t * int(index < steps)) > max_bits:
        raise ValueError("binary cylinder exceeds budget")
    m = p**precision
    q = pow(2, t, m)
    x = (q-1) * pow(3*(2-q), -1, m) % m

    def build(second):
        word = [1] * steps
        if index:
            word[index-1] = 2-second
        if index < steps:
            word[index] = 1+t*second
        return _realize_at(tuple(word), index, x * (1+second), m)

    return build(0), build(1)
