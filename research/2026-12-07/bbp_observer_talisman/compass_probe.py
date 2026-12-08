"""Exact shell experiment for the BBP observer talisman. Run with Python 3.10+."""
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from observational_succ.duck_bbp import forcing

RADIX = 16
WIDTH = F(1, RADIX)
DEPTHS = (4, 6, 8, 10)
SHELLS = (19, 61, 127)
LENGTHS = (8, 16)


def source_returns(last):
    states = [F(0)]
    for n in range(1, last + 3):
        states.append(RADIX * states[-1] + forcing(n))
    return [((v - u) / RADIX) % 1 for u, v in zip(states, states[2:])]


def occupancy_lengths(points):
    """Exact lengths on which each of the possible numbers of offsets report."""
    jumps = Counter({F(0): 0, F(1): 0})
    count = 0
    for y in points:
        left = (y - WIDTH) % 1
        jumps[left] += 1
        jumps[y] -= 1
        if left > y:
            count += 1
    prior = F(0)
    widths = defaultdict(F)
    for z, change in sorted(jumps.items()):
        if z > prior:
            widths[count] += z - prior
        count += change
        prior = z
    assert sum(widths.values()) == 1
    assert sum(k * w for k, w in widths.items()) == len(points) * WIDTH
    return widths


def tent_energy(points):
    total = F(len(points) * RADIX)
    for j, x in enumerate(points):
        for y in points[:j]:
            diff = abs(x - y)
            distance = min(diff, 1 - diff)
            total += 2 * RADIX * max(0, 1 - RADIX * distance)
    return total / len(points) ** 2


def address_deck(points, depth):
    """Only integer addresses cross this port. Return lower/grid/upper energies."""
    M = 1 << depth
    t = M // RADIX
    counts = [0] * M
    for y in points:
        counts[int(M * y)] += 1
    interior = sum(counts[1:t])
    low = middle = high = 0
    for k in range(M):
        right = counts[(k + t) % M]
        grid_count = interior + right
        low += interior * interior
        middle += grid_count * grid_count
        high += (grid_count + counts[k]) ** 2
        interior += right - counts[(k + 1) % M]
    scale = F(RADIX ** 2, M * len(points) ** 2)
    return tuple(scale * x for x in (low, middle, high))


def prime_logs(n):
    """Represent log(n) by coefficients of log(prime)."""
    coeffs = Counter()
    p = 2
    while p * p <= n:
        while n % p == 0:
            coeffs[p] += 1
            n //= p
        p += 1
    if n > 1:
        coeffs[n] += 1
    return coeffs


def information_split(widths, L):
    bias = defaultdict(F)
    offset = defaultdict(F)
    for k, w in widths.items():
        if k == 0:
            continue
        mass = w * RADIX * k / L
        for n, coeff, dest in ((RADIX*k, 1, bias), (L, -1, bias),
                               (L, 1, offset), (k, -1, offset)):
            for prime, exponent in prime_logs(n).items():
                dest[prime] += mass * coeff * exponent
    for p in set(bias) | set(offset) | {2}:
        assert bias[p] + offset[p] == (4 if p == 2 else 0)
    return bias, offset


def descriptive_bits(coeffs):
    # The receipt certifies the rational occupancy law. Logs here are display only.
    with localcontext() as ctx:
        ctx.prec = 40
        value = sum(Decimal(v.numerator) / Decimal(v.denominator) *
                    Decimal(p).ln() / Decimal(2).ln() for p, v in coeffs.items())
        return format(value, '.9f')


def enclosure(x):
    scale = 10 ** 9
    return [int(x * scale // 1), int(-(-x * scale // 1))]


def experiment(returns, B, L):
    shell_widths = defaultdict(F)
    shell_energy = F(0)
    decks = {d: [F(0), F(0), F(0)] for d in DEPTHS}
    for n in range(B, 2 * B):
        ys = returns[n:n + 2 * L:2]
        assert len(ys) == L
        widths = occupancy_lengths(ys)
        energy = sum(w * F(RADIX*k, L) ** 2 for k, w in widths.items())
        assert energy == tent_energy(ys)
        shell_energy += energy / B
        for k, w in widths.items():
            shell_widths[k] += w / B
        parent_low, parent_high = F(0), F(RADIX ** 2)
        for d in DEPTHS:
            deck = address_deck(ys, d)
            low, grid, high = deck
            assert parent_low <= low <= min(grid, energy)
            assert max(grid, energy) <= high <= parent_high
            assert high - low <= F(512, 1 << d)
            decks[d] = [s + v / B for s, v in zip(decks[d], deck)]
            parent_low, parent_high = low, high
    bias, offset = information_split(shell_widths, L)
    # Lengths are pooled uniform-origin occupation under the reference law Q.
    # Their size-biased version is the actual emitted bearing law P.
    return {
        "B": B, "L": L, "energy_nano_bounds": enclosure(shell_energy),
        "output_deficit_bits_approx": descriptive_bits(bias),
        "offset_information_bits_approx": descriptive_bits(offset),
        "clock_conditioned_shell_occupancy_lengths": {
            str(k): str(v) for k, v in sorted(shell_widths.items()) if v
        },
        "depth_lower_grid_upper_energies": {
            str(d): [str(x) for x in deck] for d, deck in decks.items()
        },
    }


def controls():
    results = {}
    for name, points, expected in (
        ("locked", [F(0)] * 16, 16),
        ("balanced", [F(j, 16) for j in range(16)], 1),
    ):
        widths = occupancy_lengths(points)
        assert tent_energy(points) == expected
        bias, offset = information_split(widths, len(points))
        results[name] = [expected, descriptive_bits(bias), descriptive_bits(offset)]
        for d in DEPTHS:
            low, grid, high = address_deck(points, d)
            assert low <= expected == grid <= high
            if name == "locked":
                assert high - low == F(512, 1 << d)
    # A different locked bearing j/16 at each clock. Hiding j gives a uniform
    # bearing density, despite maximum within-clock energy at every clock.
    controls_by_clock = [[F(j, 16)] for j in range(16)]
    assert all(tent_energy(xs) == 16 for xs in controls_by_clock)
    assert tent_energy([xs[0] for xs in controls_by_clock]) == 1
    results["moving_lock_clock_retained_then_hidden"] = [16, 1]
    # Asymmetric wrap, a duplicate and a dyadic seam test the sweep endpoints.
    seam = [F(0), F(1, 1024), F(15, 16), F(15, 16), F(999, 1000)]
    widths = occupancy_lengths(seam)
    assert sum(w * F(RADIX*k, len(seam))**2 for k, w in widths.items()) == tent_energy(seam)
    return results


def main():
    returns = source_returns(2 * max(SHELLS) + 2 * max(LENGTHS))
    result = {
        "protocol": "PROTOCOL.md", "source": "duck_bbp.forcing, U_0=0",
        "controls_energy_deficit_bits_offset_bits": controls(),
        "rows": [experiment(returns, B, L) for B in SHELLS for L in LENGTHS],
    }
    # Large rational Q-lengths are retained for independent entropy recomputation.
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
