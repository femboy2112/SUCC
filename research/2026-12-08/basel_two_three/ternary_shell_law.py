"""Check the ternary significand chart against the chronological four-lane source."""
from collections import Counter
from fractions import Fraction
import json

WEIGHTS = {1: 4, 4: -2, 5: -1, 6: -1}


def chart_cells(parity, precision, omit_chronology=False):
    period = 3 ** (precision - 1)
    modulus = 3 * period
    jumps = [0] * (3 * period)
    phases = {j: pow(16, (j - 8) * pow(8, -1, period) % period, modulus)
              for j in WEIGHTS}
    for depth in range(precision):
        scale = 3 ** depth
        step = period // scale
        lane_scale = 3 if (parity - depth) % 2 else 1
        for unit in range(1, 3 * scale):
            lane = unit * lane_scale % 8
            if unit % 3 and lane in WEIGHTS:
                phase = 1 if omit_chronology else phases[lane]
                jumps[unit * step] += scale * WEIGHTS[lane] * phase * pow(unit, -1, modulus)
    cells = []
    value = sum(jumps[:period]) % modulus
    for delta in jumps[period:]:
        value = (value + delta) % modulus
        cells.append(value)
    return cells


def local_target(parity, modulus):
    result = Counter()
    units = tuple(range(1, modulus, 3))
    cosets = [(1, Fraction(1))] if not parity else [
        (1, Fraction(1, 2)), (3, Fraction(1, 6)), (6, Fraction(1, 6)), (18, Fraction(1, 6))]
    for factor, weight in cosets:
        for unit in units:
            result[(factor * unit) % modulus] += weight / len(units)
    return result


def main():
    largest_shell = 8
    limit = (3 ** (largest_shell + 1) - 1) // 8
    common = 3 ** largest_shell
    charts = {(a, h): chart_cells(a, h)
              for a in range(2) for h in range(1, largest_shell + 2)}
    mutant = {(a, h): chart_cells(a, h, True)
              for a in range(2) for h in range(1, largest_shell + 2)}
    actual = 0
    shell = 0
    checks = 0
    first_mutation = None
    samples = {}
    for n in range(1, limit + 1):
        while 3 ** (shell + 1) <= 8 * n:
            shell += 1
        actual *= 16
        for lane, weight in WEIGHTS.items():
            address = 8 * (n - 1) + lane
            power = 1
            while address % 3 == 0:
                address //= 3
                power *= 3
            actual += (common // power) * weight * pow(address, -1, 3 * common)
        actual %= 3 * common
        power = 3 ** shell
        scaled = actual // (common // power)
        assert actual % (common // power) == 0
        for h in range(1, shell + 2):
            ph = 3 ** (h - 1)
            modulus = 3 * ph
            cell = (8 * n * ph) // power - ph
            phase = pow(16, n, modulus)
            predicted = charts[shell % 2, h][cell] * phase % modulus
            assert predicted == scaled % modulus, (n, shell, h)
            if first_mutation is None and mutant[shell % 2, h][cell] * phase % modulus != predicted:
                first_mutation = [n, h]
            samples.setdefault((shell, h), Counter())[predicted] += 1
            checks += 1
    assert first_mutation is not None
    rows = []
    for (a, h), counts in samples.items():
        ph = 3 ** (h - 1)
        target = local_target(a % 2, 3 * ph)
        size = sum(counts.values())
        distance = sum(abs(Fraction(counts[k], size) - target[k]) for k in counts.keys() | target.keys()) / 2
        bound = Fraction(2 * ph * ph + 1, 2 * size)
        assert distance <= bound
        if a in (6, 7, 8) and h in (2, 3):
            rows.append({"A": a, "h": h, "clocks": size, "TV": str(distance), "upper_bound": str(bound)})
    print(json.dumps({"clocks": limit, "exact_chart_checks": checks, "checked_shell_precision_pairs": len(samples),
                      "first_mutation_n_h": first_mutation, "selected_complete_shells": rows}, indent=2))


if __name__ == "__main__":
    main()
