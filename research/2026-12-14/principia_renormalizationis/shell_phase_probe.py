#!/usr/bin/env python3
"""Exact RN-55--60 probes. Python standard library only."""
from collections import Counter, defaultdict
from fractions import Fraction
from boundary_probe import affine_sum, compile_gaps, remainder, v3, check_lifetime

def step(x):
    return (3*x+1)/2 if x.numerator%2 else x/2

def forward(n, cap=20000):
    x=int(n); gaps=[]; bits=[]; visited=set()
    while x != 1 and len(gaps)<cap:
        if x in visited:
            return None
        visited.add(x)
        v=3*x+1
        k=(v&-v).bit_length()-1
        gaps.append(k)
        bits.extend([1]+[0]*(k-1))
        x=v>>k
    return (gaps,bits) if x==1 else None

def phase(bits,tail=Fraction(2,3)):
    # direct Fraction summation, separate from journal-as-integer decoder
    return sum((Fraction(b,2**(i+1)) for i,b in enumerate(bits)),Fraction())+tail/2**len(bits)

def decode(bits,y=1):
    x=Fraction(y)
    for b in reversed(bits):
        x=(2*x-b)/(3**b)
        assert x.numerator%2==b
    return x

def exact_phase_decode(q,m):
    # q is a phase of a primitive 3*2^m root.
    p=q*3*2**m
    assert p.denominator==1
    d,t=divmod(p.numerator,3)
    bits=[int(x) for x in f"{d:0{m}b}"]
    assert len(bits)==m and t in (1,2)
    return decode(bits,3-t)

def binary_prefix(q,b):
    return (q*2**b)//1

def main():
    H=30000
    marks={}
    groups=defaultdict(list)
    masks=defaultdict(set)
    for n in range(3,H+1,6):
        f=forward(n)
        assert f is not None, (n,"unresolved at chosen cap")
        k,bits=f
        L,A=len(k),len(bits)
        q=phase(bits)
        assert q==Fraction(3*int(''.join(map(str,bits)),2)+2,3*2**A)
        assert q.denominator==3*2**(A-1)
        assert decode(bits)==n
        assert exact_phase_decode(q,A-1)==n
        assert q not in marks
        marks[q]=n
        assert 2**A<=4**L*n
        assert 2**A>3**L*n
        assert 2**(6*A)<=3**(6*L)*n**6*(2*L+1)
        groups[(L,A)].append((n,q))
        B=H.bit_length()
        b=binary_prefix(q,B)
        assert b not in masks[L]
        masks[L].add(b)
        # Reconstruct actual tail for any shorter or longer phase prefix
        x=Fraction(n)
        for i in range(B):
            assert x.numerator%2==((b>>(B-1-i))&1)
            x=step(x)
    collision_groups=sum(len(v)>1 for v in groups.values())
    collision_pairs=sum(len(v)*(len(v)-1)//2 for v in groups.values())
    print(f"positive roots <= {H}: {len(marks)} exact phase decodes; {collision_groups} same-shell/conductor groups; {collision_pairs} alias pairs")
    print(f"first-hit logarithmic winding window: {len(marks)} exact integer-power comparisons")
    print(f"height-prefix discriminator: {H.bit_length()} bits; no same-shell source collisions")
    for n in (21,1365,69,75,261,273):
        k,bits=forward(n)
        q=phase(bits)
        print(f"n={n} L={len(k)} A={len(bits)} k={k} phase={q}")
    assert (len(forward(69)[0]),len(forward(69)[1]))==(3,11)
    assert (len(forward(75)[0]),len(forward(75)[1]))==(3,11)
    assert phase(forward(69)[1])==Fraction(1645,3072)
    assert phase(forward(75)[1])==Fraction(2497,3072)
    # Exact character orthogonality by complete residue-period cancellation,
    # with independent naive count for small rings.
    ring=3072
    a,b=1645,2497
    diff=(a-b)%ring
    from math import gcd
    d=gcd(diff,ring)
    orbit=Counter((h*diff)%ring for h in range(ring))
    assert len(orbit)==ring//d and set(orbit.values())=={d}
    assert diff!=0
    print(f"same-conductor two-mark character cancellation: modulus {ring}, period {ring//d}, multiplicity {d}")
    # Joint RN-54 reconstruction, with exact Z and same compiled x_h.
    # Use first inverse gap 4 rather than 2 to forbid padded terminal loops.
    count=0
    for L in range(1,8):
        for r in range(1,L+1):
            for unit in (-2,-1,1,2,4):
                z=3**L*unit
                h=L-r
                if h:
                    # L>=2; u=1-z=1 mod9 hence k=4 is admissible.
                    u1=(16*(1-z)-1)//3
                    assert u1%3
                    pref=(4,)+compile_gaps(u1,h-1)
                else:
                    pref=()
                S,A=affine_sum(pref)
                y=2**A*(1-S)/3**h
                assert y.denominator==1 and y.numerator%3
                y=int(y)
                bits=forward(y)[1]
                theta_y=phase(bits)
                mod=3**(r+1); period=2*3**r
                residue=3**r*pow(2,-r,3)
                s0=next(s for s in range(1,period+1)
                    if (pow(2,s,mod)*y+1)%mod==residue)
                pole=Fraction(2**r,3**r)-1
                dyadic=1-Fraction(1,2**r)
                for t in (0,1):
                    s=s0+t*period
                    w=pref+(s+1,)+(1,)*(r-1)
                    S0,A0=affine_sum(w)
                    n=2**A0*(1-S0)/3**L
                    assert n.denominator==1 and n.numerator%3==0
                    actual=forward(n.numerator)
                    assert len(actual[0])==L
                    q=phase(actual[1])
                    assert q-dyadic==theta_y/2**(r+s)
                    assert n-pole==Fraction(2**(r+s)*y,3**r)
                    assert (q-dyadic)*(n-pole)==theta_y*y/3**r
                    assert q.denominator==3*2**(len(actual[1])-1)
                    # Verify exact boundary annulus through three future digits.
                    U=2**A0*(1-z-S0)/3**L
                    tail=compile_gaps(remainder(U,3**4),3)
                    check_lifetime(1,z,w+tail)
                    # Pole itself: finitely many odd steps, then zero.
                    x=pole
                    for _ in range(r):
                        assert x.numerator%2
                        x=step(x)
                    assert x==0
                    count+=1
    print(f"fixed-boundary reciprocal phase/height and binary pole: {count} joint cases")
    # Direct finite capture bound, with all small source pairs having terminal phase.
    small=[(n,phase(forward(n)[1]),len(forward(n)[1])-1) for n in range(3,300,6)]
    comparisons=0
    for n,q,m in small:
        ell=max(m,9)
        for n2,q2,_ in small:
            if n!=n2:
                assert abs(q-q2)>=Fraction(1,3*2**ell)
            comparisons+=1
    print(f"finite phase capture margin: {comparisons} ordered source comparisons")
    print("PASS: exact source-marked phase/shell tests; no universal source coverage")

if __name__=='__main__':
    main()
