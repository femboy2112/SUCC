"""PRINCIPIA VACUI COMPRESSI — core (stdlib).  Exact Fractions where the
statement is algebraic; floats only for the two theta-series sanity checks,
which are labelled FLOAT in the probe."""
from __future__ import annotations

from fractions import Fraction
from math import comb, exp, pi as PI_FLOAT, cos


def fock_origin_ratio(n: int) -> Fraction:
    """|psi_{2n}(0)|^2 / |psi_0(0)|^2 from the ladder recurrence
    psi_{k+1}(0) = -sqrt(k/(k+1)) psi_{k-1}(0)."""
    r = Fraction(1)
    for k in range(1, n + 1):
        r *= Fraction(2 * k - 1, 2 * k)
    return r


def wallis_enclosure(n: int):
    """Exact rationals (lo, hi) with lo < pi < hi obtained from Fock data only:
    W_n = (4^n / C(2n,n))^2 / (2n+1),  2 W_n < pi < 2 W_n (2n+1)/(2n)."""
    w = Fraction(16**n, comb(2 * n, n) ** 2 * (2 * n + 1))
    return 2 * w, 2 * w * Fraction(2 * n + 1, 2 * n)


def pi_enclosure(digits: int = 60):
    """Independent exact rational enclosure of pi (Machin, integer arithmetic)."""
    scale = 10 ** (digits + 10)

    def arctan_inv(q):
        total, term, k, q2 = 0, scale // q, 0, q * q
        while term:
            total += term // (2 * k + 1) if k % 2 == 0 else -(term // (2 * k + 1))
            term //= q2
            k += 1
        return total

    v = 16 * arctan_inv(5) - 4 * arctan_inv(239)
    slack = 10**6                                   # far above the accumulated truncation error
    return Fraction(v - slack, scale), Fraction(v + slack, scale)


def squeeze_number(b: Fraction, n: int) -> Fraction:
    """<N> in the n-fold squeezed vacuum D_b^n |0>: sinh^2(n ln b) = (b^n - b^-n)^2 / 4."""
    return (b**n - b ** (-n)) ** 2 / 4


def squeeze_energy(b: Fraction, n: int) -> Fraction:
    """E_n / (hbar omega) = <N> + 1/2 = (b^2n + b^-2n)/4, from Var x = b^2n/2, Var p = b^-2n/2."""
    return (b ** (2 * n) + b ** (-2 * n)) / 4


def wrapped_density_images(x: float, mu: float, sigma: float, terms: int = 60) -> float:
    s = 0.0
    for k in range(-terms, terms + 1):
        s += exp(-((x - mu + k) ** 2) / (2 * sigma * sigma))
    return s / (sigma * (2 * PI_FLOAT) ** 0.5)


def wrapped_density_fourier(x: float, mu: float, sigma: float, terms: int = 60) -> float:
    s = 1.0
    for h in range(1, terms + 1):
        s += 2 * exp(-2 * PI_FLOAT**2 * sigma * sigma * h * h) * cos(2 * PI_FLOAT * h * (x - mu))
    return s
