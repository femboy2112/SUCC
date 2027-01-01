"""Exact deterministic finite replay; optional --full emits all raw marked data."""
import argparse
import hashlib
import json
import sys
# Trusted fixed-size arithmetic replay, not uncontrolled supplied input.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from collections import Counter
from dataclasses import asdict
from fractions import Fraction as F
from random import Random
from types import SimpleNamespace

from observational_succ.talisman_overlap import Overlap, certified_bank, aperture
from observational_succ.talisman_history import history, seam_control, atom, refine
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_existential import (
    arrow, origin_ledger, current_energy, green_pair, level_ward,
    transported_pressure, conditional_pressure, capacity,
)


def stable(x):
    return json.dumps(x, sort_keys=True, separators=(",",":"), default=str)


def digest(x):
    return hashlib.sha256(stable(x).encode()).hexdigest()


def replay(X, full):
    o=Overlap.replay(certified_bank(X))
    d=2
    actual=source_states(o)
    lock=literal_force_lock(o,16**d,X//8)
    seam,n=seam_control(o)
    # Independent chronological recurrence over Fraction, unlike scaled int loop.
    u=F(0)
    for k in range(1,o.end+1):
        u=16*u+sum((F(4,8*k-7),F(-2,8*k-4),F(-1,8*k-3),F(-1,8*k-2)))
        assert u*o.D==o.scaled[k]
    V=tuple(o.ports[0].label(k) for k in range(o.start,o.end+1))
    cases={}
    for name,tape in (("literal",actual),("historical_wrong_entry",lock.scaled),
                      ("full_grid_seam",seam)):
        H=history(o,d,scaled=tape)
        levels=[asdict(level_ward(H,j,V)) for j in range(d)]
        ports=[asdict(transported_pressure(o,H,j,scaled=tape)) for j in range(d)]
        packets=[asdict(arrow(o,k,k+h,scaled=tape,subset=ps))
                 for h in (1,2,5)
                 for k in (o.start,o.start+o.N//2,o.end-h)
                 for ps in ((),tuple(p.p for p in o.ports),(o.ports[0].p,))]
        err,imp,norm=origin_ledger(o,tape)
        assert all(not p["raw_current"] for p in packets)
        assert not any(imp[1:]) and len(set(norm))==1
        raw={"scaled":tape,"history":asdict(H),"raw_packets":packets,
             "origin_ledger":(err,imp,norm),"bank_ports":tuple(asdict(p) for p in o.ports),
             "D":o.D,"Q":o.Q,"L":o.L,"clock_interval":(o.start,o.end),
             "all_signed_taps_from_zero":o.taps,
             "original_scaled_from_zero":o.scaled}
        cases[name]={"levels":levels,"transport":ports,"raw_sha256":digest(raw),
                     "first_impulse":imp[0],"normalized_origin":norm[0],
                     "largest_depth2_fiber":max(Counter(H.words[-1]).values()),
                     "seam_starts":H.seam_starts,"contact_starts":H.contact_starts,
                     "full_ward_sum":sum(r["pressure"] for r in levels),
                     "direct_primary_sum":sum(r["primary"] for r in levels)}
        if full: cases[name]["raw"]=raw
    assert cases["literal"]["first_impulse"]==0
    assert cases["historical_wrong_entry"]["first_impulse"]!=0
    assert n in cases["full_grid_seam"]["seam_starts"]
    mutations={}
    for name,change in (("bank_preserving",o.Q),("winding_only",o.D)):
        tape=list(actual);tape[1]+=change
        a=arrow(o,o.start,o.start+1,scaled=tape)
        b=arrow(o,o.start+1,o.start+2,scaled=tape)
        assert a.residual==F(change,o.D) and b.residual==-16*a.residual
        mutations[name]={"residuals":(a.residual,b.residual),
                         "wrapped_alias":a.end%1==a.predicted%1,
                         "nonzero_current":bool(a.raw_current),
                         "signed_packets_sha256":digest((asdict(a),asdict(b)))}
    return {"X":X,"N":o.N,"bank":tuple(p.p for p in o.ports),
            "prescribed_aperture":aperture(X),"probe_depth":d,
            "historical_entry_conductor":lock.D_entry,
            "historical_entry_shift":lock.delta,
            "seam_control_clock":n,"cases":cases,"mutations":mutations}


def main():
    ap=argparse.ArgumentParser();ap.add_argument("--full",action="store_true")
    args=ap.parse_args()
    rng=Random(192860)
    checks=0
    for m in (3,5,7,16,23):
        for _ in range(32):
            s=[F(rng.randrange(-31,32),rng.randrange(1,12)) for j in range(m-1)]
            s.append(-sum(s))
            assert current_energy(s)==green_pair(s,s)
            checks+=1
    # Exact hierarchical countermodel. Marginal at each final child is
    # uniform but parent-conditioned child is fully predicted.
    y=tuple(range(16))*16
    assert conditional_pressure((0,)*len(y),y)==0
    assert conditional_pressure(y,y)==capacity()
    rows=tuple(atom(13*17+b,19,17) for b in (0,16))
    child=tuple(refine(a,19,17) for a in rows)
    H=SimpleNamespace(words=((0,0),tuple(r.digit for r in child)),
        readouts=(tuple(r.readout for r in child),),
        seams=(tuple(r.seam for r in child),),
        complements=(tuple(r.complement for r in rows),),
        primary=(tuple(r.primary for r in rows),))
    ward=level_ward(H,0)
    assert ward.primary==F(15,512)
    r={"dense_green_holdouts":checks,
       "positive_conditional_variance_control":{"L":19,"Q":17,
         "parents":tuple(asdict(a) for a in rows),
         "children":tuple(asdict(a) for a in child),"ward":asdict(ward)},
       "pooled_alias":{"marginal_pressure":F(0),"conditional_pressure":capacity()},
       "windows":[replay(X,args.full) for X in (1472,2176,2816)]}
    print(json.dumps(r, sort_keys=True, indent=2, default=str))

if __name__=="__main__":main()
