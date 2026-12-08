"""Exact collision/quantile controls, including a sharp family of periodic grids."""
from fractions import Fraction as F
from itertools import accumulate
from collections import Counter
import json


def strip_stats(strips):
    integral = square = F(0)
    for start,end,height in strips:
        integral += height*(end-start)-(end**2-start**2)/2
        square += ((end-height)**3-(start-height)**3)/3
    return square-integral**2


def variances(points):
    weights = Counter(points)
    cuts = sorted(set(points)|{F(0),F(1)})
    graph = [(a,b,F(sum(x<=a for x in points),len(points))) for a,b in zip(cuts,cuts[1:])]
    levels = list(accumulate((F(weights[x],len(points)) for x in sorted(weights)),initial=F(0)))
    inverse = list(zip(levels,levels[1:],sorted(weights)))
    return strip_stats(graph),strip_stats(inverse)


def dist(a,b):
    return min((a-b)%1,(b-a)%1)


def main():
    clouds = [[F(0)]*3, [F(1,7),F(1,7),F(2,3),F(1,16)],
              [F(i,17) for i in range(17)], [F(i*i,31)%1 for i in range(13)]]
    checks=0
    for pts in clouds:
        for shift in (F(0),F(3,17),F(15,16)):
            vals = [(x+shift)%1 for x in pts]
            v, inv = variances(vals)
            assert v == inv == variances(pts)[0]
            for J in (2,3,9,32):
                w=F(1,J)
                for e in (F(0),w/7,w/2):
                    p=F(sum(dist(a,b)<=e for a in vals for b in vals),len(vals)**2)
                    assert max(0,(1-e/w)*p-2*w)**2 <= 12*v
                    checks+=1
    grids={}
    for d in (1,17,33,49,65):
        energy=sum(16*max(0,1-16*dist(F(i,d),F(0)))-1 for i in range(d))/d
        assert energy==F(15,d*d)
        grids[d]=str(energy)
    print(json.dumps({"quantile_collision_checks":checks,"sharp_grid_energy":grids},indent=2))


if __name__ == "__main__":
    main()
