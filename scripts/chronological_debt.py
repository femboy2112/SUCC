"""Sharp Green-energy interval over continuations of chronological radix-16 words.

Finite exact arithmetic. Run from the repository root with
python -m scripts.chronological_debt
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations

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


if __name__ == "__main__":
    for n, width in [(8, 1), (8, 3), (32, 1), (32, 4)]:
        digits = n + width - 1
        prefix = source_prefix(digits)
        bounds = energy_interval(word_trace(prefix, n, width), width)
        print(f"N={n} L={width} prefix={prefix:0{digits}x}")
        for label, (energy, tail) in zip(("inf", "sup"), bounds):
            print(f"{label} {energy} at tail {tail}")
