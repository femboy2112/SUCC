"""Exact algebraic controls for Principia Categoriae Originis (stdlib only).

A certificate is validated by actual parity legs on a whole arithmetic chart,
not by comparing finitely many integer iterates. Search is only a discovery
instrument for cells; it is never treated as coverage or termination proof.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
from math import lcm
import json

from observational_succ.bbp_natural_carrier import orbit_prefix


@dataclass(frozen=True)
class Line:
    """Integer-valued affine map on q >= 0; equality is coefficientwise."""
    a: int
    b: int

    def __call__(self, q: int) -> int:
        return self.a * q + self.b

    def parity(self) -> int:
        if self.a % 2:
            raise ValueError("not a single parity on chart")
        return self.b % 2

    def step(self, e: int, *, positive: bool = True) -> Line:
        if e not in (0, 1) or self.parity() != e:
            raise ValueError("illegal parity mark")
        if positive and (self.a < 0 or self.b <= 0):
            raise ValueError("chart not everywhere positive")
        c = 3**e
        return Line(c * self.a // 2, (c * self.b + e) // 2)


def t(n: int) -> int:
    return (3*n+1)//2 if n % 2 else n//2


def chain(start: Line, word: tuple[int, ...]) -> tuple[Line, ...]:
    out = [start]
    for e in word:
        out.append(out[-1].step(e))
    return tuple(out)


def integer_word(n: int, length: int) -> tuple[tuple[int, ...], int]:
    word = []
    for _ in range(length):
        word.append(n % 2)
        n = t(n)
    return tuple(word), n


def independent_affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Closed expansion, not step-composition: (3^s, B, 2^r)."""
    s = sum(word)
    return (3**s, sum(e * 2**j * 3**sum(word[j+1:])
                       for j, e in enumerate(word)), 2**len(word))


