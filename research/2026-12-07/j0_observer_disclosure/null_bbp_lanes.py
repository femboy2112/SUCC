"""Exact probes for radial null tomography and its missing-lane discriminator."""
from fractions import Fraction as Q
from itertools import combinations
import json


def poly(coefficients, t):
    result = 0
    for coefficient in reversed(coefficients):
        result = result * t + coefficient
    return result


def multiply(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return out


def series(numerator, denominator, length):
    out = []
    for i in range(length):
        value = numerator[i] if i < len(numerator) else 0
        for j in range(1, min(i + 1, len(denominator))):
            value -= denominator[j] * out[i - j]
        out.append(Q(value, denominator[0]))
    return out


def read(q, t):
    return 1 + t * (1 - t) / poly(q, t)


def recover(points, reports):
    values = [t * (1 - t) / (f - 1) for t, f in zip(points, reports)]
    q = [0, 0, 0]
    for i, t in enumerate(points):
        s, r = (k for j, k in enumerate(points) if i != j)
        scale = values[i] / ((t - s) * (t - r))
        for j, weight in enumerate((s * r, -s - r, 1)):
            q[j] += scale * weight
    return tuple(q)


def quarter(q):
    c, b, a = q
    return 2 * c + b > 0 and 4 * a * c - b * b == (2 * c + b) ** 2


def period_bounds(a, steps):
    # Endpoint quadrature for the positive decreasing v-integrand in the proof.
    values = [4 / (1 + (4 * a - 1) * Q(i, steps) ** 2) for i in range(steps + 1)]
    return sum(values[1:]) / steps, sum(values[:-1]) / steps


def run():
    null_numerator = [8, -8, -4, -8, -2, -2, 1]
    original = [4, 0, 0, -2, -1, -1, 0, 0]
    denominator = [16] + [0] * 7 + [-1]
    null = series(null_numerator, denominator, 80)
    original_series = series([16 * x for x in original], denominator, 80)
    auth = (1, -1, Q(1, 2))
    angular = series([2], auth, 80)
    assert [4 * x + y for x, y in zip(null, angular)] == original_series
    assert tuple(null[:3]) == (Q(1, 2), Q(-1, 2), Q(-1, 4))
    assert original_series == [Q(original[i % 8], 16 ** (i // 8)) for i in range(80)]

    parameters = sorted({Q(i, j) for j in range(1, 16)
                         for i in range(1, 2 * j + 1) if 4 * i > j})
    grid = [Q(i, 17) for i in range(18)]
    identities = 0
    radius_checks = 0
    for a in parameters:
        q = (1, -1, a)
        n = (1, 0, a - 1)
        denominator_a = multiply(n, q)
        h = series([4, -4], denominator_a, 3)
        assert h == [4, 0, 4 * (1 - 2 * a)]
        assert quarter(q) == (a == Q(1, 2)) == (h[2] == 0)
        if a != 1:
            assert (a == abs(a - 1)) == quarter(q)
            if a < 1:
                assert h[2] == 4 * (abs(1 - a) - a)
            radius_checks += 1
        for t in grid:
            qt, nt = poly(q, t), poly(n, t)
            null_density = ((2 * (a - 1) * t) / nt - (-1 + 2 * a * t) / qt) / 2
            actual = 4 * (1 - t) / (nt * qt)
            assert actual == 4 * null_density + 2 / qt
            assert read(q, t) == nt / qt
            identities += 1

    quarter_grid = [Q(1, 4), Q(1, 2), Q(3, 4)]
    reports = [read(auth, x) for x in quarter_grid]
    assert reports == [Q(31, 25), Q(7, 5), Q(23, 17)]
    triples = 0
    pairs = 0
    for points in combinations(grid[1:-1], 3):
        assert recover(points, [read(auth, t) for t in points]) == auth
        triples += 1
    for x, y in combinations(grid[1:-1], 2):
        for eps in (Q(1, 128), Q(1, 256)):
            mutant = (1 + eps * x * y, -1 - eps * (x + y), Q(1, 2) + eps)
            assert all(read(mutant, t) == read(auth, t) for t in (x, y, Q(0), Q(1)))
            c, b, a = mutant
            assert 4 * a * c > b * b
            if not quarter(mutant):
                pairs += 1
                break
        else:
            raise AssertionError("two points failed to retain a different-angle rival")

    height_checks = 0
    for height in range(2, 100, 2):
        mutant = (1 + Q(1, height), -1, Q(1, 2))
        assert not quarter(mutant)
        for t in grid:
            assert abs(read(mutant, t) - read(auth, t)) <= Q(1, height)
            height_checks += 1

    # Two rational enclosures, independent of trigonometric evaluation.
    lower_param = period_bounds(Q(3, 8), 32)
    central_param = period_bounds(Q(1, 2), 32)
    upper_param = period_bounds(Q(5, 8), 32)
    assert upper_param[1] < central_param[0] < central_param[1] < lower_param[0]
    # Independent BBP partial sum, bounding remaining rows by sum |c_j|16^-k.
    prefix = sum(Q(c, 16**k * (8*k + j)) for k in range(6)
                 for j, c in enumerate(original, 1))
    tail = Q(8 * 16, 15 * 16**6)
    assert central_param[0] < prefix - tail < prefix + tail < central_param[1]
    # A lower-half-plane pole rotates the same quarter circle the opposite way.
    # Gaussian integer cross products for C(1)/C(0), using z=1+i.
    # ((1-z)*(-conj(z)))/((1-conj(z))*(-z)) = (1+i)/(1-i) = i.
    def gaussian_product(left, right):
        x, y = left
        u, v = right
        return x * u - y * v, x * v + y * u

    for sign in (-1, 1):
        cross_top = gaussian_product((0, -sign), (-1, sign))
        cross_bottom = gaussian_product((0, sign), (-1, -sign))
        assert cross_top == gaussian_product((0, sign), cross_bottom)

    return {
        "equal_radius_discriminators": radius_checks,
        "conjugate_quarter_turns": 2,
        "null_taps": [str(x) for x in null[:3]],
        "angular_plus_radial_coefficients": len(angular),
        "rational_parameter_values": len(parameters),
        "radial_angular_source_identities": identities,
        "three_radial_reports": [str(x) for x in reports],
        "three_trial_reconstructions": triples,
        "indistinguishable_two_trial_mutations": pairs,
        "bounded_height_near_misses": height_checks,
        "three_period_enclosures_disjoint": True,
        "authentic_BBP_sum_inside_central_enclosure": True,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
