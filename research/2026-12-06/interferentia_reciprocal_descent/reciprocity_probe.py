"""Exact BBP coefficient/cutoff controls and independent numerical Mellin checks.

Requires Python 3, mpmath and SymPy. Numerical checks use 55-digit arithmetic.
Run: python reciprocity_probe.py
"""

from fractions import Fraction as F
import json

import mpmath as mp
import sympy as sp


P = (4, 0, 0, -2, -1, -1)
Q = (0, 4, 2, 2, 0, 0, -F(1, 2))


def poly(coefficients, t):
    return sum(c * t**k for k, c in enumerate(coefficients))


def partial_sum(taps, count):
    return sum(
        F(c, (8 * n + k + 1) * 16 ** (n + 1))
        for n in range(count)
        for k, c in enumerate(taps)
    )


def exterior_sum(count):
    # Integrate the original P polynomial against the reciprocal finite weight.
    return -sum(
        F(16) ** (count - n - 1) * c * F(2) ** (-excess) / excess
        for n in range(count)
        for k, c in enumerate(P)
        if (excess := 8 * (count - n) - k - 1) > 0
    )


def exact_checks():
    reverse = tuple(-F(2) ** (3 - k) * P[6 - k] if 0 < k <= 6 else 0
                    for k in range(7))
    assert reverse == Q
    assert set(k for k, c in enumerate(P) if c) == {0, 3, 4, 5}
    assert {5 - k for k, c in enumerate(P) if c} == {0, 1, 2, 5}
    points = {F(n, d) for n in range(1, 14) for d in range(1, 8)}
    for t in points:
        assert poly(Q, t) == -t**6 * poly(P, 2 / t) / 8
        assert (poly(P, t) + poly(Q, t)) * (t*t - 2*t + 2) == 8 - t**8 / 2
    sizes = [1, 2, 3, 5, 7, 12, 19, 31]
    for n in sizes:
        assert partial_sum(Q, n) == exterior_sum(n)
    assert partial_sum(P, 1) == F(47, 240)
    assert partial_sum(Q, 1) == F(65, 336)
    # At t=1 moving or removing the minus/reciprocal weight changes the result.
    assert poly(Q, F(1)) != poly(P, F(2)) / 8
    assert poly(Q, F(1, 2)) != -F(1, 2)**5 * poly(P, F(4)) / 8
    assert partial_sum(Q, 5) != partial_sum(P, 5)
    return len(points), len(sizes)


def cyclotomic_check():
    """Clear the analytic denominators and compare polynomials over Q(omega)."""
    w, z = sp.symbols('w z')
    sqrt2 = w - w**3
    p = [4, 0, 0, -4 * sqrt2, -4, -4 * sqrt2]
    coeffs = [a - b for a, b in zip(p, reversed(p))]
    poles = [w**(8 - m) for m in range(1, 7)]
    numerator = sum(a * (z + pole) * sp.prod(z - u for u in poles if u != pole)
                    for a, pole in zip(coeffs, poles))
    constant = -32 * (w**3 + w**2)
    expected = constant * z * (z**2 + z + 1) * (z**2 + w*z + w**2)
    assert sp.rem(numerator - expected, w**4 + 1, w) == 0
    # Omitting the one-unit phase shift destroys the polynomial identity.
    unshifted = constant * z * (z**2 + z + 1)**2
    assert sp.rem(numerator - unshifted, w**4 + 1, w) != 0


def mellin_checks():
    mp.mp.dps = 55
    sqrt2 = mp.sqrt(2)
    p = [mp.mpf(c) * sqrt2**k for k, c in enumerate(P)]
    b = p[::-1]
    odd = [a + c for a, c in zip(p, b)]
    even = [a - c for a, c in zip(p, b)]
    assert all(c < 0 for c in odd)
    assert all(sum(even[:j + 1]) > 0 for j in range(5))

    def cot_form(coeffs, s):
        return mp.pi / 8 * sum(c * mp.cot(mp.pi * (s + k + 1) / 8)
                               for k, c in enumerate(coeffs))

    def folded(coeffs, s, sign):
        # u=-log(x); expm1 retains cancellation at the inversion fixed point.
        def kernel(u):
            if not u:
                if sign == -1:
                    return (1 - 2 * s) * sum(coeffs) / 8
                return -sum(k*c for k, c in enumerate(coeffs)) / 4
            x = mp.exp(-u)
            if sign == -1:
                powers = -mp.exp(-s * u) * mp.expm1((2 * s - 1) * u)
                numerator = poly(coeffs, x)
            else:
                powers = mp.exp(-s * u) + mp.exp((s - 1) * u)
                numerator = -mp.expm1(-u) * poly(
                    [sum(coeffs[:j + 1]) for j in range(5)], x)
            return x * powers * numerator / (-mp.expm1(-8 * u))

        return mp.quad(kernel, [0, 1, mp.inf])

    args = [mp.mpf('-0.6'), mp.mpf('0.5'), mp.mpf('1.7'),
            mp.mpc('-0.25', '0.7'), mp.mpc('0.5', '2.1'), mp.mpc('1.25', '-1.4')]
    tolerance = mp.mpf('1e-42')
    largest = 0
    for s in args:
        for coeffs, sign in [(odd, -1), (even, 1)]:
            actual = folded(coeffs, s, sign)
            reference = cot_form(coeffs, s)
            largest = max(largest, abs(actual - reference))
            assert abs(actual - reference) < tolerance
            assert abs(reference - sign * cot_form(coeffs, 1 - s)) < tolerance
        if mp.im(s):
            assert mp.im(cot_form(odd, s)) * mp.im(s) > 0
    assert abs(cot_form(odd, mp.mpf('0.5'))) < tolerance
    assert cot_form(even, mp.mpf('0.5')) > 0
    # Breaking one mirrored coefficient kills the central zero.
    mutant = odd[:]
    mutant[0] += 1
    assert abs(cot_form(mutant, mp.mpf('0.5'))) > mp.mpf('0.1')
    return 2 * len(args), mp.nstr(largest, 4)


if __name__ == '__main__':
    points, cutoffs = exact_checks()
    cyclotomic_check()
    comparisons, error = mellin_checks()
    print(json.dumps({'exact_rational_points': points, 'exact_selected_cutoffs': cutoffs,
                      'even_cyclotomic_identity': True,
                      'folded_vs_cotangent': comparisons, 'largest_absolute_error': error,
                      'mutants_detected': ['chart sign', 'degree shift',
                                           'untransformed interior', 'asymmetric tap',
                                           'unshifted cubic factors']},
                     sort_keys=True))
