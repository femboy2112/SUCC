"""Exact finite controls for the two-port static-separator theorem."""
import json
from collections import Counter
from fractions import Fraction as F


def carry_table(size, atoms):
    weights = Counter()
    for s, mass in atoms:
        address = int(size * s)
        remainder = size * s - address
        weights[address] += mass * remainder
        weights[(address - 1) % size] += mass * (1 - remainder)
    return [[weights.get((i + j) % size, F()) / size for j in range(size)]
            for i in range(size)]


def integrate_rotations(size, atoms):
    # Partition the continuous mask at every discontinuity of either port.
    table = [[F() for _ in range(size)] for _ in range(size)]
    for s, mass in atoms:
        cuts = {F(j, size) for j in range(size + 1)}
        cuts.update((s - F(i, size)) % 1 for i in range(size))
        edges = sorted(cuts)
        for left, right in zip(edges, edges[1:]):
            r = (left + right) / 2
            table[int(size * ((s - r) % 1))][int(size * r)] += mass * (right - left)
    return table


def overlap(table, alternative):
    return sum(min(a, b) for row, other in zip(table, alternative)
               for a, b in zip(row, other))


def square_fit(size, count, width):
    table = [[F() for _ in range(size)] for _ in range(size)]
    for component in range(count):
        indices = range(component * width, (component + 1) * width)
        for i in indices:
            for j in indices:
                table[i][size - 1 - j] = F(1, count * width**2)
    return table


def main():
    atoms = [(F(0), F(1, 8)), (F(1, 16), F(1, 4)),
             (F(2, 7), F(1, 2)), (F(12, 13), F(1, 8))]
    sizes = (3, 8, 16, 32)
    for size in sizes:
        table = carry_table(size, atoms)
        assert table == integrate_rotations(size, atoms)
        assert all(sum(row) == F(1, size) for row in table)
        assert all(sum(col) == F(1, size) for col in zip(*table))
    size = 16
    locked = carry_table(size, [(F(), F(1))])
    assert locked[0][0] == 0 and locked[0][-1] == F(1, size)
    errors = {}
    for count, width in [(1, 4), (4, 2), (16, 1)]:
        error = 1 - overlap(locked, square_fit(size, count, width))
        assert (1 - error)**2 == F(count, size)
        errors[count] = str(error)
    p = F(1, 5)
    uniform = F(1, size**2)
    mixture = [[(1-p)*uniform + p*z for z in row] for row in locked]
    energy = sum((size * z)**2 for row in mixture for z in row)
    tv = 1 - overlap(mixture, [[uniform] * size for _ in range(size)])
    assert energy == 1 + p*p*(size - 1)
    assert tv == p * (1 - F(1, size))
    print(json.dumps({"partition_integrations_agree": list(sizes),
                      "locked_optimal_tv": errors,
                      "nonergodic_mixture_energy": str(energy),
                      "nonergodic_mixture_tv": str(tv)}, indent=2))


if __name__ == "__main__":
    main()
