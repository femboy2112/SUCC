"""Exact cutoff residues, source reconstruction and a numerical continuation control."""
import json
from fractions import Fraction as Q
from functools import cache
from math import comb, factorial
from pathlib import Path


@cache
def bernoulli(n):
    if n == 0:
        return Q(1)
    return -sum(comb(n + 1, j) * bernoulli(j) for j in range(n)) / (n + 1)


def polynomial(n, x):
    return sum(comb(n, j) * bernoulli(j) * x ** (n - j) for j in range(n + 1))


@cache
def stirling(n, k):
    if n == 0:
        return int(k == 0)
    if k == 0 or k > n:
        return 0
    return k * stirling(n - 1, k) + stirling(n - 1, k - 1)


def powers_below(limit, order):
    return sum(stirling(order, j) * factorial(j) * comb(limit, j + 1)
               for j in range(order + 1))


def block_constant(starts, ends, phase, order):
    # Literal integer boundaries. Dilation stays in the same residue mod eight.
    xs = [phase + 8 * j for j in range(order + 2)]
    blocks = []
    for x in xs:
        value = 0
        for a, b in zip(starts, ends):
            lo, hi = (a * x + 7) // 8, (b * x + 7) // 8
            value += powers_below(hi, order) - powers_below(lo, order)
        blocks.append(value)
    total = Q(0)
    for j, x in enumerate(xs):
        weight = Q(1)
        for other in xs:
            if other != x:
                weight *= Q(-other, x - other)
        total += weight * blocks[j]
    return total


def special(order, character):
    f = len(character)
    return -Q(f ** order, order + 1) * sum(
        c * polynomial(order + 1, Q(j, f)) for j, c in enumerate(character, 1) if c)


def check_literal_73_clocks(limit):
    p = 73
    maximum = 1
    while maximum * p <= 8 * limit:
        maximum *= p
    modulus = p * maximum
    state, available = 0, 1
    taps = ((1, 4), (4, -2), (5, -1), (6, -1))
    for n in range(1, limit + 1):
        state *= 16
        for lane, weight in taps:
            unit, scale = 8 * (n - 1) + lane, maximum
            while unit % p == 0:
                unit //= p
                scale //= p
            state += weight * scale * pow(unit, -1, modulus)
        state %= modulus
        if available * p <= 8*n:
            available *= p
        # state is maximum*U_n mod p*maximum. Testing a lost power only
        # needs the digit at depth maximum/available in this scaled ring.
        loss = available > 1 and state % (p * (maximum // available)) == 0
        expected = available > 1 and 30 * available <= 8*n < 33 * available
        assert loss == expected


def run():
    import mpmath as mp
    mp.mp.dps = 65
    receipt_file = Path(__file__).resolve().parents[1] / "interferentia_nine_clock" / "receipt.json"
    parent = json.loads(receipt_file.read_text())
    starts = parent["resolution"]["37"]["last_unresolved"]
    ends = [start + 1 for start in starts]
    assert [start % 8 for start in starts] == [5, 5]
    assert [(30 * 73 + 7) // 8, (33 * 73 + 7) // 8] == [274, 302]
    for order in range(9):
        assert powers_below(30, order) == sum(j ** order for j in range(30))
    angular4 = (1, 0, -1, 0)
    angular8 = (1, 0, 1, 0, -1, 0, -1, 0)
    radial8 = (1, 0, -1, 0, -1, 0, 1, 0)
    check_literal_73_clocks(25000)
    rows, reflected = [], 0
    for order in range(13):
        r = order + 1
        residue37 = (2 * polynomial(r, Q(1, 4)) - polynomial(r, Q(7, 8))
                     - polynomial(r, Q(3, 8))) / r
        residue73 = (polynomial(r, Q(7, 8)) - polynomial(r, Q(1, 4))) / r
        assert block_constant([38], [41], 1, order) == block_constant([30], [33], 1, order)
        sampled37 = (block_constant(starts, ends, 1, order) +
                     block_constant(starts, ends, 5, order)) / 2
        assert (sampled37, block_constant([30], [33], 1, order)) == (residue37, residue73)
        two = Q(1, 2 ** order)
        odd_principal = (1 - 2 ** order) * (-polynomial(r, Q(1)) / r)
        u, v, e = [special(order, character) for character in (angular4, angular8, radial8)]
        assert residue37 == two ** 2 / 2 * ((two - 2) * odd_principal - (two + 2) * u)
        assert residue73 == two ** 2 / 2 * (odd_principal + u) - two ** 3 / 4 * (
            odd_principal - u + e - v)
        if order % 2 == 0:
            assert -2 * 4 ** order * residue37 / (2 + two) == u
            assert 4 * 8 ** order * residue73 - (1 + 2 ** r) * u == v
            if order:
                scale = 2 * (-1) ** (order // 2) * factorial(order) / (2 * mp.pi) ** r
                angular = 8 * (mp.mpf(str(residue73)) + mp.mpf(str(residue37 / (2 + two)))) / scale
                # Compare a physical lane prefix without using any Dirichlet L special values.
                taps = (4, 4, 2, 0, -1, -1, Q(-1, 2), 0)
                limit = 600
                finite = sum(float(taps[(n - 1) % 8]) * mp.sqrt(2) ** (1 + (n - 1) % 8)
                             / n ** r for n in range(1, limit + 1))
                assert abs(angular - finite) < Q(8, (r - 1) * limit ** (r - 1)) + mp.mpf("1e-60")
                reflected += 1
        rows.append([str(residue37), str(residue73)])
    assert rows[:3] == [["-3/4", "5/8"], ["-1/64", "5/128"], ["9/256", "-15/512"]]
    return dict(literal_73_clock_decisions=25000, translated_window_controls=len(rows),
                exact_block_interpolation_pairs=len(rows), exact_character_rows=2 * len(rows),
                positive_odd_prefix_checks=reflected, first_residue_pairs=rows[:5])


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
