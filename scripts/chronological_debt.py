"""Sharp Green-energy interval over continuations of chronological radix-16 words.

Finite exact arithmetic. Run from the repository root with
python -m scripts.chronological_debt
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
from typing import NamedTuple

from observational_succ.duck_bbp import lifted_orbit, source_tail_budget


def _natural(value, minimum=0):
    if type(value) is not int or value < minimum:
        raise ValueError(f"expected integer >= {minimum}")


def source_prefix(length, *, start=0, extra=8):
    """Certify a prefix of {16^start pi/16} with a bounded rational BBP enclosure."""
    _natural(length, 1)
    _natural(start)
    _natural(extra)
    end = start + length + extra
    value = lifted_orbit(end)
    lower = value // 16**extra
    upper = (value + source_tail_budget(end)) // 16**extra
    if lower != upper:
        raise ValueError("prefix unresolved at this depth")
    return lower % 16**length


def word_trace(prefix, count, width):
    """Return count successive overlapping width-digit words (integer encoding)."""
    _natural(count, 1)
    _natural(width, 1)
    _natural(prefix)
    if prefix >= 16**(count + width - 1):
        raise ValueError("prefix too long")
    return tuple((prefix >> (4 * shift)) % 16**width for shift in reversed(range(count)))


def energy_interval(words, width):
    """Infimum and supremum over all compatible starts, not independent tails.

    Returns ((lower, tail), (upper, tail)). Tail 1 denotes a one-sided limit.
    """
    _natural(width, 1)
    words = tuple(words)
    if not words:
        raise ValueError("empty trace")
    prefix = 0
    overlap = 16**(width - 1)
    for i, word in enumerate(words):
        _natural(word)
        if word >= 16*overlap:
            raise ValueError("word out of range")
        if i and prefix % overlap != word // 16:
            raise ValueError("inconsistent overlap")
        prefix = 16*prefix + word % 16 if i else word

    # x_i(t) = a_i + b_i*t. Every difference x_j - x_i (j>i)
    # increases strictly. A zero crossing subtracts 2*b*(t-root) thereafter.
    n = len(words)
    points = [(Q(prefix % q, q), Q(1, q))
              for q in (16**k for k in range(n + width - 1, width - 1, -1))]
    quadratic = linear = constant = Q(0)
    jumps = defaultdict(Q)
    for (ai, bi), (aj, bj) in combinations(points, 2):
        a, b = aj - ai, bj - bi
        quadratic += b*b
        linear += 2*a*b + (b if a < 0 else -b)
        constant += a*a - abs(a)
        if -b < a < 0:
            jumps[-a/b] += 2*b

    def value(t):
        return (Q(1, 6) + 2*((quadratic*t + linear)*t + constant)/(n*n), t)

    left = Q(0)
    candidates = [value(left)]
    for right in [*sorted(jumps), Q(1)]:
        if quadratic:
            vertex = -linear/(2*quadratic)
            if left < vertex < right:
                candidates.append(value(vertex))
        candidates.append(value(right))
        jump = jumps.get(right, 0)
        linear -= jump
        constant += right*jump
        left = right
    return min(candidates), max(candidates)


class GapCertificate(NamedTuple):
    components: int
    high_digits: tuple[int, ...]
    lower: Q
    upper: Q


def gap_certificate(addresses, width):
    """Bound the worst energy diameter over reports on a fixed sampling schedule.

    Clocks are increasing and zero-based. high_digits encodes a witness seed:
    put digit 15 at these one-based fractional positions and zero elsewhere.
    No allocation scales with the largest clock or with the gap lengths.
    """
    _natural(width, 1)
    ends = []
    n = 0
    for clock in addresses:
        _natural(clock)
        if ends and clock <= ends[-1]:
            raise ValueError("expected strictly increasing clocks")
        if not ends or clock - ends[-1] > width:
            ends.append(clock)
        else:
            ends[-1] = clock
        n += 1
    if not n:
        raise ValueError("empty schedule")
    count = len(ends)
    selected = min(count, n//2)
    high = tuple(clock + width + 1 for clock in ends[:selected])
    unit = Q(1, 16**width)
    lower = Q(2*selected*(n-selected), n*n) * Q(14, 16) * unit * (1-unit)
    upper = Q(2*(n-1)*count, n*n) * Q(16, 15) * unit
    return GapCertificate(count, high, lower, upper)


class CoverageCertificate(NamedTuple):
    first_free: tuple[int, ...]
    lower: Q
    upper: Q


def coverage_certificate(clocks, windows, *, depth_cap=4096):
    """CD-05. Fixed energy clocks with positive exact weights and independent
    report windows (zero-based clock, positive width). Normalize weights.
    Cap only the arithmetic precision, preserving enclosure on huge windows.
    """
    _natural(depth_cap, 1)
    weights = {}
    for a, weight in clocks:
        _natural(a)
        if a in weights or type(weight) not in (int, Q) or weight <= 0:
            raise ValueError("distinct clocks and positive rational weights required")
        weights[a] = Q(weight)
    if not weights:
        raise ValueError("empty clocks")
    total = sum(weights.values())
    intervals = []
    for a, length in windows:
        _natural(a)
        _natural(length, 1)
        intervals.append((a, a+length))  # digit positions (a, a+length]
    merged = []
    for a, end in sorted(intervals):
        if not merged or a > merged[-1][1]:
            merged.append((a, end))
        else:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))

    j = 0
    free = []
    low = high = Q(0)
    for a, weight in sorted(weights.items()):
        while j < len(merged) and merged[j][1] <= a:
            j += 1
        known = merged[j][1]-a if j < len(merged) and merged[j][0] <= a else 0
        free.append(a + known + 1)
        p = weight/total
        contribution = p*(1-p) / 16**min(known, depth_cap)
        high += contribution
        if known <= depth_cap:
            low += contribution
    return CoverageCertificate(tuple(free), Q(15, 128)*low, 2*high)


def prefix_budget(count, budget):
    """Minimum CD-05 W on count equal consecutive clocks with budget digit probes.

    This is a coverage weight. Deterministic worst-case energy diameter is
    between 15/128 and 2 times this number at its optimum. Cap exact powers.
    """
    _natural(count, 1)
    _natural(budget)
    if budget > 4096:
        raise ValueError("budget exceeds exact arithmetic cap")
    used = min(count, budget)
    lengths = Q(16**used - 1, 15 * 16**budget)
    return Q(count - 1, count**2) * (count - used + lengths)


class Estimate(NamedTuple):
    value: Q
    probes: int
    complete: bool


def sample_energy(count, budget, digit, randbelow):
    """CD-07. A hard-budget estimate with a disclosed overflow flag.

    digit(d) reads position d>=1 of ONE seed with the floor convention.
    The risk guarantee assumes independent uniform randbelow draws.
    Charge both readings on each comparison level, including repeats.
    """
    _natural(count, 1)
    _natural(budget)
    return _sample_pairs(count, budget, digit, randbelow, 0)


def _outside_pair(count, prefix, index):
    """Unrank ordered pairs outside the prefix square, including the diagonal."""
    width = count - prefix
    if index < prefix * width:
        a, offset = divmod(index, width)
        return a, prefix + offset
    offset, b = divmod(index - prefix * width, count)
    return prefix + offset, b


def _sample_pairs(count, budget, digit, randbelow, prefix):
    trials = budget // 4
    if not trials:
        return Estimate(Q(1, 6), 0, False)

    def draw(n):
        value = randbelow(n)
        _natural(value)
        if value >= n:
            raise ValueError("random draw outside range")
        return value

    probes = events = 0
    for _ in range(trials):
        if prefix:
            a, b = _outside_pair(count, prefix, draw(count**2 - prefix**2))
        else:
            a, b = draw(count), draw(count)
        # Parity of the four strict comparisons. Resolve only at the
        # first unequal digit of each pair. Never compare phases directly.
        live = {(i, j) for i in range(2) for j in range(2)}
        parity = False
        depth = 0
        while live:
            if probes + 2 > budget:
                return Estimate(Q(1, 6), probes, False)
            depth += 1
            phases = (digit(a + depth), digit(b + depth))
            probes += 2
            for v in phases:
                _natural(v)
                if v >= 16:
                    raise ValueError("invalid radix-16 digit")
            coins = draw(16), draw(16)
            for i, j in tuple(live):
                if phases[i] != coins[j]:
                    parity ^= phases[i] > coins[j]
                    live.remove((i, j))
        events += parity
    return Estimate(Q(1, 6) - Q(events, 2*trials), probes, True)


class GreenPlan(NamedTuple):
    prefix: int
    sample_cap: int


def green_plan(count, budget, *, positional=False):
    """CD-08. Reserve a prefix, then sample only outside its clock square."""
    _natural(count, 1)
    _natural(budget)
    if type(positional) is not bool:
        raise ValueError("expected boolean positional flag")

    def cost(t):
        return t*(t+1)//2 if positional else t

    unit = count if positional else 1
    total = cost(count)
    if budget >= total:
        length = (isqrt(8*budget + 1) - 1)//2 if positional else budget
        return GreenPlan(length, 0)
    missing = (total - budget + unit - 1)//unit
    prefix = max(0, count - 4*missing)
    return GreenPlan(prefix, (budget - cost(prefix))//(2*unit))


class GreenResult(NamedTuple):
    value: Q
    probes: int
    spent: int
    complete: bool


def _truncated_energy(digits, count):
    # Scaled phase numerators with a common denominator. Sum distances
    # by sorted rank and squared distances by the second moment.
    prefix = 0
    for d in digits:
        prefix = 16*prefix + d
    den = 16**len(digits)
    phases = []
    for _ in range(count):
        phases.append(prefix)
        prefix = 16*prefix % den
    absolute = sum((2*i+1-count)*v for i, v in enumerate(sorted(phases)))
    squared = count * sum(v*v for v in phases) - sum(phases)**2
    return Q(1, 6) + Q(2*(squared-den*absolute), count**2 * den**2)


def estimate_green(count, budget, digit, randbelow, *, positional=False):
    """Worst-input risk counts aborts. Complete only says the plan finished.

    Position d costs d for positional=True, one otherwise. No free repeats.
    A successful randomized output is not a certified enclosure.
    """
    prefix, cap = green_plan(count, budget, positional=positional)
    probes = spent = 0

    def read(d):
        nonlocal probes, spent
        spent += d if positional else 1
        if spent > budget:
            raise RuntimeError("digit budget exceeded")
        probes += 1
        value = digit(d)
        _natural(value)
        if value >= 16:
            raise ValueError("invalid radix-16 digit")
        return value

    size = min(count, prefix)
    digits = [read(j+1) for j in range(prefix)]
    mass = Q(size**2, count**2)
    fixed = mass * _truncated_energy(digits, size) if size else Q()
    if size == count:
        return GreenResult(fixed, probes, spent, True)
    sample = _sample_pairs(count, cap, read, randbelow, size)
    return GreenResult(fixed + (1-mass)*sample.value, probes, spent, sample.complete)


if __name__ == "__main__":
    for n, width in [(8, 1), (8, 3), (32, 1), (32, 4)]:
        digits = n + width - 1
        prefix = source_prefix(digits)
        bounds = energy_interval(word_trace(prefix, n, width), width)
        print(f"N={n} L={width} prefix={prefix:0{digits}x}")
        for label, (energy, tail) in zip(("inf", "sup"), bounds):
            print(f"{label} {energy} at tail {tail}")
