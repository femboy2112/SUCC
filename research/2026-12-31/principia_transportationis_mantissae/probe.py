"""Deterministic exact mantle transport receipts; no native orbit inputs."""
import json
import sys
from observational_succ.talisman_mantissa_transport import (
    mantissa_tape,realize,compensation_mass,resonance_lift,simple_bad_exit,
    return_step,compensated_horizon,
)
def summary(x,n):
    a=mantissa_tape(x,n,verify=False)
    rows=[r["transport"] for r in a["rows"]]
    return dict(origin=x,n=n,first_root=a["first_root"],mantissa_source_exhaustion=a["source_exhaustion"],
                mantle_bound=a["mantissa_exhaustion_bound"],
                comp=sum(r["compensates"] for r in rows),bad=sum(not r["compensates"] for r in rows),
                net=a["net"],labels=[(r["h"],r["g"],r["next_h"]) for r in rows],
                signed=[r["weighted_net"] for r in a["rows"]],
                final=a["states"][-1])
if len(sys.argv)>1:
    op=sys.argv[1]
    if op=="tape":
        x,n=map(int,sys.argv[2:4]);t=mantissa_tape(x,n,verify=True)
        part=sys.argv[4]
        if part=="states":out={k:v for k,v in t.items() if k!="rows"}
        elif part=="rows":out=[{k:v for k,v in r.items() if k!="transport"}|
                             {"transport":{k:v for k,v in r["transport"].items() if k not in ("micro_ledger","macro_ledger")}} for r in t["rows"]]
        elif part=="micro":out=[r["transport"]["micro_ledger"] for r in t["rows"]]
        elif part=="macro":out=[r["transport"]["macro_ledger"] for r in t["rows"]]
        else:raise ValueError(part)
    elif op=="census":
        out=dict(pairs=[return_step(x) for x in range(1,32,2)],
                 resonance=[resonance_lift(2,6,2,d) for d in (2,3,5,10)],
                 bad_exit=[simple_bad_exit(u) for u in (1,3,7,15,31,63,127,255)])
    else:raise ValueError(op)
else:
    w=((2,1,2),)*20
    t=realize(w,0,False)
    out=dict(ledgers=[summary(x,n) for x,n in ((1,0),(7,3),(27,17),(871,27),(31,16),(97,19))],
             mass=compensation_mass(24),long_bad=dict(origin=t["origin"],mantissa=t["source_mantissa"],
                 cylinder=t["cylinder"],exit=simple_bad_exit(t["source_mantissa"],False)),
             mixed=[realize(tuple((2,g,2) for g in word),0,False) for word in ((1,2,1,2),(2,1,1,2))],
             horizon=[(x,compensated_horizon(x)) for x in (1,3,7,27,871)])
print(json.dumps(out,sort_keys=True,default=str,separators=(",",":")))
