"""Actual rational register corrections, exact edge identities and directed energy checks."""
from collections import Counter
from fractions import Fraction as F
from math import comb, isqrt
from pathlib import Path
import json
import sys

research_day = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(research_day/"opposed_green_reflection"),
                str(research_day.parent/"2026-12-07/inferential_dichotomies")]
from diagonal_drift import convergents
from marked_holdout import machin_interval


def quartic_grid(points, denominator, count):
    # The signed mass is multiplicity/count on the integer grid.
    assert sum(points.values()) == 0
    moments = [0]*5
    total = 0
    for x, weight in sorted(points.items()):
        def difference_power(power):
            return sum(comb(power,l)*x**(power-l)*(-1)**l*moments[l]
                       for l in range(power+1))
        total += weight*(denominator**2*difference_power(2)
                         -2*denominator*difference_power(3)+difference_power(4))
        for l in range(5):
            moments[l] += weight*x**l
    result = F(-total, 3*count**2*denominator**4)
    assert result >= 0
    return result


def direct(points,q):
    return -sum(x*y*(t*(1-t))**2
                for a,x in points.items() for b,y in points.items()
                for t in [F((a-b)%q,q)])/6


def interval(lo, hi, scale):
    return [int(lo*scale//1), -int((-hi*scale)//1)]


def edge_sample(row, size, j):
    grid = 2**112
    points = Counter()
    for k in range(size,2*size):
        points[((16*row[k]%1)*grid)//1] += 1
        points[((row[k+1]%1)*grid)//1] -= 1
    # The quartic kernel has Lipschitz norm <=1, giving at most 8/grid.
    energy = quartic_grid(points, grid, size)
    radius = F(8,grid)
    factor = size**(2*j)*isqrt(size)
    assert isqrt(size)**2==size
    return interval(max(0,energy-radius)*factor,(energy+radius)*factor,10**12)


def main():
    for q in (3,8,17,43):
        points = Counter({0:3,1:-1,q-1:-2})
        assert quartic_grid(points,q,1) == direct(points,q)
    sizes = (16,49,121,225)
    max_order = 2
    last = 2*max(sizes)+max_order+4
    pos = convergents(last)
    y = [v*16**k for k,v in enumerate(pos)]
    rows = [[16*(b-a) for a,b in zip(y,y[1:])]]
    for _ in range(max_order+1):
        prev = rows[-1]
        rows.append([(b-a)/15 for a,b in zip(prev,prev[1:])])
    # Theta_k = 15*16^k*pi. Machin endpoints are integers enclosing 16^depth*pi.
    depth = last+24
    pi_lo, pi_hi = machin_interval(depth,0)
    scale = 16**depth
    assert pi_lo < pi_hi
    estimates, identity_count = [],0
    for j,row in enumerate(rows[:-1]):
        for k in range(1,len(rows[j+1])):
            delta = rows[j+1][k]-row[k]
            assert row[k+1]-16*row[k] == 15*delta
            identity_count += 1
        for b in sizes:
            delta_lo = F(15*16**b*pi_lo,scale)-row[b]
            delta_hi = F(15*16**b*pi_hi,scale)-row[b]
            estimates.append({"j":j,"B":b,
                "physical_shadow_error_times_billion":interval(delta_lo,delta_hi,10**9),
                "scaled_quartic_edge_energy_times_trillion":edge_sample(row,b,j)})
    print(json.dumps({"exact_register_identities": identity_count,
                      "exact_quartic_pair_controls":4,
                      "source":estimates},indent=2))


if __name__ == "__main__":
    main()
