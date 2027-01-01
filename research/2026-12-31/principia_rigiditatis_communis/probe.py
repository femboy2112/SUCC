"""Deterministic exact native dual shadows and denominator spectrum replay."""
import argparse,json,sys
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from observational_succ.talisman_common_mode_rigidity import *
from observational_succ.talisman_causal_machine import cylinder
from observational_succ.talisman_primitive_compensation import alias
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def digest(x):
    return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def plus(x,n):
    xs=[x];w=[]
    for _ in range(n):
        y=3*x+1;a=0
        while y%2==0:y//=2;a+=1
        w.append(a);xs.append(y);x=y
    return tuple(xs),tuple(w)

def minus(z,n):
    z=F(z);xs=[z];w=[]
    for _ in range(n):
        y=3*z-1;a=0
        assert y and y.denominator%2
        while y.numerator%2==0:y/=2;a+=1
        assert a>0
        w.append(a);xs.append(y);z=y
    return tuple(xs),tuple(w)

def run(full):
    words=[];origins=[];bounded=[];hist=[];aliases=[];locks=[]
    for n in range(1,6):
        for w in product((1,2,3,4),repeat=n):
            G=gamma_word(w);r=cylinder(G)["residue"]
            A=lattice_shadow(r,w,1,1)
            xs,v=minus(A["source"],n)
            assert v==w and xs[-1]==A["target"]
            assert A["source"]==2*G["P"]-r
            words.append(dict(word=w,x=r,shadow=A["source"],target=A["target"],digest=digest(A)))
    for x in range(1,8192,2):
        xs,w=plus(x,16);G=gamma_word(w);T=terminal_anchor(x,w,1);U=terminal_anchor(x,w,3)
        assert minus(T["source"],16)[1]==minus(U["source"],16)[1]==w
        assert U["denominator"]==3**16
        assert T["denominator"]==G["H"]//gcd(G["H"],xs[-1]+1)
        origins.append(dict(x=x,terminal=xs[-1],q1=T["denominator"],q3=U["denominator"],digest=digest((T,U))))
    for x,n in product((1,3,27,233,703,6171,837799),(12,24,48)):
        xs,w=plus(x,n);G=gamma_word(w);S=F(G["C"],G["H"])
        R=bounded_shadow(x,w,S+1)
        q=dict(x=x,n=n,status=R["status"],cap=R["cap"],upper_q=R["upper_q"],lower_q=R["lower_q"],digest=digest(R))
        if R["status"]=="compatible":
            assert minus(R["source"],n)[1]==w
            q.update(denominator=R["denominator"],terminal=R["terminal"],error=R["error"],next_positive=R["real_next_positive"])
        if full:q["history"]=R
        bounded.append(q)
    for x in (1,3,27,703,6171,837799):
        xs,w=plus(x,32)
        for z in (F(1),F(3,5),F(27,7),F(1,2),F(2)):
            T=rational_lock(x,w,z);locks.append(dict(x=x,z=z,matched=T["matched"],digest=digest(T)))
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,24))]+[(10087,48),(99991,64),(837799,64),(670617279,64)]:
        A=common_mode_history(x,n);Z=denominator_zappa(A,18);xs,w=plus(x,n)
        assert minus(A["anchors"][1]["source"],n)[1]==w
        q=dict(x=x,n=n,terminal=xs[-1],distinct=A["distinct_length"],
               shadows=tuple(r["shadows"] for r in A["rows"]),integer_companion=A["rows"][-1]["integer_companion"],
               anchors=tuple((t["anchor"],t["source"],t["denominator"],t["k"]) for t in A["anchors"]),
               bounded=A["bounded"]["status"],spectrum=Z["spectra"],digest=digest((A,Z)))
        if full:q.update(history=A,zappa=Z)
        else:
            q["shadows_digest"]=digest(q.pop("shadows"));q["spectrum_digest"]=digest(q.pop("spectrum"))
        hist.append(q)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,48,18)):
        B=alias(x,n,M,3);A=common_mode_history(x,n);C=common_mode_history(B["alias"],n)
        Z=denominator_zappa(A,M);W=denominator_zappa(C,M)
        assert A["native"]["fibers"]["tower"]["gamma"]==C["native"]["fibers"]["tower"]["gamma"]
        assert Z["native"]["native"]["native"]["native"]["native"]["reports"]==W["native"]["native"]["native"]["native"]["native"]["reports"]
        assert tuple(t["source"] for t in A["anchors"])==tuple(t["source"] for t in C["anchors"])
        assert Z["weights"]==W["weights"] and Z["spectra"]==W["spectra"]
        assert A["native"]["native"]["distinct_admittance"]!=C["native"]["native"]["distinct_admittance"]
        q=dict(x=x,lift=B["alias"],n=n,M=M,same_report=True,same_shadow_sources=True,same_denominator_spectra=True,
               admittance=(A["native"]["native"]["distinct_admittance"],C["native"]["native"]["distinct_admittance"]),
               digest=digest((A,C,Z,W)))
        if full:q.update(history=(A,C),zappa=(Z,W))
        aliases.append(q)
    out=dict(words=dict(count=len(words),digest=digest(words)),origins=dict(count=len(origins),digest=digest(origins)),
             bounded=bounded,locks=locks,histories=hist,aliases=aliases)
    if full:out.update(words_full=words,origins_full=origins)
    return cv(out)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
