"""Exact sufficient chronological sampling gate for the native rectangle law."""

from fractions import Fraction
from math import factorial, prod


def _positive(*args):
    if any(type(x) is not int or x < 1 for x in args):
        raise ValueError("positive integers required")


def _majorant(band, order, scale):
    return prod((Fraction(scale + 3 + band + j, scale) for j in range(order)),
                start=Fraction(1))


def schedule(k, g, band, atoms):
    """Return one sufficient scale and first index. No claim of minimality."""
    _positive(k, g, band, atoms)
    order = 2 * atoms - 1
    scale = 1
    while _majorant(band, order, scale) > Fraction(3, 2):
        scale *= 2
    support = 8 * (g - 1) + 5 + 8 * k
    # (1-u)^p >= 1-pu > 3/4 for 8*n+1 > 4*p*support.
    p = 3 + band + order + scale
    return scale, 4 * p * support // 8 + 1


def certify(k, g, band, atoms, scale, indices):
    """Return a rational upper bound on the normalized matrix defect.

    A failing gate is inconclusive about actual uniqueness. It also does
    not estimate the response errors or certify sparsity of a preparation.
    """
    _positive(k, g, band, atoms, scale)
    indices = tuple(indices)
    if (len(indices) != 2 * atoms
            or any(type(n) is not int or n < 0 for n in indices)
            or len(set(indices)) != len(indices)):
        raise ValueError("need 2s distinct nonnegative chronological indices")
    u = Fraction(8 * (g - 1) + 5 + 8 * k, 8 * min(indices) + 1)
    order = 2 * atoms - 1
    denominator = 1 - (3 + band + order + scale) * u
    if denominator <= 0:
        raise ValueError("tail bound unavailable")
    q = _majorant(band, order, scale) / denominator - 1
    if q >= 1:
        raise ValueError("no strict contraction")
    return q


def wasserstein_constants(k, g, band, atoms, scale, indices):
    """For m union nodes return C_m in W1 <= (m-1)(C_m epsilon)^(1/(m-1)).

    Use m=2..2s or maximize over that range for unknown joint support.
    Jensen's inequality m_i >= (4k)^i avoids a rectangle moment oracle.
    """
    indices = tuple(indices)
    q = certify(k, g, band, atoms, scale, indices)
    z = [Fraction(1, 8*n + 1) for n in indices]
    radius = band + 4
    reciprocal = 2 * radius * 3 ** (radius + radius**2)
    norm = Fraction(0)
    constants = {}
    for i in range(2 * atoms):
        row = sum(1 / prod((abs(x - y) for y in z[:i+1] if x != y),
                           start=Fraction(1)) for x in z[:i+1])
        norm = max(norm, row * Fraction(factorial(i), (4*k*scale)**i))
        if i:
            constants[i+1] = (i+1) * reciprocal * (2*band*scale)**i * norm / (1-q)
    return constants
