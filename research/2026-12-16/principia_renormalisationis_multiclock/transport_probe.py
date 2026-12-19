#!/usr/bin/env python3
"""Exact activation-fiber contrasts and Collatz phase-resolution controls."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter, defaultdict
from pathlib import Path
import importlib.util
import json
import sys

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("renorm_cert",HERE/"certificate.py")
C=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=C
spec.loader.exec_module(C)
I,S=C.I,C.S

def wavefront():
    a,b,L=C.LOG2,C.P.logint(3),I.of(C.LENGTH)
    def val(x): return x[0]*a+x[1]*b+x[2]*L
    def lt(x,y): return val(tuple(j-i for i,j in zip(x,y))).lo>0
    origin,top=(0,0,0),(0,0,1)
    marks=[(1,0),(0,1),(2,0)]
    def shift(x,t):return (x[0]+t[0],x[1]+t[1],x[2])
    # Close formal endpoints under *both* directions.
    endpoints={origin,top}
    for iteration in range(16):
        new=set(endpoints)
        for x in endpoints:
            for t in marks:
                for sign in (1,-1):
                    y=shift(x,(sign*t[0],sign*t[1]))
                    if lt(origin,y) and lt(y,top): new.add(y)
                    else:
                        assert y in (origin,top) or lt(y,origin) or lt(top,y)
        if new==endpoints:break
        endpoints=new
    else: raise AssertionError("no finite closure")
    X=sorted(endpoints,key=lambda x:val(x).lo)
    assert len(X)==14 and all(lt(x,y) for x,y in zip(X,X[1:]))
    edges={}
    for t in marks:
        pairs=[]
        for i,(x,y) in enumerate(zip(X,X[1:])):
            u,v=shift(x,t),shift(y,t)
            for j,(l,r) in enumerate(zip(X,X[1:])):
                if v==l or lt(v,l) or r==u or lt(r,u):continue
                assert (u,v)==(l,r)
                pairs.append((i,j))
        edges[t]=pairs
    assert edges=={(1,0):[(0,6),(1,7),(2,8),(3,9),(4,10),(5,11),(6,12)],
                   (0,1):[(0,10),(1,11),(2,12)],(2,0):[(0,12)]}
    nodes=[0,2,4,6,8,10,12]
    ii={n:i for i,n in enumerate(nodes)}
    edge_types={}
    for q,t in enumerate(marks):
        for i,j in edges[t]:
            if i in ii and j in ii:
                edge_types[ii[i],ii[j]]=edge_types[ii[j],ii[i]]=q
    # Exact finite walk enumeration: record multidegree, not approximate
    # matrix moments, and verify the full factorial contrast.
    def trace_walks(length,mask):
        found=Counter()
        for root in range(7):
            def walk(v,n,powers):
                if n==length:
                    if v==root:found[powers]+=1
                    return
                for u in range(7):
                    t=edge_types.get((v,u))
                    if t is not None and mask[t]:
                        q=list(powers);q[t]+=1
                        walk(u,n+1,tuple(q))
            walk(root,0,(0,0,0))
        return found
    factorial={}
    mixed=Counter()
    for mask in product((0,1),repeat=3):
        cnt=trace_walks(5,mask);factorial["".join(map(str,mask))]=sum(cnt.values())
        for key,v in cnt.items():mixed[key]+=(-1)**(3-sum(mask))*v
    assert {k:v for k,v in mixed.items() if v}=={(2,2,1):20}
    tri=trace_walks(3,(1,1,1))
    assert tri=={(2,0,1):6}
    w2=a*C.P.invsqrt(2); w3=b*C.P.invsqrt(3); w4=a/2
    d=L-2*a
    assert d.lo>0
    return {"endpoints_formal":X,"edges":{str(k):v for k,v in edges.items()},
            "fiber_nodes":nodes,"width":d.display(12),
            "triangle_trace":(6*w2*w2*w4).display(12),
            "all_eight_fifth_trace_unit_weights":factorial,
            "mixed_fifth_trace":(20*w2*w2*w3*w3*w4).display(12),
            "integrated_mixed_fifth_trace":(d*20*w2*w2*w3*w3*w4).display(12)}


def offset(w):
    c=k=0
    for j,b in enumerate(w):
        if b:c=3*c+2**j;k+=1
    return c,k

def direct_offset(w):
    return sum(2**j*3**sum(w[j+1:]) for j,b in enumerate(w) if b)

def travel(n,k,c,x):
    y=x
    for b in n:
        assert y%2==b
        y=(3*y+1)//2 if b else y//2
    assert y==(3**k*x+c)//(2**len(n))

def legal_seed(w,c,k):
    q=2**len(w)
    x=(-c*pow(3**k,-1,q))%q
    return x if x else q

def valuation(n,p):
    assert n
    i=0
    while n%p==0:n//=p;i+=1
    return i

def collatz():
    # Hypotheses: count-only phase erases all adjacent swaps;
    # CRT observer sees swaps iff at least one rail exceeds its valuation.
    swaps=0; checked=0; gaps=[]
    collisions={}
    # Exhaustive calibrated domain, not an asymptotic proof.
    for n in range(1,12):
        bins=defaultdict(list)
        for w in product((0,1),repeat=n):
            c,k=offset(w)
            assert c==direct_offset(w)
            travel(w,k,c,legal_seed(w,c,k))
            bins[k].append((c,w))
            for j in range(n-1):
                if w[j:j+2]!=(1,0):continue
                v=w[:j]+(0,1)+w[j+2:];cv,kv=offset(v)
                s=sum(w[j+2:]);delta=2**j*3**s
                assert kv==k and cv-c==delta
                assert valuation(delta,2)==j and valuation(delta,3)==s
                for h in range(5):
                    for r in range(5):
                        assert ((cv-c)%(2**h*3**r)==0)==(h<=j and r<=s)
                        checked+=1
                swaps+=1
        for k,rows in bins.items():
            assert len({c%2**n for c,w in rows})==len(rows)
    for n in [6,10,14]:
        k=n//2
        offsets=[offset(w)[0] for w in product((0,1),repeat=n) if sum(w)==k]
        assert len(offsets)==len(set(offsets))
        for h,r in [(2,2),(4,3),(6,4),(n,0),(0,n)]:
            cnt=Counter(c%(2**h*3**r) for c in offsets)
            pair=sum(v*(v-1)//2 for v in cnt.values())
            collisions[f"{n},{k};{h},{r}"]={"routes":len(offsets),"classes":len(cnt),
                                             "indistinguishable_pairs":pair}
    for h,r in [(0,0),(2,3),(5,4),(8,7)]:
        w=(0,)*h+(1,0)+(1,)*r;v=(0,)*h+(0,1)+(1,)*r
        c,k=offset(w);cv,kv=offset(v)
        assert cv-c==2**h*3**r and kv==k
        q=2**h*3**r
        assert c%q==cv%q and c%(2*q)!=cv%(2*q) and c%(3*q)!=cv%(3*q)
        gaps.append({"h":h,"r":r,"length":len(w),"delta":str(q),
                     "both_rails_blind":True,"either_next_rail_detects":True})
    # Independent exact character inner-product via counting CRT translations:
    # normalized trace of permutation offset difference is 0 unless identity.
    for q in [5,7,9,25,27,81]:
        for d in [0,1,4,3,9,q]:
            assert sum((x+d)%q==x for x in range(q))==q*int(d%q==0)
    # Stronger hostile pair: same fixed node, same CRT offset, SAME CRT
    # source and output endpoints, but opposite net descent.
    w=tuple(map(int,"01101101")); v=tuple(map(int,"01011101"))
    x,y=6390,18; q=108
    c,k=offset(w);cv,kv=offset(v)
    travel(w,k,c,x);travel(v,kv,cv,y)
    u=(3**k*x+c)//2**len(w);z=(3**kv*y+cv)//2**len(v)
    assert (c,cv,k,kv,u,z)==(638,746,5,5,6068,20)
    assert x%q==y%q and u%q==z%q and c%q==cv%q and u<x and z>y
    hostile={"q":q,"word1":"01101101","word2":"01011101",
             "offsets":[c,cv],"sources":[x,y],"outputs":[u,z],
             "source_residue":x%q,"output_residue":u%q,"offset_residue":c%q,
             "opposite_block_descent":True}
    return {"words_through_length":11,"hostile_descent_pair":hostile,"adjacent_swaps":swaps,"CRT_checks":checked,
            "collisions":collisions,"sharp_blindness_examples":gaps,
            "commutator_spectrum":"4 sin^2(pi r/q), permuted by unit 4^-1",
            "uniform_gap_refuted":"least positive eigenvalue <= 4*pi^2/q^2 -> 0"}

def exact_rank_update():
    # Independent rational stress identity using symmetric affine polynomial
    # banks with common parity. G(L) computed from exact monomial integrals.
    # Use even columns 1,x^2 (negative), 1+x^2 (positive) and A=2.
    A=Q(2); R=Q(3,7); L=2*R
    def gram(p,q):return sum(a*b*2*R**(i+j+1)/Q(i+j+1)
                          for i,a in p.items() for j,b in q.items())
    def boundary(p):return sum(a*R**i for i,a in p.items())
    ns=[{0:Q(1)},{2:Q(1)}];ps={0:Q(1),2:Q(1)}
    K=A+gram(ps,ps); z=[gram(p,ps) for p in ns]; b=boundary(ps)
    h=[boundary(p)-v*b/K for p,v in zip(ns,z)]
    for i,p in enumerate(ns):
        for j,q in enumerate(ns):
            dp,dq=boundary(p),boundary(q)
            # independently differentiate G-- - zz*/K via quotient rule
            deriv=dp*dq-(dp*b*z[j]+z[i]*dq*b)/K+z[i]*z[j]*b*b/K**2
            assert deriv==h[i]*h[j]
    return {"length":str(L),"positive_base":str(A),"boundary_residual":[str(x) for x in h],
            "rank_one_derivative_exact":True}

def main():
    data={"wavefront":wavefront(),"collatz":collatz(),"transport":exact_rank_update()}
    (HERE/"transport_probe.json").write_text(json.dumps(data,indent=2)+"\n")
    print("PASS",json.dumps({k:v for k,v in data.items() if k!="collatz"}),flush=True)
if __name__=="__main__": main()
