"""Positive rational-moment rivals of a finite literal BBP forcing report.

Indices j are zero-based moments. No floating point, fitted digits or
unverified square roots. Only the forcing and initial envelope are imported.
"""
from fractions import Fraction as Q
from functools import lru_cache
from importlib import import_module
from math import ceil, comb, isqrt

IR = import_module("..principia_redistributionis_informationis.redistribution", __package__)


def _radius(r):
    if type(r) not in (Q, int) or not 0 < r <= 1:
        raise ValueError("expected 0 < rational radius <= 1")
    return Q(r)


def _choose(n, j):
    return comb(n, j) if 0 <= j <= n else 0


def _integral(j, m):
    return Q(_choose(2*j, j-m) - _choose(2*j, j-m-2), 8 * 4**j)


def moment(r, n, j):
    """Moment j of signed direction n. All j<n vanish identically."""
    r = _radius(r)
    IR.natural(n)
    IR.natural(j)
    if j < n:
        return Q()
    return r**(j+1) * (_integral(j+1, n+1) - _integral(j, n+1))


@lru_cache(maxsize=128)
def _response(r, n, bits):
    z = 32/r - 1
    d = z*z - 1
    scale = 1 << bits
    root = isqrt((d.numerator * scale**2) // d.denominator)
    # q=1/(z+sqrt(z^2-1)), preserving the direction of both endpoints.
    return tuple((z-1) / (4 * (z + Q(i, scale))**(n+2)) for i in (root+1, root))


def response(r, n, bits):
    """Outward rational bounds on the exact resolvent increment."""
    return _response(_radius(r), IR.natural(n), IR.natural(bits, 1))


def periodic_target(r, first):
    """Choose a finite hexadecimal expansion strictly inside the corridor."""
    r = _radius(r)
    first = IR.natural(first, 1)
    radius = response(r, first, 8)[0]/8
    precision = 1
    while Q(2, 16**precision) >= radius:
        precision *= 2
    lo, hi = IR.tail_box(0, precision)
    target = Q(int(lo * 16**precision), 16**precision)
    if not target <= lo < hi < target + radius:
        raise ArithmeticError("initial enclosure failed")
    return target


def _weight(index, critical):
    if type(critical) is not bool:
        raise ValueError("select geometric or dyadic block weights")
    exponent = 2*((index+1).bit_length()-1) if critical else index
    return Q(1, 8 << exponent)


def residual(r, first, target, prefix, bits, *, critical=False):
    """Enclose target minus literal completion minus chosen increments."""
    r = _radius(r)
    IR.natural(first, 1)
    IR.natural(bits, 1)
    if type(target) not in (Q, int):
        raise ValueError("rational target required")
    low, high = IR.tail_box(0, bits)
    a, b = target-high, target-low
    for i, c in enumerate(prefix):
        if type(c) not in (Q, int) or abs(c) >= _weight(i, critical):
            raise ValueError("coefficient outside strict budget")
        x, y = response(r, first+i, bits)
        a -= max(c*x, c*y)
        b -= min(c*x, c*y)
    return a, b


def periodic_coefficients(r, first, count, *, critical=False):
    """Produce a consistent prefix of the infinite construction.

    The next step depends only on previous choices. Report every successful
    precision so a checker can recompute the strict enclosures.
    """
    r = _radius(r)
    target = periodic_target(r, first)
    steps = []
    prefix = []
    grid = ceil(512/r)
    bits = 8
    for i in range(IR.natural(count)):
        n = first+i
        w = _weight(i, critical)
        while True:
            a, b = residual(r, first, target, prefix, bits, critical=critical)
            x, y = response(r, n, bits)
            numerator = round((a+b)*grid / ((x+y)*w))
            c = w * Q(max(1-grid, min(grid-1, numerator)), grid)
            limit = _weight(i+1, critical) * response(r, n+1, bits)[0]
            if max(abs(a-max(c*x, c*y)), abs(b-min(c*x, c*y))) < limit:
                prefix.append(c)
                steps.append((c, bits))
                break
            bits *= 2
    return target, tuple(steps)


def rival_moment(r, first, prefix, j, *, critical=False):
    """Return a stabilized rational moment or refuse insufficient history."""
    r = _radius(r)
    IR.natural(first, 1)
    IR.natural(j)
    if j >= first + len(prefix):
        raise ValueError("missing coefficient")
    value = IR.force(j+1)
    for i, c in enumerate(prefix):
        if type(c) not in (Q, int) or abs(c) >= _weight(i, critical):
            raise ValueError("coefficient outside strict budget")
        value += c * moment(r, first+i, j)
    return value


def _multiply(p, q):
    out = [Q()] * (len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return tuple(out)


def _expect(p, shift=0):
    return sum((c*IR.force(i+shift+1) for i, c in enumerate(p)), Q())


def _orthogonal(weight, degree):
    # Monic polynomial for the positive weighted measure. Positive
    # definiteness guarantees nonzero leading pivots, including near rank loss.
    rows = [[_expect(weight, i+j) for j in range(degree+1)]
            for i in range(degree)]
    for j in range(degree):
        pivot = rows[j][j]
        if pivot <= 0:
            raise ArithmeticError("unexpected nonpositive pivot")
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(degree):
            if i != j:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    return tuple(-row[-1] for row in rows) + (Q(1),)


def extremum(first, upper):
    """Sharp unrestricted completion and monic support polynomial, R=1.

    Reads only the first 'first' forcing terms. No root approximation.
    Coefficients are in increasing order.
    """
    IR.natural(first, 1)
    if type(upper) is not bool:
        raise ValueError("select lower or upper endpoint")
    b = int(upper)
    a = (first-b) % 2
    weight = (Q(),)*a + ((Q(1), Q(-1)) if b else (Q(1),))
    p = _orthogonal(weight, (first-a-b)//2)
    support = _multiply(tuple((-1)**b * v for v in weight), p)
    double = _multiply(support, p)
    # (Q(16)-Q(x))/(16-x) by synthetic division.
    h = [Q()] * first
    h[-1] = double[-1]
    for j in range(first-2, -1, -1):
        h[j] = double[j+1] + 16*h[j+1]
    at16 = double[0] + 16*h[0]
    return _expect(h)/at16, support


def endpoint_moments(first, upper, count):
    """Continue the quadrature witness by its rational recurrence."""
    _, p = extremum(first, upper)
    order = len(p)-1
    row = []
    for i in range(IR.natural(count)):
        if i < order:
            row.append(IR.force(i+1))
        else:
            row.append(-sum(c*m for c, m in zip(p[:-1], row[-order:])))
    return tuple(row)
