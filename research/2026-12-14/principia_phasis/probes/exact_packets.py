#!/usr/bin/env python3
"""Exact rational calibrations of phase packet and finite Haar bank. No zero data.
Use unnormalized integer sum/difference and track each factor of two explicitly.
"""
from fractions import Fraction as F
from itertools import product
import json
def energy(v): return sum(x*x for x in v)
def main():
    haar=weighted=packets=phase=aliases=0
    for a,b in product([F(i,7) for i in range(-8,9)],repeat=2):
        s,d=a+b,a-b
        assert (s*s+d*d)/2==a*a+b*b
        assert (s+d)/2==a and (s-d)/2==b
        haar+=1
        for q in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
            r=1-q
            assert (q*a+r*b)**2+(q*a-r*b)**2==2*(q*q*a*a+r*r*b*b)
            if q==F(1,2):assert (q*a+r*b)**2+(q*a-r*b)**2==q*a*a+r*b*b
            weighted+=1
    assert 2*F(3,4)**2!=F(3,4)
    for j in range(1,10):
        N=2**j
        a=[F((i*i+3*i+7)%17-8,11) for i in range(N)]
        v=a
        for d in range(j):
            n=2**(j-d)
            out=[]
            for z in range(0,N,n):
                half=n//2
                x,y=v[z:z+half],v[z+half:z+n]
                out += [u+w for u,w in zip(x,y)]+[u-w for u,w in zip(x,y)]
            assert energy(out)==2*energy(v)
            v=out;packets+=1
        assert energy(v)/N==energy(a)
        # Unit distinguishable packet inside a coarse cell, invisible to coarser average.
        fine=[F(0)]*N;fine[0]=1;fine[1]=-1
        assert sum(fine)==0 and energy(fine)==2
        # Exact abstract cyclic Fourier coefficient support of alpha*cos(2pi j/N):
        # coefficient dictionary using character orthogonality, not numerical cos.
        if N>=4:
            alpha=F(1,2);four={1:alpha/2,N-1:alpha/2}
            assert sum(x*x for x in four.values())/N==alpha*alpha/(2*N)
            assert N*(four[1]**2)==N*alpha*alpha/4
            aliases+=1
        # Binary address route (least significant bits).
        for k in range(N):
            bits=[];s=k
            while s:bits.append(s%2);s//=2
            assert sum(b*2**i for i,b in enumerate(bits))==k
            phase+=1
    # weighted layer support and square-tail bound exactly; partial sum telescopes.
    R=F(1,8)
    for J in range(1,25):
        assert sum(2**j*R/(2**j*j*(j+1)) for j in range(1,J+1))==R*(1-F(1,J+1))
        for m in (1,3,7,11):
            rj=R/(2**J*J*(J+1))
            assert R/(2**(J+1)*(J+1)*(J+2))==rj*F(J,2*(J+2))
    # finite factorial comb identity exactly as integer prime products
    from math import factorial
    comb_checks=0
    for x in range(1,81):
        # exp(b(x)): product of n's with divisor summatory exponent via factorial ratios
        A=factorial(x)//(factorial(x//2)**2)
        # exp psi(y) = lcm(1..floor y)
        from math import lcm
        pos=neg=1
        for k in range(1,x+1):
            l=1
            for n in range(1,x//k+1): l=lcm(l,n)
            if k%2:pos*=l
            else:neg*=l
        assert F(pos,neg)==A
        comb_checks+=1
    return dict(status="exact controls passed",haar_blocks=haar,unequal_reference_tests=weighted,
        packet_layers=packets,binary_modes=phase,haar_whitening_hostile_families=aliases,
        exact_factorial_comb_controls=comb_checks,
        scope="Exact finite transforms and synthetic alias bank; not proof of actual source packet energy.")
if __name__=="__main__":print(json.dumps(main(),indent=2))
