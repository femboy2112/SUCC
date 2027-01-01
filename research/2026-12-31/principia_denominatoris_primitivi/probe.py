"""Compact deterministic receipt; --full streams all exact marked records as JSONL."""
import sys,json,argparse,hashlib
from fractions import Fraction as F
from itertools import product
from math import gcd
from observational_succ.talisman_primitive_denominator import *
from observational_succ.talisman_causal_machine import cylinder
from observational_succ.talisman_primitive_compensation import alias
sys.set_int_max_str_digits(0)

def cv(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    return x

def encode(x):return json.dumps(cv(x),sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(encode(x).encode()).hexdigest()

def run(full,quick):
    sums={};details=[]
    def record(kind,data,summary=None):
        b=encode(data);h=hashlib.sha256(b.encode()).hexdigest()
        d=sums.setdefault(kind,dict(count=0,acc=hashlib.sha256()))
        d["count"]+=1;d["acc"].update(bytes.fromhex(h))
        if full:print(encode(dict(kind=kind,digest=h,record=data)))
        if summary is not None:details.append(dict(kind=kind,digest=h,summary=summary))
    for n in range(1,3 if quick else 6):
        for w in product((1,2,3,4),repeat=n):
            G=gamma_word(w);x=cylinder(G)["residue"];y=check_word(x,w)[-1]
            R=tuple(reverse_capacity(w,t) for t in (-1,1,3))
            assert tuple(a["denominator"] for a in R)==tuple(G["H"]//gcd(G["H"],y+t) for t in (-1,1,3))
            record("words",dict(x=x,y=y,word=w,reverse=R))
    for x in range(1,64 if quick else 2048,2):
        T=capacity_trace(x,16)
        for i,r in enumerate(T["rows"]):
            a,b=r["rails"]
            assert gcd(r["H"],gcd(a["residue"],b["residue"]))==1
            if i:
                prev=T["rows"][i-1];w=T["word"][:i]
                for j,t in enumerate((-1,1)):
                    G=gamma_word(w)
                    direct=F(G["C"]+G["P"]*t,G["H"])
                    assert direct.denominator==r["rails"][j]["denominator"]
                    assert reverse_capacity(w,t)["integer_suffix"]==r["rails"][j]["credit"]
        record("origins",T)
    for k in (1,4,12,32,64):
        T=capacity_trace(2**(k+1)-1,k)
        assert T["word"]==(1,)*k and T["reverse"][1]["integer_suffix"]==k
        record("moving",T,dict(k=k,origin=T["origin"],full_capacity=T["rows"][-1]["H"],
                              cancelling_denominator=T["rows"][-1]["rails"][1]["denominator"]))
    for x,n in [(1,24),(27,24),(703,24),(6171,48),(837799,64)]:
        T=capacity_trace(x,n);r=T["rows"][-1];B=F(r["C"],r["H"])+1
        R=bounded_relative_price(T,B)
        record("caps",dict(trace=T,price=R),dict(x=x,n=n,status=R["lattice_slice"]["status"],
                    cap=R["cap"],relative_cap=R["uniform_ratio_cap"],actual_ratio=None if R["lattice_slice"]["status"]!="compatible" else F(r["primitive_max"],R["lattice_slice"]["denominator"])))
    cases=[(1,12),(27,24),(703,24),(6171,24),(10087,48),(99991,48),(837799,64)]
    if quick:cases=[(1,6),(27,6)]
    for x,n in cases:
        T=denominator_capacity_history(x,n);Z=capacity_zappa(T,18);r=T["trace"]["rows"][-1]
        lanes=Z["screened_spectra"][0]
        if x==1:assert all(not v for row in lanes["before"] for v in row)
        record("histories",dict(history=T,zappa=Z),dict(x=x,n=n,y=r["state"],d=[a["denominator"] for a in r["rails"]],
            credit=[a["credit"] for a in r["rails"]],relative=r["full_pole_ratio"],normalized=r["normalized_full_pole"],
            screened_digest=digest(Z["screened_spectra"]),spectrum_digest=digest(Z["spectra"]),pairs=len(Z["events"])))
    for x,n,M in [(27,8,6),(703,12,12),(6171,16,18),(10087,16,30),(837799,24,18)]:
        A=alias(x,n,M,3);U,V=capacity_trace(x,n),capacity_trace(A["alias"],n)
        def res(T):return tuple(tuple(r["residue"] for r in a["rails"]) for a in T["rows"])
        assert U["word"]==V["word"] and res(U)==res(V) and U["weights"]!=V["weights"]
        record("aliases",dict(first=U,second=V,alias=A),dict(x=x,alias=A["alias"],n=n,M=M,
                      same_residues=True,same_ratio=False))
    # Same destination 5 on two genuinely different Gamma words.
    A,B=capacity_trace(3,1),capacity_trace(13,1)
    assert A["word"]!=B["word"] and A["rows"][-1]["state"]==B["rows"][-1]["state"]==5
    assert tuple(r["residue"] for r in A["rows"][-1]["rails"])==tuple(r["residue"] for r in B["rows"][-1]["rails"])
    record("parity_alias",dict(first=A,second=B),dict(origins=(3,13),target=5,words=(A["word"],B["word"])))
    out=dict(quick=quick,counts={k:dict(count=v["count"],digest=v["acc"].hexdigest()) for k,v in sums.items()},details=details)
    print(encode(dict(receipt=out)) if full else json.dumps(cv(out),sort_keys=True,indent=2))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");p.add_argument("--quick",action="store_true");a=p.parse_args();run(a.full,a.quick)
