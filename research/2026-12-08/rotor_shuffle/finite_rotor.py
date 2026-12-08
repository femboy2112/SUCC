"""Exact lattice Green functions, signed dyadic hats and selected BBP energy."""
from collections import defaultdict
from fractions import Fraction as F
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "opposed_green_reflection"))
from diagonal_drift import convergents


def b2(x):
    x %= 1
    return F(1,6)-x*(1-x)


def energy(atoms):
    """Centered primitive identity, retaining every signed multiplicity."""
    points = defaultdict(F)
    for x,w in atoms:
        points[x%1] += w
    assert sum(points.values()) == 0
    flux = previous = first = second = F(0)
    for x,w in sorted(points.items()):
        first += (x-previous)*flux
        second += (x-previous)*flux*flux
        flux += w
        previous = x
    return 2*(second-first*first)


def paired_energy(atoms):
    return sum(a*b*b2(x-y) for x,a in atoms for y,b in atoms)


def project(atoms, q):
    projected = defaultdict(F)
    for x,w in atoms:
        left = int(q*x)
        t = q*x-left
        projected[F(left,q)] += (1-t)*w
        projected[F((left+1)%q,q)] += t*w
    return list(projected.items())


def hats(atoms, q):
    signed = defaultdict(F)
    absolute = defaultdict(F)
    for x,w in atoms:
        left = int(q*x)
        t = q*x-left
        signed[left] += 2*min(t,1-t)*w
        absolute[left] += abs(w)
    return sum(v*v for v in signed.values())/(2*q), sum(v*v for v in absolute.values())/(2*q)


def box(value, scale=10**9):
    return [int(value*scale), -((-value*scale)//1)]


def main():
    cycle_sizes = (2,3,4,5,6,9,16,21,37,43,73)
    for q in cycle_sizes:
        green = [b2(F(j,q))-F(1,6*q*q) for j in range(q)]
        assert sum(green) == 0 and green[0] == F(q*q-1,6*q*q)
        for j in range(q):
            assert q*q*(green[j]-(green[(j-1)%q]+green[(j+1)%q])/2) == q*(j==0)-1
        atoms = [(F(1,q),F(1)),(F(0),F(-1))]
        assert paired_energy(atoms)==energy(atoms)==2*(green[0]-green[1])
    for q in (1,2,4,8,16):
        atoms = [(F(1,2*q),F(1)),(F(0),F(-1,2)),(F(1,q)%1,F(-1,2))]
        assert energy(project(atoms,q)) == 0
        assert energy(atoms) == hats(atoms,q)[0] == F(1,2*q)
    orders = (7,17,31,67,131,257)
    ps = convergents(2*max(orders)+1)
    ys = [16**k*p for k,p in enumerate(ps)]
    rows = []
    for size in orders:
        atoms = []
        for k in range(size,2*size):
            innovation = ys[k+1]-16*ys[k]
            projected = 16*(15*ys[k]+innovation)
            if size <= 17:
                atoms.extend([(projected%1,F(1,size)),((projected+10*innovation)%1,F(-1,size))])
            else:
                grid = 2**42
                for x,sign in ((projected,1),(projected+10*innovation,-1)):
                    atoms.append((F(((x%1)*grid)//1,grid),F(sign,size)))
        exact = energy(atoms)
        if size<=17:
            assert exact==paired_energy(atoms)
        estimate = F(0)
        for exponent in range(8):
            q = 2**exponent
            step, upper = hats(atoms,q)
            assert 0<=exact-estimate<=upper
            estimate += step
            assert estimate == energy(project(atoms,2*q))
        # b2 is 1-Lipschitz; the two within-law and two cross terms each cost 2/grid.
        radius = F(0) if size<=17 else F(8,2**42)
        rows.append({"B":size,"billion_J_outward":[box(exact-radius)[0],box(exact+radius)[1]],
                     "billion_q256_grid_energy_of_input":box(estimate)})
    print(json.dumps({"cycle_sizes":cycle_sizes,"source_shells":rows},indent=2))


if __name__ == "__main__":
    main()
