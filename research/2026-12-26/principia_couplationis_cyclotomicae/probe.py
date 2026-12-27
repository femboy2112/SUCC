"""Deterministic exact receipt, designed controls and fresh larger holdouts."""
from cyclotomic import *
import json
import random
def clean(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):clean(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [clean(v) for v in x]
    return x
def probe():
    # Exact run formulas against inherited bitwise replay; deterministic holdouts.
    chi=0;largest=0;count=0
    for x in range(1,16384,2):
        r=run(x);count+=1
        if r["chi"] is not None:chi+=1;largest=max(largest,r["chi"])
    rng=random.Random(20261226);holdouts=0
    for _ in range(128):
        x=rng.getrandbits(80)|1
        run(x);holdouts+=1
    cases={"outside_core_phantom":sew([11,55],11),"core_phantom":sew([7,27],7),
           "endpoint_cancel":sew([1,9],1),"faithful_regeneration":sew([55,47]),
           "faithful_null":sew([1,1],1)}
    out={}
    for key,t in cases.items():
        s=F(3,2);g=gamma_journal(t,s)
        out[key]=dict(tape=t,gamma=g,credit_gamma=full_credit_gamma(t,s),ports=[port(t,j) for j in range(1,len(t["rows"])+1)])
    # Finite obstruction is exact; sampled larger windows do not settle global credit.
    v=0
    for x in range(11,1024):
        y=x;n=0
        while y>=11 and n<32:y=RX.short_step(y);n+=1
        if n:vacuum_bound(x,n);v+=1
    return clean(dict(cyclotomic_norms=(norm(ALPHA),norm(BETA)),odd_runs=count,
                      valuation_ties=chi,max_extra_valuation=largest,holdout_80bit=holdouts,
                      valuation_witness=run(141),regeneration_family=[regeneration_family(a,b) for a,b in ((1,2),(7,9),(31,17))],vacuum_prefixes=v,cases=out))
if __name__=="__main__":
    from pathlib import Path
    result=probe();p=Path(__file__).with_name("receipt.json")
    p.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print({k:v for k,v in result.items() if k not in ("cases","valuation_witness","regeneration_family")})
    for k,v in result["cases"].items():print(k,"J",[r["J"] for r in v["tape"]["rows"]],"Gamma energy",v["gamma"]["energy"])
