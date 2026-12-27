"""ASC-F6. Legal competitors and sharp local controls for gap (12, 19).

The finite shadow certificate applies to every prescribed finite lookback,
with the local realization allowed to depend on that lookback. It does not
supply the earlier history of a selected source. See docs/ascensio/SUFFIX.md.
"""

from collections.abc import Iterator
from functools import cache
from itertools import combinations

from . import cucc

Word = tuple[int, ...]
_G, _P = 3**12, 2**19
_P_INV = pow(_P, -1, _G)


def gap_words() -> Iterator[Word]:
    """All twelve positive valuations of total cost nineteen, in order."""
    for cuts in combinations(range(1, 19), 11):
        yield tuple(b-a for a, b in zip((0,) + cuts, cuts + (19,)))


def _carry(word: Word) -> int:
    if (type(word) is not tuple or len(word) != 12
            or any(type(a) is not int or a < 1 for a in word) or sum(word) != 19):
        raise ValueError("expected a positive (12, 19) valuation word")
    carry, scale = 0, 1
    for a in word:
        carry, scale = 3*carry + scale, scale << a
    return carry


def _reverse(residue: int, depth: int, cost: int) -> Word | None:
    # Reaching a multiple of three is legal. It only prevents *further* steps.
    if 1000 * 3**depth >= 1051 << cost:
        return ()
    if depth == 12 or residue % 3 == 0:
        return None
    a = 1 if residue % 3 == 2 else 2
    # After choosing a, the largest possible future gain uses all remaining
    # steps at valuation one. No parity or positivity test on representatives.
    while 1000 * _G >= 1051 << (cost+a+11-depth):
        earlier = _reverse(((residue << a)-1)//3, depth+1, cost+a)
        if earlier is not None:
            return earlier + (a,)
        a += 2
    return None


def exclusion_witness(word: Word) -> Word | None:
    """Chronological competitor of gain >= 1051/1000, at most twelve steps.

    Every positive odd endpoint of the given word admits this competitor.
    None means that this particular gain and depth test fails.
    """
    return _reverse(_carry(word) * _P_INV % _G, 0, 0)


@cache
def survivors() -> frozenset[Word]:
    """Words with no exclusion witness."""
    return frozenset(w for w in gap_words() if exclusion_witness(w) is None)


def _visit(r: int, d: int, n: int) -> tuple[int, int]:
    # Before overshoot the shadow is r/2**d. After it, r is the integer
    # shadow and -d records the excess cost over eighteen.
    left, right = 3**n * _P, _G << (18-d)
    if left > right:
        raise ArithmeticError("shadow gain exceeds suffix gain")
    if d < 0:
        if d < -2 or r < 1 or r % 2 == 0 or (r == 5 and 2*left > right):
            raise ArithmeticError("invalid integral boundary")
        return 0, 1
    if r < 1 << d:
        raise ArithmeticError("shadow below one")
    interior, boundary = 1, 0
    if r % 3:
        a = 1 if (r << d) % 3 == 2 else 2
        while a <= d:
            x, y = _visit((r-(1 << (d-a)))//3, d-a, n+1)
            interior += x
            boundary += y
            a += 2
        x, y = _visit(((r << (a-d))-1)//3, d-a, n+1)
        interior += x
        boundary += y
    return interior, boundary


def shadow_certificate(word: Word) -> tuple[int, int]:
    """Verify all bounds in ASC-F6. Return interior and boundary visit counts."""
    numerator = _G + _carry(word)
    if word not in survivors():
        raise ValueError("word already excluded")
    if numerator % 4 != 2 or numerator >= 4*_G:
        raise ArithmeticError("invalid starting shadow")
    return _visit(numerator//2, 18, 0)


def local_seed(word: Word, lag: int, index: int = 0) -> int:
    """A positive odd Y >= 2**70 with no cheaper ancestor at cut k up to k+lag.

    index enumerates one arithmetic progression of controls. Replay every
    valuation. The auxiliary dyadic shadows alone are never actual histories.
    """
    _carry(word)
    if word not in survivors():
        raise ValueError("word already excluded")
    if any(type(i) is not int or i < 0 for i in (lag, index)):
        raise ValueError("nonnegative integral lag and index required")
    ternary = 3**max(lag, 2)
    base = cucc.word_seed(word)
    base += 2*_P * ((1-base)*pow(2*_P, -1, ternary) % ternary)
    period = 2*_P*ternary
    seed = base + (index + ((1 << 70)-base+period-1)//period)*period
    actual, endpoint = cucc.actual_word(seed, 12)
    if actual != word or 1000*endpoint >= 1051*seed:
        raise ArithmeticError("failed to realize the bounded local control")
    return seed
