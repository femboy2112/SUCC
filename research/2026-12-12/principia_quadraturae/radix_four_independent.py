"""Exact small-aperture forward law and numerical hostile packet controls."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import json
import math
import numpy as np


def forward(f):
    N=len(f); M=3*N; P=2*N; den=2**P-1
    g=[Q(0)]*M
    for a in range(1,P+1):
        inv=pow(2,-a,M); w=Q(3*2**(P-a),den)
        for x,v in enumerate(f):
            g[(3*x+1)*inv%M]+=w*v
    return g


def resolvent(f):
    N=len(f); den=4**N-1; g=[]
    for t in range(N):
        x=t; b=Q(0)
        for j in range(1,N+1):
            x=(4*x+1)%N;b+=3*4**(N-j)*f[x]
        assert x==t
        g.append(b/den)
    return g


def embed(g):
    N=len(g); out=[Q(0)]*(3*N)
    for t,v in enumerate(g):
        out[3*t+1]=v;out[(2*(3*t+1))%(3*N)]=2*v
    return out


def project(g):
    N=len(g)//3
    return [(g[t]+g[t+N]+g[t+2*N])/3 for t in range(N)]


def lift(f):return f*3


def energy(f):return sum(v*v for v in f)/len(f)


def exact_checks():
    p=[Q(1)];previous_detail=None;cases=0;rows=[]
    for m in range(5):
        for f in (p,[Q((j*j+7*j+3)%17-8) for j in range(3**m)]):
            g=resolvent(f);v=embed(g);N=len(f)
            assert v==forward(f)
            assert energy(v)==Q(5,3)*energy(g)
            grad=sum((g[t]-g[(4*t+1)%N])**2 for t in range(N))/N
            assert energy(f)==energy(g)+Q(4,9)*grad
            if m>0:assert project(v)==forward(project(f))
            assert forward(lift(f))==lift(v)
            cases+=1
        pnext=forward(p)
        assert project(pnext)==p
        detail=[a-b for a,b in zip(pnext,lift(p))]
        if previous_detail is not None:assert detail==forward(previous_detail)
        rows.append(dict(n=m+1,energy=float(energy(pnext)),detail_tv=float(sum(map(abs,detail))/(2*len(detail)))))
        p=pnext;previous_detail=detail
    assert rows[0]['energy']==float(Q(5,3)) and rows[1]['energy']==float(Q(15,7))
    return dict(cases=cases,rows=rows)


def conditioned_counts():
    # Independent coefficient extraction from the stochastic affine map:
    # each a contributes a monomial q^a, and leading even prefix q^g0.
    checks=0;histories=0;cells=0
    for s in range(10):
        M=3**s;bank={0:Counter({0:1})}
        for _ in range(s):
            new={}
            for cost,dist in bank.items():
                for a in range(1,10-cost):
                    inv=pow(2,-a,M) if M>1 else 0
                    c=new.setdefault(cost+a,Counter())
                    for z,n in dist.items():c[(3*z+1)*inv%M]+=n
            bank=new
        for m in range(s,10):
            expected=Counter()
            for cost,dist in bank.items():
                if cost<=m:expected.update(dist)
            actual=Counter()
            for positions in __import__('itertools').combinations(range(m),s):
                B=sum(2**j*3**(s-i-1) for i,j in enumerate(positions))
                z=B*pow(2,-m,M)%M if M>1 else 0
                actual[z]+=1
            assert actual==expected and sum(actual.values())==math.comb(m,s)
            checks+=1;histories+=sum(actual.values());cells+=len(actual)
    return dict(checks=checks,histories=histories,cells=cells)


def L_float(f):
    # Geometric tail <=4^-32 ||f||_infinity before species amplification.
    # Floating roundoff is not interval-certified; results are diagnostics.
    N=len(f);idx=np.arange(N,dtype=np.int64);g=np.zeros(N,dtype=np.complex128)
    for j in range(1,33):
        idx=(4*idx+1)%N;g+=3*4.0**(-j)*f[idx]
    out=np.zeros(3*N,dtype=np.complex128);t=np.arange(N,dtype=np.int64)
    out[3*t+1]=g;out[(2*(3*t+1))%(3*N)]=2*g
    return out


def packet(n,J):
    N=3**n;x=np.arange(N)/N
    return sum(np.exp(2j*np.pi*2**j*x) for j in range(J))/math.sqrt(J)


def norm1(f):return float(np.mean(np.abs(f)))
def norm2sq(f):return float(np.mean(np.abs(f)**2))


def packets():
    rows=[]
    for m in (4,6,8,10,11):
        J=max(1,int(math.log2(3**m)/2));g=packet(m,J)
        # Top ternary detail, exactly in the algebraic model.
        assert np.max(np.abs(g.reshape(3,-1).mean(axis=0)))<1e-8
        h=L_float(g);v=L_float(h)
        p1=np.resize(np.array([0,1,2]),len(h))
        err=norm2sq(h-p1*packet(m+1,J))**.5
        rows.append(dict(m=m,J=J,L1_ratio=norm1(v)/norm1(h),L2_energy_ratio=norm2sq(v)/norm2sq(h),first_modulation_error=err))
    return rows


if __name__=='__main__':
    print(json.dumps(dict(exact=exact_checks(),conditional=conditioned_counts(),packets=packets()),indent=2))
