"""Exact Fourier orbit calibration and source support across radix amplifications."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "opposed_green_reflection"))
from diagonal_drift import convergents
from address_reciprocal import valuation


def supports(size, a, z):
    # Check against actual fractions at each rung; true reduced denominators are odd.
    points = {}
    for k in range(size,2*size):
        for value, sign in ((a[k],1),(z[k],-1)):
            den = value.denominator
            assert den%2 and gcd(value.numerator,den)==1
            residue = value.numerator%den
            for r in range(size//2+1):
                label = (residue,den)
                assert label not in points
                points[label] = sign*(r+1)
                residue = (16*residue)%den
    square_mass = F(sum(w*w for w in points.values()),size**2)
    expected = F(2,size)*sum((r+1)**2 for r in range(size//2+1))
    assert square_mass == expected
    return {"B":size,"distinct_atoms":len(points),"signed_bank_square_mass":str(square_mass)}


def main():
    fixtures=(7,13,29,61)
    last=2*max(fixtures)
    vals=convergents(last)
    y=[16**k*v for k,v in enumerate(vals)]
    a=[16*(y[k+1]-y[k]) for k in range(last)]
    z=[a[k]+10*(y[k+1]-16*y[k]) for k in range(last)]
    for k in range(1,last):
        order=12*k-2*k.bit_count()+3
        assert valuation(a[k])==valuation(z[k])==order
        assert valuation(z[k]-a[k])==order+1
    # On a 4-grid the complete character bank can be checked over Gaussian integers.
    weights=(2,-1,-2,1)
    a0,a1,a2,a3=weights
    squares=[sum(weights)**2,(a0-a2)**2+(a1-a3)**2,(a0-a1+a2-a3)**2,
             (a0-a2)**2+(a1-a3)**2]
    assert sum(squares)==4*sum(v*v for v in weights)
    print(json.dumps({"full_binary_signatures":last-1,
                      "four_grid_character_squares":squares,
                      "source":[supports(b,a,z) for b in fixtures]},indent=2))


if __name__=="__main__":
    main()
