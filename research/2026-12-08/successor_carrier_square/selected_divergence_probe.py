"""Finite calibrations for the dispersion of the anchored Pascal observer."""

from fractions import Fraction as F
from math import comb
import json

from pascal_square import source_phases, experiment, green


def beta_cdf(depth, k, x):
    """Exact beta(k+1,N-k+1) CDF by the binomial tail."""
    n = depth + 1
    a, d = x.numerator, x.denominator
    lower = sum(comb(n, j) * a**j * (d-a)**(n-j) for j in range(k+1))
    return 1-F(lower, d**n)


def circ(x):
    t = x % 1
    return min(t, 1-t)


def no_wrap_controls():
    # The cyclic rational phase 1/17 hits the no-wrap boundary with equality.
    assert {16**j % 17 for j in range(8)} == {1, 16}
    for den in (17, 31, 79, 257):
        for num in range(1, den):
            phase = F(num, den)
            for _ in range(20):
                old = (phase + F(1, 2)) % 1 - F(1, 2)
                phase = (16*phase) % 1
                new = (phase + F(1, 2)) % 1 - F(1, 2)
                if abs(old) < F(1, 17) and abs(new) < F(1, 17):
                    assert new == 16*old


def exact_pair_inequality():
    probability = (F(1, 7), F(2, 7), F(4, 7))
    tested = 0
    for tape in ((F(0), F(1, 3), F(2, 3)), (F(0), F(1, 10), F(1, 10)),
                 (F(2, 5), F(2, 5), F(2, 5))):
        energy = sum(w*z*green(x-y)
                     for x, w in zip(tape, probability)
                     for y, z in zip(tape, probability))
        for i in range(2):
            d = circ(tape[i]-tape[i+1])
            w, z = probability[i:i+2]
            assert F(1, 6)-energy >= 2*w*z/(w+z)*d*(1-d) >= min(w,z)*d*(1-d)
            tested += 1
    return tested


def charge(n, phases):
    left = (n+19)//20
    right = 8*left
    pairs = [j for j in range(left, right+1) if circ(phases[j+1]-phases[j]) >= F(1, 20)]
    assert pairs
    j = pairs[0]
    k = j-1
    mass = beta_cdf(n, k, F(3, 4)) - beta_cdf(n, k, F(1, 64))
    assert mass > F(1, 2)
    ratio = min(F(1), F(n-k, 63*(k+1)))
    d = circ(phases[j+1]-phases[j])
    lower = F(90, 2048) * mass/(n+1) * ratio * d*(1-d)
    # R(t)>=(1-t)/4, T_1<=1/90, 1-t>=(1-u)/8 on I.
    unit = 10**12
    return {"N": n, "observed_raw_separated_pairs_in_interval": len(pairs),
            "first_witness_j": j,
            "adjacent_distance_lower_in_grid_units": int(d*unit),
            "beta_interval_mass_lower_in_grid_units": int(mass*unit),
            "certified_one_pair_D_lower_in_grid_units": int(lower*unit)}


def subgroup_controls():
    # Two independent descriptions: denominator arithmetic and actual orbit repetition.
    checked = convergent = 0
    for den in range(1, 65):
        for num in range(den):
            x = F(num, den)
            odd_part = x.denominator
            exponent = 0
            while odd_part % 2 == 0:
                exponent += 1
                odd_part //= 2
            seen = {}
            z = x
            while z not in seen:
                seen[z] = len(seen)
                z = (16*z) % 1
            period = len(seen) - seen[z]
            assert (period == 1) == (15 % odd_part == 0)
            if period == 1:
                assert seen[z] == (exponent+3)//4
                convergent += 1
            checked += 1
    points = [F(1,17), F(16,17)]
    two_cycle_variance = F(1,6) - sum(green(a-b) for a in points for b in points)/4
    assert two_cycle_variance == F(15,289) and (16*F(1,240))%1 == F(1,15)
    return {"rational_grid_inputs_checked": checked, "eventually_fixed_inputs": convergent,
            "inverse_17_limit_D": str(two_cycle_variance),
            "inverse_240_fixed_point_after_one_tick": "1/15"}


def main():
    no_wrap_controls()
    phases = source_phases(8*((1024+19)//20)+1)
    rows = [charge(n, phases) for n in (32, 64, 256, 1024)]
    pascal = experiment(1)["rows"]
    # Existing certified V intervals yield opposite-order bounds for D.
    width = 10**12
    for record in pascal:
        native_lo, native_hi = record["selected_raw_interval"]
        lock_lo, lock_hi = record["locked_raw_interval"]
        assert 0 < F(1, 6)-F(lock_hi, width) <= F(1, 6)-F(lock_lo, width)
        assert F(1, 6)-F(lock_lo, width) < F(1, 6)-F(native_hi, width)
    raw_hi = F(pascal[-1]["selected_raw_interval"][1], width)
    assert F(rows[0]["certified_one_pair_D_lower_in_grid_units"], width) < F(1, 6)-raw_hi
    print(json.dumps({"grid_denominator": width, "pair_variance_checks": exact_pair_inequality(),
                      "strict_no_wrap_boundary": "1/17", "completed_seed_controls": subgroup_controls(), "charged_selected_pairs": rows,
                      "direct_native_and_locked_deficits_ordered_at_depths": [r["depth"] for r in pascal]},
                     indent=2))


if __name__ == "__main__":
    main()
