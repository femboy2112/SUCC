"""Exact birth-bank/corridor holdouts, compact binary provenance digests."""
import argparse,hashlib,json,sys
from dataclasses import fields,is_dataclass
from fractions import Fraction as F
from math import isqrt
from observational_succ.talisman_activation import (
    alias_safe_age,power_age,gap,finite_pressure,corridor,corridor_distance,
    tail_intervals,energy_intervals,quantized_intervals,mode_bounds,native_birth_bank,
)
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control,history
from observational_succ.talisman_realization import realize,completion_seam_control
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_logarithm import log_transport
from observational_succ.talisman_pascal_growth import native_pair

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def digest(x):
    """Canonical typed binary digest; large carried integers never stringify."""
    h=hashlib.sha256()
    def blob(tag,b):
        h.update(tag);h.update(len(b).to_bytes(8,"big"));h.update(b)
    def visit(v):
        if v is None:h.update(b"0")
        elif isinstance(v,bool):h.update(b"T" if v else b"F")
        elif isinstance(v,int):blob(b"-" if v<0 else b"+",abs(v).to_bytes((abs(v).bit_length()+7)//8,"big"))
        elif isinstance(v,F):h.update(b"R");visit(v.numerator);visit(v.denominator)
        elif isinstance(v,str):blob(b"S",v.encode())
        elif is_dataclass(v):
            h.update(b"C");visit(type(v).__name__);visit(tuple((f.name,getattr(v,f.name)) for f in fields(v)))
        elif isinstance(v,dict):
            h.update(b"D");visit(tuple(sorted(v.items(),key=lambda x:str(x[0]))))
        elif isinstance(v,(list,tuple)):
            h.update(b"L");h.update(len(v).to_bytes(8,"big"))
            for w in v:visit(w)
        else:raise TypeError(type(v))
    visit(x);return h.hexdigest()

def unpack(x):
    if is_dataclass(x):return {f.name:unpack(getattr(x,f.name)) for f in fields(x)}
    if isinstance(x,dict):return {str(k):unpack(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [unpack(v) for v in x]
    return x

def pure(B,K,full):
    print("birth",B,file=sys.stderr,flush=True)
    vals,marks=tail_intervals(B,B,0,4)
    out=[]
    for label,t in (("newborn",0),("slow",power_age(B)),("alias_safe",alias_safe_age(B,K))):
        rel=tuple((16**t*a,16**t*b) for a,b in vals)
        P=finite_pressure(B,B,t,K,4)
        E=energy_intervals(rel,K,4096)
        assert max(P[1],E[0])<=min(P[2],E[1])
        cuts=tuple((N,*finite_pressure(B,N,t,K,4)[1:3]) for N in (1,max(2,B//16),B//4,B))
        C=F(16**t,B*B)
        # Exact frequency leakage control on a smaller calibrated sub-bank.
        q=quantized_intervals(rel[:min(B,127)]);g=gap(B,len(q[0]),t,4)
        if K*g.high<=F(1,2):
            band=corridor(g,K,max(1,isqrt(B)))
            _,r=mode_bounds(q,K,tuple(i for i in range(g.N) if i not in band.indices),2048,direction=1)
            assert sum(x[-2] for x in r)<=band.leakage_bound
            for row in r:
                d=corridor_distance(row[0],band.low,band.high,g.N)
                assert row[-2]<=min(F(1),1/d**2)
        else:band=None;r=()
        raw=(rel,P,E,cuts,band,r)
        item={"label":label,"age":t,"C":C,"energy":E[:2],"analytic":P[1:3],
              "prefix_bounds":cuts,"safe_modes":sum(x[2] for x in P[3]),"digest":digest(raw)}
        if full:item["marks"]=unpack(raw)
        out.append(item)
    result={"B":B,"K":K,"prescribed_aperture":aperture(B),"tail_digest":digest(marks),"regimes":out}
    if full:result["tails"]=unpack(marks)
    return result

def native(X,full):
    print("native",X,file=sys.stderr,flush=True)
    o=Overlap.replay(certified_bank(X));B=o.start;N=B;K=4;t=alias_safe_age(B,K);d=2
    assert B+N-1+t<=o.end
    actual=source_states(o);lock=literal_force_lock(o,16,N-1+t)
    seam,idx=seam_control(o);cs=completion_seam_control(o,d)
    cases={};ref=None
    for name,vals in (("literal",actual),("wrong_entry",lock.scaled),("primary_seam",seam),("completion_seam",cs)):
        A=native_birth_bank(o,B,N,t,K,vals,order=4,grid=2048)
        rc=realize(o,d,scaled=vals);mt=completed_words(o,d,scaled=vals)
        assert (rc.completed.integer,rc.completed.completed,rc.completed.carry)==(mt.integer,mt.completed,mt.carry)
        assert bool(A["origin"][1][0])==(name!="literal") and not any(A["origin"][1][1:])
        H=history(o,d,scaled=vals)
        if name=="primary_seam":assert idx in H.seam_starts
        if name=="completion_seam":assert rc.completed.carry[0]==1
        if ref is None:ref=A["relative_energy"]
        assert ref==A["relative_energy"]
        words=[]
        for r in A["rows"]:
            n=r.n+t;w=mt.completed[n-o.start];lo,hi=r.completed
            a=(16**d*lo).__floor__();b=(16**d*hi).__floor__()
            # If the birth bracket straddles a word seam, MT pays it.
            assert any(v%16**d==w for v in range(a,b+1))
            words.append((n,a,b,w,mt.carry[n-o.start]))
        if name=="wrong_entry":
            assert A["actual_energy"][0]>F(9*K,10)
        raw={"birth_bank":A,"RC":rc,"MT":mt,"history":H,"word_checks":words,
             "LE":tuple(log_transport(o,H,j,scaled=vals) for j in range(d)),
             "pair":tuple(native_pair(o,B,h,vals) for h in (1,3,t)),
             "tape":vals,"taps":o.taps,"bank":(o.D,o.Q,o.L,o.ports)}
        cases[name]={"origin_nonzero":bool(A["origin"][1][0]),"relative":A["relative_energy"][:2],
                     "inherited":A["inherited_energy"][:2],"actual":A["actual_energy"][:2],
                     "dual":A["dual_average_bound"],"period":A["period"],
                     "focus_upper":A["focus"][0],
                     "origin_corridor":[(k+1,len(row[0].indices),row[7],row[8],row[9]) for k,row in enumerate(A["focus"][1])],
                     "completion_changes":sum(bool(v) for v in rc.completed.carry),
                     "digest":digest(raw)}
        if full:cases[name]["marks"]=unpack(raw)
    return {"X":X,"B":B,"N":N,"overlap":o.N,"bank":[p.p for p in o.ports],"age":t,"K":K,
            "prescribed_aperture":aperture(X),"depth":d,"cases":cases}

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    out={"pure":[pure(B,K,a.full) for B,K in ((257,4),(1027,8),(4099,16))],
         "native":[native(X,a.full) for X in (1152,1536,2112)]}
    print(json.dumps(unpack(out),sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()
