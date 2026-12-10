"""Exact Green dispersion in two families of periodic hexadecimal clocks."""

from fractions import Fraction as F
from functools import reduce
import json


def variance(points):
    P = len(points)
    return sum(x*x for x in points)/P - (sum(points)/P)**2


def sorted_energy(points):
    xs = sorted(points)
    P = len(xs)
    mean_abs = 2*sum((2*i-P+1)*x for i,x in enumerate(xs))/P**2
    return F(1, 6) + 2*variance(xs) - mean_abs


def direct_energy(points):
    P = len(points)
    return sum((x-y)**2-abs(x-y)+F(1, 6) for x in points for y in points)/P**2


def prime_family(j):
    modulus = 17**j
    orbit = [1]
    nxt = 16 % modulus
    while nxt != 1:
        assert len(orbit) < modulus
        orbit.append(nxt)
        nxt = 16*nxt % modulus
    q = 17**(j-1)
    assert len(orbit) == 2*q
    assert set(orbit) == {i for i in range(modulus) if i % 17 in (1, 16)}
    points = [F(k, modulus) for k in orbit]
    energy = sorted_energy(points)
    assert energy == F(199, 1734*q*q)
    if j <= 2:
        assert energy == direct_energy(points)
    return {"completed_phase": f"1/{modulus}", "period": len(orbit),
            "energy": str(energy), "limiting_G_over_X": str(F(1, 6)-energy)}


def de_bruijn(L):
    # Hierholzer circuit on 16^(L-1) vertices. Edges are last-digit-labelled.
    vertices = 16**(L-1)
    next_digit = [0]*vertices
    stack = [(0, None)]
    circuit = []
    while stack:
        v, edge = stack[-1]
        if next_digit[v] < 16:
            d = next_digit[v]
            next_digit[v] += 1
            stack.append(((16*v+d) % vertices, d))
        else:
            stack.pop()
            if edge is not None:
                circuit.append(edge)
    return circuit[::-1]


def de_bruijn_family(L):
    word = de_bruijn(L)
    P = 16**L
    assert len(word) == P
    blocks = {tuple(word[(i+j) % P] for j in range(L)) for i in range(P)}
    assert len(blocks) == P
    denom = 16**P-1
    start = reduce(lambda v,d: 16*v+d, word, 0)
    p = start
    points = []
    for _ in range(P):
        points.append(F(p, denom))
        p = (16*p) % denom
    assert p == start
    offsets = []
    for i,x in enumerate(sorted(points)):
        assert P*x//1 == i
        offsets.append(P*x-i)
    assert sorted(offsets) == sorted(points)
    energy = sorted_energy(points)
    assert P**2*energy == F(1, 6)+2*variance(offsets)
    assert F(1, 6*P**2) <= energy <= F(2, 3*P**2)
    if L == 1:
        assert energy == direct_energy(points)
    precision = 10**12
    scaled = P**2*energy*precision
    return {"word_order": L, "period": P, "distinct_verified_words": len(blocks),
            "P_squared_energy_enclosure_1e_minus_12": [scaled//1, -(-scaled//1)]}


if __name__ == "__main__":
    print(json.dumps({"periodic_same_forcing_controls": [prime_family(j) for j in (1,2,3)],
                      "de_bruijn_controls": [de_bruijn_family(L) for L in (1,2)]}, indent=2))
