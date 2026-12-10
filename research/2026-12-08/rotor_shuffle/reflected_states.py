"""Calibrate the reciprocal heat-scale and finite BBP rotor experiments."""
from fractions import Fraction
import json
import math


def heat_kernel(t, single_mode=None):
    # Both Mellin integrations use t >= 1. All terms are positive.
    total = 0.0
    for n in ([single_mode] if single_mode is not None else range(1, 12)):
        a = math.pi * n * n * t
        total += a * (2 * a - 3) * math.exp(-a)
    return total


def upper_mellin(order, single_mode=None):
    # Composite Simpson quadrature in log(t). Numerical check, not an error proof.
    steps = 2048
    width = 4.0 / steps
    total = 0.0
    for j in range(steps + 1):
        log_t = j * width
        factor = 1 if j in (0, steps) else (4 if j % 2 else 2)
        total += factor * heat_kernel(math.exp(log_t), single_mode) * math.exp(order * log_t / 2)
    return total * width / 3


def inverse_moment(order):
    return upper_mellin(order) + upper_mellin(1 - order)


def signed_prior(q):
    return [1 / q**2] + [3 / (q * math.sin(math.pi * r / q))**2 for r in range(1, q)]


def b2(x):
    t = x % 1
    return t * (t - 1) + Fraction(1, 6)


def run():
    pi = math.pi
    normalizer = inverse_moment(2)
    right = upper_mellin(2) / normalizer
    assert abs(normalizer - pi / 6) < 2e-11
    assert abs(inverse_moment(4) / normalizer - 2 * pi / 5) < 2e-11
    assert abs(inverse_moment(0) / normalizer - 3 / pi) < 2e-11
    assert 0.5 < right and abs(right + upper_mellin(-1) / normalizer - 1) < 1e-14

    # The differentiated heat preparation marks a real unsigned momentum.
    # Recompute each mass separately. The inverse trace prior is different.
    marked = [(upper_mellin(2, n) + upper_mellin(-1, n)) / normalizer
              for n in range(1, 7)]
    assert abs(sum(marked) - 1) < 2e-13
    assert marked[0] > 0.99 and all(w > 0 for w in marked)
    assert marked[0] - 1 / (pi**2 / 6) > 0.3

    grid_cases = 0
    for q in range(2, 31):
        prior = signed_prior(q)
        assert abs(sum(prior) - 1) < 2e-14
        finer = signed_prior(3 * q)
        for k in range(q):
            assert abs(prior[k] - sum(finer[k::q])) < 2e-14
        for d in range(q):
            distance = Fraction(d, q)
            bernoulli = 2 * (b2(Fraction(0)) - b2(distance))
            success = sum(w * math.sin(pi * r * d / q)**2 for r, w in enumerate(prior))
            assert abs(success - 1.5 * float(bernoulli)) < 2e-14
            grid_cases += 1

    cutoff_cases = []
    for y, prime in [(3, 5), (11, 13), (31, 37), (71, 73), (97, 101)]:
        excluded = math.prod(n for n in range(2, y + 1)
                             if all(n % k for k in range(2, math.isqrt(n) + 1)))
        for cutoff in [prime - 1, prime]:
            survivors = [n for n in range(1, cutoff + 1) if math.gcd(n, excluded) == 1]
            mass = Fraction(1, sum(survivors))
            assert mass == (1 if cutoff < prime else Fraction(1, 1 + prime))
            cutoff_cases.append([y, cutoff, str(mass)])

    return {
        "heat_scale_numerical": {
            "xi_two": round(normalizer, 10),
            "probability_scale_above_one_at_two": round(right, 10),
            "probability_scale_above_one_at_minus_one": round(1 - right, 10),
            "mean_scale_at_two": round(inverse_moment(4) / normalizer, 10),
            "mean_scale_at_minus_one": round(inverse_moment(0) / normalizer, 10),
        },
        "first_three_marked_heat_excitation_probabilities": [f"{w:.9g}" for w in marked[:3]],
        "finite_grid_point_difference_cases": grid_cases,
        "negative_order_cutoffs_y_N_probability_of_one": cutoff_cases,
        "continued_normalized_even_odd_weights": ["2", "-1"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
