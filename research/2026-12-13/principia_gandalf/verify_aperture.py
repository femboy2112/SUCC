"""Standalone exact finite checks for GA-03 through GA-05 (requires SymPy).

Run: python research/2026-12-13/principia_gandalf/verify_aperture.py
Finite checks, not universal proof or source-orbit validation.
"""
from fractions import Fraction as F
from math import gcd

import sympy as sp


def verify():
    x = sp.symbols("x")
    for m in range(2, 129):
        P = sp.Poly(sp.cyclotomic_poly(m, x), x)
        a, b, c = (
            int(P.eval(1)),
            int(P.diff().eval(1)),
            int(P.diff().diff().eval(1)),
        )
        susceptibility = -2 * (F(b, a) ** 2 - F(c, a) - F(b, a))
        # Independent counting definition of the Jordan totient.
        j2 = sum(
            gcd(gcd(i, j), m) == 1
            for i in range(m)
            for j in range(m)
        )
        assert susceptibility == F(j2, 6), (m, susceptibility, j2)
        factors = sp.factorint(m)
        expected = next(iter(factors)) if len(factors) == 1 else 1
        assert a == expected, (m, a, expected)
    print("PASS: primitive susceptibility trace and seam norm for m=2..128")

    for m in range(2, 17):
        S = sp.zeros(m)
        for j in range(m):
            S[(j + 1) % m, j] = 1
        I = sp.eye(m)
        P0 = sp.ones(m) / m
        Q = I - P0
        D = 2 * I - S - S.T
        C = (S + I) * (S - I + P0).inv() * Q  # G=i*C
        chi = (Q - C * C) / 2
        Dplus = (D + P0).inv() - P0
        assert C.T == -C, m
        assert chi == 2 * Dplus, m
        assert sp.trace(chi) == sp.Rational(m * m - 1, 6), m
    print("PASS: exact rational matrix identities for m=2..16")


if __name__ == "__main__":
    verify()
