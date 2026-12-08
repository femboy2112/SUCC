"""Rational orbit certificates and hostile norms for the Cayley trial."""
from fractions import Fraction as F
from math import gcd
import json


def quarter(point):
    x, y = point
    return -y, x


def rotate(point):
    x, y = point
    return (3*x - 4*y)/5, (4*x + 3*y)/5


def determinant(p, q):
    return p[0]*q[1] - p[1]*q[0]


def dot(p, q):
    return p[0]*q[0] + p[1]*q[1]


def first_quadrant(point):
    for _ in range(4):
        if point[0] > 0 and point[1] >= 0:
            return point
        point = quarter(point)
    raise ValueError("zero direction")


def bbp_interval(count):
    value = F(0)
    for k in range(count):
        row = sum(F(c, 8*k + j) for j, c in zip((1, 4, 5, 6), (4, -2, -1, -1)))
        value += row / 16**k
    radius = F(128, 15*16**count*(8*count + 1))
    return value - radius, value + radius


def orbit_interval(count):
    x = (F(1), F(0))
    quarter_points = []
    for _ in range(count):
        assert dot(x, x) == 1
        quarter_points.append(first_quadrant(x))
        x = rotate(x)
    if len(set(quarter_points)) != count:
        raise AssertionError("unexpected finite rotation")
    points = sorted(quarter_points, key=lambda p: p[1]/p[0]) + [(F(0), F(1))]
    low = high = 0
    for p, q in zip(points, points[1:]):
        area, cosine = determinant(p, q), dot(p, q)
        assert area > 0 and cosine >= 0
        low += 2 * area
        high += 4 * area/(1 + cosine)
    # The next orbit point is outside the convex hull of the previously observed
    # unit points, giving an explicit alternative polygonal norm at this depth.
    holdout = first_quadrant(x)
    assert any(determinant((q[0]-p[0], q[1]-p[1]),
                           (holdout[0]-p[0], holdout[1]-p[1])) < 0
               for p, q in zip(points, points[1:]))
    return low, high


def run():
    bbp_low, bbp_high = bbp_interval(18)
    receipts = []
    old_low = 0
    old_high = 5
    den = 10**8
    for count in (1, 2, 4, 8, 16, 32, 64, 128):
        low, high = orbit_interval(count)
        assert old_low < low < bbp_low < bbp_high < high < old_high
        receipts.append((count, int(low*den), -((-high*den)//1)))
        old_low, old_high = low, high
    cases = 0
    for n in range(2, 48):
        for m in range(1, n):
            if gcd(m, n) == 1:
                u = F(m, n)
                point = ((1-u*u)/(1+u*u), 2*u/(1+u*u))
                assert dot(point, point) == 1
                assert (2*point[0]).denominator != 1
                cases += 1
    assert max(abs(x) for x in rotate((F(1), F(0)))) == F(4, 5)
    return {"rational_interior_trials": cases, "enclosure_units": "1e-8 outward",
            "trials_lower_upper": receipts, "quarter_isometry_max_norm_fails_at_half_trial": "4/5"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
