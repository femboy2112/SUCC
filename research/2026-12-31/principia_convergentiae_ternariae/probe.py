"""Deterministic exact receipts. No native orbit oracle in constructor."""
import json
import sys
from observational_succ.talisman_ternary_convergence import (
    virtual_ledger, capped_graph, root_aperture,
)

def graph_summary(K):
    g=capped_graph(K)
    out={k:g[k] for k in ("cap","roof","coarse_horizon","exact_horizon","counts")}
    out["origin27"]=g["outcomes"][13] if len(g["outcomes"])>13 else None
    out["max_witness"]=next(r for r in g["outcomes"] if r["accepted"]==g["exact_horizon"])
    return out

def summarize(x,n):
    a=virtual_ledger(x,n,forms=False)
    return dict(origin=x,n=n,horizon=a["window_horizon"],source_depth=a["source_depth"],
                first_root=a["first_root"],source_exhaustion=a["source_exhaustion"],
                peak=max((r["pair_max"] for r in a["rows"]),default=1),
                final=a["states"][-1],max_lambda=max(s["normalized_rank_carry"] for s in a["states"]))

if len(sys.argv)>1:
    option=sys.argv[1]
    if option=="ledger":
        x,n=map(int,sys.argv[2:4]);out=virtual_ledger(x,n)
        if len(sys.argv)>4:
            part=sys.argv[4]
            if part=="states":out=out["states"]
            else:out={k:v for k,v in out.items() if k!="states"}
    elif option=="graph":out=capped_graph(int(sys.argv[2]))
    else:raise ValueError(option)
else:
    out=dict(graphs=[graph_summary(K) for K in (1,2,4,8,16,32,64,128,256,512,729,1025,2048)],
             ledgers=[summarize(x,n) for x,n in ((1,0),(3,2),(7,5),(27,41),(31,39),(41,40),(97,43),(871,65))],
             aliases=[root_aperture(1+2**(8*K).bit_length(),K) for K in (1,2,8,32)])
print(json.dumps(out,default=str,sort_keys=True,separators=(",",":")))
