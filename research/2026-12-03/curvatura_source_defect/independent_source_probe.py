"""Independent exact enclosure of one original-BBP return collision count.

This code does not import SUCC, source_probe, a common denominator, or a
forward BBP state recurrence. It sums the defining four signed BBP series
to enclose x=pi/16, extracts fixed-point completed phases, and separately
sums the four signed future-tail series at every requested source time.
Only integer/rational predicates determine the certificate.
"""
from bisect import bisect_left, bisect_right
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from time import perf_counter
import json


def four_poles(n):
    return (Fraction(4, 8*n-7)-Fraction(2, 8*n-4)
            -Fraction(1, 8*n-3)-Fraction(1, 8*n-2))


def signed_scaled_term(n, power_of_sixteen):
    """Integer estimate; exact scaled term minus this lies in (-4,4)."""
    z = power_of_sixteen
    return 4*(z//(8*n-7))-2*(z//(8*n-4))-(z//(8*n-3))-(z//(8*n-2))


def direct_x_enclosure(hex_places):
    """x*16^P in (S-4P,S+4P+1), by signed floors and positive tail."""
    S = 0
    for n in range(1, hex_places+1):
        S += signed_scaled_term(n, 1 << (4*(hex_places-n)))
    return S, 4*hex_places+1


def tail_grid_estimate(n, hex_places):
    """T_n*16^H differs from output by an amount in (-4H,4H+1)."""
    S = 0
    for j in range(1, hex_places+1):
        S += signed_scaled_term(n+j, 1 << (4*(hex_places-j)))
    return S


def count_by_windows(points, modulus, threshold):
    """Count all ordered pairs and diagonals via independent bisect windows."""
    assert 0 <= threshold < modulus//2
    values = sorted(points)
    extended = [v-modulus for v in values]+values+[v+modulus for v in values]
    return sum(bisect_right(extended, v+threshold)
               -bisect_left(extended, v-threshold) for v in values)


def simple_counter_control():
    """Brute-force calibration covers wraps, duplicate points, and boundaries."""
    cases = 0
    for modulus in (17, 31, 64):
        fixtures = [[], [0], [0, 0], [0, 1, modulus-1],
                    [0, modulus//2, modulus-1], list(range(modulus))]
        for xs in fixtures:
            for radius in (0, 1, 3, modulus//2-1):
                expected = sum(min(abs(x-y), modulus-abs(x-y)) <= radius
                               for x in xs for y in xs)
                assert count_by_windows(xs, modulus, radius) == expected
                cases += 1
    return cases


def run():
    started = perf_counter()
    B, d, p, a, L = 16384, 1, 1, 0, 4
    n_end = 2*B-1+d
    source_hex_places = n_end+40
    phase_hex_places = 32
    modulus = 1 << (4*phase_hex_places)
    x_grid, x_error = direct_x_enclosure(source_hex_places)

    # At every requested time, source-enclosure error contributes less than
    # one phase-grid unit; truncating the extracted phase costs another unit.
    shift_at_end = source_hex_places-n_end-phase_hex_places
    assert shift_at_end >= 0
    assert x_error < (1 << (4*shift_at_end))
    z_error_units = 2
    tail_error_units = 4*phase_hex_places+1
    u_error_units = z_error_units+tail_error_units
    return_error_units = 2*u_error_units
    pair_error_units = 2*return_error_units

    raw_points = []
    completed_digit_counts = [0]*16
    for n in range(B, n_end+1):
        shift = 4*(source_hex_places-n-phase_hex_places)
        z_grid = (x_grid >> shift) % modulus
        if n < 2*B:
            digit_lo = 16*(z_grid-z_error_units)//modulus
            digit_hi = 16*(z_grid+z_error_units)//modulus
            assert digit_lo == digit_hi, "source digit meets enclosure boundary"
            completed_digit_counts[digit_lo % 16] += 1
        tail_grid = tail_grid_estimate(n, phase_hex_places)
        raw_points.append((z_grid-tail_grid) % modulus)
    returns = [(raw_points[i+1]-raw_points[i]) % modulus for i in range(B)]
    assert len(returns) == B

    def A(n):
        return four_poles(n+1)-four_poles(n+2)

    padding = (A(B)-A(2*B-1))/15
    assert padding > 0
    radius = Fraction(1, 16**L)+padding
    grid_radius = radius*modulus
    lower_threshold = (grid_radius-pair_error_units).__floor__()
    upper_threshold = (grid_radius+pair_error_units).__floor__()
    counter_controls = simple_counter_control()
    lower_count = count_by_windows(returns, modulus, lower_threshold)
    upper_count = count_by_windows(returns, modulus, upper_threshold)
    assert lower_count <= upper_count

    # E is recorded only when the enclosure certifies the exact count.
    exact = lower_count == upper_count
    energy = Fraction(16**L*lower_count, B**2) if exact else None
    packed_points = b"".join(v.to_bytes(16, "big") for v in returns)
    return {
        "status": "CERTIFIED_EXACT" if exact else "AMBIGUOUS",
        "parameters": {"B": B, "d": d, "p": p, "a": a, "L": L, "N": B},
        "method": "direct four-pole BBP x sum plus per-time independent four-pole tail sums; no state recurrence or common denominator",
        "source_hex_places": source_hex_places,
        "phase_hex_places": phase_hex_places,
        "tail_terms_per_time": phase_hex_places,
        "x_grid_error_units": x_error,
        "phase_grid_error_units": z_error_units,
        "tail_grid_error_units": tail_error_units,
        "raw_U_grid_error_units": u_error_units,
        "raw_return_grid_error_units": return_error_units,
        "pair_distance_grid_error_units": pair_error_units,
        "pair_distance_error_exact": str(Fraction(pair_error_units, modulus)),
        "radius_exact": str(radius),
        "radius_padding_exact": str(padding),
        "lower_threshold_grid_units": lower_threshold,
        "upper_threshold_grid_units": upper_threshold,
        "ordered_pairs_lower": lower_count,
        "ordered_pairs_upper": upper_count,
        "ambiguous_ordered_pairs": upper_count-lower_count,
        "includes_diagonals": True,
        "energy_exact": str(energy) if energy is not None else None,
        "completed_next_digit_counts": completed_digit_counts,
        "two_state_support_error_lower": B-sum(sorted(completed_digit_counts)[-2:]),
        "counter_control_cases": counter_controls,
        "estimated_return_grid_sha256": sha256(packed_points).hexdigest(),
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "elapsed_seconds_display_only": round(perf_counter()-started, 3),
        "scope": "one finite original-source collision count; not an asymptotic bound or normality proof",
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
