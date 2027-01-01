"""Exact positive pressure, affine transversality and historical reset probes."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import lcm
import json

from observational_succ.talisman_overlap import Overlap,certified_bank,aperture,charge
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_tensor import (
    Chart,Report,glue,source_states,origin_trace,edge_packet,phase_pair,
    pressure,hot_chains,weighted_force_budget,reset_currents,talisman_turn,talisman_origin_turn,
)


def digest(values):
    h=sha256()
    for x in values:
        x=F(x)
        for v in (int(x<0),abs(x.numerator),x.denominator):
            b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
            h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()


def info(P):
    t=P.tensor
    assert t.tt>=0 and t.uu>=0 and t.tt*t.uu>=t.tu*t.tu
    return {"pressure":round(float(t.tt),9), "exact_tensor_sha256":digest((t.tt,t.tu,t.uu)),
            "lag_pressure_sha256":digest(P.by_lag),"zero_transverse_stress":t.tu==t.uu==0,
            "positive_edges":P.positive_edges,"considered_edges":P.considered_edges}


def run(X):
    o=Overlap.replay(certified_bank(X));M=aperture(X)
    H=4; start=o.start;stop=o.end
    fake=literal_force_lock(o,M,X//8)
    A=source_states(o);B=fake.scaled
    auth_origin=origin_trace(o,A);fake_origin=origin_trace(o,B)
    assert set(auth_origin)=={0} and set(fake_origin)=={fake.delta/16**start}
    for h in (1,3,7):
        for n in range(start,start+11):
            p=edge_packet(o,A,n,n+h);q=edge_packet(o,B,n,n+h)
            assert p.signed_force==q.signed_force and p.residual==q.residual==0
            assert p.bank_gap==q.bank_gap and p.primary_overflow==q.primary_overflow
            v=phase_pair(o,B,n,n+h,5,())
            w=phase_pair(o,B,n,n+h,5,tuple(p.p for p in o.ports[::2]))
            assert (v[0]-v[1])%1==(w[0]-w[1])%1
            assert (w[0]-v[0])%1==(w[1]-v[1])%1
    # actual chart/port common-time comparison on original and wrong entry
    c=Chart(start,F(A[0],o.D)); d=Chart(start+2,F(A[2],o.D),F(3))
    u=fake_origin[0]
    assert c.transport(c.point(start+3,u),d)==d.point(start+3,u)
    for n in (start,start+1):
        y=F(B[n-start],o.D);x=F(A[n-start],o.D)
        for divisor in (1,13,16):
            assert (talisman_turn(15*y,16**n*divisor)-talisman_turn(15*x,16**n*divisor))%1==talisman_origin_turn(15*u,divisor)
    pa=pressure(o,M,H); pb=pressure(o,M,H,scaled=B)
    lock=fake.locked_end-start+1
    floor=F(sum(lock-h for h in range(1,H+1)),2*o.N)
    assert pb.tensor.tt>=floor
    assert pa.tensor.tu==pa.tensor.uu==pb.tensor.tu==pb.tensor.uu==0
    # One altered complement unit retains prime bank but violates local force.
    bad=list(B);bad[1]+=o.Q
    pc=pressure(o,M,H,scaled=tuple(bad));assert pc.tensor.uu>0
    lab=charge(o,M).bins
    lb=charge(o,M,scaled=B).bins
    w,t,cov=weighted_force_budget(o,lb)
    assert 0<=sum(w)<=sum(t) and all(abs(x)<=abs(y) for x,y in zip(w,t))
    hot=set(j for j,_ in Counter(lb).most_common(2))
    chains=hot_chains(lb,hot,H,4)
    assert F(chains["short_edges"],2*o.N)<=pb.tensor.tt
    return {"X":X,"I":[start,stop],"N":o.N,"ports":len(o.ports),"M":M,"H":H,
        "genuine_source_sha256":digest(A),"comparison_unwrapped_sha256":digest(B),
        "zero_source_origin":True,"comparison_constant_origin_sha256":digest((u,)),
        "authentic":info(pa),"literal_force_wrong_entry":info(pb),"one_row_mutation":info(pc),
        "certified_lock_starts":lock,"pressure_lower_bound":str(floor),
        "hot_chains":chains,"coverage_max_fraction":str(F(max(cov),o.N)),
        "paid_four_lane_budget_sha256":digest(w+t),
        "exact_shared_force_budget_verified":True},fake


if __name__=="__main__":
    results=[];these=[]
    for X in (1280,5120,9216):
        result,fake=run(X);results.append(result);these.append(fake)
    # Only the first two chosen windows are disjoint. Explicitly mark the
    # third as an independent holdout, not part of the patched history.
    entries=tuple((f.start,f.delta) for f in these[:2])
    assert results[0]["I"][1]<results[1]["I"][0]
    currents,tv=reset_currents(entries)
    assert tv<2*sum(F(1,16**a) for a,_ in entries)
    for (a,_),f,j in zip(entries,these,currents):
        assert (j*16**a*f.D_entry).denominator==1
    reports=(Report(1,5,0,1),Report(0,6,0,2),Report(0,6,0,3))
    assert glue(reports) is None
    print(json.dumps({"parent":"345a6b023fdc09d04c2b4d6e1db69327b2312b53",
        "scope":"exact rational pressure; descriptive rounded scalars; no OT-08 conclusion",
        "cases":results,"patched_two_window_control":{
            "entry_clocks":[a for a,_ in entries],
            "currents_sha256":digest(currents),"variation_sha256":digest((tv,)),
            "variation_upper_bound_power16":entries[0][0]-1,
            "historical_reset_conductors_verified":True,
            "variation_positive":tv>0}},indent=2,sort_keys=True))
