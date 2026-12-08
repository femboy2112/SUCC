"""Rational arc-density enclosures and exact normalized endpoint checks."""
from collections import defaultdict
from fractions import Fraction as F
import json
from math import floor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent/"opposed_green_reflection"))
from diagonal_drift import convergents


def measurements(edges):
    size = len(edges)
    events = defaultdict(F)
    events[0] += 0
    height = F(0)
    total_turns = 0
    for u,v in edges:
        lo,hi = sorted((u,v))
        length = hi-lo
        assert length > 0
        turns = floor(length)
        total_turns += turns
        weight = 1/(size*length)
        height += turns*weight
        a,b = lo%1,hi%1
        if a>b:
            height += weight
        events[a] += weight
        events[b] -= weight
    mass = second = coverage = F(0)
    activity = sorted(events.items())+[(1,F(0))]
    for (a,jump),(b,_) in zip(activity,activity[1:]):
        height += jump
        assert height>=0
        step = b-a
        mass += step*height
        second += step*height**2
        if height:
            coverage += step
    assert mass==1 and second>=1
    return total_turns, coverage, second


def kernel4(x):
    t = x%1
    return F(1,180)-(t*(1-t))**2/6


def quartic_secant(edges):
    atoms = [(p%1,sign/(len(edges)*(u-v))) for u,v in edges
             for p,sign in ((u,1),(v,-1))]
    return sum(a*b*kernel4(x-y) for x,a in atoms for y,b in atoms)


def main():
    assert measurements([(F(-1,4),F(3,4))])==(1,1,1)
    for a,b in ((F(0),F(1,3)),(F(7,8),F(9,8)),(F(5,7),F(-8,9))):
        assert measurements([(a,b)])==measurements([(b,a)])
        l=abs(a-b)
        t=l%1
        expected=F(1,3)*(t*(1-t)/l)**2
        assert quartic_secant([(a,b)])==expected
    sizes=(9,25,49)
    last=2*max(sizes)+5
    pos=convergents(last)
    ys=[16**k*v for k,v in enumerate(pos)]
    row=[16*(v-u) for u,v in zip(ys,ys[1:])]
    rows=[]
    for j in range(3):
        for size in sizes:
            # Endpoints floored before winding reduction. Treat these as explicit
            # finite observations; enclose the original L2 integral separately.
            grid=2**40
            edges=[(16*row[k],row[k+1]) for k in range(size,2*size)]
            rounded=[(F(floor(u*grid),grid),F(floor(v*grid),grid)) for u,v in edges]
            turns,covered,second=measurements(rounded)
            original_turns=sum(floor(abs(u-v)) for u,v in edges)
            assert original_turns==turns
            # For real segments of length L, moving each endpoint by at most eps
            # gives L1 difference <=4 eps/min(lengths), also after pushforward.
            # Each projected arc density is bounded by 1+1/L.
            minimum=min(abs(u-v) for u,v in edges+rounded)
            error=8*(1+1/minimum)/(grid*minimum)
            rows.append({"j":j,"B":size,"full_turns":turns,
                         "grid_support_floor_million":floor(10**6*covered),
                         "actual_L2_squared_times_million":[floor(10**6*max(1,second-error)),
                                                           -floor(-10**6*(second+error))]})
        row=[(v-u)/15 for u,v in zip(row,row[1:])]
    print(json.dumps({"source":rows,"exact_quartic_arc_controls":3},indent=2))


if __name__=="__main__":
    main()
