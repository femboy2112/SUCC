"""Exact finite holdouts, including declared cover and nonauthentic controls."""
import argparse
from dataclasses import fields,is_dataclass
from fractions import Fraction as F
from hashlib import sha256
import json
from math import gcd
from random import Random
import sys
from observational_succ.talisman_solenoidal_flux import *
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_activation import power_age,alias_safe_age
from observational_succ.talisman_holography import integer_power,native_boundary
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control,history
from observational_succ.talisman_realization import realize,completion_seam_control
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_pascal_growth import native_pair
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)


def digest(x):
    h=sha256()
    def b(tag,v):h.update(tag+len(v).to_bytes(8,"big")+v)
    def walk(v):
        if v is None:h.update(b"N")
        elif isinstance(v,bool):h.update(b"T" if v else b"F")
        elif isinstance(v,int):b(b"-" if v<0 else b"+",abs(v).to_bytes((abs(v).bit_length()+7)//8,"big"))
        elif isinstance(v,F):h.update(b"R");walk(v.numerator);walk(v.denominator)
        elif isinstance(v,str):b(b"S",v.encode())
        elif is_dataclass(v):h.update(b"C");walk(type(v).__name__);walk(tuple((f.name,getattr(v,f.name)) for f in fields(v)))
        elif isinstance(v,dict):h.update(b"D");walk(tuple(sorted(v.items(),key=lambda p:str(p[0]))))
        elif isinstance(v,(tuple,list)):h.update(b"L");h.update(len(v).to_bytes(8,"big"));[walk(z) for z in v]
        else:raise TypeError(type(v))
    walk(x);return h.hexdigest()


def serial(v):
    if is_dataclass(v):return {f.name:serial(getattr(v,f.name)) for f in fields(v)}
    if isinstance(v,dict):return {str(k):serial(x) for k,x in v.items()}
    if isinstance(v,(tuple,list)):return [serial(x) for x in v]
    if isinstance(v,F):return str(v)
    return v


def brackets(intervals):
    intervals=tuple(intervals)
    return [sum(a for a,b in intervals),sum(b for a,b in intervals)]


def native(X,full):
    o=Overlap.replay(certified_bank(X));B=o.start;N=B;K=4;L=integer_power(B,9,20)
    t=power_age(B,41,20);fast=alias_safe_age(B,K);hi=max(t,fast)
    assert B+N-1+hi<=o.end
    lock=literal_force_lock(o,16,N-1+hi);s,i=seam_control(o);c=completion_seam_control(o,2)
    cases=[]
    for name,tape in (("literal",source_states(o)),("wrong_entry",lock.scaled),("primary_seam",s),("completion_seam",c)):
        print(X,name,file=sys.stderr,flush=True)
        R=realize(o,2,scaled=tape);MT=completed_words(o,2,scaled=tape);H=history(o,2,scaled=tape)
        assert (R.completed.integer,R.completed.completed,R.completed.carry)==(MT.integer,MT.completed,MT.carry)
        assert bool(R.origin[1][0])==(name!="literal") and not any(R.origin[1][1:])
        if name=="primary_seam": assert i in H.seam_starts
        if name=="completion_seam":assert R.completed.carry[0]==1
        boundary=native_boundary(o,B,11,5,scaled=tape)
        raw={"RC":R,"MT":MT,"history":H,"boundary":boundary,"pair":native_pair(o,B,hi,tape),"taps":o.taps,"tape":tape}
        regimes=[]
        # Both ages tested for authentic and lock; seam controls on slow age.
        for tag,age in (("slow",t),("alias_safe",fast)) if name in ("literal","wrong_entry") else (("slow",t),):
            a=native_flux(o,B,N,age,K,L,scaled=tape,grid=2048)
            for r in a["birth_rows"]:
                n=r.n+age;lo,up=r.completed
                w=MT.completed[n-o.start];x=(256*lo).__floor__();y=(256*up).__floor__()
                assert any(v%256==w for v in range(x,y+1))
            if name=="wrong_entry":assert a["actual"][0]>F(9*K,10)
            assert all(not any(r["pure_descends"]) for r in a["modes"])
            A=a["modes"];ns=len(A[0]["origin_bands"])
            report={"age":age,"label":tag,"actual":a["actual"][:2],
                "origin_shells":tuple(brackets(q["origin_bands"][j] for q in A) for j in range(ns)),
                "birth_shells":tuple(brackets(q["birth_bands"][j] for q in A) for j in range(ns)),
                "rank_increments":a["rank_increments"],"max_primary_fiber":a["max_primary_fiber"],
                "trace_shells":tuple(K*x for x in a["trace_shells"]),"occupancy":a["occupancy"],
                "bound":sum(q["upper"] for q in A),"coarse_bound":sum(q["coarse_upper"] for q in A),
                "affine_mean":brackets(q["affine"]["mean"] for q in A),
                "affine_slope":brackets(q["affine"]["slope"] for q in A),
                "affine_weighted_slope_upper":sum(q["affine"]["d1"]*q["affine"]["slope"][1] for q in A),
                "affine_second_debt":sum(q["affine"]["d2"] for q in A),
                "affine_bound":sum(q["affine"]["upper"] for q in A),
                "digest":digest(a)}
            if full:report["full"]=a
            regimes.append(report)
        item={"name":name,"origin_nonzero":bool(R.origin[1][0]),"carry_count":sum(bool(x) for x in MT.carry),
              "raw_digest":digest(raw),"regimes":regimes}
        if full:item["raw"]=raw
        cases.append(item)
    return {"X":X,"B":B,"N":N,"K":K,"L":L,"aperture":aperture(X),"overlap":o.N,
            "v3_D":v3(o.D),"Q":str(o.Q),"bank":tuple(p.p for p in o.ports),"cases":cases}


def pure():
    rng=Random(291229);rows=[]
    for m in range(9):
        for _ in range(75):
            p=tuple(rng.randrange(-999,1000) for _ in range(2))
            l=eisenstein_label(p,m);r=representative(l,m)
            x,y=p[0]-r[0],p[1]-r[1]
            for j in range(m):
                assert (x+y)%3==0
                x,y=(2*x-y)//3,(x+y)//3
            assert eisenstein_label(p,m+1) in lift_children(l,m)
            rows.append((m,p,l,r,lift_children(l,m)))
    ts=[]
    for _ in range(71):
        v=tuple(tuple(F(rng.randrange(-25,26),rng.randrange(1,20)) for _ in range(2)) for j in range(3))
        ts.append((v,ternary_fourier(v)))
    return {"cover_checks":len(rows),"three_sheet_checks":len(ts),"cover_digest":digest(rows),"ternary_digest":digest(ts)}


def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(serial({"pure":pure(),"native":[native(X,a.full) for X in (1328,1856,2464)]}),sort_keys=True,indent=2))
if __name__=="__main__":main()
