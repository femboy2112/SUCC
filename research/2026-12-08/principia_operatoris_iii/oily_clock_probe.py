#!/usr/bin/env python3
"""Certified shell observations for the selected BBP orbit and altered-seed lock."""
import json
from fractions import Fraction as F

GRID = 2**48
TAIL_TERMS = 22
SHELLS = (8, 17, 32, 73, 137, 257, 509)


def kick(n):
    return (F(4, 8*n-7) - F(2, 8*n-4)
            - F(1, 8*n-3) - F(1, 8*n-2))


def raw_phases(kicks, end):
    phase = F(0)
    phases = [phase]
    for n in range(1, end + 1):
        phase = (16*phase + kicks[n]) % 1
        phases.append(phase)
    return phases


def tail(kicks, n):
    estimate = F(0)
    for j in range(TAIL_TERMS, 0, -1):
        estimate = (estimate + kicks[n+j]) / 16
    return estimate


def atom(q, grid=GRID):
    return (q.numerator * grid // q.denominator) % grid


def grid_energy(first, second, grid=GRID):
    """J via the exact signed sums of squared and absolute pair distances."""
    assert len(first) == len(second) > 0
    atoms = sorted([(x, 1) for x in first] + [(x, -1) for x in second])
    prefix_weight = prefix_moment = pair_sum = 0
    for x, w in atoms:
        pair_sum += w*(x*prefix_weight - prefix_moment)
        prefix_weight += w
        prefix_moment += w*x
    assert prefix_weight == 0
    numerator = -2*prefix_moment**2 - 2*grid*pair_sum
    assert numerator >= 0
    return F(numerator, len(first)**2 * grid**2)


def direct_energy(first, second, grid):
    def b(d):
        s = F(d % grid, grid)
        return s*s - s + F(1, 6)
    atoms = [(x, 1) for x in first] + [(x, -1) for x in second]
    return sum(w*v*b(x-y) for x, w in atoms for y, v in atoms) / len(first)**2


def controls():
    # Exact BBP forcing polynomial and Oily endpoint factorization at samples.
    for t in (F(0), F(2, 7), F(1, 2), F(19, 20), F(1)):
        green = (1-t)/(4*(1-t+t*t/2)*(1-t*t/2))
        assert (16-t**8)*green == 4-2*t**3-t**4-t**5
    grid = 13
    for left, right in [([0], [0]), ([0], [1]), ([0, 1, 6], [0, 1, 6]),
                        ([0, 0, 12, 12], [0, 1, 7, 7])]:
        assert grid_energy(left, right, grid) == direct_energy(left, right, grid)
    assert grid_energy([0], [1], 2) == F(1, 2)
    mean_v = (1 - F(1, 4))/2
    mean_t_inverse_squared = F(1, 2)
    gini = 2*(3*mean_v - 2*mean_t_inverse_squared)
    lock_limit = 2*mean_v - 2*mean_v**2 - gini
    assert (mean_v, gini, lock_limit) == (F(3, 8), F(1, 4), F(7, 32))
    return lock_limit


def observation(value, radius, size):
    numerator = value * size**2 * GRID**2
    assert numerator.denominator == 1
    return {"grid_energy_numerator": numerator.numerator,
            "grid_energy_decimal": format(float(value), ".12g"),
            "radius_upper_units_1e_minus_16": -(-radius*10**16 // 1)}


def shell(size, phases, tails, kicks):
    nrange = range(size, 2*size)
    k = 32*size**3
    # r(n+1) is the integral of t^(8n)(16-t^8)R(t), hence positive decreasing.
    omitted = kicks[size + TAIL_TERMS + 1] / (15 * 16**TAIL_TERMS)
    grid_error = F(8, GRID)
    raw, raw_shifted, surrogate_shifted = [], [], []
    lock, lock_shifted, slow_lock_shifted = [], [], []
    max_clock_gap = F(0)
    for n in nrange:
        theta = tails[n] - tails[n+1]
        proxy = F(size, n)**3
        # True theta is within omitted of this lower-truncated estimate.
        assert theta > 0
        assert theta - omitted <= F(1, 32*n**3)
        assert theta + omitted >= F(1, 32*n**3) - F(45, 512*n**4)
        max_clock_gap = max(max_clock_gap, abs(proxy - k*theta))
        raw.append(atom(phases[n]))
        raw_shifted.append(atom(phases[n] + k*theta))
        surrogate_shifted.append(atom(phases[n] + proxy))
        lock.append(atom(-tails[n]))
        lock_shifted.append(atom(-tails[n] + k*theta))
        slow_lock_shifted.append(atom(-tails[n] + 32*size**2*theta))
    selected = grid_energy(raw, raw_shifted)
    surrogate = grid_energy(raw, surrogate_shifted)
    locked = grid_energy(lock, lock_shifted)
    slow = grid_energy(lock, slow_lock_shifted)
    assert abs(selected - surrogate) <= 4*max_clock_gap + 2*grid_error
    assert max_clock_gap <= F(45, 16*size) + k*omitted
    assert slow <= F(4, size) + 4*(32*size**2+2)*omitted + grid_error
    return {
        "B": size,
        "grid_energy_denominator": size**2 * GRID**2,
        "selected_native": observation(selected, grid_error + 4*k*omitted, size),
        "selected_rational_shear": observation(surrogate, grid_error, size),
        "altered_seed_native": observation(locked, grid_error + 4*(k+2)*omitted, size),
        "altered_seed_subcritical_32B2": observation(
            slow, grid_error + 4*(32*size**2+2)*omitted, size),
        "max_observed_native_surrogate_gap_turns": format(float(max_clock_gap), ".10g")
    }


def main():
    lock_limit = controls()
    end = 2*max(SHELLS)
    kicks = [F(0)] + [kick(n) for n in range(1, end+TAIL_TERMS+2)]
    phases = raw_phases(kicks, end)
    tails = [tail(kicks, n) for n in range(end+1)]
    rows = [shell(size, phases, tails, kicks) for size in SHELLS]
    print(json.dumps({"phase_unit": "turn", "grid": GRID, "tail_terms": TAIL_TERMS,
                      "locked_native_limit": str(lock_limit), "shells": rows}, indent=2))


if __name__ == "__main__":
    main()
