"""Verify reflected conductor recovery and the radial angular transport of GAMMA.md."""
import json
from fractions import Fraction
from math import comb, factorial

import mpmath as mp


# P+Q, after the native radius normalization, as pairs a + b sqrt(2).
ANGULAR = [(0, 4), (8, 0), (0, 4), (0, 0), (0, -4), (-8, 0), (0, -4), (0, 0)]
CHI4 = [0, 1, 0, -1]
CHI8 = [0, 1, 0, 1, 0, -1, 0, -1]


def bernoulli_values(order):
    values = [Fraction(1)]
    for n in range(1, order + 1):
        values.append(-sum(comb(n + 1, k) * b for k, b in enumerate(values)) / (n + 1))
    return values


def hurwitz_at_negative(n, bernoulli):
    """Use the Bernoulli special value of each original residue exactly."""
    scalar = radical = Fraction(0)
    for j, (a, b) in enumerate(ANGULAR, 1):
        x = Fraction(j, 8)
        polynomial = sum(comb(n + 1, k) * bernoulli[k] * x ** (n + 1 - k)
                         for k in range(n + 2))
        factor = -Fraction(8 ** n, n + 1) * polynomial
        scalar += a * factor
        radical += b * factor
    return scalar, radical


def kernel_derivatives(order):
    """Differentiate (sqrt(2) cosh u - 1) K(u) = 4 at the origin."""
    values = []
    for n in range(order + 1):
        scalar, radical = (4 if n == 0 else 0), 0
        for j in range(2, n + 1, 2):
            a, b = values[n - j]
            scalar -= 2 * comb(n, j) * b
            radical -= comb(n, j) * a
        # Divide by sqrt(2)-1, i.e. multiply by 1+sqrt(2).
        values.append((scalar + 2 * radical, scalar + radical))
    return values


def close(a, b):
    return abs(a - b) <= mp.mpf("1e-42") * max(1, abs(a), abs(b))


def completed_component(s, chi):
    d = len(chi)
    return (d / mp.pi) ** ((s + 1) / 2) * mp.gamma((s + 1) / 2) * mp.dirichlet(s, chi)


def observed(s):
    """Start from all eight angular addresses via their Hurwitz continuations."""
    total = sum((a + mp.sqrt(2) * b) * mp.zeta(s, mp.mpf(j) / 8)
                for j, (a, b) in enumerate(ANGULAR, 1) if a or b)
    return ((8 / mp.pi) ** ((s + 1) / 2) * mp.gamma((s + 1) / 2)
            * total / (4 * mp.sqrt(2) * mp.power(8, s)))


def weight(s):
    return mp.power(2, 1 - s / 2)


def main():
    mp.mp.dps = 65
    half = mp.mpf("0.5")
    tau = mp.pi / mp.log(2)
    off_grid = [half + 1j, half + 1j * tau, mp.mpf("2.5"), mp.mpc("0.7", "1.25")]
    for s in off_grid:
        h, reflected = observed(s), observed(1 - s)
        c, other = weight(s), weight(1 - s)
        assert close((h - reflected) / (c - other), completed_component(s, CHI4))
        assert close((c * reflected - other * h) / (c - other), completed_component(s, CHI8))

    for s in [half, half + 2j * tau]:
        assert close(weight(s), weight(1 - s))
        recovered = -(mp.diff(observed, s) + mp.diff(observed, 1 - s)) / (mp.log(2) * weight(s))
        assert close(recovered, completed_component(s, CHI4))

    quarter = half + 1j * tau
    angular = observed(quarter)
    assert close(angular.real, completed_component(quarter, CHI8))
    target = weight(half) * completed_component(quarter, CHI4)
    assert close(angular.imag, -target)
    assert not close(angular.imag, target)  # Reversing the phase orientation.

    bernoulli = bernoulli_values(34)
    derivatives = kernel_derivatives(33)
    for n, expected in enumerate(derivatives):
        a, b = hurwitz_at_negative(n, bernoulli)
        assert ((-1) ** n * a, (-1) ** n * b) == expected
        if n % 2:
            assert expected == (0, 0)

    source_radius_log = mp.log(2) / 2
    radius = mp.mpf("0.65")
    majorant = 4 / (mp.sqrt(2) * mp.cos(radius) - 1)
    partial = mp.mpf(0)
    for k in range(17):
        a, b = derivatives[2 * k]
        partial += (a + mp.sqrt(2) * b) * source_radius_log ** (2 * k + 1) / factorial(2 * k + 1)
        q = source_radius_log / radius
        bound = majorant * source_radius_log * q ** (2 * k + 2) / ((2 * k + 3) * (1 - q * q))
        assert abs(mp.pi - partial) <= bound

    # Direct damped source at an interior parameter and at the BBP radius.
    for u in [mp.mpf("0.4"), source_radius_log]:
        native = mp.fsum((ANGULAR[(m - 1) % 8][0] + mp.sqrt(2) * ANGULAR[(m - 1) % 8][1])
                         * mp.exp(-m * u) / m for m in range(1, 501))
        v = (1 + mp.sqrt(2)) * mp.tanh(u / 2)
        assert close(native, 3 * mp.pi - 8 * mp.atan(v))
        if u == source_radius_log:
            assert close(((1 + 1j * v) / (1 - 1j * v)) ** 2, 1j)
        else:
            assert not close(native, 2 * mp.pi)

    pole_ratio = source_radius_log / (mp.pi / 4)
    tail_ratios = []
    truncation = mp.mpf(0)
    coefficients = kernel_derivatives(80)
    for k in range(41):
        a, b = coefficients[2*k]
        truncation += (a + b*mp.sqrt(2)) * source_radius_log**(2*k+1) / factorial(2*k+1)
        if k in (4, 12, 24, 40):
            leading = (8 * (-1)**(k+1) * pole_ratio**(2*k+3)
                       / ((2*k+3) * (1 + pole_ratio**2)))
            ratio = (mp.pi - truncation) / leading
            assert 1 < ratio < 1 + mp.mpf('0.5') / (2*k+3)
            tail_ratios.append(mp.nstr(ratio, 8))

    print(json.dumps({
        "nearest_pole_error_ratios": tail_ratios,
        "exact_negative_order_coefficients": len(derivatives),
        "reflected_pairs": len(off_grid),
        "resonance_jet_checks": 2,
        "source_radius_checks": 2,
        "cauchy_tail_checks": 17,
        "final_partial_error": mp.nstr(abs(mp.pi - partial), 8),
        "last_analytic_error_bound_evaluated": mp.nstr(bound, 8),
        "working_decimal_digits": mp.mp.dps,
        "wrong_orientation_and_wrong_radius_detected": True,
    }, indent=2))


if __name__ == "__main__":
    main()
