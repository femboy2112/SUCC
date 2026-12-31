"""CS full carry: fresh deterministic selected sources, exact native controls."""
from dataclasses import asdict,is_dataclass
from fractions import Fraction
from pathlib import Path
from itertools import product
import argparse,base64,gzip,hashlib,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.spectral_conservation import *
from observational_succ.talisman_entanglement import silent_parameter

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
    counts=dict(tapes=0,steps=0,pulses=0,exact_state_decodes=0,clock_only=0,
                pulse_pairs=0,shell_coefficients=0,recharge_budget=0,occupation=0,
                completed_runs=0,censored_runs=0,root_comparisons=0,silent_controls=0)
    actual=[]
    for x in (1,3,5,27,703,10087,17531,20087,37855,2**35+1,2**73+1):
        R=conservation_tape(x,18,(1,2,3))
        counts["tapes"]+=1;counts["steps"]+=18
        cap=occupation_cap(R);counts["occupation"]+=cap["status"]=="certified"
        counts["recharge_budget"]+=R["recharge_budget"] is not None
        for row in R["rows"]:
            for p in row["pulses"]:
                counts["pulses"]+=1
                D=decode_pulse(p["value"],p["degree"])
                counts["clock_only"]+=D["x"] is None
                counts["exact_state_decodes"]+=D["x"] is not None
        for F in R["run_forecasts"]:
            if F.get("actual_merger"):counts["root_comparisons"]+=1
            elif F["complete"]:counts["completed_runs"]+=1
            else:counts["censored_runs"]+=1
        # Actual dyadic pulse-pair census; each native signed shell and magnitude.
        P=[p["pulses"][1] for p in R["rows"]]
        shots=[]
        for i,j in product(range(6),repeat=2):
            for depth in (4,9,16):
                Z=pulse_horizon(P[i]["value"],P[j]["value"],depth)
                cut=depth+1 if i==j else min(2*min(P[i]["K"],P[j]["K"])+1,depth+1)
                assert Z["cut"]==cut
                counts["pulse_pairs"]+=1;counts["shell_coefficients"]+=depth
                shots.append(dict(pair=(i,j),depth=depth,raw=Z))
        actual.append(dict(source=x,full=R,cap=cap,pulse_shells=shots))
    hostile=[]
    for r in (1,3,5,8):
        L=silent_parameter(r);x=2**(L+1)-1;N=L+2+r
        T=lag_one(x,N);w=T["letters"];xs=T["states"]
        assert w[:N]==(1,)*L+(2,2)+(1,)*r and w[N]!=1
        assert T["edges"][L+1][14]==r
        U=Q(2**sum(w[:N])*xs[N],3**N);rate=Q(2,3)**L;tail=Q(2,3)**r
        prefix=1+Q(14,9)*rate-Q(16,9)*rate*tail
        assert U-x==prefix
        normalized=(U/x)**2-1
        assert normalized<Q(8,x)+Q(16,x*x)
        F=run_forecast(1,valuation(xs[L+2]-xs[L+3],2));assert F["length"]==r
        row=moment_pulse(xs[L+2],L+2,sum(w[:L+2]))
        counts["silent_controls"]+=1
        hostile.append(dict(recharge=r,L=L,source=x,full_native=T,normalized=normalized,
                            normalized_state=U,relative_flux_bound=Q(8,x)+Q(16,x*x),
                            affine_increase=prefix,forecast=F,pulse=row,
                            potential_shells=potential_shells(xs[L+2],xs[L+3],max(8,r))))
    return dict(counts=counts,actual=actual,hostile=hostile,
                root_control=actual[0]["full"]["excess_total"])

if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--out",type=Path,required=True)
    a=parser.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    result=run();raw=canon(result);gz=gzip.compress(raw,mtime=0)
    enc=base64.b64encode(gz).decode()
    for i in range(0,len(enc),60000):(a.out/f"carry.b64.part-{i//60000:02d}").write_text(enc[i:i+60000]+"\n")
    receipt=dict(counts=result["counts"],raw_bytes=len(raw),gzip_bytes=len(gz),
                 parts=(len(enc)+59999)//60000,raw_sha256=hashlib.sha256(raw).hexdigest(),
                 gzip_sha256=hashlib.sha256(gz).hexdigest())
    (a.out/"RECEIPT.json").write_text(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps(receipt,sort_keys=True))
