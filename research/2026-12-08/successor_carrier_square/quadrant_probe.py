"""Rational certificates for the summable Pascal quadrant and finite unit squares.

All claimed intervals use positive-integrand geometric tails and integer
polynomial integration. No decimal quadrature or value of pi is an input.
"""
import json
from fractions import Fraction as F
from math import comb

CLOCK_TERMS = 13
BOUNDARY_TERMS = 240
GRID = 10**14
P = {0: 4, 3: -2, 4: -1, 5: -1}
H = {0: 4, 1: 4, 2: 4, 3: 2, 4: 1}


def multiply(poly, taps):
    out = [0] * (len(poly) + max(taps))
    for offset, value in taps.items():
        for j, coefficient in enumerate(poly):
            out[j+offset] += value * coefficient
    return out


def geometric_clock(poly):
    # numerator for sum_{j<K} (t^8)^j / 16^(j+1), denominator 16^K.
    return multiply(poly, {8*j: 16**(CLOCK_TERMS-1-j) for j in range(CLOCK_TERMS)})


def integrate(poly):
    return sum((F(c, i+1) for i, c in enumerate(poly) if c), F())


def total_quadrant():
    # W = H/(S*(16-t^8)), S = 1+t+...+t^7. At t in [0,1], 1<=S<=8.
    # Numerator for 1/8 sum_{l<L} (1-S/8)^l, denominator 8^L.
    complement = {0: 7, **{k: -1 for k in range(1, 8)}}
    boundary = [1]
    for h in range(1, BOUNDARY_TERMS):
        boundary = multiply(boundary, complement)
        boundary[0] += 8**h
    numerator = geometric_clock(multiply(boundary, H))
    lo = integrate(numerator) / (8**BOUNDARY_TERMS * 16**CLOCK_TERMS)
    retained = (1-F(7, 8)**BOUNDARY_TERMS) * (1-F(1, 16**CLOCK_TERMS))
    return lo, lo/retained


def finite_square(side):
    # In u=t^8, A(u)=sum_{j=0}^side (1-u)^j.
    # Coefficient l is (-1)^l binom(side+1,l+1); convolution below adds rows 1..side.
    column = [(-1)**l * comb(side+1, l+1) for l in range(side+1)]
    rect = multiply(column, {n: 1 for n in range(1, side+1)})
    def partial(poly):
        numerator = [0] * (8*(len(poly)-1)+1)
        numerator[::8] = poly
        return integrate(geometric_clock(multiply(numerator, P))) / 16**CLOCK_TERMS
    col, anchor = map(partial, (column, rect))
    assert col > 0 and anchor > 0
    return col, anchor


def outward(lo, hi):
    return [lo*GRID//1, -(-hi*GRID//1)]


def run():
    lower, upper = total_quadrant()
    assert 0 < lower < upper and upper-lower < F(1, 10**14)
    rows, previous = [], F()
    retained = 1-F(1, 16**CLOCK_TERMS)
    for n in (1, 4, 16, 64, 256):
        column, anchored = finite_square(n)
        assert previous < anchored < lower
        previous = anchored
        if n == 1:
            # The omitted column is Z_00+Z_01, the remaining row is Z_10+Z_11.
            # Verify with separate sparse four-lane moments in the same truncation.
            def tail(power):
                return sum(F(c, (8*(j+power)+i+1)*16**(j+1))
                           for j in range(CLOCK_TERMS) for i,c in P.items())
            assert column == 2*tail(0)-tail(1)
            assert anchored == 2*tail(1)-tail(2)
        rows.append({"cutoff": n,
                     "anchored_rows_1_to_N_grades_0_to_N": outward(anchored, anchored/retained),
                     "origin_column_0_to_N": outward(column, column/retained),
                     "whole_origin_square_0_to_N": outward(column+anchored,(column+anchored)/retained)})
    return {"grid_denominator": GRID, "clock_geometric_terms": CLOCK_TERMS,
            "boundary_geometric_terms": BOUNDARY_TERMS,
            "infinite_anchored_square": outward(lower, upper), "finite_cutoffs": rows}


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
