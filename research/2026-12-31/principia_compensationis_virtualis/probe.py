"""Deterministic exact construction receipts (no native arrow inputs)."""
import json
import sys
from observational_succ.talisman_virtual_compensation import (
    macro_compensation, micro_ledger, renewal, compensation_pair,
)
def short(x,n):
    t=macro_compensation(x,n,forms=False)
    keys=("origin","n","activation","discharge","positive","negative","neutral","residual","first_root")
    r={k:t[k] for k in keys}
    s=t["micro"]["signs"];r.update(microclock=len(s),sign_counts={str(a):s.count(a) for a in (-1,0,1)},
                                   first_root_pair=t["micro"]["first_root_pair"])
    r["weighted"]={k:t["weighted"][k] for k in ("initial","final","positive","negative","transport")}
    return r
if len(sys.argv)>1:
    op=sys.argv[1]
    if op=="ledger":
        x,n=map(int,sys.argv[2:4]);t=macro_compensation(x,n)
        part=sys.argv[4]
        if part=="micro":out=t["micro"]
        elif part=="macro":out=t["macro"]
        elif part=="blocks":out={k:w for k,w in t.items() if k not in ("macro","micro")}
        else:raise ValueError(part)
    elif op=="pairs":
        out=[compensation_pair(x) for x in range(1,32,2)]
    else:raise ValueError(op)
else:
    rs=[renewal(x) for x in (1,2,3,4,5,7,9,17,33,65,129,257,1025)]
    ps=[compensation_pair(x) for x in (1,3,7,9,11,15,27,31,63,127,255)]
    out=dict(ledgers=[short(x,n) for x,n in ((1,5),(3,2),(7,5),(27,41),(27,45),(31,39),(871,65),(255,25))],
             renewals=[{k:w for k,w in t.items() if k not in ("ledger","first_edge")} for t in rs],
             pairs=[{k:w for k,w in t.items() if k!="ledger"} for t in ps],
             boundary=micro_ledger(5,1))
print(json.dumps(out,default=str,sort_keys=True,separators=(",",":")))
