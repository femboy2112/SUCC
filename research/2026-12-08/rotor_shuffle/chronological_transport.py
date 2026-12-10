"""Certified signed rotor energies and chronology-constrained circle transport."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
import json
import sys
from pathlib import Path


def flux(left, right, grid):
    """Sweep mass jumps; integrate first/second flux moments and median deviation."""
    size = len(left)
    assert len(right) == size
    changes = Counter(left)
    changes.subtract(right)
    changes[0] += 0
    widths = Counter()
    before = 0
    level = 0
    for x in sorted(changes):
        widths[level] += x-before
        level += changes[x]
        before = x
    widths[level] += grid-before
    assert level == 0 and sum(widths.values()) == grid
    mass = 0
    for median in sorted(widths):
        mass += widths[median]
        if 2*mass >= grid:
            break
    mean = F(sum(v*w for v,w in widths.items()), size*grid)
    square = F(sum(v*v*w for v,w in widths.items()), size**2*grid)
    cost = F(sum(abs(v-median)*w for v,w in widths.items()), size*grid)
    energy = 2*(square-mean*mean)
    assert 2*cost*cost <= energy <= 2*cost*(1-cost)
    return cost, energy


def dist(a, b, grid):
    v = abs(a-b)
    return min(v, grid-v)


def constrained(left, right, grid, lag):
    """Exact assignment with a time band. Expired unused columns are inadmissible."""
    size = len(left)
    states = {0:0}
    for i,x in enumerate(left):
        new = {}
        for used,base in states.items():
            for j in range(max(0,i-lag),min(size,i+lag+1)):
                bit = 1 << j
                if used & bit:
                    continue
                mask = used | bit
                if i>=lag and not mask & (1 << (i-lag)):
                    continue
                value = base+dist(x,right[j],grid)
                if mask not in new or value<new[mask]:
                    new[mask]=value
        states = new
    return F(states[(1<<size)-1],size*grid)


def fixture():
    for grid,left,right in ((11,[0,1,7],[3,7,10]), (17,[2,2,13,14],[0,6,6,9])):
        size = len(left)
        cost,energy = flux(left,right,grid)
        for lag in range(size):
            brute = min(sum(dist(left[i],right[j],grid) for i,j in enumerate(order))
                        for order in permutations(range(size))
                        if all(abs(i-j)<=lag for i,j in enumerate(order)))
            assert constrained(left,right,grid,lag)==F(brute,size*grid)
        assert cost==constrained(left,right,grid,size-1)
        signs = [(x,1) for x in left]+[(x,-1) for x in right]
        direct = sum(s*t*(F(1,6)-F((x-y)%grid,grid)*(1-F((x-y)%grid,grid)))
                     for x,s in signs for y,t in signs) / size**2
        assert energy==direct
    for k in range(1,8):
        # A single traveling atom saturates the upper transport bound.
        w,j = flux([0],[k],16)
        assert j==2*w*(1-w)
        # A small signed common-mass perturbation separated by half a turn
        # saturates the lower bound with arbitrarily small rational distance.
        w,j = flux([0]*k,[0]*(k-1)+[8],16)
        assert j==2*w*w


def outward(v,radius):
    lo = max(F(0),v-radius)*10**6
    hi = (v+radius)*10**6
    return [lo.numerator//lo.denominator, -(-hi.numerator//hi.denominator)]


def main():
    # Resolve the sibling source from a repository checkout, or an explicit
    # research/date root for a standalone replay of the draft.
    date = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0,str(date/'opposed_green_reflection'))
    from diagonal_drift import convergents
    fixture()
    shells = (17,41,101,211)
    grid = 2**48
    ps = convergents(2*max(shells)+1)
    rows = []
    def read(k):
        y = 16**k*ps[k]
        i = 16**(k+1)*(ps[k+1]-ps[k])
        a = 16*(15*y+i)
        return int(grid*((a+10*i)%1)), int(grid*(a%1))
    for size in shells:
        left,right = zip(*(read(k) for k in range(size,2*size)))
        free,energy = flux(left,right,grid)
        band = [constrained(left,right,grid,h) for h in (0,1,3)]
        assert free<=band[2]<=band[1]<=band[0]
        rows.append({"B":size,"unrestricted_micro":outward(free,F(2,grid)),
                     "lags_0_1_3_micro":[outward(w,F(2,grid)) for w in band],
                     "signed_energy_micro":outward(energy,F(8,grid))})
    print(json.dumps({"binary_enclosure_bits":48,"lag_assignment_fixtures":2,
                      "sharp_controls_each":7,"genuine_shells":rows},indent=2))


if __name__ == '__main__':
    main()
