"""Independent exact backward residue search and direct-source lane census."""
from functools import lru_cache
from collections import defaultdict
from fractions import Fraction as F
import json


def T(n):
    return (3*n+1)//2 if n&1 else n//2


def inverse_search(y,t,budget):
    @lru_cache(None)
    def go(y,t,b):
        if t==0:return () if y%3==0 else None
        if y%3==0 or b<t:return None
        M=3**(t+1)
        for a in ([1] if t==1 else range(1,b-t+2)):
            u=(pow(2,a,M)*y-1)%M
            if u%3:continue
            v=go(u//3,t-1,b-a)
            if v is not None:return v+(a,)
        return None
    return go(y,t,budget)


def ports():
    pending=[1,2];cells=[];counts=[]
    for t in range(1,12):
        pending=[y+j*3**t for y in pending for j in range(3)]
        if t==1:continue
        b=(128*3**t).bit_length()-1;rest=[];count=0
        for y in pending:
            w=inverse_search(y,t,b)
            if w is None:rest.append(y);continue
            cells.append((t,y,w));count+=1
        pending=rest;counts.append((t,count,len(pending)))
    assert not pending and len(cells)==108
    seen=bytearray(3**12);checks=steps=0;mx=F(0)
    for t,y,w in cells:
        X=2**sum(w);G=3**t;M=3*G
        assert len(w)==t and w[0]==1 and X<120*G and sum(w)<=24
        mx=max(mx,F(X,G))
        for r in range(y,len(seen),M):
            assert not seen[r] and r%3;seen[r]=1
        for h in (0,2,31,10**9):
            Y=y+M*h;z=Y
            for a in reversed(w):
                z,rem=divmod(2**a*z-1,3)
                assert not rem and z>0 and z%2
            assert z%12==3 and G*z<X*Y
            for a in w:
                assert z%2;z=T(z)
                for _ in range(a-1):
                    assert not z%2;z=T(z)
                steps+=a
            assert z==Y;checks+=1
    assert all(v==bool(i%3) for i,v in enumerate(seen))
    return dict(cells=len(cells),levels=counts,unit_residues=sum(seen),checks=checks,steps=steps,max_slope=str(mx))


def rows(l):
    X=1<<l
    for r in range(3,X,4):
        y=r;s=0;w=[]
        for _ in range(l):
            e=y%2;s+=e;w.append(e);y=T(y)
        yield l,r,y,s,tuple(w)


def rule(u,v):
    l,r,z,s,_=u;L,R,Z,t,_=v
    X,V=2**l,2**L;G,H=3**s,3**t
    a0=(-r*pow(X,-1,3))%3;b0=(-R*pow(V,-1,3))%3
    if t>=s:
        d=t-s;M=3**d
        if (Z-z)%G:return
        J=(Z-z)//G
        if (J+M*b0)%3!=a0:return
        c=(J+M*b0-a0)//3
        N=r+X*(J+M*b0);P=R+V*b0;A=3*X*M;B=3*V
    else:
        d=0;M=1;Q=3**(s-t)
        if (z-Z)%H:return
        J=(z-Z)//H
        if (Q*a0+J)%3!=b0:return
        c=0;N=r+X*a0;P=R+V*(Q*a0+J);A=3*X;B=3*V*Q
    assert 0<=c<M and N%12==P%12==3 and N>0 and P>0
    if A<B or (A==B and N<=P):return
    shift=0 if N>P else (P-N)//(A-B)+1
    assert N+A*shift>P+B*shift
    if shift:assert N+A*(shift-1)<=P+B*(shift-1)
    return d,c,shift,N,P,A,B


def union(keys):
    keep=set();total=F(0)
    for d,c in sorted(keys):
        if any((j,c%3**j) in keep for j in range(d+1)):continue
        keep.add((d,c));total+=F(1,3**d)
    return total,keep


def survey(p,L):
    ix=defaultdict(list)
    for l in range(2,L+1):
        for v in rows(l):
            t=v[3];Z=v[2]
            for s in range(2,min(t,p)+1):ix[s,t,Z%3**s].append(v)
            if t<p:ix['low',t,Z].append(v)
    uc=ec=F(0);rr=checks=kept=0
    for u in rows(p):
        s,z=u[3],u[2];rules={}
        for t in range(2,L+1):
            for v in (ix[s,t,z] if t>=s else ix['low',t,z%3**t]):
                q=rule(u,v)
                if q is None:continue
                d,c,shift,*_=q;rr+=1
                if (d,c) not in rules or rules[d,c][0]>shift:rules[d,c]=(shift,v,q)
        a,_=union(rules);b,k=union({c for c,v in rules.items() if not v[0]})
        ec+=a;uc+=b;kept+=len(k)
        for key in k:
            _,v,q=rules[key];_,_,_,N,P,A,B=q
            for h in (2,23):
                x,y=N+A*h,P+B*h
                assert 0<y<x and x%12==y%12==3
                for e in u[-1]:
                    assert x%2==e;x=T(x)
                for e in v[-1]:
                    assert y%2==e;y=T(y)
                assert x==y;checks+=1
    return dict(p=p,L=L,rules=rr,uniform=str(uc/2**(p-2)),eventual=str(ec/2**(p-2)),kept=kept,checks=checks)


if __name__=='__main__':
    results=[survey(p,p+2) for p in (4,6,8,10,12,14,16)]
    assert [r['uniform'] for r in results]==['1/36','7/144','20861/69984','69083/139968','90923/139968','6692675/8957952','28847959/35831808']
    print(json.dumps(dict(results=results,ports=ports()),indent=2))
