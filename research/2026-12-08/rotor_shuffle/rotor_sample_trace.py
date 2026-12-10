"""Exact checks of the finite circle Green trace and authenticated shuffle supports."""
import json
import sys
from collections import Counter
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path

# An optional checkout root permits running the script before integration.
if len(sys.argv) > 1:
    parent = Path(sys.argv[1]) / 'research/2026-12-08/opposed_green_reflection'
else:
    parent = Path(__file__).resolve().parent.parent / 'opposed_green_reflection'
sys.path.insert(0, str(parent))
from diagonal_drift import convergents


def kernel(x):
    x %= 1
    return x*x - x + F(1, 6)


def form(u, matrix, v):
    return sum(a*b*entry for a, row in zip(u, matrix) for b, entry in zip(v, row))


def inverse_and_det(matrix):
    n = len(matrix)
    rows = [row[:] + [F(i == j) for j in range(n)] for i,row in enumerate(matrix)]
    determinant = F(1)
    for i in range(n):
        pivot = rows[i][i]
        assert pivot > 0
        determinant *= pivot
        rows[i] = [value/pivot for value in rows[i]]
        for j in range(n):
            if i != j:
                scale = rows[j][i]
                rows[j] = [a-scale*b for a,b in zip(rows[j],rows[i])]
    return [row[n:] for row in rows], determinant


def geometry(points):
    edges = [y-x for x,y in zip(points,points[1:]+[1+points[0]])]
    t = sum(g**3 for g in edges)/6
    residual = sum(g*g for g in edges)/3 - sum(g**5 for g in edges)/(30*t)
    voronoi = [(a+b)/2 for a,b in zip(edges[-1:]+edges[:-1],edges)]
    return edges,t,residual,voronoi


def fixture(points):
    gram = [[kernel(x-y) for y in points] for x in points]
    inv, determinant = inverse_and_det(gram)
    gaps,t,residual,weights = geometry(points)
    assert all(sum(a*b for a,b in zip(row,weights)) == t for row in gram)
    assert determinant == 2**(len(points)-1)*prod(gaps)*t
    sum_integrals = F(0)
    for x,g in zip(points,gaps):
        # The residual's diagonal is quartic on each open gap; Boole is exact.
        grid = [x+g*F(j,4) for j in range(5)]
        for node, quadrature in zip(grid, (7,32,12,32,7)):
            vals = [kernel(node-y) for y in points]
            conditional = kernel(0) - form(vals,inv,vals)
            u, v = node-x, x+g-node
            predicted = 2*u*v/g - u*u*v*v/t
            assert conditional == predicted
            sum_integrals += conditional*g*quadrature/90
        split = x+g/3
        new_points = sorted(points+[(split%1)])
        new_edges,new_t,_,_ = geometry(new_points)
        assert t-new_t == (g/3)*(2*g/3)*g/2
        ratio = 2**len(points)*prod(new_edges)*new_t/determinant
        assert ratio == 2*(g/3)*(2*g/3)/g - ((g/3)*(2*g/3))**2/t
    assert sum_integrals == residual
    return len(points)


def source_rows():
    sizes = (2,3,5,8,12)
    approximants = convergents(2*max(sizes))
    y = [16**k*p for k,p in enumerate(approximants)]
    impulse = [b-16*a for a,b in zip(y,y[1:])]
    rows = []
    for b in sizes:
        plain, shifted = Counter(), Counter()
        for k in range(b,2*b):
            x = 15*y[k]+impulse[k]
            plain[(16*x)%1] += 1
            shifted[(16*x+10*impulse[k])%1] += 1
        points = sorted(plain.keys() | shifted.keys())
        gaps,t,miss,v = geometry(points)
        matrix = [[kernel(x-y) for y in points] for x in points]
        weights = [F(plain[p],b) for p in points]
        signed = [F(plain[p]-shifted[p],b) for p in points]
        correction = [a-d for a,d in zip(weights,v)]
        assert form(weights,matrix,weights) == t+form(correction,matrix,correction)
        signed_energy = form(signed,matrix,signed)
        # Cumulative charge is the negative half-derivative of the Green potential,
        # up to its periodic integration constant. This uses only sorted masses.
        slope, partial = F(0), []
        for mass in signed:
            slope += mass
            partial.append(slope)
        center = sum(a*g for a,g in zip(partial,gaps))
        assert signed_energy == 2*sum(g*(a-center)**2 for a,g in zip(partial,gaps))
        assert (F(2,15)*sum(g*g for g in gaps) <= miss <= sum(g*g for g in gaps)/3)
        rows.append({"B": b, "distinct_joint_points":len(points),
                     "floor_billion_unresolved_trace":int(10**9*miss),
                     "floor_billion_minimum_energy":int(10**9*t),
                     "floor_billion_signed_shuffle":int(10**9*signed_energy)})
    return rows


def main():
    cases = [[F(0)], [F(2,13),F(5,13)], [F(j,7) for j in range(7)],
             [F(1,17),F(2,17),F(4,17),F(13,17)], [F(j,19) for j in (1,5,9,11,18)]]
    checked = sum(fixture(points) for points in cases)
    for q in (3,4,6,8,9,10):
        survivors = {n for n in range(1,151) if gcd(n,q)==1}
        one_twist = {abs(q*n+1) for n in range(-151,151) if abs(q*n+1)<=150}
        assert (survivors == one_twist) == (q in (3,4,6))
    for n in (2,3,8,17):
        points = [F(k,n) for k in range(n)]
        g,t,miss,_ = geometry(points)
        assert miss == F(1,3*n)-F(1,5*n*n)
        z = [F(i==0,2)-F(1,2*n) for i in range(n)]
        a = [[kernel(x-y) for y in points] for x in points]
        assert form(z,a,z) == F(n*n-1,24*n*n)
    # For N=1 the raw Dirichlet trace would be 1/3, larger than the total.
    assert geometry([F(0)])[2] == F(2,15)
    print(json.dumps({"fixed_supports":len(cases),"boole_subintervals":checked,
                      "quartic_diagonals_checked":5*checked,"tested_unit_class_moduli":6,
                      "hostile_dense_grid_sizes":4,"source_shells":source_rows()},indent=2))


if __name__ == "__main__":
    main()
