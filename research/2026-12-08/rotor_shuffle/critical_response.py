"""Compare the quartic rotor energy with the exact linear-spline norm on BBP data."""
from collections import Counter
from fractions import Fraction as F
import json

from shuffle_windows import convergents, bernoulli


def kernel4(x):
    x %= 1
    return (F(1,30)-x*x*(1-x)*(1-x))/6


def compare(masses):
    masses = [(x,w) for x,w in masses.items() if w]
    assert sum(w for _,w in masses) == 0
    direct = sum(v*w*kernel4(x-y) for x,v in masses for y,w in masses)
    points = sorted({F(0), F(1), *(x for x,_ in masses)})
    potential = [sum(w*bernoulli(t-x) for x,w in masses) for t in points]
    integral = sum((y-x)*(u*u+u*v+v*v)/3
                   for x,y,u,v in zip(points,points[1:],potential,potential[1:]))
    assert direct == integral and integral >= 0
    return integral


def main():
    q = 16
    sizes = (3,5,7,11)
    p = convergents(2*max(sizes)+1)
    y = [value*q**k for k,value in enumerate(p)]
    rows = []
    for size in sizes:
        states = [q*(y[k+1]-y[k]) % 1 for k in range(size,2*size)]
        masses = Counter(q*x % 1 for x in states)
        masses.subtract(states)
        value = compare(masses)/size**2
        assert value > 0
        rows.append({"B":size,"floor_trillion_quartic_energy":int(10**12*value)})
    for size in (1,2,3,5,17):
        grid = [F(i,size) for i in range(size)]
        energy = sum(kernel4(x) for x in grid)/size
        assert energy == F(1,180*size**4)
    # Exact synthetic control at fourth-root times; Gamma_0 = -1 and physical angle zero.
    critical = []
    for depth in (2,3,4):
        B = q**(4*depth)
        fourth_root = q**depth*17//16
        k = fourth_root**4
        assert B <= k < 2*B and q**(4*depth) <= B < q**(4*depth+4)
        ordinary = -F(1,fourth_root)
        projected = (q**depth*ordinary) % 1
        assert projected == F(1,17)
        critical.append([depth,str(ordinary),str(projected)])
    print(json.dumps({"source_quartic_pair_spline_checks":rows,"grid_trace_checks":5,
                      "critical_depth_ordinary_fraction_critical_fraction":critical},indent=2))


if __name__ == "__main__":
    main()
