"""Independent exact phase-reference and weighted echo calibration.
Uses Fraction pairs for Gaussian rational amplitudes. No physical state
preparation or asymptotic normality is inferred from the finite checks.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json

Z = (F(0), F(0))
roots = ((F(1), F(0)), (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1)))

def add(x, y):
    return (x[0]+y[0], x[1]+y[1])

def scale(x, a):
    return (a*x[0], a*x[1])

def sub(x, y):
    return add(x, scale(y, -1))

def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])

def conj(x):
    return (x[0], -x[1])

def norm2(x):
    return x[0]**2+x[1]**2

def csum(seq):
    out = Z
    for x in seq:
        out = add(out, x)
    return out

def mean(seq):
    return scale(csum(seq), F(1, len(seq)))

counts = dict(weighted_variance=0, endpoint_shift=0, weighted_lag_shift=0,
              exact_radix_frequency=0, phase_only_fibers=0,
              phase_reference=0, boundary_modes=0, source_steps=0)
for B, m in ((2,2), (3,2), (3,3), (4,3)):
    for a in (3,4):
        p = [F(B, B+i)**a/B for i in range(B)]
        for z in product(roots, repeat=B+m-1):
            Fbar = [mean(z[i:i+m]) for i in range(B)]
            W = mean(z[:B])
            assert norm2(sub(W, mean(Fbar))) <= F(m-1,B)**2
            counts['endpoint_shift'] += 1
            energy = sum(p[i]*norm2(Fbar[i]) for i in range(B))
            assert norm2(mean(Fbar)) <= 2**a * energy
            # Expand signed lags, not independent phases.
            lag_sum = F(0)
            for d in range(1,m):
                base = csum(scale(mul(z[i+d],conj(z[i])),p[i]) for i in range(B))
                for r in range(m-d):
                    shifted = csum(scale(mul(z[i+r+d],conj(z[i+r])),p[i]) for i in range(B))
                    assert norm2(sub(shifted,base)) <= F(2*r,B)**2
                    lag_sum += shifted[0]
                    counts['weighted_lag_shift'] += 1
            assert energy == sum(p)/m + 2*lag_sum/m**2
            counts['weighted_variance'] += 1
# Exact exponent transport on complete (rational) radix orbits.
for q in (7,17,31,65,127):
    for x in range(q):
        for h in (1,7):
            for r in range(4):
                for d in range(1,4):
                    assert (h*(pow(16,r+d,q)-pow(16,r,q))*x -
                            h*(16**d-1)*pow(16,r,q)*x) % q == 0
                    counts['exact_radix_frequency'] += 1
# Pinched phase-only density blocks retain relative phases, but not component gauges.
# Full qubit X,Y readout is a different allowed instrument.
for labels in ((0,0,1,1),(0,1,2,3),(0,0,0,0),(0,0,0,1)):
    B = len(labels)
    for z in product(roots, repeat=B):
        for gs in product(roots, repeat=max(labels)+1):
            w = tuple(mul(z[i],gs[labels[i]]) for i in range(B))
            for i in range(B):
                for j in range(B):
                    if labels[i]==labels[j]:
                        assert mul(z[i],conj(z[j])) == mul(w[i],conj(w[j]))
            counts['phase_only_fibers'] += 1
        # qubit reduced density is [[1,conj(W)],[W,1]]/2.
        # Tr(rho X)=Re W, Tr(rho Y)=Im W with standard Pauli sign.
        W = mean(z)
        rho01, rho10 = scale(conj(W), F(1,2)), scale(W,F(1,2))
        X = add(rho01,rho10)
        Y = add(mul(rho01,roots[1]),mul(rho10,roots[3]))
        assert X == (W[0], F(0)) and Y == (W[1], F(0))
        counts['phase_reference'] += 1
# Compare exact finite mode evaluation against a different construction
# of the negative-binomial tail (truncated binomial polynomial).
for B in (2,5,11):
    for a in (3,4,5):
        for r in range(1,10):
            cap = F(sum(comb(a+r-1,j) for j in range(a)),2**(a+r-1))
            for i in range(B):
                x = F(i,B+i)
                rem = sum(F(comb(a+r-1,j))*(1-x)**j*x**(a+r-1-j) for j in range(a))
                main = (1-x)**a*sum(comb(a+l-1,a-1)*x**l for l in range(r))
                assert main+rem==1 and 0<=rem<=cap
                counts['boundary_modes']+=1
# Reduced Fraction source oracle: rational formula, original four signed lanes.
R=F(0)
for n in range(1,258):
    g=F(60,8*n-7)-F(30,8*n-4)-F(15,8*n-3)-F(15,8*n-2)
    assert g==F(15*(120*n*n-89*n+16),(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
    R=16*R+g
    assert R.denominator%2==1
    counts['source_steps']+=1
print(json.dumps(dict(counts=counts, notes='Exact Fraction and integer tests. Distinct implementation; no independent referee or universal cancellation claim.'),indent=2))
