"""Exact finite-horizon design for SCG-02 with at most two atoms per law.

The objective is K4, conditional on the original SCG-01 gate. The result
concerns the stated bound, with no inference of sparsity from measurements.
"""
from fractions import Fraction as Q
from itertools import count
from math import isqrt, prod
from typing import NamedTuple

from .certificate import certify, wasserstein_constants
from .enclosure import rectangle_moment


class Design(NamedTuple):
    indices: tuple[int, int, int, int]
    scale: int
    defect_bound: Q
    k4: Q


class Limit(NamedTuple):
    prefix: tuple[int, int, int]
    scale: int
    defect_bound: Q
    k4_infimum: Q


def _multiplier(k, band):
    radius = band+4
    reciprocal = 2*radius*3**(radius + radius**2)
    return 24*reciprocal*Q(band, 2*k)**3


def _first(lo, hi, predicate):
    """First true index of a monotone predicate, or hi + 1 if absent."""
    if hi is None:
        hi = lo
        while not predicate(hi):
            hi *= 2
    hi += 1
    while lo < hi:
        mid = (lo + hi) // 2
        if predicate(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def _scale(support, band, n):
    # The logarithm of 1+q is strictly convex on the feasible interval.
    a = 8*n + 1
    b = 3 + band
    last = (a-1)//support - b - 3
    if last < 1:
        return None

    def parts(h):
        num = a*(h+b)*(h+b+1)*(h+b+2)
        den = h**3 * (a - support*(h+b+3))
        return num, den

    def turns(h):
        u, v = parts(h)
        x, y = parts(h+1)
        return u*y <= x*v

    h = _first(1, last-1, turns)
    u, v = parts(h)
    if u >= 2*v:
        return None
    return h, Q(u-v, v)


def _z(n):
    return Q(1, 8*n+1)


def _interiors(first, last):
    """Minimize the absolute cubic leading-coefficient functional.

    Write a,b,c for positive consecutive z gaps, L for their sum. The
    objective S = 2(a+c)/(abcL) is attained continuously at a=c=L/4.
    Scan the outer gap outwards. For each a, bracket c* = sqrt(aL)-a.
    """
    # last=None represents z_last=0 only for the limiting lower bound.
    high, low = _z(first), _z(last) if last is not None else Q(0)
    length = high-low
    split = _first(first+1, None if last is None else last-2,
                   lambda i: 4*(high-_z(i)) >= length)
    best = None
    right = count(split) if last is None else range(split, last-1)
    for side in (range(split-1, first, -1), right):
        for i in side:
            a = high-_z(i)
            if best is not None:
                # The relaxed lower bound is 2/(aL (sqrt(L)-sqrt(a))^2).
                # It increases away from the split on each side.
                d = length + a - 2/(best[0]*a*length)
                if d < 0 or d*d < 4*a*length:
                    break
            j0 = _first(i+1, None if last is None else last-1,
                        lambda j: (a+_z(j)-low)**2 <= a*length)
            for j in (j0-1, j0):
                if i < j and (last is None or j < last):
                    c = _z(j)-low
                    b = length-a-c
                    candidate = 2*(a+c)/(a*b*c*length), i, j
                    if best is None or candidate < best:
                        best = candidate
    return best


def _optimize(k, g, band, horizon):
    support = 8*(g-1) + 5 + 8*k
    last = _z(horizon) if horizon is not None else Q(0)
    best = None
    for first in (range(horizon-2) if horizon is not None else count()):
        lower = 32/(_z(first)-last)**3
        if best is not None and lower > best[0]:
            break
        result = _scale(support, band, first)
        if result is None:
            continue
        h, q = result
        if best is not None and lower > best[0]*(1-q):
            continue
        s, i, j = _interiors(first, horizon)
        candidate = s/(1-q), (first, i, j), h, q
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise ValueError("no four-sample design passes the sufficient gate")
    return best


def optimal_four(k, g, band, horizon):
    """Global minimum of SCG-02 K4 over the gate with indices 0..horizon.

    Ties use lexicographic chronological indices, then smallest scale.
    No feasible design means the sufficient test is inconclusive.
    """
    if any(type(x) is not int or x < 1 for x in (k, g, band, horizon)):
        raise ValueError("positive integer parameters required")
    reduced, prefix, h, q = _optimize(k, g, band, horizon)
    indices = prefix + (horizon,)
    # Reconcile the reduced objective with the full donor implementation.
    bound = wasserstein_constants(k, g, band, 2, h, indices)[4]
    if (q != certify(k, g, band, 2, h, indices) or
            bound != _multiplier(k, band)*reduced):
        raise ArithmeticError("SCG-02 reduction mismatch")
    return Design(indices, h, q, bound)


def limiting_four(k, g, band):
    """Exact unattained infimum over all finite integer schedules.

    Append a finite integer larger than the returned prefix to approach
    the infimum. No measurement at z=0 is assumed or certified.
    """
    if any(type(x) is not int or x < 1 for x in (k, g, band)):
        raise ValueError("positive integer parameters required")
    reduced, prefix, h, q = _optimize(k, g, band, None)
    return Limit(prefix, h, q, _multiplier(k, band)*reduced)


def reciprocal_bound(band):
    """Integer upper bound for 2/|Gamma| on unit disks over the band."""
    if type(band) is not int or band < 1:
        raise ValueError("positive integer band required")
    t = (band+1)**2
    # N = 3t makes the exponential tail at most exp(1/6) <= 6/5.
    squared = Q(144, 25) * prod(Q(j*j+t, j*j) for j in range(2, 3*t+1))
    return isqrt(squared.numerator // squared.denominator) + 1


def native_factor(k, g, band, m):
    """Exact ratio K'_m/K_m, constant over all admissible schedules."""
    if type(m) is not int or m not in (2, 3, 4):
        raise ValueError("union of two to four nodes required")
    moment = rectangle_moment(k, g, m-1)
    improved = reciprocal_bound(band)
    radius = band+4
    original = 2*radius*3**(radius+radius**2)
    return Q(min(improved, original), original) * (4*k)**(m-1)/moment


def _law(band, atoms):
    if not isinstance(atoms, (tuple, list)) or not 1 <= len(atoms) <= 2:
        raise ValueError("one or two atoms required")
    masses = {}
    for frequency, weight in atoms:
        if any(type(v) not in (int, Q) for v in (frequency, weight)):
            raise ValueError("exact rational inputs required")
        if abs(frequency) > band or weight <= 0 or frequency in masses:
            raise ValueError("distinct in-band atoms with positive mass required")
        masses[frequency] = Q(weight)
    if sum(masses.values()) != 1:
        raise ValueError("atomic part must carry the entire probability")
    return masses


def separation_floor(k, g, band, scale, indices, left, right, *, readout):
    """Lower bound on the maximum full complex sample difference for two laws.

    This checks explicit mathematical probabilities, not their physical origin.
    Any unlisted component, including a continuum, invalidates the model.
    """
    if readout != "complex":
        raise ValueError("full complex responses required")
    bounds = wasserstein_constants(k, g, band, 2, scale, indices)
    lhs, rhs = _law(band, left), _law(band, right)
    support = sorted(lhs.keys() | rhs.keys())
    if len(support) == 1:
        return Q(0)
    cost = cumulative = Q(0)
    for a, b in zip(support, support[1:]):
        cumulative += lhs.get(a, 0) - rhs.get(a, 0)
        cost += abs(cumulative)*(b-a)
    m = len(support)
    return (cost/(m-1))**(m-1) / (bounds[m]*native_factor(k, g, band, m))
