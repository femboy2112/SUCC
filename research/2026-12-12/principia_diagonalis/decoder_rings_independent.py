"""Independent exact matrix and modular replay for the cyclotomic decoder.
Uses direct linear systems, not the closed numerator formula to solve them.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from collections import Counter


def primitive(w):
    return not any(len(w) % j == 0 and w == w[:j] * (len(w)//j)
                   for j in range(1, len(w)))


def matrix(w, h):
    p = len(w)
    A = [[0]*p for _ in w]
    for i,e in enumerate(w):
        A[i][i] -= h**e
        A[i][(i+1)%p] += 2
    return A


def solve(A, rhs):
    # Exact Gauss-Jordan; returns determinant as well as rational solution.
    p = len(A)
    M = [[F(x) for x in row]+[F(y)] for row,y in zip(A,rhs)]
    det = F(1)
    for i in range(p):
        j = next(j for j in range(i,p) if M[j][i])
        if j != i:
            M[i], M[j] = M[j], M[i]; det = -det
        a = M[i][i]; det *= a
        M[i] = [x/a for x in M[i]]
        for k in range(p):
            if k != i:
                a = M[k][i]
                M[k] = [x-a*y for x,y in zip(M[k],M[i])]
    return det, [row[-1] for row in M]


def T(x,h=3):
    return (h*x+1)/2 if x.numerator%2 else x/2


def Bword(w,h):
    return sum(e*2**i*h**sum(w[i+1:]) for i,e in enumerate(w))

matrix_checks = coordinate_checks = modular_checks = scanned_seeds = 0
cycle_counts = []
for p in range(1,11):
    counts = Counter()
    for w in product((0,1),repeat=p):
        if not primitive(w):continue
        # One matrix solve for each cyclic orbit; count all of its marked states.
        if w != min(w[i:]+w[:i] for i in range(p)):continue
        s=sum(w)
        for h in (1,3,5,7):
            A=matrix(w,h)
            det, xs=solve(A,w)
            D=2**p-h**s; B=Bword(w,h)
            assert det == (-1)**(p-1)*D
            assert xs[0] == F(B,D)
            q=xs[0].denominator
            assert q == abs(D)//gcd(D,B)
            for j,x in enumerate(xs):
                assert x.denominator==q and x.numerator%2==w[j]
                assert T(x,h)==xs[(j+1)%p]
                coordinate_checks+=1
            matrix_checks+=1
            if h==3:
                counts['states']+=p
                counts['integer']+=p*(q==1)
                counts['positive']+=sum(x>0 for x in xs)
                counts['negative']+=sum(x<0 for x in xs)
                if p<=8:
                    # Brute force modular seeds and propagate the marked maps.
                    for L in (3,5,7,9,11,25,49,121):
                        half=pow(2,-1,L)
                        observed=0
                        for seed in range(L):
                            x=seed
                            for e in w:x=((3 if e else 1)*x+e)*half%L
                            observed+=x==seed
                            scanned_seeds+=1
                        g=gcd(D,L)
                        assert observed==(g if B%g==0 else 0)
                        modular_checks+=1
    cycle_counts.append(dict(p=p,**counts))

# Direct denominator invariant on nonperiodic candidates, retaining actual sign.
charge_checks=0
for q in range(1,128,2):
    for a in range(-73,74):
        x=F(a,q); y=T(x)
        b,c=x.denominator,y.denominator
        expected=b//3 if x.numerator%2 and b%3==0 else b
        assert c==expected
        charge_checks+=1

print(dict(matrix_checks=matrix_checks,coordinate_checks=coordinate_checks,
           modular_checks=modular_checks,scanned_seeds=scanned_seeds,
           charge_checks=charge_checks,cycle_counts=cycle_counts))
