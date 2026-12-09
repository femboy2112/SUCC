"""Replay unit-edge addition and the local Green time-square criterion."""

from fractions import Fraction as F
from itertools import product
import json
import math


def forcing(n):
    return F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)


def bernoulli(x):
    s = x % 1
    return s*s - s + F(1, 6)


def edge_budget():
    data = [F(3, 5), F(-2, 11), F(5, 7), F(-7, 19), F(13, 17)]
    def current(a, b):
        return sum(data[a:b]) if a <= b else -sum(data[b:a])
    count = 0
    for path in product(range(len(data)+1), repeat=4):
        assert sum(current(a, b) for a, b in zip(path, path[1:])) == current(path[0], path[-1])
        count += 1
    losses = {}
    for d in (1, 2, 3, 8):
        n = 6*d
        sample = [1 if j % d == 0 else -1 for j in range(n)]
        loss = F(sum(sample[::d]), n//d) - F(sum(sample), n)
        assert loss == 2*(1-F(1, d))
        losses[d] = str(loss)
    return {"signed_walks": count, "extremal_stride_error": losses}


def grid_kernel_numerator(a, b, grid):
    diff = (a-b) % grid
    return 6*diff*(diff-grid) + grid**2


def subblock_sum(points, grid):
    # Double sum obtained from prefix powers, independent of the lag-loop oracle.
    first = second = 0
    total_abs = 0
    for j, x in enumerate(sorted(points)):
        total_abs += j*x-first
        first += x
        second += x*x
    n = len(points)
    return n*n*grid**2 + 12*(n*second-first*first-grid*total_abs)


def energy(points, length, grid):
    assert len(points) % length == 0
    total = sum(subblock_sum(points[j:j+length], grid)
                for j in range(0, len(points), length))
    return F(total, 6*grid**2*len(points)*length)


def direct_energy(points, length):
    total = sum(bernoulli(x-y)
                for j in range(0, len(points), length)
                for x in points[j:j+length] for y in points[j:j+length])
    return total/(len(points)*length)


def contrast(points, length, grid):
    total = 0
    for j in range(0, len(points), 2*length):
        block = points[j:j+2*length]
        total += sum((1 if (a<length)==(b<length) else -1)
                     * grid_kernel_numerator(x, y, grid)
                     for a, x in enumerate(block) for b, y in enumerate(block))
    return F(total, 12*grid**2*len(points)*length)


def controls():
    for points in ((0, 0, 0, 0, 0, 0, 0, 0), (0, 12)*4, (7, 23, 2, 2, 19, 4, 4, 9)):
        for length in (1, 2, 4):
            small, large = (energy(points, m, 24) for m in (length, 2*length))
            assert small == direct_energy([F(x, 24) for x in points], length)
            assert small-large == contrast(points, length, 24) >= 0
    assert energy((0, 12)*4, 4, 24) == F(1, 24)
    assert energy((0,)*8, 4, 24) == F(1, 6)
    # An odd grid coprime to all differences at hand approaches Haar. Its
    # exact Bernoulli mean is 1/(6q^2) on every nonzero permutation multiplier.
    for q in (19, 23, 53):
        for length in (2, 4):
            assert all(math.gcd(q, 16**d-1) == 1 for d in range(1, length))
            avg = sum(energy(tuple(x*16**i % q for i in range(length)), length, q)
                      for x in range(q))/q
            assert avg == F(1, 6*length)+F(length-1, 6*length*q*q)


def selected():
    grid = 2**42
    shells = (16, 64, 256, 1024)
    phases = [F(0)]
    for n in range(1, 2*max(shells)):
        phases.append((16*phases[-1]+forcing(n)) % 1)
    rows = []
    for size in shells:
        rational = phases[size:2*size]
        points = [int(x*grid) for x in rational]
        levels = (1, 2, 4, 8, 16)
        values = [energy(points, length, grid) for length in levels]
        assert all(s >= t >= 0 for s, t in zip(values, values[1:]))
        if size == 16:
            for length, approx in zip(levels, values):
                assert abs(direct_energy(rational, length)-approx) <= F(2, grid)
        if size <= 64:
            for length, s, t in zip(levels, values, values[1:]):
                assert s-t == contrast(points, length, grid)
        for d in (1, 2, 3):
            contribution = sum(16**(d-i)*forcing(size+i) for i in range(1, d+1))
            assert (phases[size+d]-16**d*phases[size]-contribution) % 1 == 0
            assert contribution <= F(16**d,15)*forcing(size+1)
        rows.append({"B": size,"L": levels, "grid_energy_exact": [str(v) for v in values],
                     "rounded_for_display": [round(float(v), 10) for v in values]})
    return {"floor_grid": grid, "raw_energy_error_at_most": str(F(2, grid)), "shells": rows}


if __name__ == "__main__":
    controls()
    print(json.dumps({"edge_accounting": edge_budget(), "locked_reference": "1/6",
                      "alternating_control": "1/24", "selected_zero_seed": selected()}, indent=2))