def equality_fiber(left: Line, right: Line) -> tuple[str, int | None]:
    """On q>=0. Line chart legality is checked separately."""
    a, b = left.a-right.a, right.b-left.b
    if a == 0:
        return ("all" if b == 0 else "empty", None)
    if b % a or b//a < 0:
        return ("empty", None)
    return ("point", b//a)


def boundary(edges: dict[int, int]) -> dict[int, int]:
    out: Counter[int] = Counter()
    for n, coeff in edges.items():
        if n <= 0:
            raise ValueError("nonpositive edge")
        out[t(n)] += coeff
        out[n] -= coeff
    return {k:v for k,v in out.items() if v}


def meeting_certificate(left: int, right: int,
                        wl: tuple[int, ...], wr: tuple[int, ...]) -> dict[int, int]:
    """Boundary e_right-e_left by forward left path, minus forward right path."""
    counts: Counter[int] = Counter()
    def walk(n: int, w: tuple[int, ...], sign: int) -> int:
        for e in w:
            if n <= 0 or n % 2 != e:
                raise ValueError("illegal executed edge")
            counts[n] += sign
            n = t(n)
        return n
    if walk(left, wl, 1) != walk(right, wr, -1):
        raise ValueError("endpoints do not meet")
    return {k:v for k,v in counts.items() if v}


def discover_cells(max_depth: int) -> list[dict]:
    """Coverage of WHOLE cylinders only, not all sources; exact verified cells."""
    covered: set[int] = set()
    receipt = []
    for depth in range(1, max_depth+1):
        mod = 2**depth
        prev = {a+j*(mod//2) for a in covered for j in (0,1)}
        new = set()
        examples = []
        for r in range(mod):
            if r in prev:
                continue
            # Positive representative of the entire nonnegative q chart.
            m = r or mod
            wl, xl = integer_word(2*m-1, depth+1)
            wr, xr = integer_word(m, depth)
            if sum(wl) != sum(wr) or xl != xr:
                continue
            l = chain(Line(2*mod,2*m-1),wl)[-1]
            v = chain(Line(mod,m),wr)[-1]
            assert l == v
            new.add(r)
            if len(examples) < 3:
                examples.append({"residue":r, "left_word":list(wl),
                                 "right_word":list(wr), "endpoint":[l.a,l.b]})
        covered = prev | new
        receipt.append({"depth":depth, "new":len(new), "covered":len(covered),
                        "modulus":mod, "examples":examples})
    return receipt


def literal_r(j: int) -> Q:
    return Q(4,8*j-7)-Q(2,8*j-4)-Q(1,8*j-3)-Q(1,8*j-2)


def bbp_gauge(count: int) -> dict:
    # Two independent source formulas: literal four-pole vs pinned natural machine.
    D, A = 1, 0
    translated = 0
    distinct = 0
    for j, original in enumerate(orbit_prefix(count+1)):
        if j == 0:
            assert original.rational == 0
            continue
        r = literal_r(j)
        Dnew = lcm(D,r.denominator)
        a = 16 * (Dnew//D)
        b = int(Dnew*r)
        assert Q(b,Dnew) == r
        old_c = -A
        A = a*A+b
        c = -A
        bprime = b+c-a*old_c
        assert bprime == 0
        translated = a*translated+bprime
        assert Q(A,Dnew) == original.rational
        assert Dnew % 2 == 1
        distinct += Q(A,Dnew) != Q(translated,Dnew)
        D = Dnew
    return {"steps":count,"origin":0,"distinct_fixed_readouts":distinct,
            "mutated_final_state":translated,"denominator_odd":D%2==1}


def counts(labels: list[int], size: int) -> tuple[int,...]:
    if any(not 0 <= x < size for x in labels):
        raise ValueError("label outside cylinder")
    c = Counter(labels)
    return tuple(c[j] for j in range(size))


def cyclic_defects(labels: list[int], size: int) -> tuple[int,...]:
    c = counts(labels,size)
    return tuple(c[(j+1)%size]-c[j] for j in range(size))


def match_by_labels(labels: list[int], size: int) -> dict[int,int]:
    """Converse witness ONLY; circular if used to assert uniformity."""
    fibers = [[i for i,x in enumerate(labels) if x == j] for j in range(size)]
    minimum = min(map(len,fibers))
    return {fibers[j][k]:fibers[(j+1)%size][k]
            for k in range(minimum) for j in range(size)}


def verify_transport(labels: list[int], size: int, mapping: dict[int,int]) -> dict:
    N = len(labels)
    if any(not 0 <= u < N or not 0 <= v < N for u,v in mapping.items()):
        raise ValueError("time out of bounds")
    if len(set(mapping.values())) != len(mapping):
        raise ValueError("not injective")
    if any(labels[v] != (labels[u]+1)%size for u,v in mapping.items()):
        raise ValueError("not an odometer lift")
    return {"count":N,"matched":len(mapping),"omitted":N-len(mapping)}


def debruijn(base: int, order: int) -> list[int]:
    """Classical recursive word generator; verify its overlapping words independently."""
    a = [0]*(base*order+1)
    out = []
    def db(t_: int, p: int) -> None:
        if t_ > order:
            if order % p == 0:
                out.extend(a[1:p+1])
        else:
            a[t_] = a[t_-p]
            db(t_+1,p)
            for j in range(a[t_-p]+1,base):
                a[t_] = j
                db(t_+1,t_)
    db(1,1)
    return out


def words_cycle(digits: list[int], base: int, order: int) -> list[int]:
    return [sum(base**i*digits[(n+i)%len(digits)] for i in range(order))
            for n in range(len(digits))]


def receipt() -> dict:
    m3left = (1,0,0,0,1)
    m3right = (1,1,0,0)
    left = chain(Line(32,5),m3left)
    right = chain(Line(16,3),m3right)
    assert left[-1] == right[-1] == Line(9,2)
    # m=2 actual ray, isolated affine intersection inside a genuine legal chart.
    # m=8q+2 -> 2m-1=16q+3 ; four left steps -> 9q+2 vs 8q+2.
    point_left = chain(Line(16,3),(1,1,0,0))[-1]
    point_right = Line(8,2)
    assert equality_fiber(point_left,point_right) == ("point",0)
    cert = meeting_certificate(3,2,(1,1,0,0),())
    assert boundary(cert) == {2:1,3:-1}
    controls = {}
    for label,digits in (("debruijn",debruijn(16,2)),("zero",[0]*256),
                         ("periodic",[i%16 for i in range(256)])):
        w = words_cycle(digits,16,2)
        defects = cyclic_defects(w,256)
        controls[label] = {
            "nonzero_defects":sum(x!=0 for x in defects),
            "transport":verify_transport(w,256,match_by_labels(w,256))}
    return {"whole_chart":{"left":[[x.a,x.b] for x in left],
                           "right":[[x.a,x.b] for x in right]},
            "singleton":{"left":[point_left.a,point_left.b],
                         "right":[point_right.a,point_right.b],
                         "fiber":list(equality_fiber(point_left,point_right)),
                         "boundary":boundary(cert)},
            "whole_cylinder_search":discover_cells(13),
            "BBP_gauge":bbp_gauge(40),"statistical_controls":controls,
            "interpretation":"Finite controls and exact identities; no universal coverage, pi normality or Collatz claim."}


if __name__ == "__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
