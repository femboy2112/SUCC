#!/usr/bin/env python3
"""Exact clocks, CRT finite parts, and selected ternary conditional Green probes."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, ceil
from collections import Counter, defaultdict
import json

b=16

def K(x):
    x=x%1
    return x*x-x+F(1,6)

def twirl(f,x,m):
    return sum(f(x+F(j,m)) for j in range(m))/m

def joint(x):
    return K(x)-K(2*x)/4-K(3*x)/9+K(6*x)/36

def v(n,p):
    assert n
    n=abs(n); k=0
    while n%p==0: n//=p;k+=1
    return k

def clock_checks():
    # independent exact Faulhaber and filter computations at mixed 2/3 cutoffs.
    moment=heat=proj=0
    for a in range(1,6):
        for c in range(1,5):
            M=2**a*3**c
            for d in (1,2,3,6):
                n=M//d
                assert F(sum(x for x in range(0,M,d)),M)==F(n-1,2)
                assert F(sum(x*x for x in range(0,M,d)),M)==F(d*(n-1)*(2*n-1),6)
                moment+=2
            assert F(sum(x*x for x in range(M) if gcd(x,6)==1),M)==sum(F(s*d*(M//d-1)*(2*(M//d)-1),6) for s,d in ((1,1),(-1,2),(-1,3),(1,6)))
            moment+=1
    for m in (1,2,3,6,12,18,36):
        for r in range(1,m+1):
            # Coefficients of exp(-rt)/(1-exp(-mt)) through order t.
            c0=F(1,2)-F(r,m)
            c1=F(m,12)-F(r,2)+F(r*r,2*m)
            assert -c1==-F(m,2)*(F(r*r,m*m)-F(r,m)+F(1,6))
            M=12
            s1=F(sum(m*j+r for j in range(M)),M)
            s2=F(sum((m*j+r)**2 for j in range(M)),M)
            assert s1==r+F(m*(M-1),2)
            assert s2==r*r+r*m*(M-1)+F(m*m*(M-1)*(2*M-1),6)
            assert c0==-F(r,m)+F(1,2)
            assert -c1==-F(r*r-m*r,m*2)-F(m,12)
            heat+=1
    for q in (6,12,18,24,36,60,97):
        for i in range(q):
            x=F(i,q)
            assert twirl(K,x,2)==K(2*x)/4
            assert twirl(K,x,3)==K(3*x)/9
            assert twirl(K,x,6)==K(6*x)/36
            assert twirl(joint,x,2)==0 and twirl(joint,x,3)==0
            assert sum(joint(2**r*x)/4**r for r in range(4))==K(x)-K(16*x)/256-K(3*x)/9+K(48*x)/2304
            proj+=6
    cells=[-3*K(F(r,6)) for r in range(6)]
    mixed=[-3*joint(F(r,6)) for r in range(6)]
    assert cells==[F(-1,2),F(-1,12),F(1,6),F(1,4),F(1,6),F(-1,12)]
    assert mixed==[F(-1,3),F(-1,6),F(1,6),F(1,3),F(1,6),F(-1,6)]
    assert sum(cells)==F(-1,12) and sum(mixed)==0 and joint(0)==F(1,9)
    return {'finite_moments':moment,'residue_heat_coefficients':heat,'green_twirl_checks':proj,'mod6_finite_parts':[str(x) for x in cells],'mod6_interactions':[str(x) for x in mixed]}

def orbit(Q,c,T):
    inv=pow(b,-1,Q); out=[]; z=c%Q
    for _ in range(T):out.append(z);z=z*inv%Q
    return out

def cyclo_reduce(counts,Q):
    # Phi_(3^a)(X)=1+X^(Q/3)+X^(2Q/3).
    if Q==1:return tuple([counts.get(0,0)])
    T=Q//3
    return tuple(counts.get(r,0)-counts.get(r%T+2*T,0) for r in range(2*T))

def autocorr_checks():
    checks=0
    for a in range(2,7):
        Q=3**a;T=Q//3
        for c in (1,2,4):
            xs=orbit(Q,c,T)
            assert len(set(xs))==T
            for d in range(T):
                C=Counter((xs[(i+d)%T]-x)%Q for i,x in enumerate(xs))
                if d%(T//3):expected={}
                else:expected={(xs[d]-xs[0])%Q:T}
                assert cyclo_reduce(C,Q)==cyclo_reduce(expected,Q)
                checks+=1
    return checks

def green(xs,Q):
    # Exact cumulative integration over distinct sorted grid sites.
    # F(t)=empirical CDF(t)-t; E=2 Var(F(t)).
    n=len(xs); assert n
    counts=Counter(xs);total=0;last=0;i1=i2=0
    for x,w in sorted(counts.items())+[(Q,0)]:
        if x>last:
            a=Q*total-n*last;h=n*(x-last)
            i1+=(x-last)*(2*a-h)
            i2+=(x-last)*(3*a*a-3*a*h+h*h)
        total+=w;last=x
    mean=F(i1,2*Q*Q*n)
    E=2*(F(i2,3*Q**3*n*n)-mean*mean)
    assert E>=F(1,6*n*n)
    if n<=12:assert E==sum(K(F(x-y,Q)) for x in xs for y in xs)/(n*n)
    return E

def conditional(xs,Q,J,intervals=1):
    B=len(xs);groups=defaultdict(list)
    for i,x in enumerate(xs):groups[(i%J,i*intervals//B)].append(x)
    E=sum(F(len(g),B)*green(g,Q) for g in groups.values())
    assert E>=F(len(groups)**2,6*B*B)
    # Explicit bound from proof, with a conservative integer log/sqrt ceiling.
    u=v(J,3); A=F(Q,3**u);rt=isqrt(ceil(A))+1
    upper=F(J*intervals,3*B)+F(2*intervals*rt*(1+Q.bit_length()),3*B)+F(8*3**u,Q)
    assert E<=upper
    return E,len(groups)

def g(n):return 15*(F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2))

def source(B):
    N=2*B+1;gs=[g(n) for n in range(1,N+1)];D=lcm(*(z.denominator for z in gs));R=0;states=[0]
    for z in gs:R=(b*R+z.numerator*(D//z.denominator))%D;states.append(R)
    x=F(R,D);a=v(x.denominator,3);Q=3**a
    assert a>=1
    c=(x.numerator*pow(x.denominator//Q,-1,Q))%Q
    assert gcd(c,3)==1
    if B<=257:
        rr=F(0)
        for z in gs:rr=(b*rr+z)%1
        assert rr==x
    return Q,c,D,states,gs

def source_checks():
    rows=[]; crt=diff=groups_count=0
    for B in (64,127,128,257,256,512,1024,2048):
        Q,c,D,states,gs=source(B);a=v(Q,3);N=2*B+1
        xs=orbit(Q,c*pow(b,-1,Q)%Q,B)
        # Literal binary residue from each chronological rational state is computed separately.
        m=4;mod=2**m;binary=[0]
        for z in gs:binary.append((b*binary[-1]+z.numerator*pow(z.denominator,-1,mod))%mod)
        for k in range(1,a+1):
            J=lcm(mod,3**(k-1)); f={};rmap={}
            for i,x in enumerate(xs):
                n=N-(i+1);label=(binary[n],x%3**k);rr=i%J
                if label in f:assert f[label]==rr
                if rr in rmap:assert rmap[rr]==label
                f[label]=rr;rmap[rr]=label;crt+=1
            counts=Counter((i%J) for i in range(B));s=B%J
            tv=sum(abs(F(counts[i],B)-F(1,J)) for i in range(J))/2
            assert tv==F(s*(J-s),B*J)
        # Check authentic pair differences reduce to a lower ternary conductor exactly.
        for d in range(1,min(B,65)):
            Qd=3**max(0,a-1-v(d,3));coef=(pow(b,-d,Q)-1)%Q
            for i in range(B-d):
                z=(xs[i+d]-xs[i])%Q
                assert z==xs[i]*coef%Q and z%(Q//Qd)==0
                if Qd>1:assert gcd(z//(Q//Qd),3)==1
                diff+=1
        cases=sorted({1,2,3,4,8,9,12,27,81,max(1,B//16),max(1,B//4),B,3**max(0,a-2),3**max(0,a-1)})
        out=[]
        for J in cases:
            for I in (1,3):
                E,M=conditional(xs,Q,J,I);groups_count+=1
                if J>=B:assert E==F(1,6)
                if B<=128 and J in (1,3,9):
                    cells=defaultdict(list)
                    for i,x in enumerate(xs):cells[(i%J,i*I//B)].append(x)
                    assert E==sum(sum(K(F(x-y,Q)) for x in z for y in z)/(B*len(z)) for z in cells.values())
                out.append([J,I,M,str(E)])
        rows.append({'B':B,'Q':Q,'c_mod3':c%3,'samples':out})
    return {'binary_ternary_label_checks':crt,'pair_conductor_checks':diff,'conditional_cases':groups_count,'shells':rows}

if __name__=='__main__':
    print(json.dumps({'clock':clock_checks(),'exact_cyclotomic_autocorrelations':autocorr_checks(),'selected':source_checks(),'row_schema':['J','intervals','nonempty_labels','exact_energy'],'scope':'All assertions use integers/Fraction. No selected complementary cancellation claim.'},separators=(',',':')))
