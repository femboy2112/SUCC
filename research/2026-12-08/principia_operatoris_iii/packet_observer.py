"""Calibrate the count-observer information and finite-clock covariance."""

import json
from math import comb
from fractions import Fraction

import mpmath as mp


def packet_information(direction, cutoff=80):
    """Differentiate the joint masses and sum within each grade before squaring."""
    a, b = direction
    half = Fraction(1, 2)
    split_info = Fraction()
    grade_info = Fraction()
    for grade in range(cutoff + 1):
        grade_prob = Fraction()
        grade_derivative = Fraction()
        for k in range(grade + 1):
            ell = grade - k
            joint = half ** (grade + 2)
            # Differentiate (1-u) u^k (1-v) v^ell at (1/2,1/2).
            du = (k - 1) * half ** (grade + 1)
            dv = (ell - 1) * half ** (grade + 1)
            deriv = a * du + b * dv
            grade_prob += joint
            grade_derivative += deriv
            split_info += deriv**2 / joint
        grade_info += grade_derivative**2 / grade_prob
    targets = (8 * (a*a + b*b), 4 * (a+b)**2)
    for subtotal, target in zip((split_info, grade_info), targets):
        assert 0 <= target - subtotal < Fraction(1, 10**17)
    return {"tangent": [a, b], "split": targets[0], "grade": targets[1],
            "omitted_information_below": "1e-17 at grade 80"}


def covariances(n, lags):
    count = 8 * n
    r = 2 + len(lags)

    def integral(statistic):
        def integrand(y):
            t = mp.exp(-y / count)
            d = -mp.expm1(-y / count)
            # Independent positive factorization of the original four BBP lanes.
            kernel = d * (4 + 4*t + 4*t*t + 2*t**3 + t**4) / (16 - t**8)
            weight = mp.exp(-y) * t * kernel
            for lag in lags:
                weight *= -mp.expm1(-8 * lag * y / count)
            # Scaled conditional deficits avoid cancellation at large clocks.
            k_def = 2 * (count*d)**2 / (1 + d*d)
            l_def = count*d*(1+t) / (1 - t*t/2)
            return weight * statistic(y, k_def, l_def)
        return mp.quad(integrand, [0, 1, 6, 20, 70, mp.inf])

    z = integral(lambda y, k, l: 1)
    mean = integral(lambda y, k, l: y) / z
    k_cov = -integral(lambda y, k, l: (y-mean)*k) / z
    l_cov = -integral(lambda y, k, l: (y-mean)*l) / z
    return [float(k_cov / (-4*r*(r+1))), float(l_cov / (-4*r))]


def main():
    mp.mp.dps = 30
    info = [packet_information(d) for d in [(0, 1), (1, 1), (1, -1), (2, -3)]]
    # The squared coherent invariant is rational; a grade-two sign flip is visible.
    a0, a1, a2 = [mp.sqrt(comb(j+1, 1) / mp.mpf(2)**(j+2)) for j in range(3)]
    assert mp.almosteq(a0*a2/a1**2, mp.sqrt(3)/2)
    assert -a0*a2/a1**2 < 0
    rows = []
    for lags in ((), (1,), (2, 5)):
        ratios = [covariances(n, lags) for n in (24, 240, 2400)]
        for col in (0, 1):
            errors = [abs(1-row[col]) for row in ratios]
            assert errors[2] < errors[1] < errors[0]
            assert errors[2] < 0.02
        rows.append({"lags": lags, "clocks": [24, 240, 2400],
                     "scaled_covariance_over_limit_K_L": ratios})
    print(json.dumps({"exact_information_controls": info,
                      "positive_coherent_ratio_squared": "3/4",
                      "mutation": "opposite ratio sign, identical grade probabilities",
                      "quadrature_diagnostics": rows}, indent=2))


if __name__ == "__main__":
    main()
