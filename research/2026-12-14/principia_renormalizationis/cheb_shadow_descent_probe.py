#!/usr/bin/env python3
"""RN-68--74: exact arithmetic witnesses and rational phase bounds."""
from fractions import Fraction as Q
from collections import Counter

def v2(a):
    a=abs(a)
    assert a
    return (a&-a).bit_length()-1

def step(x):
    if isinstance(x,Q):
        return (3*x+1)/2 if x.numerator%2 else x/2
    return (3*x+1)//2 if x%2 else x//2

def parity(x):
    return x.numerator%2 if isinstance(x,Q) else x%2

def local(u):
    q=Q(1,3) if u%2 else Q(4)
    if u==4:
        return q,None,None
    z=3*u-1 if u%2 else u-4
    r=v2(z)
    k=z//2**r
    return q,r,k

def exact_phase(u,cap=20000):
    x=u; bits=[]; seen=set()
    while x not in (1,2):
        if x in seen or len(bits)>=cap:return None
        seen.add(x)
        bits.append(parity(x));x=step(x)
    z=0
    for b in bits:z=2*z+b
    return (z+Q(2 if x==1 else 1,3))/2**len(bits)

def replay(u,q,r):
    x=u;y=q;s=0
    for _ in range(r):
        e=parity(x)
        assert e==parity(y)
        s+=e
        x=step(x);y=step(y)
    assert parity(x)!=parity(y)
    return x,y,s

def main():
    H=30000
    shifts=0; phases=0; descent=0; parity_counts=Counter()
    for u in range(1,H+1):
        q,r,k=local(u)
        if r is None:
            assert u==4 and exact_phase(u)==Q(1,6)
            continue
        assert r>=1 and k%2
        x,y,s=replay(u,q,r);shifts+=r+1
        if u%2:
            assert s==1+r//2 and x-y==3**(r//2)*k
            assert k>0
        else:
            assert s==(r-1)//2 and x-y==3**s*k
            if r>=2:assert k>0
        phase=exact_phase(u)
        assert phase is not None, (u,"censored phase")
        d=abs(phase-Q(5 if u%2 else 1,6))
        assert Q(1,6*2**r)<=d<=Q(2,3*2**r)
        assert 4*d*u>=Q(2,9)
        if not u%2:assert 4*d*u>=Q(2,3)
        phases+=1
        # Exact power form of contraction x <= 2 + 3u*(sqrt(3)/2)^r.
        if r>=2:
            if x>2:
                assert (x-2)**2*4**r<=9*u*u*3**r
        if r>=7:
            assert x<u
            descent+=1
        parity_counts[(u%2,r)]+=1
    print(f"height {H}: {phases} rational phase brackets and weighted gaps; {shifts} literal prefix/mismatch checks")
    print(f"r>=7 strict local descents: {descent}; exact contraction square bound at r>=2")
    q,r,k=local(107); x,y,s=replay(107,q,r)
    assert (r,x)==(6,137)
    print("sharp suffix-depth cutoff mutation: 107 at r=6 goes to 137, not a descent")
    for r in range(2,81):
        k=next(k for k in range(1,18,2) if (1+pow(2,r,9)*k)%9==0)
        u=(1+2**r*k)//3
        assert u%2 and u%3==0
        q0,r0,k0=local(u)
        assert (r0,k0)==(r,k)
        x,y,s=replay(u,q0,r)
        if r>=7:assert x<u
    print("79 exact positive ternary-root dyadic shadows (r=2..80), no terminal-outcome hypothesis")
    # Arbitrarily long selected root prefixes avoid the deep aperture.
    hostile=0
    for k in range(4,129,2):
        n=2**k-1
        assert n%3==0
        u=n
        for j in range(k-2):
            assert u==3**j*2**(k-j)-1
            assert u%2 and local(u)[1]==2
            u=step(u);hostile+=1
    print(f"Mersenne hostile prefixes: {hostile} exact states, no r>=7 within specified prefixes")
    # Integer-only original-source aperture: test actual finite paths.
    certificates=0
    for n in range(3,3001,6):
        u=n;t=0
        while u!=4 and t<20000:
            q,r,k=local(u)
            if r>=2 and (n-2)**2*4**r>9*u*u*3**r:
                v,y,s=replay(u,q,r)
                assert v<n
                certificates+=1
            u=step(u);t+=1
        assert u==4
    print(f"source-below integer-only contraction certificates (roots <=3000): {certificates}")
    # Reference dyadic aperture counts. Exclude the fixed u=4 via residue
    # congruences rather than an artificial valuation at a zero.
    cells=0
    for b in range(2,13):
        for r in range(1,b+1):
            for e in (0,1):
                count=sum(1 for u in range(e,2**b,2)
                    if ((3*u-1 if e else u-4)%(2**r))==0)
                assert count==2**(b-r)
                cells+=1
    print(f"reference congruence cells: {cells}")
    for n in (27,31):
        u=n;t=0;found=[]
        while u!=4 and t<20000:
            q,r,k=local(u)
            if r>=7:
                x,y,s=replay(u,q,r);found.append((t,u,r,x))
            u=step(u);t+=1
        assert u==4
        assert found==[(46 if n==27 else 43,2308,8,244)]
        assert found[0][-1]>n
        print(f"source {n}: first 4 at t={t}; local descent record {found[0]}, not source-below descent")
    print("PASS: exact matched-depth, phase bracket, weighted gap and shadow descent checks")

if __name__=='__main__':
    main()
