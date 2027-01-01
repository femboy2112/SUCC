"""Exact deterministic replay, full inherited marks via --full."""
import argparse,json,sys
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_causal_impedance import *
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [cv(v) for v in x]
    return x

def digest(x):
    return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def direct(x,n):
    xs=[x];w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)

def run(full):
    origins=[];languages=[];rank=[];hist=[];aliases=[];incompatible=[]
    for x in range(1,8192,2):
        xs,w=direct(x,16);T=cylinder_tower(w,x)
        assert T["residue"]==x
        at=next((r["clock"] for r in T["rows"] if r["quotient"]==0),0)
        assert all(r["digit"]==0 for r in T["rows"][at:]) if at else x==1
        origins.append(dict(x=x,first_exhaustion=0 if x==1 else at,word=w,terminal=xs[-1],digest=digest(T)))
    for n in range(1,6):
        for w in product((1,2,3,4),repeat=n):
            T=cylinder_tower(w);x=T["residue"];m=T["modulus"]
            assert direct(x,n)[1]==direct(x+m,n)[1]==w
            languages.append(T)
    for n in (8,32,64,128):
        A=cylinder_tower((1,)*n);B=noninteger_language(n)
        assert A["residue"]==2**(n+1)-1
        assert direct(B["tower"]["residue"],n)[1]==B["tower"]["gamma"]["word"]
        incompatible.append(dict(n=n,all_ones=A["residue"],adaptive=B["tower"]["residue"],
                                 adaptive_word=B["tower"]["gamma"]["word"],digest=digest((A,B))))
    for L,m,stride in product((1,2,7,64,2048),(1,2,5,16,64),(1,7)):
        xs=tuple(2*(L+stride*j)+1 for j in range(m))
        R=rank_envelope(xs[::-1]);rank.append(R)
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,24))]+[(10087,48),(99991,64),(837799,64),(670617279,64)]:
        R=response_history(x,n);Z=response_zappa(R,18);xs,w=direct(x,n)
        assert R["raw_sources"]==xs[:-1] and R["gain"]==F(2**sum(w)*xs[-1],3**n*x)
        first=0 if x==1 else next(r["clock"] for r in R["tower"]["rows"] if r["quotient"]==0)
        q=dict(x=x,n=n,terminal=xs[-1],merger=R["merger"],repeat=R["repeat"],
               first_exhaustion=first,word=w,post_exhaustion_word=w[first:],
               rank=R["rank"],pressure=[gamma_pressure(R,e) for e in (F(1,10),F(1),F(10))] if R["rank"] else [],raw_square=R["raw_square"],active_square=R["active_square"],
               pp=R["pp_bridge"],gain=R["gain"],drive=R["normalized_drive"],
               rz=Z["spectra"],digest=digest((R,Z)))
        if full:q.update(history=R,zappa=Z)
        hist.append(q)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,48,18)):
        A=alias(x,n,M,3);R=response_history(x,n);S=response_history(A["alias"],n)
        Z=response_zappa(R,M);W=response_zappa(S,M)
        assert Z["native"]["native"]["reports"]==W["native"]["native"]["reports"]
        assert R["source"]["gamma"]==S["source"]["gamma"] and R["gain"]>S["gain"]
        assert R["raw_square"]>S["raw_square"]
        q=dict(x=x,lift=A["alias"],n=n,M=M,same_reports=True,same_gamma=True,
               gain=[R["gain"],S["gain"]],square=[R["raw_square"],S["raw_square"]],
               digest=digest((R,S,Z,W)))
        if full:q.update(history=(R,S),zappa=(Z,W))
        aliases.append(q)
    out=dict(origins=dict(count=len(origins),digest=digest(origins)),
             languages=dict(count=len(languages),digest=digest(languages)),
             rank=dict(count=len(rank),digest=digest(rank)),
             incompatible=incompatible,histories=hist,aliases=aliases)
    if full:out.update(origins_full=origins,languages_full=languages,rank_full=rank)
    return cv(out)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
