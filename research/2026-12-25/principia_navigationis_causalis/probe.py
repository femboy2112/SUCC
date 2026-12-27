"""Deterministic finite witnesses. --full retains per-clock journals."""
import json,sys,hashlib
from fractions import Fraction as F
from pathlib import Path
import navigation as N
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def encode_fraction(v):
    if isinstance(v,F):return [v.numerator,v.denominator]
    raise TypeError(type(v))
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),
        default=encode_fraction).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def pack(x,summary,full):
    y=dict(summary,sha256=digest(x))
    if full:y["full"]=x
    return y
def run(full=False):
    rows=N.journal(390)
    pris=[N.residual_ports(n,rows) for n in (7,31,64,121)]
    blocks=[]
    # Fixed contrasting banks; do not fit or select by the observed energy.
    for params in ((64,24,2,1),(192,24,3,-3),(320,24,5,7),(320,24,2,7)):
        z=N.shell(rows,*params)
        blocks.append(pack(z,{k:v for k,v in z.items() if k!="start_reports"},full))
    fibers=[N.fiber_energy(*x) for x in ((17,3,1),(19,3,1),(257,3,1),(15,3,1))]
    # Consecutive edits in the explicit nonbirth progression, with a linear
    # lead-in/window, plus a fresh holdout at a different harmonic.
    muts=[];edits={}
    for s,a,L,h in ((38,4,4,1),(158,19,19,1),(638,79,79,-3)):
        z=N.mutation(s,a,L,h,prior=edits)
        edits[s]=z["edit"]["delta"]
        muts.append(pack(z,{k:z[k] for k in ("edit","all_anchors_equal","all_birth_digits_equal","changed_carries","protected_prime_checks","mutant_completed","mutant_completed_energy","native_literal_force","edited_force")}|{"native_energy":z["native"]["energy"],"mutant_long_cofactor_energy":z["mutant"]["energy"],"mutant_short_cofactor_energy":z["mutant_short_cofactor"]["energy"]},full))
    z=N.bridge_gate(64,12,3,4,1,2)
    gate=pack(z,{k:v for k,v in z.items() if k!="raw_head_bank"},full)
    return dict(bridge_gate=gate,journal=pack(rows,dict(N=390,structural_events=sum(r["event"] for r in rows),
        births=sum(r["birth"]>1 for r in rows),last_H=rows[-1]["H"]),full),
        residual_ports=pris,blocks=blocks,fibers=fibers,mutations=muts)
if __name__=="__main__":
    sys.stdout.buffer.write(encode(run("--full" in sys.argv))+b"\n")
