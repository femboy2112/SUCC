"""Deterministic exact bipolar compatibility / signed adelic replay."""
import argparse,json,sys
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_adelic_convergence import *
from observational_succ.talisman_primitive_compensation import alias
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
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
    words=[];origins=[];stat=[];sparse=[];hist=[];aliases=[]
    for n in range(1,6):
        for w in product((1,2,3,4),repeat=n):
            B=bipolar_word(w);r=B["source_residue"];s=B["target_residue"]
            P=B["source_modulus"];H=B["target_modulus"]
            for k in (-2,-1,0,1,3):
                xs,v=direct(r+k*P,n);assert v==w and xs[-1]==s+k*H
            words.append(B)
    for x in range(1,8192,2):
        xs,w=direct(x,16);B=bipolar_word(w,x)
        assert B["target"]==xs[-1]
        first=0 if x==1 else next((r["clock"] for r in B["rows"] if not r["rank"]),None)
        origins.append(dict(origin=x,target=xs[-1],first_exhaustion=first,digest=digest(B)))
    for x,W,n in ((1,F(7,3),12),(27,30,14),(703,F(4221,6),24),(6171,F(12343,2),32)):
        A=static_adelic_model(x,W,n,12)
        q=dict(x=x,limit=W,start=n,errors=tuple(r["real_error"] for r in A["rows"]),
               defects=tuple(r["gamma_recurrence_defect"] for r in A["rows"]),digest=digest(A))
        if full:q["history"]=A
        stat.append(q)
    for n in (8,32,64,128,256):
        A=sparse_convergent_language(n);B=sparse_convergent_language(2*n)
        assert B["word"][:n]==A["word"] and B["real_partial"]-A["real_partial"]<A["real_tail_cap"]
        q=dict(n=n,markers=A["marker_count"],source=A["rows"][-1]["source"],
               target=A["rows"][-1]["target"],real_partial=A["real_partial"],
               real_tail=A["real_tail_cap"],word=A["word"],digest=digest(A))
        if full:q["history"]=A
        sparse.append(q)
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,24))]+[(10087,48),(99991,64),(837799,64),(670617279,64)]:
        A=adelic_history(x,n);Z=signed_rail_zappa(A,18);xs,w=direct(x,n)
        assert A["fibers"]["target"]==xs[-1]
        P=polynomial_channel(A,((2,0,1),(1,1,-2),(0,2,1)))
        assert P["universal_compatible"]
        q=dict(x=x,n=n,terminal=xs[-1],distinct=A["distinct_length"],
            sums=A["sums"],absolute=A["absolute"],symmetric=A["rows"][-1]["symmetric"],
            antisymmetric=A["rows"][-1]["antisymmetric"],local=A["rows"][-1]["normalized_height"],
            fiber_rank=A["fibers"]["rows"][-1]["rank"],primitive=tuple(z["new_rails"] for z in A["rows"]),
            outer=Z["outer"],diagonal=Z["diagonal"],antisymmetric_square=Z["antisymmetric_square"],
            spectrum=Z["spectra"],digest=digest((A,Z,P)))
        if full:q.update(history=A,zappa=Z,polynomial=P)
        hist.append(q)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,48,18)):
        B=alias(x,n,M,3);A=adelic_history(x,n);C=adelic_history(B["alias"],n)
        Z=signed_rail_zappa(A,M);W=signed_rail_zappa(C,M)
        assert A["fibers"]["tower"]["gamma"]==C["fibers"]["tower"]["gamma"]
        assert Z["native"]["native"]["native"]["native"]["reports"]==W["native"]["native"]["native"]["native"]["reports"]
        assert A["sums"]==C["sums"] and Z["spectra"]==W["spectra"]
        shift=B["alias"]-x
        assert all(z["new_rails"][j]["value"]-r["new_rails"][j]["value"]==shift
                   for r,z in zip(A["rows"],C["rows"]) for j in (0,1))
        assert A["native"]["distinct_admittance"]!=C["native"]["distinct_admittance"]
        q=dict(x=x,lift=B["alias"],n=n,M=M,same_reports=True,same_gamma=True,
               same_signed_spectrum=True,shift=shift,admittance=(A["native"]["distinct_admittance"],C["native"]["distinct_admittance"]),
               digest=digest((A,C,Z,W)))
        if full:q.update(history=(A,C),zappa=(Z,W))
        aliases.append(q)
    out=dict(words=dict(count=len(words),digest=digest(words)),
             origins=dict(count=len(origins),digest=digest(origins)),static=stat,sparse=sparse,histories=hist,aliases=aliases)
    if full:out.update(words_full=words,origins_full=origins)
    return cv(out)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
