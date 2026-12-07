"""Exact held-out BBP pulse, truth-table and delayed-fiber controls."""

from fractions import Fraction
from itertools import product
from math import gcd
import json


def circular_size(x):
    return min(x % 1, (-x) % 1)


def source_pulse(k, shell):
    addresses = [8 * k + j for j in (1, 4, 5, 6)]
    product_of_addresses = 1
    for address in addresses:
        product_of_addresses *= address
    row = sum(Fraction(c, address) for c, address in zip((4, -2, -1, -1), addresses))
    row_gain = 1 - Fraction(product_of_addresses, 16 ** (10 * shell))
    assert 0 < row_gain < 1
    return row * (1 - row_gain)


def pulse_readings(k, shell, terminal_ticks):
    delta_at_k = source_pulse(k, shell)
    out = []
    for m in range(1, terminal_ticks + 1):
        delta = delta_at_k * 16 ** (10 * shell - m)
        assert delta.denominator == 2 ** (4 * m - 3)
        baseline = Fraction(37, 73)
        r = Fraction(43, 97)
        first = (baseline - r + 16 * r) % 1
        second = (baseline - r + 256 * r) % 1
        changed_r = r + delta
        changed_first = (baseline - changed_r + 16 * changed_r) % 1
        changed_second = (baseline - changed_r + 256 * changed_r) % 1
        out.append(((changed_first - first) % 1, (changed_second - second) % 1))
    return out


def calibration(k, shell, height):
    ticks = 1
    while 2 ** (4 * ticks - 3) <= 18 * height:
        ticks += 1
    readings = pulse_readings(k, shell, ticks)
    missed, classified = [], 0
    for u, v in product(range(-height, height + 1), repeat=2):
        scores = [circular_size(u * a + v * b) for a, b in readings]
        if u + 17 * v:
            assert max(scores) >= Fraction(1, 16)
            if not any(scores[:-1]):
                missed.append((u, v))
        else:
            assert not any(scores)
        classified += 1
    assert missed
    return dict(gate=k, height=height, ticks=ticks, tested=classified,
                one_tick_short_aliases=len(missed), false_map=list(missed[0]))


def kernel(lags):
    a = min(lags)
    differences = [16 ** ell - 16 ** a for ell in lags]
    D = gcd(*differences)
    g = gcd(*(ell - a for ell in lags))
    N = 16 ** a * (16 ** g - 1) // (16 ** gcd(a, g) - 1)
    assert D == 16 ** a * (16 ** g - 1)
    s_values = set()
    for j in range(D):
        r = Fraction(j, D)
        s = (-(16 ** a - 1) * r) % 1
        assert all((s + (16 ** ell - 1) * r) % 1 == 0 for ell in lags)
        s_values.add(s)
    assert len(s_values) == N
    projected = []
    for h in range(4):
        projected.append(len({16 ** h * s % 1 for s in s_values}))
        assert projected[-1] == N // gcd(N, 16 ** h)
    return dict(lags=lags, invisible_states=D, distinct_source_aliases=projected)


def finite_fiber():
    # Odd grid, with 15 and 16 invertible. Exercise nonuniform source mixing.
    q, source_weights = 31, {0: 5, 1: 2, 16: 2, 8: 2, 4: 2, 2: 2}
    assert {16 * s % q: w for s, w in source_weights.items()} == source_weights
    measured = {}
    for s, weight in source_weights.items():
        for r in range(q):
            pair = ((s + 15 * r) % q, (s + 255 * r) % q)
            measured[pair] = measured.get(pair, 0) + weight
    expected = {(t, (17 * t - z) % q): w for t in range(q) for z, w in source_weights.items()}
    assert measured == expected
    assert {(t, 17 * t % q) for t in range(q)} == {(15 * r % q, 255 * r % q) for r in range(q)}
    wrong = sum(measured.get((t, (16 * t - z) % q), 0) != weight
                for t in range(q) for z, weight in source_weights.items())
    assert wrong > 0
    return dict(grid=q, exact_cells=len(measured), wrong_slope_cells=wrong)


def rational_quadrature():
    # Monotone rational Riemann sums, independent of a numerical pi constant.
    lower = Fraction(0)
    upper = Fraction(0)
    intervals = {}
    for n in (16, 64, 256):
        left = sum(Fraction(4 * n * n, n * n + i * i) for i in range(n)) / n
        right = left - Fraction(2, n)
        assert left - right == Fraction(2, n)
        if n > 16:
            assert lower < right < left < upper
        lower, upper = right, left
        intervals[str(n)] = [right * 10000 // 1, -((-left) * 10000 // 1)]
    return intervals


def run():
    return dict(
        pulse_controls=[calibration(k, shell, height) for k, shell, height in
                        [(16**4, 4, 8), (16**4 + 10, 4, 17), (16**5 + 2, 5, 29)]],
        kernel_controls=[kernel(lags) for lags in ((0, 2), (1, 2), (1, 3), (2, 3), (1, 3, 4))],
        prefix_bin_widths=[str(min(1, Fraction(18, 16**depth))) for depth in (1, 2, 3)],
        fiber_control=finite_fiber(),
        rational_quadrature_in_ten_thousandths=rational_quadrature(),
    )


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
