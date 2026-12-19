#!/usr/bin/env python3
"""Exact finite-field source-count and Toeplitz rigidity instruments.

No numerical root computation, Riemann zero positions, external libraries or
floating point. Curves are y^2=f(x) with odd degree and squarefree f, p odd.
"""
from fractions import Fraction as Q
from itertools import product
import json


def remainder(a, b, p):
    """Polynomial coefficients in ascending order; b monic."""
    a = [x % p for x in a]
    while a and a[-1] == 0:
        a.pop()
    while len(a) >= len(b):
        c, shift = a[-1], len(a) - len(b)
        for i, v in enumerate(b):
            a[i + shift] = (a[i + shift] - c * v) % p
        while a and a[-1] == 0:
            a.pop()
    return a


def gcd(a, b, p):
    a, b = [x % p for x in a], [x % p for x in b]
    while b and b[-1] == 0:
        b.pop()
    while b:
        z = pow(b[-1], -1, p)
        b = [(z*x) % p for x in b]
        a, b = b, remainder(a, b, p)
    while a and a[-1] == 0:
        a.pop()
    return a


def irreducible(p, r):
    if r == 1:
        return [0, 1]
    divisors = [
        list(a) + [1] for d in range(1, r//2+1)
        for a in product(range(p), repeat=d)
    ]
    for a in product(range(p), repeat=r):
        if a[0] == 0:
            continue
        f = list(a) + [1]
        if all(remainder(f, g, p) for g in divisors):
            return f
    raise AssertionError("no irreducible")


def point_count(p, r, f):
    # Independent source count in extension field; no trace recurrence used.
    assert p % 2 == 1 and (len(f)-1) % 2 == 1
    assert len(gcd(f, [i*f[i] for i in range(1, len(f))], p)) == 1
    mod = irreducible(p, r)
    elts = list(product(range(p), repeat=r))
    zero = (0,)*r
    def const(c):
        return (c % p,) + (0,)*(r-1)
    def add(a, b):
        return tuple((x+y) % p for x,y in zip(a,b))
    def mul(a, b):
        u = [0]*(2*r-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                u[i+j] = (u[i+j]+x*y) % p
        v = remainder(u, mod, p)
        return tuple(v + [0]*(r-len(v)))
    squares = {}
    for y in elts:
        u = mul(y,y)
        squares[u] = squares.get(u,0)+1
    n = 1  # one point at infinity for a squarefree odd-degree model
    for x in elts:
        y = zero
        for c in reversed(f):
            y = add(mul(y,x),const(c))
        n += squares.get(y,0)
    return n, mod


def newton_char_from_half(q, g, counts):
    """Monic char poly in descending order; recover from g source counts."""
    s = [0] + [q**r+1-counts[r-1] for r in range(1,g+1)]
    c = [1]
    for k in range(1,g+1):
        n = -sum(c[j]*s[k-j] for j in range(k))
        assert n % k == 0
        c.append(n//k)
    return c + [q**(g-j)*c[j] for j in range(g-1,-1,-1)]


def trace_powers(c, n):
    """Independent Newton recurrence from a given monic polynomial."""
    d = len(c)-1
    s = [d]
    for k in range(1,n+1):
        if k <= d:
            s.append(-sum(c[j]*s[k-j] for j in range(1,k))-k*c[k])
        else:
            s.append(-sum(c[j]*s[k-j] for j in range(1,d+1)))
    return s


def gram(q, s, n):
    """Integer version of the normalized bilateral Toeplitz Gram."""
    return [[q**min(i,j)*s[abs(i-j)] for j in range(n)] for i in range(n)]


def inertia(a):
    """Exact symmetric congruence elimination (positive,negative,zero)."""
    a = [list(map(Q,row)) for row in a]
    pos = neg = nul = 0
    while a:
        n = len(a)
        pivot = next((i for i in range(n) if a[i][i]), None)
        if pivot is not None:
            order = [pivot] + [i for i in range(n) if i != pivot]
            a = [[a[i][j] for j in order] for i in order]
            b = a[0][0]
            pos += b > 0
            neg += b < 0
            a = [[a[i][j]-a[i][0]*a[0][j]/b for j in range(1,n)]
                 for i in range(1,n)]
        else:
            pair = next(((i,j) for i in range(n) for j in range(i+1,n)
                         if a[i][j]),None)
            if pair is None:
                nul += n
                break
            i,j = pair
            order = [i,j] + [k for k in range(n) if k not in pair]
            a = [[a[i][j] for j in order] for i in order]
            b = a[0][1]
            pos += 1
            neg += 1
            a = [[a[i][j]-(a[i][0]*a[1][j]+a[i][1]*a[0][j])/b
                  for j in range(2,n)] for i in range(2,n)]
    return [pos,neg,nul]


def solve(a,b):
    """Exact linear solve on a nonsingular Gram, no spectral input."""
    m = [list(map(Q,row))+[Q(v)] for row,v in zip(a,b)]
    n=len(m)
    for j in range(n):
        k=next(k for k in range(j,n) if m[k][j])
        m[j],m[k]=m[k],m[j]
        t=m[j][j]
        m[j]=[x/t for x in m[j]]
        for k in range(n):
            if k!=j:
                t=m[k][j]
                m[k]=[x-t*y for x,y in zip(m[k],m[j])]
    return [row[-1] for row in m]


def graph_shift(q,s,d):
    """Use only raw Gram contacts to recover unnormalized graph evolution A."""
    b = gram(q,s,d)
    v = [q**i*s[d-i] for i in range(d)]
    c = solve(b,v)
    a = [[Q(j+1==i) for j in range(d-1)]+[c[i]] for i in range(d)]
    for i in range(d):
        for j in range(d):
            assert sum(a[k][i]*b[k][l]*a[l][j]
                       for k in range(d) for l in range(d)) == q*b[i][j]
    return [[str(x) for x in row] for row in a]


def multiply(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            c[i+j] += v*w
    return c


def curve_probe(p,f,rmax):
    g = (len(f)-2)//2
    records = [point_count(p,r,f) for r in range(1,rmax+1)]
    counts = [x[0] for x in records]
    c = newton_char_from_half(p,g,counts)
    s = [2*g] + [p**r+1-counts[r-1] for r in range(1,rmax+1)]
    assert s == trace_powers(c,rmax), (p,f,s,c)
    b = gram(p,s,2*g)
    sig = inertia(b)
    assert sig[1] == 0, (p,f,b,sig)
    # rmax may be <d; the missing contact is from the independently
    # reconstructed reciprocal polynomial, and is not an observed count.
    d=sig[0]
    sr=trace_powers(c,max(rmax,d))
    shift=graph_shift(p,sr,d)
    return dict(p=p,f=f,g=g,counts=counts,extension_moduli=[x[1] for x in records],
                char=c,gram=b,inertia=sig,graph_shift=shift,holdout_r=list(range(g+1,rmax+1)))


def primitive_counts(n):
    a = [0]
    for r in range(1,len(n)):
        s = n[r]-sum(d*a[d] for d in range(1,r) if r%d==0)
        assert s % r == 0
        a.append(s//r)
    return a


def run():
    # Source calibration and previously unused genus-two examples.
    curves = [curve_probe(5,[0,-1,0,1],4),
              curve_probe(5,[1,0,1,0,0,1],4),
              curve_probe(7,[1,0,1,0,0,1],4)]
    assert curves[0]["counts"] == [8,32,104,640]
    assert curves[0]["char"] == [1,2,5]
    # Synthetic reciprocal direct sum: same dimension, q, first trace as fake.
    q=5
    matched = multiply([1,-1,q],[1,-1,q])
    fake = multiply([1,-5,q],[1,3,q])
    ts,fs = trace_powers(matched,8),trace_powers(fake,8)
    assert ts[1] == fs[1] == 2
    assert inertia(gram(q,ts,4)) == [2,0,2]
    repeated_shift=graph_shift(q,ts,2)
    assert inertia(gram(q,fs,4)) == [3,1,0]
    # Genuine periodic-orbit data, but deliberately not a geometric curve:
    # full 16-shift minus two disjoint full subshifts (sizes 2,8), plus a fixed point.
    q=16
    n = [0]+[1+q**r-2**r-8**r for r in range(1,21)]
    a = primitive_counts(n)
    assert all(x>=0 for x in a)
    s = [2]+[2**r+8**r for r in range(1,21)]
    assert s == trace_powers([1,-10,16],20)
    b=gram(q,s,2)
    wrong=gram(q*q,s,2)
    assert inertia(b)==[1,1,0]
    # Excess damping plus artificial conjugate symmetry hides the bad pair.
    assert inertia(gram(q*q,s,20))==[20,0,0]
    # Independent algebraic inertia stress: all reciprocal pairs for q=16,
    # including diagonally repeated/same pair and off-axis pair combinations.
    stress=0
    for a0,a1 in product(range(-12,13),repeat=2):
        c=multiply([1,-a0,16],[1,-a1,16])
        s0=trace_powers(c,3)
        got=inertia(gram(16,s0,4))
        # Quadratic pairs real/off-circle iff |a|>8; equality repeated fixed root.
        distinct = set((a0,a1))
        off=sum(abs(a)>8 for a in distinct)
        on=sum(1 if abs(a)==8 else 2 for a in distinct if abs(a)<=8)
        exp=[on+off,off,4-on-2*off]
        assert got==exp,(a0,a1,got,exp)
        stress+=1
    # Complex (not merely real) off-circle quartet over q=25;
    # (1±2i) paired with (5±10i), repeated-root variant checks nullity.
    quartet = multiply([1,-2,5],[1,-10,125])
    quartet_inertia = inertia(gram(25,trace_powers(quartet,3),4))
    repeated = multiply(quartet,quartet)
    repeat_inertia = inertia(gram(25,trace_powers(repeated,7),8))
    assert quartet_inertia == [2,2,0]
    assert repeat_inertia == [2,2,4]
    return dict(complex_quartet=dict(char=quartet,inertia=quartet_inertia,
                     repeated_inertia=repeat_inertia),
        curves=curves, matched=dict(char=matched,trace=ts,inertia=[2,0,2],graph_shift=repeated_shift),
        fake=dict(char=fake,trace=fs,inertia=[3,1,0]),
        shift_countermodel=dict(q=q,point_counts=n[1:],primitive_counts=a[1:],
            gram=b,inertia=[1,1,0],wrong_half_density_gram=wrong,
            wrong_half_density_inertia_20=[20,0,0]),
        reciprocal_polynomial_stress=stress, RH_PROVED=False)


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
