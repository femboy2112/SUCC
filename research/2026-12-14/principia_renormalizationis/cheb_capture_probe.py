#!/usr/bin/env python3
"""Exact RN-61--67 Chebyshev ring/capture checks, standard library."""
from fractions import Fraction as Q
from math import gcd

def trim(p):
    p=list(p)
    while len(p)>1 and not p[-1]:
        p.pop()
    return p

def add(a,b):
    p=[0]*max(len(a),len(b))
    for i,v in enumerate(a):p[i]+=v
    for i,v in enumerate(b):p[i]+=v
    return trim(p)

def scale(a,s):return trim([x*s for x in a])
def mul(a,b):
    p=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            p[i+j]+=x*y
    return trim(p)

def compose(a,b):
    p=[0]
    for x in reversed(a):
        p=add(mul(p,b),[x])
    return p

def value(a,x):
    z=0
    for c in reversed(a):z=z*x+c
    return z

def chebs(n):
    T=[[1],[0,1]]
    for _ in range(2,n+1):
        T.append(add(mul([0,2],T[-1]),scale(T[-2],-1)))
    return T[:n+1]

def traces(P, kmax):
    """Newton sums in Q[x]/P; independent of trigonometric nodes."""
    d=len(P)-1
    a=[Q(P[d-i],P[-1]) for i in range(d+1)]
    p=[Q(d)]
    for k in range(1,kmax+1):
        if k<=d:
            p.append(-sum(a[j]*p[k-j] for j in range(1,k))-k*a[k])
        else:
            p.append(-sum(a[j]*p[k-j] for j in range(1,d+1)))
    return p

def trace_poly(a,sums):
    return sum(c*sums[k] for k,c in enumerate(a))

def tape(p,M,k):
    n=0
    for _ in range(k):
        e=2*p//M
        n=2*n+e
        p=2*p%M
    return n

def infbits(p,M,k):
    for _ in range(k):
        yield 2*p//M
        p=2*p%M

def parity_prefix(n,k):
    v=0
    for _ in range(k):
        e=n%2; v=2*v+e
        n=(3*n+1)//2 if e else n//2
    return v

def decode(p,M,m):
    # literal inverse composition from first circle-entry terminal port
    t=p*(2**m)//M
    e=(p*2**m)%M
    assert 3*e%M==0
    port=3-3*e//M
    assert port in (1,2)
    x=Q(port)
    for b in reversed([int(c) for c in f'{t:0{m}b}']):
        x=(2*x-b)/3**b
        assert x.numerator%2==b
    return x

def half_labels(m):
    M=3*2**m
    return M,[p for p in range(M//2+1,M) if gcd(p,M)==1]

def main():
    T=chebs(192)
    checks=0; gram_cases=0; direct_cases=0
    product=[1]
    for m in range(1,8):
        d=2**(m-1)
        P=add(scale(T[d],2),[-1])
        energy=add(T[3*d],[1])
        assert energy==mul(add(T[d],[1]),mul(P,P))
        assert add(scale(T[2*d],2),[1])==mul(add(scale(T[d],2),[1]),P)
        assert compose(P,T[2])==add(scale(T[2*d],2),[-1])
        product=mul(product,P)
        assert mul([1,2],product)==add(scale(T[2*d],2),[1])
        assert value(product,1)==1
        assert sum(i*c for i,c in enumerate(product))==2*(4**m-1)//3
        checks+=5
        assert value(P,-1)==(-3 if d==1 else 1)
        # Exact Newton traces of every harmonic through degree 2d-2.
        s=traces(P,2*d-2)
        tr=[trace_poly(T[h],s)/d for h in range(2*d-1)]
        for h in range(len(tr)):
            expected=Q(1) if h==0 else Q(1,2) if h==d else Q(0)
            assert tr[h]==expected
        # Independently verify all Gram entries, and direct monomial products at d<=16.
        G=[]
        for h in range(d):
            row=[]
            for k in range(d):
                g=(tr[abs(h-k)]+tr[h+k])/2
                expected=Q(1) if h==k==0 else Q(0) if (h==0 or k==0) else Q(h==k,2)+Q(h+k==d,4)
                assert g==expected
                if d<=16:
                    assert trace_poly(mul(T[h],T[k]),s)/d==g
                    direct_cases+=1
                row.append(g)
                gram_cases+=1
            G.append(row)
        # Sparse analytic inverse of the full Gram bank.
        for h in range(d):
            for k in range(d):
                prod=G[0][k] if h==0 else Q(8,3)*G[h][k]-Q(4,3)*G[d-h][k]
                assert prod==(h==k)
    print(f"integer polynomial identities: {checks}; Gram/inverse entries: {gram_cases} each; independent monomial trace entries: {direct_cases}")
    # Dyadic counterfeit and genuine ring zero, in exact quotient coordinates u.
    assert 1+value(T[3],-1)==0 and (2*(-1)-1)**2==9
    assert 1+value(T[3],Q(1,2))==0 and (2*Q(1,2)-1)**2==0
    print("dyadic counterfeit: raw E=0, renormalized E=9; true ring: both 0")

    nodes=0; transitions=0; integer_odd=0; fractional_or_negative=0
    for m in range(1,13):
        M,ps=half_labels(m)
        assert len(ps)==2**(m-1)
        real_marks=set()
        for p in ps:
            key=min(p,M-p); assert key not in real_marks
            real_marks.add(key)
            x=decode(p,M,m)
            x_conj=decode(M-p,M,m)
            assert x.numerator%2==1 and x_conj.numerator%2==0
            if x.denominator==1 and x>0:integer_odd+=1
            else:fractional_or_negative+=1
            n=p; e=1; state=x
            for j in range(m+4):
                assert e==2*n//M==state.numerator%2
                sign_neg=(4*n>M and 4*n<3*M)
                assert 4*n not in (M,3*M)
                if j==m:
                    assert state in (1,2)
                state=(3*state+1)/2 if e else state/2
                e ^= sign_neg
                n=2*n%M
                transitions+=1
            nodes+=1
    print(f"real half-ring decoder: {nodes} marked nodes; {transitions} exact orientation/forward transitions; {integer_odd} positive integral odd, {fractional_or_negative} other")

    H=500
    tested=0; positives=0; rejected=0
    for m in range(1,11):
        M,ps=half_labels(m)
        B=3**m*(H+1)+2**(m+1)
        ell=max(m,B.bit_length())
        assert 2**ell>B
        src={parity_prefix(n,ell):n for n in range(1,H+1,2)}
        assert len(src)==(H+1)//2
        for p in ps:
            x=decode(p,M,m)
            q=tape(p,M,ell)
            if q in src:
                assert x==src[q]
                positives+=1
            else:
                assert not (x.denominator==1 and 1<=x<=H)
                rejected+=1
            s=x.denominator
            a=x.numerator
            assert s<=3**m and abs(a)<=3**m+2**(m+1)
            tested+=1
    M,ps=half_labels(1)
    assert len(ps)==1 and decode(ps[0],M,1)==Q(1,3)
    assert tape(ps[0],M,1)==parity_prefix(1,1)
    assert decode(ps[0],M,1)!=1
    print(f"uniform finite prefix capture: {tested} formal real nodes; {positives} authenticated small sources; {rejected} rejected; shallow-prefix alias retained")
    print("PASS: exact Chebyshev ring and arithmetic gate checks (not source coverage)")

if __name__=='__main__':
    main()
