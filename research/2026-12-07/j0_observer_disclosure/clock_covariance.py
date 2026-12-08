"""Rational controls for origin offsets, clock discrepancy, and BBP pulse tests."""

from fractions import Fraction
from itertools import product
import json

from trial_discrimination import circular_size, pulse_readings


def triangle(x):
    return 2 * circular_size(x)


def triangle_bounds():
    # The residual is affine between the grid points including k/32.
    grid = [Fraction(i, 32) for i in range(33)]
    cases = []
    for amplitude, offset in ((Fraction(1, 128), 0), (0, Fraction(1, 320)),
                              (Fraction(1, 256), Fraction(1, 15))):
        defect = max(circular_size(amplitude * (triangle(16*t) - 16*triangle(t)) - 15*offset)
                     for t in grid)
        c = Fraction(round(15 * offset), 15)
        distance = max(circular_size(amplitude * triangle(t) + offset - c) for t in grid)
        assert distance <= defect / 15
        if not amplitude:
            assert distance == defect / 15
        cases.append(dict(discrepancy=str(defect), inferred_offset=str(c),
                          distance_to_winding=str(distance)))
    return cases


def nonlinear_calibration():
    responses = pulse_readings(65546, 4, 3)
    first, second = Fraction(41, 79), Fraction(73, 97)
    # Deliberately choose a variable perturbation whose linear character is unknown to the test.
    amplitude = Fraction(1, 256)
    classified = 0
    for u, v in product(range(-17, 18), repeat=2):
        control = u*first + v*second + amplitude*triangle(first)
        differences = [circular_size(u*(first+a) + v*(second+b) + amplitude*triangle(first+a) - control)
                       for a, b in responses]
        assert (max(differences) < Fraction(1, 32)) == (u + 17*v == 0)
        classified += 1
    return classified


def restricted_base():
    base = {Fraction(0): (1, Fraction(0)), Fraction(1, 15): (17, Fraction(2, 15))}
    checks = 0
    for z, (degree, offset) in base.items():
        next_degree, next_offset = base[16*z % 1]
        for j in range(37):
            t = Fraction(j, 37)
            assert (next_degree*(16*t % 1)+next_offset) % 1 == (16*(degree*t+offset)) % 1
            checks += 1
    # A tent placed strictly inside one grid interval can hide from all the finite clock tests.
    q = 31
    def hidden_bump(t):
        return max(0, 1 - 2*q*circular_size(t-Fraction(1, 2*q))) / 64
    assert all(hidden_bump(Fraction(i, q)) == hidden_bump(16*Fraction(i, q)) == 0
               for i in range(q))
    witness = Fraction(1, 2*q)
    assert circular_size(hidden_bump(16*witness)-16*hidden_bump(witness)) == Fraction(1, 4)
    return checks


if __name__ == "__main__":
    print(json.dumps(dict(piecewise_linear_bounds=triangle_bounds(),
                          nonlinear_BBP_candidates=nonlinear_calibration(),
                          disconnected_base_clock_checks=restricted_base(),
                          missed_grid_bump_defect="1/4"), indent=2))
