"""Relative arithmetic work: exact rational certificates, no numerical pi oracle."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from collections import Counter
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "acq", Path(__file__).resolve().parent.parent /
    "principia_rigiditatis_acquisitionis/probe.py")
ar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ar)
vc, cr = ar.vc, ar.cr
D = (1, 2, 3, 4, 6, 7)
LIP = 46


def p(z):
    return 4 - 2*sum(min((j*z)%1, (-j*z)%1) for j in D)


def sew(n):
    return vc.du.sew([cr.force(i) for i in range(1, n+2)])


def pi_lift(N, U, terms=8):
    return U+sum((cr.force(N+j)/16**j for j in range(1, terms+1)), F()), cr.force(N+terms+1)/(15*16**terms)


def split(U):
    d = ar.oc.val(U.denominator, 3)
    q = 3**d
    a = U*q
    b = a.numerator*pow(a.denominator,-1,q)%q
    alpha = F(b,q)
    gamma = (U-alpha)%1
    assert gamma.denominator%3 and (alpha+gamma-U)%1==0
    return alpha,gamma


def rectangle(U,V):
    a,c=split(U); b,d=split(V)
    A,B,C,E=p(a+c),p(b+c),p(a+d),p(b+d)
    t=(B-A+E-C)/2; o=(C-A+E-B)/2
    assert t+o==E-A
    return t,o,E-B-C+A


def path(N, length):
    nodes=[N]
    for _ in range(length):
        nodes.append(cr.step(nodes[-1],"C"))
    return nodes


def edges(nodes, ell):
    h=[cr.mark(N)[0] for N in nodes[:-1]]
    return [(nodes[i],nodes[i+1],nodes[i+ell],2**sum(h[i+1:i+ell])-1)
            for i in range(len(nodes)-ell)]


def cohort(lo,hi,word):
    _,H,_=cr.semigroup(word)
    k,_,_=cr.cylinders(word)
    residue=(k+1)//2%2**H
    start=lo+(residue-lo)%2**H
    out=[]
    for N in range(start,hi,2**H):
        ns=path(N,len(word))
        assert tuple(cr.mark(m)[0] for m in ns[:-1])==tuple(word)
        out.extend(edges(ns,len(word)))
    return out


def check(rows, raw, corr, *, terms=8):
    if not rows:
        return None
    actual=F(); rational=F(); ideal=F(); uncertainty=F()
    for N,M,K,w in rows:
        z=(corr[N+1]/16)%1; zz=(corr[M+1]/16)%1
        u=raw[N]; v=raw[M]
        x,e=pi_lift(N,u,terms); y,f=pi_lift(M,v,terms)
        actual+=w*(p(zz)-p(z)); rational+=w*(p(v)-p(u))
        ideal+=w*(p(y)-p(x)); uncertainty+=w*LIP*(e+f)
        assert p(z)==vc.gram(z,z)
        assert 0<=x-corr[N+1]/16 and x+e-corr[N+1]/16<F(1,40*N*N)
        assert abs(corr[N+1]/16-u)<F(1,40*N*N)
        assert sum(rectangle(u,v)[:2])==p(v)-p(u)
        assert split(u)[0]==F(ar.from_clock(N,u)[1],3**ar.from_clock(N,u)[0])
    return dict(count=len(rows), actual=actual, rational=rational, ideal=ideal, radius=uncertainty)


def bound(rows,ell):
    """Per-address multiplicity bound; distinct cohorts/paths give <=20.7*4**(ell-1)."""
    lists=[[(2*r[j]-1) for r in rows] for j in range(3)]
    a,b,c=[sum((F(1,k*k) for k in col),F()) for col in lists]
    # 2xy <= x²+y², no irrational numerical approximation.
    return F(23,5)*4**(ell-1)*(a+F(b,2)+F(3,2)*c)


def cert(rows,ell,raw,corr):
    result=check(rows,raw,corr)
    if result is None:
        return None
    B=bound(rows,ell)
    assert abs(result["actual"]-result["rational"])<=B
    assert abs(result["actual"]-result["ideal"])<=B+result["radius"]
    distinct=all(len(set(r[j] for r in rows))==len(rows) for j in range(3))
    if distinct:
        assert B<=F(207,10)*4**(ell-1)
    return dict(**result,bound=B,distinct=distinct)


def receipt():
    # Exact authentic choices; first witnesses are selected deterministically.
    raw,corr,_=sew(1500)
    witnesses={}
    for N in range(2,100):
        nodes=[N]
        while nodes[-1]!=1 and len(nodes)<100:
            nxt=cr.step(nodes[-1],"C")
            if nxt>1500 or nxt in nodes: break
            nodes.append(nxt)
        if len(nodes)<3 or nodes[-1]!=1: continue
        # Include the last edge to 1 with the genuine fixed-point lookahead.
        allrows=edges(nodes+[1],2)
        W=sum((w*(p(corr[M+1]/16)-p(corr[S+1]/16)) for S,M,K,w in allrows),F())
        sign="positive" if W>0 else "negative" if W<0 else "zero"
        if sign not in witnesses:
            witnesses[sign]=dict(N=N,nodes=nodes,work=W)
        if "positive" in witnesses and "negative" in witnesses: break
    series=[]
    for N,m in ((16,25),(49,35),(4,5),(1,5)):
        nodes=path(N,m)
        for ell in (1,2,3):
            if max(nodes)<=1500:
                series.append(dict(N=N,ell=ell,**cert(edges(nodes,ell),ell,raw,corr)))
    cohorts=[]
    for a in range(3,8):
        q=3**a
        segments=[(q+1)//4,(3*q+7)//8] if a%2 else [(q+7)//8,(q+1)//2,(5*q+3)//8,(3*q+1)//4]
        for lo,hi in zip(segments,segments[1:]):
            for word in ((1,1),(2,1),(1,2),(3,2),(1,1,1)):
                rows=cohort(lo,hi,word)
                if not rows or max(max(r[:3]) for r in rows)>1500: continue
                cohorts.append(dict(a=a,lo=lo,hi=hi,word=word,**cert(rows,len(word),raw,corr)))
    mix=next((N,cr.step(N,"C"),rectangle(raw[N],raw[cr.step(N,"C")])) for N in range(2,40)
             if rectangle(raw[N],raw[cr.step(N,"C")])[2]!=0)
    return dict(parent="26cf42e162a8b552f0002d0c0908e4ef624e52c7",
                witnesses=witnesses,series=series,cohorts=cohorts,mixed_rectangle=mix)

if __name__=="__main__":
    print(json.dumps(receipt(),default=str,indent=2))
