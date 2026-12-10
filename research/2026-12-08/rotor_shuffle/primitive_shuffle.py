"""Exact primitive signed tent on source pairs and single-missing-row controls."""
from collections import Counter
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import sys
import json


def kernel_numerator(x,m,q):
    x %= q
    return m*max(0,q-m*min(x,q-x))-q


def signed_tent(masses,m,q):
    value=sum(v*w*kernel_numerator(a-b,m,q)
              for a,v in masses.items() for b,w in masses.items())
    assert value>=0
    return F(value,q)


def row_controls():
    # Fourier coefficients on an eight-bit grid are tested as polynomials at
    # primitive 2^k-th roots, whose minimal polynomial is z^(2^(k-1))+1.
    grid=256
    rows=[]
    for a in range(4):
        weights=[]
        for x in range(grid):
            odds=1
            for j in range(1,9):
                if (j-1)%4==a and ((x>>(8-j))&1)==0:
                    odds*=2
            weights.append(odds)
        visible=[]
        for h in range(1,grid):
            depth=(h&-h).bit_length()-1
            q=grid>>depth
            folded=[sum(weights[k::q]) for k in range(q)]
            zero=folded[:q//2]==folded[q//2:]
            assert zero==(depth%4!=a)
            if not zero:
                visible.append(h)
        rows.append(len(visible))
    return rows


def width_controls():
    # Use two digits of the stationary hostile law; first-digit translation
    # and the odd-grid symmetry are preserved already at finite truncation.
    for m in (2,3,4,6,8,10,12,14,15,20,24,42):
        subgroup=m&-m
        odd=m//subgroup
        digits=list(range(0,16,16//subgroup))
        grid=256*odd
        charges=Counter((odd*(16*a+b)+256*j)%grid
                        for a in digits for b in digits for j in range(odd))
        assert len(charges)<grid
        assert Counter({(a+grid//m)%grid:w for a,w in charges.items()})==charges
        assert signed_tent(charges,m,grid)==0


def source_row(size,ps):
    signed=Counter()
    for k in range(size,2*size):
        y=16**k*ps[k]
        i=16**(k+1)*(ps[k+1]-ps[k])
        a=16*(15*y+i)
        signed[a%1]+=1
        signed[(a+10*i)%1]-=1
    q=lcm(*(x.denominator for x in signed))
    masses={int(k*q):v for k,v in signed.items() if v}
    value=signed_tent(masses,16,q)/size**2
    nano=value*10**9
    return {"B":size,"nonzero_nodes":len(masses),"common_grid_bits":q.bit_length(),
            "billion_signed_primitive_tent_interval":
                [nano.numerator//nano.denominator, -(-nano.numerator//nano.denominator)]}


def main():
    date=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0,str(date/'opposed_green_reflection'))
    from diagonal_drift import convergents
    shells=(8,19,31)
    ps=convergents(2*max(shells))
    width_controls()
    print(json.dumps({"source":[source_row(b,ps) for b in shells],
                      "eight_bit_visible_counts_for_four_omissions":row_controls(),
                      "hostile_finite_width_symmetries":12},indent=2))


if __name__=='__main__':
    main()
