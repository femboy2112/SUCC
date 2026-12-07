"""Certified width-1/16 occupancy energy on full zero-seed BBP shells."""
import json
from bisect import bisect_left, bisect_right
from fractions import Fraction
from itertools import accumulate
from math import floor, ceil
from pathlib import Path

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))
BITS = 48
GRID = 1 << BITS
TAIL_ROWS = 8
SIZES = tuple(2**j for j in range(6, 16))


def scaled_row(scale, k):
    """Integer approximation to scale*r(k), with error at most 8."""
    return sum(weight * (scale // (8*k+j)) for j, weight in LANES)


def bbp_anchor(rows):
    # All positive-denominator floors have error <1 before weighting.
    # The omitted rows contribute <9 in units of 16^-rows, since |r(k)|<=8.
    scaled = 0
    scale = 1 << (4*rows)
    for k in range(rows):
        scaled += scaled_row(scale, k)
        scale >>= 4
    return scaled


def kernel_energy(points):
    # Tent autocorrelation via ordered windows and sums of integer distances.
    radius = GRID // 16
    ordered = points
    copies = [x - GRID for x in ordered] + ordered + [x + GRID for x in ordered]
    prefix = [0, *accumulate(copies)]
    total = 0
    for x in ordered:
        left = bisect_left(copies, x-radius)
        mid = bisect_left(copies, x)
        end = bisect_right(copies, x+radius)
        total += (radius-x)*(mid-left) + prefix[mid]-prefix[left]
        total += (radius+x)*(end-mid) - prefix[end]+prefix[mid]
    return Fraction(16*total, radius*len(points)**2) - 1


def main():
    max_clock = 2*max(SIZES)-1
    rows = max_clock + 33
    anchor = bbp_anchor(rows)
    assert (8*rows+9)*GRID < 16**(rows-max_clock)
    scaled_kicks = [scaled_row(GRID, k) for k in range(max_clock+TAIL_ROWS+1)]
    reference = Path(__file__).with_name("primitive_collisions.json")
    small = {r["B"]: Fraction(r["primitive_energy"])
             for r in json.loads(reference.read_text())["literal_BBP"] if r["M"] == 16}
    shells = []
    for B in SIZES:
        points = []
        for n in range(B, 2*B):
            completed = (anchor >> (4*(rows-n)-BITS)) % GRID
            tail = sum(scaled_kicks[n+i] >> (4*i) for i in range(1, TAIL_ROWS+1))
            points.append((completed-tail) % GRID)
        # Center-cell truncation + BBP anchor <2/G. Tail integer rounding
        # costs (8+8/15)/G; remaining true tail <=16^-8/[64(B+1)^2].
        phase_error = Fraction(11, GRID) + Fraction(1, 16**TAIL_ROWS * 64*(B+1)**2)
        points.sort()
        centre = kernel_energy(points)
        # Before and after each empirical jump, in common denominator B*GRID.
        offsets = [i*GRID - B*x for i, x in enumerate(points)]
        discrepancy = Fraction(max(offsets)+GRID-min(offsets), B*GRID)
        radius = 512*phase_error
        lo, hi = centre-radius, centre+radius
        if B in small:
            assert lo <= small[B] <= hi
        discrepancy_low = discrepancy - 2*phase_error
        discrepancy_high = discrepancy + 2*phase_error
        assert max(0, discrepancy_high - Fraction(1, 32*(B+1)**2))**3 <= 9*(lo+Fraction(9, B**2))
        assert hi <= 16**2 * discrepancy_low**2
        shells.append({"B": B, "energy": [floor(lo*10**9), ceil(hi*10**9)],
                       "arc_discrepancy": [floor(discrepancy_low*10**9),
                                           ceil(discrepancy_high*10**9)]})
    print(json.dumps({"unit": "one billionth", "raw_state": "U_(n+1)",
                      "width": "1/16", "overlap_with_exact_rational": sorted(small),
                      "shells": shells}, indent=2))


if __name__ == "__main__":
    main()
