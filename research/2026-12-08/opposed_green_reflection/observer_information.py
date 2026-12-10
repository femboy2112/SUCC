"""Exact cell counts for the maximal-dependence and independent observer controls."""
import json
from collections import Counter
from fractions import Fraction as F

from diagonal_drift import convergents


def quantize(x, cells):
    return (x % 1 * cells).__floor__()


def main():
    rows = []
    for depth in (1,2,3):
        cells = 16 ** depth
        # One midpoint in each subcell cut by i=-15y inside a y-cell.
        counts = Counter()
        y_counts = Counter()
        i_counts = Counter()
        for j in range(cells):
            for k in range(15):
                y = F(2*(15*j+k)+1,30*cells)
                i = (-15*y) % 1
                left, right = quantize(y,cells), quantize(i,cells)
                counts[left,right] += 1
                y_counts[left] += 1
                i_counts[right] += 1
                assert quantize(15*y+i,cells)==0
        assert set(counts.values())=={1}
        assert len(counts)==15*cells
        assert set(y_counts.values())==set(i_counts.values())=={15}
        # joint probability divided by product marginal is s/15 at each occupied pair.
        rows.append({"depth":depth, "occupied_joint_cells":len(counts),
                     "exp_mutual_information":str(F(cells,15))})
    # For independent uniform I, the projected rank is uniform for arbitrary Y.
    cells = 16
    projected = Counter((15*y+i)%cells for y in (0,0,0,1,7,7) for i in range(cells))
    assert set(projected.values()) == {6}
    p = convergents(96)
    y = [16**k * v for k,v in enumerate(p)]
    innovations = [b-16*a for a,b in zip(y,y[1:])]
    carry_counts = Counter()
    for k in range(1,95):
        x = y[k+1] - y[k]
        for level in (1,2,4):
            s = 16**level
            left,right=y[k]%1,innovations[k]%1
            carry=(15*((s*left)%1)+(s*right)%1).__floor__()
            assert 0<=carry<=15
            assert (15*quantize(left,s)+quantize(right,s)+carry)%s==quantize(x,s)
            carry_counts[carry]+=1
    assert len(carry_counts)>1
    print(json.dumps({"locked_seed_cell_laws":rows,"selected_carry_checks":sum(carry_counts.values()),
                      "selected_distinct_carries":sorted(carry_counts)},indent=2))


if __name__ == "__main__":
    main()
