#!/usr/bin/env python3
"""Exact checks for RN-46--54 (stdlib; no probabilistic claims)."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import inf

GAPS = range(2, 8)

def v3(n):
    if isinstance(n, Fraction):
        return v3(n.numerator) - v3(n.denominator)
    if n == 0:
        return inf
    n = abs(n)
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

def remainder(q, m):
    q = Fraction(q)
    return q.numerator * pow(q.denominator, -1, m) % m

def compile_gaps(u, depth, endpoint=None, root_at=None, prefer_root=True):
    """Use u mod 3**(depth+1), keep residual unit at each step."""
    modulus = 3 ** (depth + 1)
    u %= modulus
    assert u % 3 != 0
    x = Fraction(endpoint) if endpoint is not None else None
    word = []
    for j in range(1, depth+1):
        choices = [k for k in GAPS if ((1 << k)*u-1) % 9 in (3, 6)]
        assert len(choices) == 2
        if j == root_at:
            def is_root(k):
                a = ((1 << k)*x-1)/3
                return a.denominator == 1 and a.numerator % 3 == 0
            assert sum(map(is_root, choices)) == 1
            k = next(k for k in choices if is_root(k) == prefer_root)
        else:
            k = choices[0]
        if x is not None:
            x = ((1 << k)*x-1)/3
        word.append(k)
        modulus //= 3
        u = (((1 << k)*u-1)//3) % modulus
        assert u % 3 != 0
    return tuple(word)

def affine_sum(word):
    a = 0
    s = Fraction()
    for i,k in enumerate(word):
        a += k
        s += Fraction(3**i, 2**a)
    return s, a

def literal_replay(x, k):
    """Independent shortened-map replay on odd-denominator rationals."""
    assert x.numerator % 2 and x.denominator % 2
    x = (3*x+1)/2
    for _ in range(k-1):
        assert x.numerator % 2 == 0 and x.denominator % 2
        x /= 2
    assert x.numerator % 2
    return x

def check_lifetime(y, z, word):
    x = Fraction(y)
    s = Fraction()
    a = 0
    L = v3(z)
    for j,k in enumerate(word, 1):
        x0 = x
        x = ((1 << k)*x-1)/3
        assert literal_replay(x,k) == x0
        a += k
        s += Fraction(3**(j-1), 2**a)
        assert x == 2**a * (y-s) / 3**j
        assert v3(y-s-z) == j
        assert (x.denominator == 1) == (j <= L)
        if j < L:
            assert v3(x) == 0
        if j > L:
            assert v3(x) == L-j
        assert x > 0 if y > 0 else x < 0
    return x

def main():
    # Exhaustive word->residue histogram via a separate direct modular sum.
    for m in range(1, 7):
        mod = 3**m
        counts = Counter()
        for w in product(GAPS, repeat=m):
            a = 0
            s = 0
            for i,k in enumerate(w):
                a += k
                s += 3**i * pow(2, -a, mod)
            counts[s % mod] += 1
        assert set(counts) == {u for u in range(mod) if u%3}
        assert set(counts.values()) == {3*2**(m-1)}
        print(f"histogram m={m}: words={6**m} residues={len(counts)} multiplicity={next(iter(counts.values()))}")
    # Full unit compiler: use all classes at depth+1, verify exact annulus with Fraction.
    depth = 7
    mod = 3**(depth+1)
    n = 0
    for u in range(1, mod):
        if u % 3 == 0:
            continue
        w = compile_gaps(u, depth)
        S,a = affine_sum(w)
        assert v3(Fraction(u)-S) == depth
        for y in (3, -3):
            check_lifetime(y, y-u, w)
        n += 1
    print(f"full unit compiler depth={depth}: {n} terminal annuli; {2*n*depth} signed literal replays")
    # Both last-integral orientations at every tested positive unit and shell.
    cases = 0
    for y in (1, 5, 7, 11, 19, 31, 97):
        for L in range(1, 7):
            for t in (-5, -2, -1, 1, 2, 4, 7):
                z = 3**L*t
                for root in (False, True):
                    w = compile_gaps(y-z, 8, y, L, root)
                    check_lifetime(y,z,w)
                    S,a = affine_sum(w[:L])
                    x = 2**a*(y-S)/3**L
                    assert x.denominator == 1
                    assert (x.numerator%3 == 0) == root
                    cases += 1
        for y0 in (y,-y):
            w = compile_gaps(y0, 10)
            check_lifetime(y0,0,w)
    print(f"finite lifetime/orientation: {cases} cases; zero-boundary: 14 signed cases")
    # Whole-block inverse: accelerated gaps (s+1,1,...,1).
    blocks = 0
    for y in (1,3,5,-3,31):
        for r in range(1,9):
            for s in range(1,9):
                w = (s+1,)+(1,)*(r-1)
                S,a = affine_sum(w)
                x = Fraction(2**a)*(y-S)/3**r
                assert x == Fraction(2**r*(2**s*y+1),3**r)-1
                for k in reversed(w):
                    x = literal_replay(x,k)
                assert x == y
                blocks += 1
    print(f"whole-block equivalence: {blocks} cases")
    # Independently prescribe full last block (r,s) at fixed ternary boundary.
    joint = 0
    for y in (1, 5, 11, 31):
        for L in range(1, 7):
            for r in range(1, L+1):
                for t in (-2, 1, 2):
                    z = 3**L*t
                    h = L-r
                    pref = compile_gaps(y-z,h)
                    S,A = affine_sum(pref)
                    x = 2**A*(y-S)/3**h
                    assert x.denominator == 1 and x.numerator%3
                    mod = 3**(r+1)
                    period = 2*3**r
                    s0 = next(s for s in range(1,period+1)
                              if (pow(2,s,mod)*x.numerator+1)%mod == 3**r*pow(2,-r,3))
                    for s in (s0,s0+period):
                        word = pref+(s+1,)+(1,)*(r-1)
                        S,A = affine_sum(word)
                        n = 2**A*(y-S)/3**L
                        assert n.denominator == 1 and n.numerator%3 == 0
                        assert (n+1).numerator%(2**(r+1)) == 2**r
                        u = 2**A*(y-z-S)/3**L
                        assert v3(u)==0 and u.denominator%3 != 0
                        tail = compile_gaps(remainder(u,3**4),3)
                        check_lifetime(y,z,word+tail)
                        pole = Fraction(2**r,3**r)-1
                        delta = n-pole
                        assert delta.numerator%(2**(r+s+1)) == 2**(r+s)
                        joint += 1
    print(f"joint boundary/block grade and binary pole: {joint} cases")
    # Mutation: setting q=0 mod 3 rather than q=2**(-r) mod 3.
    # This was caught by the first joint-grade test run.
    for r in range(1,7):
        for y in (1,5,11,31):
            m=3**(r+1)
            s=next(s for s in range(1,2*3**r+1) if (pow(2,s,m)*y+1)%m==0)
            n=2**r*((2**s*y+1)//3**r)-1
            assert n%3==2
    print("root-orientation mutation rejected: 24 q-divisible-by-3 controls")
    # Mutation: ignoring orientation or marks fails; explicit boundary-alias witnesses.
    x1,x2 = (2**6-1)//3,(2**12-1)//3
    assert (x1,x2)==(21,1365)
    assert literal_replay(Fraction(x1),6)==literal_replay(Fraction(x2),12)==1
    for z in (3,-3,6,12,15,24):
        for k in (6,12):
            S,a=affine_sum((k,))
            residual = 2**a*(1-z-S)/3
            assert v3(residual)==0
    assert v3(Fraction(1)-Fraction(1,4)) == 1
    print("alias controls: 21 and 1365 reach 1; identical valuation-one shell; k=2 has a unit source")
    # Failed expectation that ternary boundary zero means bounded real height:
    # start at 5, choose legal gaps >=2, every inverse integer increases.
    w = compile_gaps(5, 16)
    x = check_lifetime(5,0,w)
    assert x > 5
    print(f"zero-boundary real growth witness: endpoint 5, depth 16, ancestor {x}")
    print("PASS: exact finite checks (not global source coverage)")

if __name__ == "__main__":
    main()
