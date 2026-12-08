"""Exact primitive-sector collision integrals for the zero-seeded four-tap BBP.

The pair and sweep algorithms operate on the same list of rational readings.
They have different intermediate data and use no floating-point comparisons.
"""
from collections import defaultdict
from fractions import Fraction
import json
import math


B = 16


def literal_readings(max_index):
    state = Fraction(0)
    values = []
    for n in range(max_index + 1):
        lane = sum(Fraction(w, 8 * n + j) for j, w in ((1, 4), (4, -2), (5, -1), (6, -1)))
        state = (B * state + lane) % 1
        values.append(state)
    return values


def common_grid(readings, resolution):
    grid = math.lcm(B, resolution, *(p.denominator for p in readings))
    nodes = [p.numerator * (grid // p.denominator) % grid for p in readings]
    return grid, nodes


def pair_energy(readings, resolution):
    grid, nodes = common_grid(readings, resolution)
    width, sector = grid // resolution, grid // B
    numerator, unsigned = 0, 0
    for i, x in enumerate(nodes):
        for j in range(i + 1):
            diff = abs(x - nodes[j])
            unshifted = max(0, width - min(diff, grid - diff))
            remainder = diff % sector
            # Only the two enclosing labels can have positive tent overlap.
            bank = max(0, width - remainder) + max(0, width - (sector - remainder))
            multiplicity = 1 if j == i else 2
            numerator += multiplicity * (B * unshifted - bank)
            unsigned += multiplicity * unshifted
    scale = Fraction(resolution**2, grid * len(nodes)**2)
    return scale * Fraction(numerator, B), scale * unsigned


def sweep_energy(readings, resolution):
    # Between neighboring boundary events the empirical window imbalance is constant.
    grid, nodes = common_grid(readings, resolution)
    width, sector = grid // resolution, grid // B
    events = defaultdict(int)
    at_origin = 0
    for x in nodes:
        for a in range(B):
            y = (x + a * sector) % grid
            weight = B - 1 if a == 0 else -1
            events[(y - width) % grid] += weight
            events[y] -= weight
            if 0 < y <= width:
                at_origin += weight
    assert sum(events.values()) == 0
    last = 0
    running = at_origin
    integrated = 0
    for point in sorted(events):
        if point == 0:
            continue
        integrated += (point - last) * running**2
        running += events[point]
        last = point
    integrated += (grid - last) * running**2
    assert running + events.get(0, 0) == at_origin
    return Fraction(resolution**2 * integrated, (B * len(nodes))**2 * grid)


def exact(value):
    return str(value)


def run():
    controls = []
    for cells in (16, 256, 4096):
        for name, readings, expected in (
            ("atom", [Fraction(3, 37)], Fraction(15 * cells, 16)),
            ("complete_shift_bank", [Fraction(3, 37) + Fraction(i, 16) for i in range(16)],
             Fraction(0)),
        ):
            measured, unsigned = pair_energy(readings, cells)
            assert measured == expected == sweep_energy(readings, cells)
            assert unsigned > measured
            controls.append({"model": name, "M": cells, "primitive_energy": exact(measured),
                             "unsigned_collision_energy": exact(unsigned)})
    period = list(range(B))
    word = sum(digit * B**(B - 1 - i) for i, digit in enumerate(period))
    initial = Fraction(word, B**B - 1)
    periodic = [(initial * B**n) % 1 for n in range(B)]
    counts = [sum(int(x * B) == j for x in periodic) for j in period]
    measured, _ = pair_energy(periodic, B)
    assert counts == [1] * B
    assert measured == sweep_energy(periodic, B) > 0
    controls.append({"model": "repeated_0123456789ABCDEF", "M": B,
                     "origin_digit_counts": counts, "primitive_energy": exact(measured)})
    source = literal_readings(511)
    results = []
    for length, cells in ((64, 16), (128, 16), (256, 16), (256, 256)):
        readings = source[length:2 * length]
        measured, unsigned = pair_energy(readings, cells)
        assert measured == sweep_energy(readings, cells)
        assert 0 < measured < unsigned
        lower = math.floor(10**9 * measured)
        results.append({"B": length, "M": cells, "primitive_energy": exact(measured),
                        "energy_floor_billionths": lower, "sweep_equals_pair": True})
    return {"controls": controls, "literal_BBP": results}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
