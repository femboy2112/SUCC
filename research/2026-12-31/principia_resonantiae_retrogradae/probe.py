"""Exact source/density/resonance probes. --full streams complete marked JSONL."""
import sys,json,argparse,hashlib
from fractions import Fraction as F
from itertools import product
from observational_succ.talisman_retrograde_resonance import *
from observational_succ.talisman_retrograde_compensation import backwards_native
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
def actual(x):
    a,y=odd_arrow(x)
    if x<=1 or x%3==0 or y==1:return None
    eta=-1 if x%3==1 else 1;sig=1 if a%2 else -1
    c=vp(x+eta,3);U=vp(y+sig,3)-1-c
    return (eta,a,c,U) if U>=1 else None
def validate(T):
    for i,r in enumerate(T["rows"]):
        R=r["parent"];x=R["parent_source"]["state"];v=actual(x)
        should=bool(v and i>v[2] and min(i-v[2],v[3])>=1)
        assert should==r["live_revelation"]
        if should:
            assert r["formal_unlock"]==min(i-v[2],v[3])
            assert (R["old_sign"],R["letter"],R["old_credit"])==v[:3]
        for l in r["lifetime"]:
            assert i+1<=l["deadline"]
def run(full,quick):
    sums={};details=[]
    def rec(kind,data,summary=None):
        h=dig(data);a=sums.setdefault(kind,dict(count=0,acc=hashlib.sha256()));a["count"]+=1;a["acc"].update(bytes.fromhex(h))
        if full:print(encode(dict(kind=kind,digest=h,record=data)))
        if summary is not None:details.append(dict(kind=kind,digest=h,summary=summary))
    for eta,c,s in product(SIGNS,range(1,3 if quick else 5),range(1,4 if quick else 9)):
        a=(1 if eta==1 else 2)+3**c;C=resonance_cylinder(eta,a,s);R=six_refinement(C)
        for z in R["children"]:
            x=z["residue"]+z["modulus"];v=actual(x)
            assert v[:3]==(eta,a,c) and v[3]>=s
            assert (v[3]>=s+1)==z["deeper_revelation"]
        rec("six_lifts",R)
    for r,s in product(range(1,3 if quick else 5),range(1,4 if quick else 9)):
        D=density_certificate(r,s,3);K=resonance_tail(r,s)
        assert D["upper"]<=D["coarse"] and D["coarse"]/2<=F(1,2**K["first_shell"])
        rec("density",dict(density=D,tail=K),dict(r=r,s=s,J=K["first_shell"],coarse=D["coarse"],primitive_cap=K["primitive_cap"]) if (r,s) in ((1,1),(2,1),(3,1),(1,4)) else None)
    for lo,hi in ((1,2048),(1729,8192),(8192,16384),(16384,32768)):
        V=[v for x in range(lo|1,hi,2) if (v:=actual(x)) is not None]
        for r,s in product((1,2,3),range(1,5)):
            C=cylinder_count(lo,hi,r,s)
            assert C["count"]==sum(v[2]>=r and v[3]>=s for v in V)
            rec("counts",C)
    for n in range(1,3 if quick else 6):
        for w in product((1,2,3,4),repeat=n):
            x=cylinder(gamma_word(w))["residue"];T=resonance_trace(x,n);assert T["native"]["native"]["word"]==w
            validate(T);rec("words",T)
    for x in range(1,64 if quick else 2048,2):
        T=resonance_trace(x,16);validate(T);rec("origins",T)
    for c,eta in product(range(1,5),SIGNS):
        a=(1 if eta==1 else 2)+3**c;k=c+7;y=1+2*3**k if a%2==0 else 2*3**k-1
        B=backwards_native(y,k,a);T=resonance_trace(B["origin"],k);validate(T);R=T["rows"][-1]
        assert R["live_revelation"] and R["formal_unlock"]==6 and R["residual"]["ternary_depth"]==c
        rec("families",dict(family=B,trace=T),dict(c=c,a=a,k=k,eta=eta,origin=B["origin"],target=y,unlocked=R["formal_unlock"],charge=R["charge"],relative=R["primitive_charge"]))
    cases=[(1,12),(27,32),(18207,24),(23679,32),(20487,24),(27311,32),(30731,32),(837799,64)]
    if quick:cases=[(1,6),(18207,16)]
    for x,n in cases:
        T=resonance_history(x,n);Z=resonance_zappa(T,18);validate(T["trace"])
        if x==1:assert all(not sum(w) for w in Z["weights"])
        rec("histories",dict(history=T,zappa=Z),dict(x=x,n=n,pairs=len(Z["events"]),
              revelations=sum(r["live_revelation"] for r in T["trace"]["rows"]),moment=T["trace"]["primitive_moment"],
              spectrum_digest=dig(Z["spectra"])))
    for x,n,M in ((27,8,6),(703,12,12),(18207,8,6),(20487,8,18),(27311,8,30)):
        A=alias(x,n,M,3);U,V=resonance_trace(x,n),resonance_trace(A["alias"],n)
        assert tuple(r["formal_unlock"] for r in U["rows"])==tuple(r["formal_unlock"] for r in V["rows"])
        rec("aliases",dict(first=U,second=V,alias=A),dict(x=x,alias=A["alias"],n=n,same_unlock=True,same_weights=U["weights"]==V["weights"]))
    rec("zeta",zeta_scalar_bridge(),zeta_scalar_bridge())
    out=dict(quick=quick,counts={k:dict(count=v["count"],digest=v["acc"].hexdigest()) for k,v in sums.items()},details=details)
    print(encode(dict(receipt=out)) if full else json.dumps(cv(out),sort_keys=True,indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");p.add_argument("--quick",action="store_true");a=p.parse_args();run(a.full,a.quick)
