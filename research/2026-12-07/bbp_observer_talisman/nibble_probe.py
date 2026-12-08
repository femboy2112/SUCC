"""Certify the middle-eight raw BBP nibbles using integer enclosures."""
from collections import Counter
from fractions import Fraction
import json

B = 16
GRID = 1 << 48
CELL = GRID // B
SHELLS = (257, 1025, 4093, 8191, 32749)
CALIBRATION_END = 128
LANES = ((4, 7), (-2, 4), (-1, 3), (-1, 2))


def source_interval(terms):
    """x=pi/16 in units 16^-(terms+4). Floor the signed lanes separately."""
    lower = 0
    for n in range(1, terms + 1):
        shift = 4 * (terms + 4 - n)
        for weight, offset in LANES:
            lower += (weight << shift) // (8*n - offset)
    # Each floor costs <1 unit. Beyond the last term r(n)<1.
    error = 4*terms + (16**4 + 14)//15
    return lower, error


def exact_raw_digits(last):
    """Independent reduced Fraction recurrence on the literal four lanes."""
    states = [Fraction(0)]
    for n in range(1, last + 3):
        r = (Fraction(4, 8*n-7) - Fraction(2, 8*n-4)
             - Fraction(1, 8*n-3) - Fraction(1, 8*n-2))
        states.append(16*states[-1] + r)
    return [int((states[n+2] - states[n]) // 1) % 16
            for n in range(1, last + 1)]


def main():
    terms = 2*max(SHELLS) + 40
    lower, error = source_interval(terms)
    completed = 255*lower
    last = 2*max(SHELLS)-1
    min_shift = 4*(terms+4-(last-1))-48
    assert 255*error < 1 << min_shift
    fallback = []
    smallest_margin = None

    def digit(n):
        nonlocal smallest_margin
        shift = 4*(terms+4-(n-1))-48
        q = (completed >> shift) % GRID
        # Completed phase is in [q,q+2]/GRID modulo one. The raw
        # phase adds the positive (T_n - T_(n+2))/16. The MH-02
        # beta-integral bound is 2/[(8n+1)(8n+2)(8n+3)].
        den = (8*n+1)*(8*n+2)*(8*n+3)
        raw_ceil = (2*GRID + den-1)//den
        upper = q+2+raw_ceil
        a = q//CELL
        if upper//CELL != a:
            fallback.append(n)
            return exact_raw_digits(n)[-1]
        margin = min(q % CELL, CELL-upper % CELL)
        smallest_margin = margin if smallest_margin is None else min(smallest_margin, margin)
        return a

    baseline = exact_raw_digits(CALIBRATION_END)
    assert [digit(n) for n in range(1, CALIBRATION_END+1)] == baseline
    rows = []
    for start in SHELLS:
        counts = Counter(digit(n) for n in range(start, 2*start))
        hist = [counts[i] for i in range(16)]
        assert sum(hist) == start
        rows.append({"B": start, "histogram": hist, "hits": sum(hist[4:12])})
    control = [16*(255*16**i % 7)//7 for i in range(3)]
    assert control == [6, 13, 11] and sum(4 <= a <= 11 for a in control) == 2
    assert not 4 <= 0 <= 11
    print(json.dumps({"shells": rows, "source_terms": terms, "grid_bits": 48,
                      "source_rounding_units": error, "small_exact_checks": len(baseline),
                      "exact_fallback_clocks": fallback,
                      "minimum_certified_grid_margin_units": smallest_margin,
                      "completed_control_x_1_over_7": control,
                      "locked_zero_control_hits": 0}, indent=2))


if __name__ == "__main__":
    main()
