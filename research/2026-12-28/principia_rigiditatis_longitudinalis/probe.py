"""Exact integer calibration weights and full source/counterentry pressure.

All tested scales use the conservative finite bank; 256 is off schedule
at these X. Decimal values are display summaries, not asymptotic evidence.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import log
import json

from observational_succ.talisman_overlap import Overlap,certified_bank,aperture,charge
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import source_states,pressure,origin_trace
from observational_succ.talisman_longitudinal import (
    flow,telescope,rank_energy,duplicated_word,cyclic_words,
)

def digest(xs):
    h=sha256()
    for x in xs:
        x=F(x)
        for v in (int(x<0),abs(x.numerator),x.denominator):
            b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
            h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()

def show(x):return round(float(x),9)

def run(X):
    o=Overlap.replay(certified_bank(X));M=aperture(X);H=4
    A=source_states(o);B=literal_force_lock(o,16*M,X//8)
    weights=tuple(range(1,len(o.ports)+1))
    out=[]
    for name,tape in (("source",A),("same_force_wrong_entry",B.scaled)):
        row=flow(o,M,H,scaled=tape)
        assert row.force_mismatch_count==0
        assert row.coarse==pressure(o,M,H,scaled=tape).tensor.tt
        assert row.fine==pressure(o,16*M,H,scaled=tape).tensor.tt
        assert not pressure(o,M,H,scaled=tape).tensor.uu
        assert sum(telescope((row,)))==row.fine
        labels=charge(o,M,scaled=tape).bins
        R=rank_energy(o,labels,weights)
        counts=Counter(labels)
        deficit=sum(c*log(c*M/o.N) for c in counts.values())/o.N
        exact_asymptotic_center=log(o.N/M)+deficit+0.5772156649015329-1
        # H_m - log m - gamma between zero and 1/m; prime removal.
        assert -float(R.epsilon*R.harmonic)-1e-12 <= float(R.rank)-exact_asymptotic_center <= len(counts)/o.N+1e-12
        out.append({"tape":name,"unwrapped_sha256":digest(tape),
            "origin_constant":len(set(origin_trace(o,tape)))==1,
            "coarse":show(row.coarse),"fine_off_schedule":show(row.fine),
            "all_aliases":[show(v) for v in row.branches],
            "alias_flow_exact_sha256":digest((row.coarse,*row.branches,row.error,row.imbalance,row.bound)),
            "zero_alias_excess":show(row.imbalance),"transport_error":show(row.error),
            "analytic_error_bound":show(row.bound),
            "four_lane_signed_and_absolute_sha256":digest(row.signed_detuning+row.absolute_lane_detuning),
            "harmonic":show(R.harmonic),"rank":show(R.rank),"chronological":show(R.chronological),
            "stretch":show(R.stretch),"square_rank":show(R.square_rank),"integer_weight_epsilon":show(R.epsilon),
            "rank_energy_exact_sha256":digest((R.harmonic,R.rank,R.chronological,R.square_rank,R.stretch,R.epsilon)),
            "entropy_deficit":show(deficit),"occupied":R.occupied})
    altered=list(B.scaled);altered[1]+=o.Q
    mutation=flow(o,M,H,scaled=altered)
    assert mutation.force_mismatch_count==2
    assert out[0]["four_lane_signed_and_absolute_sha256"]==out[1]["four_lane_signed_and_absolute_sha256"]
    return {"X":X,"I":[o.start,o.end],"N":o.N,"ports":len(o.ports),"M":M,"H":H,
            "entry_delta_sha256":digest((B.delta,)),"mutation_force_mismatches":2,"cases":out}

def duplicate(d):
    old,L,z=duplicated_word(d);M=16**d
    before=cyclic_words(old,d);after=cyclic_words(z,d)
    assert len(set(before))==M
    C=Counter(after)
    tv=F(sum(abs(C[j]-2) for j in range(M)),4*M)
    assert tv<=F(d-1,L)
    matches=sum(after[i]==after[i+L] for start in range(0,2*M,2*L)
                for i in range(start,start+L-d+1))
    assert matches>=M*(L-d+1)//L
    return {"d":d,"M":M,"L":L,"tv":str(tv),
        "entropy_deficit":show(sum(c*log(c/2) for c in C.values())/(2*M)),
        "certified_cyclic_pressure_floor":str(F(matches,4*M)),
        "period_sha256":digest(z)}

if __name__=="__main__":
    print(json.dumps({"parent":"fbda07ca03e58a9967eef2e5f2a38ba52803e3d5",
        "scope":"exact source and control arithmetic; integer calibration weights; off-schedule fine aperture; no OT-08 proof",
        "cases":[run(X) for X in (1792,2304,3328)],"duplicated_block_family":[duplicate(d) for d in (1,2,3)]},
        indent=2,sort_keys=True))
