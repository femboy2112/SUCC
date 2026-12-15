"""Exact signed seams, finite Gamma-product identities and reference controls.
Run with Python 3 standard library; no external packages required.
"""
from fractions import Fraction as F
from collections import Counter
from math import prod, comb
from pathlib import Path
import hashlib, json


def val(x,p):
    assert x
    a,b=x.numerator,x.denominator
    def v(n):
        k=0
        while n%p==0:n//=p;k+=1
        return k
    return v(a)-v(b)


def T(x):
    assert x.denominator%2
    return (3*x+1)/2 if x.numerator%2 else x/2


def block(x):
    x=F(x);r=s=0
    while x.numerator%2:x=T(x);r+=1
    while not x.numerator%2:x=T(x);s+=1
    return r,s,x


def gate(r,s):
    return F(3**r,2**(r+s)),F(3**r-2**r,2**(r+s))


def anchor(r,s):
    g,b=gate(r,s);return b/(1-g)


def powsum(x,k):
    return sum((F(1)/(j+x)**k for j in range(16)),F(0))


def run():
    ct=Counter();example={}; controls=[]
    # Independent literal parity replay on a disjoint slab above signed oracle.
    for n in range(65547,98304,12):
        assert n%12==3
        xs=[F(n)];w=[]
        for _ in range(5):
            r,s,y=block(xs[-1]);w.append((r,s));xs.append(y)
        R=sum(r for r,s in w);K=sum(r+s for r,s in w)
        S=3*2**(K+1);ss=[F(S)];cs=[anchor(*v) for v in w]
        for j,(r,s) in enumerate(w):
            g,b=gate(r,s);ss.append(g*ss[-1]);assert ss[-1].denominator==1
            assert xs[j+1]==g*xs[j]+b
            assert (xs[j+1]-cs[j])/ss[j+1]==(xs[j]-cs[j])/ss[j]
            ct['edge_transport']+=1
        # At t=0,1 independently check same word in the genuine source ray.
        for t in (0,1):
            x=F(n+t*S)
            for j,(r,s) in enumerate(w):
                rr,st,x=block(x);assert (rr,st)==(r,s)
                assert x==xs[j+1]+t*ss[j+1]
                ct['ray_replay']+=1
        alpha=[];beta=[]
        for j in range(1,5):
            a=(xs[j]-cs[j-1])/ss[j];b=(xs[j]-cs[j])/ss[j]
            alpha.append(a);beta.append(b)
            assert xs[j]-cs[j]==xs[j]-cs[j-1]+cs[j-1]-cs[j]
            if cs[j]!=cs[j-1] and xs[j]!=cs[j-1] and xs[j]!=cs[j]:
                for p in (2,3):
                    A=val(xs[j]-cs[j-1],p);B=val(cs[j-1]-cs[j],p);C=val(xs[j]-cs[j],p)
                    assert C>=min(A,B) and (A==B or C==min(A,B))
                    if C>min(A,B):ct[f'valuation_refill_{p}']+=1
                    ct['valuation_checks']+=1
            # Compare composition anchors and noncommuting affine orders.
            g,d=gate(*w[j-1]);h,e=gate(*w[j]);c1=cs[j-1];c2=cs[j]
            assert (h*d+e)/(1-h*g)==(h*(1-g)*c1+(1-h)*c2)/(1-h*g)
            assert h*d+e-(g*e+d)==(1-g)*(1-h)*(c2-c1)
            ct['composition']+=1
        # A tail cut after all poles: a,b>0, preserving all source marks.
        shift=1+max(0,*[-(x.numerator//x.denominator) for x in alpha+beta]);a=[x+shift for x in alpha];b=[x+shift for x in beta]
        assert min(a+b)>0
        assert all(b[j]==a[j+1] for j in range(3))
        for t in (0,1,7):
            assert prod((F(t)+v)/(F(t)+u) for u,v in zip(a,b))==(t+b[-1])/(t+a[0])
            ct['scalar_telescopes']+=1
        # Finite product recurrence, actual source ray, not numeric Gamma eval.
        for u,v in zip(a,b):
            p16=prod((j+v)/(j+u) for j in range(16))
            p17=prod((j+v)/(j+u) for j in range(17))
            assert p17==p16*(16+v)/(16+u)
            ct['gamma_product_recurrence']+=1
        ct['sources']+=1
    # Finite exact Green action: reciprocal difference vectors on declared ray.
    for a,b,c in [(F(1,96),F(5,537),F(2,3)),(F(1),F(2),F(1)),(F(1,7),F(2,7),F(3,7)),(F(3,2),F(1,2),F(5,2))]:
        u=[[1/(j+x) for j in range(16)] for x in (a,b,c)]
        ds=[[v-w for v,w in zip(u[i+1],u[i])] for i in (0,1)]
        Delta=[v-w for v,w in zip(u[-1],u[0])]
        for w1,w2 in [(F(1),F(1)),(F(2),F(3)),(F(5,3),F(7,2))]:
            W=w1+w2;ws=(w1,w2)
            energy=sum(sum(d*d for d in v)/w for v,w in zip(ds,ws))
            minimum=sum(d*d for d in Delta)/W
            hidden=sum(sum((d-w*D/W)**2 for d,D in zip(v,Delta))/w for v,w in zip(ds,ws))
            assert energy==minimum+hidden and hidden>=0
            ct['green_split']+=1
            if a==c: assert minimum==0 and energy>0;ct['closed_action_control']+=1
        # finite Gram inner product via partial fractions (diagonal direct)
        for x in (a,b,c):
            for y in (a,b,c):
                direct=sum(1/((j+x)*(j+y)) for j in range(16))
                target=powsum(x,2) if x==y else (powsum(x,1)-powsum(y,1))/(y-x)
                assert direct==target;ct['gram']+=1
    # Exact finite tilted law and mark generating function. Conditional r is uniform.
    for p in (F(1,2),F(1,4),F(1,8),F(1,16)):
        q=1-p
        for N in range(2,30):
            mass=sum(p*p*q**(N-2) for r in range(1,N))
            assert mass==(N-1)*p*p*q**(N-2)
            exp=sum(3**r>2**N for r in range(1,N))
            assert exp==N-1-max(r for r in range(N) if 3**r<2**N)
            for z in (F(0),F(1,3),F(1)):
                mark=sum(F(comb(N,k))*p**k*q**(N-k)*z**k for k in range(N+1))
                assert mark==(q+p*z)**N;ct['mark_gf']+=1
            ct['conditional_clock']+=1
        # Native Haar p=1/2 is only one member of the tilted ensemble.
        for v in (F(0),F(1,2),F(3,4),F(1)):
            exact=(p*v/(1-q*v))**2
            partial=sum((N-1)*p*p*q**(N-2)*v**N for N in range(2,65))
            tail=q**63*(64*p+q)
            assert partial<=exact<=partial+tail
            ct['gf_tail']+=1
    # Concrete phase transition, computed independently from literal T.
    n=F(27);r,s,m=block(n);rr,ss,y=block(m);c,d=anchor(r,s),anchor(rr,ss)
    scale=F(3*2**(r+s+rr+ss+1))*gate(r,s)[0]
    a,b=(m-c)/scale,(m-d)/scale
    assert (a,b)==(F(1,96),F(5,537))
    example=dict(n=27,m=int(m),y=int(y),anchors=[str(c),str(d)],scale=str(scale),alpha=str(a),beta=str(b),binary=[val(m-c,2),val(c-d,2),val(m-d,2)],ternary=[val(m-c,3),val(c-d,3),val(m-d,3)])
    return dict(counts=dict(ct),example=example)

if __name__=='__main__':
    b=Path(__file__).read_bytes(); print(json.dumps(dict(blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),**run()),indent=2))
