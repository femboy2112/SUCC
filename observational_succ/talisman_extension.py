"""Exact chronological extension and hostile fixed-tape controls for TALISMAN.

All candidate arithmetic is rational. A reset is NOT the original BBP source.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, lcm

from observational_succ.duck_bbp import source_tail_budget, tail_interval
from observational_succ.talisman_overlap import Overlap


def floor(x: F) -> int:
    return x.numerator // x.denominator


def historical_conductor(o: Overlap, n: int) -> int:
    if not 0 <= n <= o.end:
        raise ValueError("outside paid history")
    return lcm(*(o.force(i).denominator for i in range(1, n+1)))


def corrected_word(o: Overlap, n: int, length: int, depth: int,
                   *, scaled: int | None = None) -> int | None:
    """Certify completed phase word by a rational enclosure, not a float.

    scaled is a marked comparison entry in the same chart D.
    None means the enclosure crosses a digit boundary.
    """
    if not 0 <= n <= o.end or length < 0:
        raise ValueError("invalid word domain")
    u = F(o.scaled[n] if scaled is None else scaled, o.D)
    lo, hi = tail_interval(n, depth)
    M = 16**length
    a, b = M*(u+lo), M*(u+hi)
    j = floor(a)
    # Strict upper tail enclosure permits equality at next boundary.
    return j % M if b <= j+1 else None


def cylinder_count(grid: int, offset: F, lo: F, hi: F) -> int:
    """Count translated grid points mod 1 in the half-open nonwrapping arc.

    All grid points counted exactly, including equality at the left endpoint.
    """
    if grid < 1 or not 0 <= lo <= hi <= 1:
        raise ValueError("invalid grid or arc")
    # Use all integer translates: one representative per point in [0,1).
    # ceil(y) = -floor(-y).
    return floor(grid*(offset-lo))-floor(grid*(offset-hi))


def shifted_cells(o: Overlap, M: int, shift: F) -> tuple[int, ...]:
    """Raw phase cells under a single rational change at overlap entry."""
    if M < 1:
        raise ValueError("positive aperture")
    q = shift.denominator
    r = shift.numerator % q
    out = []
    for n in range(o.start, o.end+1):
        out.append(M*((o.scaled[n] % o.D)*q + r*o.D)//(o.D*q) % M)
        r = 16*r % q
    return tuple(out)


def transport_support(before: tuple[int, ...], after: tuple[int, ...],
                      M: int, shifts: tuple[F, ...]) -> tuple[int, int]:
    """Check exact finite translation support; return maximum both ways."""
    if not before or len(before) != len(after) or len(before) != len(shifts) or M < 1:
        raise ValueError("invalid transport")
    forward, inverse = {}, {}
    for j, k, t in zip(before, after, shifts):
        if not 0 <= j < M or not 0 <= k < M:
            raise ValueError("invalid cell label")
        r = floor(M*t)
        if (k-j-r) % M not in {0, 1 % M}:
            raise ValueError("unpaid cell transport")
        forward.setdefault(j, set()).add(k)
        inverse.setdefault(k, set()).add(j)
    return max(map(len, forward.values())), max(map(len, inverse.values()))


@dataclass(frozen=True)
class CounterEntry:
    start: int
    locked_end: int
    D_entry: int
    L_entry: int
    delta: F
    scaled: tuple[int, ...]   # complete unwrapped comparison on whole overlap
    bound: F                  # a priori uniform distance below marked integer


def literal_force_lock(o: Overlap, M: int, horizon: int) -> CounterEntry:
    """A different entry, same historical alphabet, all bank residues/forces.

    Look ahead using the literal source to choose an entry near a target
    integer. Round only in the *entry* conductor, never in the future one.
    """
    a, b = o.start, o.end
    if M < 2 or not 0 <= horizon <= b-a:
        raise ValueError("invalid lock domain")
    Da = historical_conductor(o, a)
    assert Da % o.Q == 0 and o.D % Da == 0
    La = Da // o.Q
    bound = source_tail_budget(a)+F(2*16**horizon, La)
    if bound >= F(1, M):
        raise ValueError("entry alphabet too small for requested certificate")
    U = F(o.scaled[a], o.D)
    J = floor(U)+1
    _, upper = tail_interval(a, horizon)
    shift = F(floor(La*(J-upper-U)), La)
    if not shift:
        shift -= F(1, La)  # distinct from authentic entry, always
    v = U+shift
    assert 0 < J-v < F(1, M)
    z = o.D*v
    assert z.denominator == 1
    z = int(z)
    out = [z]
    for n in range(a+1, b+1):
        f = o.D*o.force(n)
        assert f.denominator == 1
        z = 16*z+int(f)
        out.append(z)
    return CounterEntry(a, a+horizon, Da, La, shift, tuple(out), bound)


def hot_grid_bound(grid: int, M: int, q: int, K: int, t: int) -> int:
    """Upper bound for >=t of q disjoint M-ary words in a fixed K-list.

    Counts candidate entry points, NOT probability that a selected entry
    is authentic. No assumptions of independence of actual source clocks.
    """
    if grid < 1 or M < 2 or q < 1 or not 0 <= K <= M or not 0 <= t <= q:
        raise ValueError("invalid cylinder bound")
    cells = M**q
    return min(grid, comb(q,t)*K**t*M**(q-t)*((grid+cells-1)//cells))


def disjoint_extension_bound(grid: int, constraints: tuple[tuple[int,int,int], ...]) -> int:
    """Single-grid count for disjoint (digit offset, length, list size) marks."""
    if grid < 1 or not constraints:
        raise ValueError("positive grid and at least one mark")
    ordered = sorted(constraints)
    begin = ordered[0][0]
    end = begin
    count = 1
    paid = 0
    for u,d,K in ordered:
        if u < end or u < 0 or d < 1 or not 0 <= K <= 16**d:
            raise ValueError("overlapping or invalid digit marks")
        end = u+d
        paid += d
        count *= K
    span = end-begin
    cells = 16**span
    return min(grid, ((grid+cells-1)//cells)*16**(span-paid)*count)
