"""Exact integer checks for CVP-01 and CVP-02."""

from fractions import Fraction
from math import gcd, isqrt, lcm, prod
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from observational_succ.duck_bbp import forcing, pi_interval

BASE = 16


def primes_between(start, stop):
    for p in range(max(2, start), stop):
        if all(p % divisor for divisor in range(2, isqrt(p) + 1)):
            yield p


def source(shell):
    injections = [15 * forcing(n) for n in range(1, 2 * shell)]
    common = lcm(*(value.denominator for value in injections))
    residues = [0]
    for value in injections:
        residues.append((BASE * residues[-1] + int(common * value)) % common)
    packet = prod(p for p in primes_between(4 * shell + 1, 8 * shell - 6) if p % 4 == 1)
    assert common % packet == 0
    return common, residues, packet, injections


def away_from_denominator(number, denominator):
    while (shared := gcd(number, denominator)) > 1:
        number //= shared
    return number


def block(start, length, common, residues, expect_distinct, inspect_gcds,
          cross_lag_packet=1):
    unit = 255 * common
    denominator = 2 * length * unit**2
    seen = set()
    factor_locations = {}
    weighted_defect = loss = gcd_checks = 0
    cross_lag_certified = cross_lag_packet > 2 * (BASE - 1) * BASE**(2 * length - 1)
    for lag in range(1, length):
        count = length - lag
        values = []
        for i in range(start, start + count):
            residue = (residues[i + lag] - residues[i]) % common
            digit = BASE * residue // common
            value = unit + 6 * (BASE * (2 * digit + 1 - BASE) * residue
                                - digit * (digit + 1) * common)
            assert -43 * unit <= 85 * value <= 85 * unit
            seen.add(value)
            values.append(value)
        lag_sum = sum(values)
        weighted_defect += count * (count * unit - lag_sum)
        for i, value in enumerate(values):
            assert -denominator <= 2 * lag_sum * value <= 2 * count * unit**2
            if cross_lag_certified:
                factor = denominator + lag_sum * value
                if factor in factor_locations:
                    old_i, old_lag = factor_locations[factor]
                    assert old_i == i
                    assert 3 * min(old_lag, lag) < length + 1
                factor_locations[factor] = (i, lag)
        loss += (count * unit)**2 - lag_sum**2
        if inspect_gcds:
            for i in range(count - 1):
                exterior = away_from_denominator(
                    gcd(denominator + lag_sum * values[i],
                        denominator + lag_sum * values[i + 1]),
                    denominator,
                )
                assert (values[i] - values[i + 1]) % exterior == 0
                gcd_checks += 1

    # The integrated derivative lower bound is loss/(3 L unit^2).
    assert 85 * loss >= 42 * weighted_defect * unit
    assert loss <= 2 * weighted_defect * unit
    pair_count = length * (length - 1) // 2
    if expect_distinct:
        assert len(seen) == pair_count
    return {
        "pairs": pair_count,
        "distinct": len(seen),
        "exterior_gcd_checks": gcd_checks,
        "cross_lag_certified": cross_lag_certified,
        "distinct_factor_numerators": len(factor_locations),
        "weighted_defect_floor": weighted_defect // (length * unit),
    }, Fraction(weighted_defect, length * unit)


def replay(shell):
    common, residues, packet, injections = source(shell)
    length = shell // 2
    complementary = common // packet
    pi_low, pi_high = pi_interval(2 * shell + 12)
    beta_low = 15 * pi_low / BASE
    beta_high = 15 * pi_high / BASE
    start_scale = BASE**shell
    offset = round(-complementary * start_scale * beta_low)
    seed_index = offset * pow(start_scale, -1, complementary) % complementary
    locked = [
        (residue + packet * pow(BASE, n, complementary) * seed_index) % common
        for n, residue in enumerate(residues)
    ]
    for n in range(shell, 2 * shell):
        assert locked[n] % packet == residues[n] % packet
    error = BASE**(shell - 1) * (
        Fraction(1, 2 * complementary) + start_scale * (beta_high - beta_low)
    )
    assert error < Fraction(1, shell**2)
    packet_certifies = packet > 2 * BASE**(length - 1)
    results = []
    for start in (shell, shell + length):
        wide_packet = 1
        if start == shell + length:
            future_den = lcm(*(g.denominator for g in injections[start:]))
            wide_packet = prod(
                p for p in primes_between(17, 16 * shell)
                if common % p == 0 and common % p**2 != 0
                and future_den % p != 0 and residues[start] % p != 0
            )
        literal, literal_defect = block(
            start, length, common, residues, packet_certifies, True, wide_packet
        )
        control, control_defect = block(
            start, length, common, locked, packet_certifies, False
        )
        assert literal_defect > control_defect
        assert control_defect < 16
        results.append({"start": start, "zero_seed": literal, "near_lock": control})
    return {
        "shell": shell,
        "packet_certifies_distinctness": packet_certifies,
        "same_denominator_primary_checks": shell,
        "half_blocks": results,
    }


if __name__ == "__main__":
    print(json.dumps([replay(B) for B in (34, 66, 128, 258, 512)], indent=2))
