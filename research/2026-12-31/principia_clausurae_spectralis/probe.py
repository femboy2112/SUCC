"""CL deterministic complete finite carry and controls; no selected-limit claim."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from pathlib import Path
import argparse,base64,gzip,hashlib,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.spectral_closure import *

def clean(x):
    if is_dataclass(x):return dict(type=type(x).__name__,fields=clean(asdict(x)))
    if isinstance(x,Fraction):return str(x)
    if isinstance(x,dict):
        if all(isinstance(k,str) for k in x):return {k:clean(v) for k,v in x.items()}
        return {"ordered_mapping":[[clean(k),clean(v)] for k,v in x.items()]}
    if isinstance(x,(tuple,list)):return [clean(y) for y in x]
    if isinstance(x,(str,bool,int)) or x is None:return x
    raise TypeError(type(x))

def canon(x):return json.dumps(clean(x),sort_keys=True,separators=(",",":")).encode()

def run():
    cnt=dict(windows=0,complete=0,marked_poles=0,witness_poles=0,insertions=0,
             interior_cases=0,exterior_cases=0,interior_exact_exclusions=0,
             exterior_retimings=0,rational_repairs=0,mode_probes=0,
             shell_gaps=0,shell_complete=0,force_marks=0,tail_couplings=0,
             native_slices=0,weighted_mass=0)
    actual=[]
    # Cohort fixed in advance; incomplete certificates are retained.
    for n,L,H,y in ((1,3,5,0),(97,4,6,0),(100003,4,7,0),
                     (1000000,4,7,0),(10001937,5,8,0),
                     (10000000,4,7,200),(10000123,4,7,400)):
        W=window(n,L,H,y);cnt["windows"]+=1;cnt["complete"]+=W.complete
        cnt["marked_poles"]+=len(W.poles);cnt["witness_poles"]+=len(W.poles)-len(W.missing)
        A=[]
        for g in range(L+1):
            T=insert(W,((g,1),))
            cnt["insertions"]+=1;cnt["interior_cases"]+=T["interior"];cnt["exterior_cases"]+=not T["interior"]
            excluded=not any(x["result"]["closes_phase"] for x in T["references"])
            cnt["interior_exact_exclusions"]+=T["interior"] and excluded
            cnt["exterior_retimings"]+=(not T["interior"]) and not excluded
            A.append(T)
        # Combine before/inside/after with actual order and all references.
        T=insert(W,((0,3),(L//2,-1),(L,2)))
        cnt["insertions"]+=1;cnt["interior_cases"]+=1
        cnt["interior_exact_exclusions"]+=not any(x["result"]["closes_phase"] for x in T["references"])
        A.append(T)
        # Hostile arbitrary rational repair, explicitly not a native force.
        g=L//2;T=insert(W,((g,0),));Q=T["references"][0]["result"]["comparison"]
        paid=-Q["delta"]/16**(L-g)
        repaired=insert(W,((g,paid),))
        assert repaired["references"][0]["result"]["closes_phase"]
        cnt["rational_repairs"]+=1
        old=native_exponents(W);new=tuple(reversed(old))
        compare=compare_rails(W,old,new)
        modes=tuple(repair(W,old,new,0,mode=h) for h in (1,2,17,257))
        cnt["mode_probes"]+=len(modes)
        tail=tuple(tail_compensation(W,depth) for depth in (0,3,7));cnt["tail_couplings"]+=len(tail)
        actual.append(dict(window=W,insertions=A,paid_control=repaired,
                           reverse=compare,modes=modes,tail=tail))
    shells=[]
    for B,H,y in ((1000,5,0),(10000,6,0),(1000000,8,0),
                  (10000000,8,200),(100000000,9,1000)):
        S=gap_shell(B,48,H,y);shells.append(S)
        cnt["shell_gaps"]+=S["count"];cnt["shell_complete"]+=S["complete"]
    forces=tuple(force_identity(n) for n in range(1,129));cnt["force_marks"]=len(forces)
    native=[native_slice(n,L,16) for n,L in ((0,4),(19,5),(57,7),(105,8))]
    cnt["native_slices"]=len(native)
    mass=[]
    for N in (8,32,128):
        labels=tuple(F(n%7,7) for n in range(N))
        for g in (0,N//2,N):
            mass.append(insertion_mass(labels,((g,F(1,11)),)))
    cnt["weighted_mass"]=len(mass)
    # Size is not enough: order-four prime 257 is rejected, and original
    # near-zero Gamma retains its full denominator in the high-clock control.
    order_control=window(33,1,4)
    assert order_control.poles[0].denominator==257 and order_control.poles[0].witness is None
    return dict(counts=cnt,actual=actual,shells=shells,forces=forces,native=native,
                mass=mass,order_control=order_control)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--out",type=Path,required=True)
    a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    result=run();raw=canon(result);gz=gzip.compress(raw,mtime=0);enc=base64.b64encode(gz).decode()
    for i in range(0,len(enc),60000):
        (a.out/f"carry.b64.part-{i//60000:02d}").write_text(enc[i:i+60000]+"\n")
    receipt=dict(counts=result["counts"],raw_bytes=len(raw),gzip_bytes=len(gz),
                 parts=(len(enc)+59999)//60000,raw_sha256=hashlib.sha256(raw).hexdigest(),
                 gzip_sha256=hashlib.sha256(gz).hexdigest())
    (a.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
