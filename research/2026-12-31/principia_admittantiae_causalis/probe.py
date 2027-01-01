"""Deterministic exact native admittance/cylinder compression replay."""
import argparse,json,sys
from hashlib import sha256
from itertools import product
from fractions import Fraction as F
from observational_succ.talisman_causal_admittance import *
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
    aperture=[];scans=[];shells=[];family=[];hist=[];aliases=[]
    for j in (0,4,5,6,9,10,11,12,13,14,15):
        B=shell_bound(j);low=0;high=set()
        for x in range(1,B["aperture"],2):
            xs,w=direct(x,B["clock"])
            if sum(w)<=5*B["m"]:low+=1
            else:
                assert xs[-1]<=B["high_roof"];high.add(xs[-1])
        assert low==B["low"] and len(high)<=B["high"]
        aperture.append(dict(shell=B,observed_low=low,distinct_high_outputs=len(high),high_digest=digest(sorted(high))))
    for j in range(0,161):
        B=shell_bound(j);shells.append(B)
    for x in range(1,8192,2):
        xs,w=direct(x,24);seen=set();pre=[]
        for y in xs[:-1]:
            if y in seen:break
            seen.add(y);pre.append(y)
        R=native_window(pre);scans.append(dict(x=x,turns=len(pre),harmonic=R["harmonic"],M=R["tail_M"],digest=digest(R)))
    for r in range(1,10):
        A=zero_digit_neutral_family(r);xs,w=direct(A["origin"],A["k"]+A["l"])
        assert xs==A["states"] and w==(1,)*A["k"]+(2,)*A["l"]
        q=dict(r=r,origin=A["origin"],k=A["k"],l=A["l"],exhaustion=A["source_exhaustion"],
               mass=A["mass"],peak=A["peak_scale"],first_neutral=A["first_neutral"],digest=digest(A))
        if full:q["history"]=A
        family.append(q)
    for x,n in [(x,n) for x,n in product((1,3,27,233,703,6171),(12,24))]+[(10087,48),(99991,64),(837799,64),(670617279,64)]:
        A=primitive_admittance(x,n);Z=admittance_zappa(A,18);xs,w=direct(x,n)
        assert A["source"]["raw_sources"]==xs[:-1]
        d=A["distinct_length"]
        q=dict(x=x,n=n,terminal=xs[-1],distinct=d,first_repeat=A["source"]["repeat"],
               harmonic=A["distinct"]["harmonic"],harmonic_cap=A["distinct"]["harmonic_cap"],
               mass=A["distinct_mass"],gain=A["distinct_gain"],admittance=A["distinct_admittance"],
               raw_mass=A["raw_mass"],raw_admittance=A["raw_admittance"],active_admittance=A["active_admittance"],
               normalized_primitive=tuple(r["normalized_primitive"] for r in A["rows"]),
               spectra=Z["spectra"],digest=digest((A,Z)))
        if full:q.update(history=A,zappa=Z)
        hist.append(q)
    for x,n,M in ((27,12,6),(703,24,12),(6171,32,18),(10087,32,30),(837799,48,18)):
        B=alias(x,n,M,3);A=primitive_admittance(x,n);C=primitive_admittance(B["alias"],n)
        Z=admittance_zappa(A,M);W=admittance_zappa(C,M)
        assert Z["native"]["native"]["native"]["reports"]==W["native"]["native"]["native"]["reports"]
        assert A["source"]["source"]["gamma"]==C["source"]["source"]["gamma"]
        assert A["distinct_admittance"]!=C["distinct_admittance"]
        assert A["distinct_mass"]==C["distinct_mass"] # Q determined by word, not heights!
        q=dict(x=x,lift=B["alias"],n=n,M=M,same_reports=True,same_gamma=True,
               mass=A["distinct_mass"],admittance=(A["distinct_admittance"],C["distinct_admittance"]),
               gain=(A["distinct_gain"],C["distinct_gain"]),digest=digest((A,C,Z,W)))
        if full:q.update(history=(A,C),zappa=(Z,W))
        aliases.append(q)
    out=dict(apertures=aperture,scans=dict(count=len(scans),digest=digest(scans)),
             shells=dict(count=len(shells),digest=digest(shells)),family=family,
             histories=hist,aliases=aliases,harmonic_cap=harmonic_tail(),
             tail_caps=tuple((m,harmonic_tail(m)) for m in (0,1,2,4,8,16,32,64,128)))
    if full:out.update(scans_full=scans,shells_full=shells)
    return cv(out)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
