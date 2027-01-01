"""Exact compact receipt; --full streams each complete native marked record."""
import sys,json,argparse,hashlib
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_retrograde_compensation import *
from observational_succ.talisman_causal_machine import cylinder,gamma_word
from observational_succ.talisman_primitive_compensation import alias
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def encode(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def dig(x):return hashlib.sha256(encode(x).encode()).hexdigest()

def integer_count(w,t):
    c=0
    for a in reversed(w):
        q=2**a*t+1
        if q%3:break
        t=q//3;c+=1
    return c

def validate(T):
    w=T["native"]["word"]
    for i,r in enumerate(T["transitions"]):
        c=integer_count(w[:i],r["old_sign"]) if i else 0
        cn=integer_count(w[:i+1],r["new_sign"])
        assert (c,cn)==(r["old_credit"],r["new_credit"])
        assert min(c,cn-1)==len(r["shared_clocks"])

def run(full,quick):
    sums={};details=[]
    def record(kind,data,summary=None):
        b=encode(data);h=hashlib.sha256(b.encode()).hexdigest()
        d=sums.setdefault(kind,dict(count=0,acc=hashlib.sha256()))
        d["count"]+=1;d["acc"].update(bytes.fromhex(h))
        if full:print(encode(dict(kind=kind,digest=h,record=data)))
        if summary is not None:details.append(dict(kind=kind,digest=h,summary=summary))
    for eta,a in product((-1,1),range(1,33 if quick else 513)):
        A=anchor_offset(eta,a);actual=A["rebased_anchor"]-eta
        assert A["depth"]==(None if not actual else vp(actual,3))
        record("offsets",A)
    for n in range(1,3 if quick else 6):
        for w in product((1,2,3,4),repeat=n):
            x=cylinder(gamma_word(w))["residue"];T=retrograde_trace(x,n);validate(T)
            assert T["native"]["word"]==w
            record("words",T)
    for x in range(1,64 if quick else 2048,2):
        T=retrograde_trace(x,16);validate(T);record("origins",T)
    for k in (3,8,16,32):
        for a,y in ((4,1+2*3**k),(7,2*3**k-1)):
            B=backwards_native(y,k,a);T=retrograde_trace(B["origin"],k);validate(T);r=T["transitions"][-1]
            assert r["old_credit"]==1 and r["new_credit"]==k and len(r["shared_clocks"])==1
            record("resonances",dict(family=B,trace=T),dict(k=k,a=a,origin=B["origin"],terminal=y,
               old=r["old_credit"],new=r["new_credit"],shared=len(r["shared_clocks"]),cross=r["cross_overlap"],
               unlocked=len(r["unlocked_clocks"]),rebased_anchor=r["offset"]["rebased_anchor"]))
    for k in (1,4,12,32,64):
        T=retrograde_trace(2**(k+1)-1,k);validate(T)
        assert all(r["case"]=="homogeneous" for r in T["transitions"][1:])
        record("homogeneous",T,dict(k=k,origin=T["origin"],final_shared_path=T["transitions"][-1]["shared_path"]))
    for m in range(1,17 if quick else 65):
        S=path_spectrum(m)
        assert S["normalized_trace"]==F(m*m-1,6*m*m)
        assert path_spectrum(m+1)["rz2"]-2*S["rz2"]+path_spectrum(m-1)["rz2"]==F(1,m*m)
        record("paths",S)
    cases=[(1,12),(27,24),(703,24),(6171,24),(10087,48),(99991,48),(837799,64)]
    if quick:cases=[(1,6),(27,6)]
    for x,n in cases:
        T=retrograde_history(x,n);Z=retrograde_zappa(T,18);R=T["trace"];validate(R)
        if x==1:assert R["primitive_traffic"]==0 and all(not w for row in Z["weights"] for w in row)
        record("histories",dict(history=T,zappa=Z),dict(x=x,n=n,pairs=len(Z["events"]),
                variation=R["primitive_variation"],traffic=R["primitive_traffic"],
                cross_max=max(r["cross_overlap"] for r in R["transitions"]),
                shared_max=max(len(r["shared_clocks"]) for r in R["transitions"]),
                unlocked_max=max(len(r["unlocked_clocks"]) for r in R["transitions"]),spectrum_digest=dig(Z["spectra"])))
    for x,n,M in ((27,8,6),(703,12,12),(6171,16,18),(10087,16,30),(837799,24,18)):
        A=alias(x,n,M,3);U,V=retrograde_trace(x,n),retrograde_trace(A["alias"],n)
        def marks(T):return tuple((r["old_credit"],r["new_credit"],r["shared_clocks"],r["unlocked_clocks"],r["offset"]) for r in T["transitions"])
        assert marks(U)==marks(V) and U["weights"]!=V["weights"]
        record("aliases",dict(first=U,second=V,alias=A),dict(x=x,alias=A["alias"],n=n,same_credit=True,same_weights=False))
    out=dict(quick=quick,counts={k:dict(count=v["count"],digest=v["acc"].hexdigest()) for k,v in sums.items()},details=details)
    print(encode(dict(receipt=out)) if full else json.dumps(cv(out),sort_keys=True,indent=2))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");p.add_argument("--quick",action="store_true");a=p.parse_args();run(a.full,a.quick)
