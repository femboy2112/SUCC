"""Exact chronological current, pickup direction and opposite-order controls."""
from collections import Counter
from fractions import Fraction as F
from math import comb, floor
import json

from shuffle_windows import bernoulli, convergents


def edge_observation(edges):
    pairs = len(edges)
    mean = sum(u-v for u,v in edges)/pairs
    assert mean
    masses = Counter(u%1 for u,v in edges)
    masses.subtract(v%1 for u,v in edges)
    points = sorted({F(0),F(1),*masses})
    current_integral = current_square = F(0)
    for lo,hi in zip(points,points[1:]):
        mid = (lo+hi)/2
        hits = sum(floor(u-mid)-floor(v-mid) for u,v in edges)
        current = F(hits,pairs)
        current_integral += (hi-lo)*current
        current_square += (hi-lo)*current**2
    assert current_integral == mean
    charge_energy = sum(u*v*bernoulli(x-y)
                        for x,u in masses.items() for y,v in masses.items())/pairs**2
    assert charge_energy == 2*(current_square-mean**2)
    positive_order_over_pi = -(current_square-mean**2)/mean
    signed_residue_times_two_pi = -F(sum(w*w for w in masses.values()),pairs*pairs)/mean
    return mean, positive_order_over_pi, signed_residue_times_two_pi


def main():
    p = convergents(20)
    y = [value*16**j for j,value in enumerate(p)]
    a = [16*(y[k+1]-y[k]) for k in range(20)]
    rows = []
    for B in (2,3,5,7,9):
        edges = [(16*a[k],a[k+1]) for k in range(B,2*B)]
        m,v,r = edge_observation(edges)
        assert edge_observation([(end,start) for start,end in edges]) == (-m,-v,-r)
        assert m < 0 and v > 0 and r > 0
        rows.append([B,floor(10**12*v),floor(10**12*r)])
    # Rational spectral weights for σ=δ_(1/4)−δ_0 have successive values 2,4,2,0.
    bernoulli_numbers = [F(1),F(-1,2),F(1,6),0,F(-1,30),0,F(1,42),0]
    zero_orders = []
    for d in (1,3,5,7):
        def polynomial(t):
            return sum(comb(d,j)*b*t**(d-j) for j,b in enumerate(bernoulli_numbers[:d+1]))
        value = sum(w*polynomial(F(r,4)) for r,w in enumerate((0,2,4,2,0)) if r)
        assert value == 0
        zero_orders.append(-d)
    # Energies in units of 2*pi^2; opposite unperturbed momenta give equal energy.
    assert (-1)**2==1**2 and tuple((h+1)**2 for h in (-1,1))==(0,4)
    print(json.dumps({"source_B_floor_trillion_A1_over_pi_and_residue_times_2pi":rows,
                      "negative_spectral_zeros_on_quarter_grid":zero_orders,
                      "unit_kick_energies_for_minus_and_plus_in_2pi_sq_units":[0,4]},
                     indent=2))


if __name__ == "__main__":
    main()
