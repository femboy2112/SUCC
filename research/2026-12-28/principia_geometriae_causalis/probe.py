"""Exact causal lifetime bands, seam transport and overlapping chart gluing."""
from fractions import Fraction as F
from hashlib import sha256
import json
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states,origin_trace
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history,readout_words,seam_control,diagonal_packet
from observational_succ.talisman_memory import completed_words,seam_threshold,entropy,debruijn16
from observational_succ.talisman_innovation import BASE,ladder
from observational_succ.talisman_geodesic import (
    CAP,align,lifetime,frame,bank_bands,lifetime_discrepancy,signed_lifetime,overlap_ward,
)

def digest(xs):
    h=sha256()
    for x in xs:
        x=F(x)
        for v in (int(x<0),abs(x.numerator),x.denominator):
            b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
            h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()

def flat(a):return (x for row in a for x in row)
def show(x):return round(float(x),9)
def vec(xs):return [show(x) for x in xs]
def frame_info(T,trace,d):
    s=entropy(trace)
    assert float(T.before_gain)<=2*s+1e-10 and float(T.after_gain)<=2*s+1e-10
    assert float(d*T.discrepancy)<=4*s+1e-10
    return {"entropy":show(s),"before_gain":show(T.before_gain),"after_gain":show(T.after_gain),
        "lifetime_discrepancy":show(T.discrepancy),
        "exact_sha256":digest((*flat(T.before),*flat(T.after),*flat(T.marked),T.before_gain,T.after_gain,T.discrepancy))}

def run(X):
    o=Overlap.replay(certified_bank(X));M=aperture(X);d=3
    source=source_states(o);lock=literal_force_lock(o,16**d,X//8)
    positive,n=seam_control(o);weights=tuple(range(1,len(o.ports)+1))
    cases=[]
    for name,tape in (("authentic",source),("historical_wrong_entry",lock.scaled),("full_grid_seam",positive)):
        H=history(o,d,scaled=tape);assert H.force_mismatches==0
        C=completed_words(o,d,scaled=tape);assert C.raw==H.words[-1]
        A=align(C.completed,d);L=lifetime(A)
        S=tuple(tuple(row[i] for row in H.seams) for i in range(o.N))
        R=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(C.raw,C.completed,C.carry))
        frames={}
        for label,words,trace in (("direct",readout_words(H),S),("lower_projection",H.projection_words[-1],H.projection_thresholds),("completion",C.completed,R)):
            T=frame(C.raw,words,trace,d);frames[label]=frame_info(T,trace,d)
            if label=="completion":raw=T.before
        aligned_error=lifetime_discrepancy(A.original,A.aligned)
        assert A.original==T.after
        assert aligned_error<=4*BASE*F(A.boundary,o.N)
        bank=[]
        for j,(w,e) in enumerate(ladder(C.raw,d)):
            B=bank_bands(o,w,e,weights,direct=(j==1))
            assert B.positive==raw[j]
            bank.append({"positive":vec(B.positive),"signed":vec(B.signed),"subtracted":vec(B.subtracted),
                "self":vec(B.self_restored),"epsilon":show(B.epsilon),
                "exact_sha256":digest((*B.positive,*B.signed,*B.subtracted,*B.self_restored,B.epsilon))})
        N=len(A.ys);shift=max(1,N//8)
        W=overlap_ward(A.labels[1],A.ys,range(N-shift),range(shift,N))
        packets=tuple(diagonal_packet(o,t,j,scaled=tape) for t in (o.start,o.end-d) for j in range(1,d+1))
        cases.append({"name":name,"origin_constant":len(set(origin_trace(o,tape)))==1,
            "unwrapped_tape_sha256":digest(tape),"completed_carry_sha256":digest((*C.completed,*C.carry)),
            "gamma_lanes_sha256":digest(x for p in packets for x in p.signed_lanes),
            "gamma_winding_sha256":digest(p.winding_overflow for p in packets),
            "seam_starts":list(H.seam_starts),"aligned_N":N,"boundary_per_depth":A.boundary,
            "band_atoms":[vec(row) for row in L.atoms],"band_lifetime_moment":vec(L.moment),
            "mean_aligned_bias":show(sum(L.moment)),"mean_raw_bias":show(sum(sum(row) for row in raw)/d),
            "complete_energy":str(L.geodesic_energy),"aligned_error":show(aligned_error),
            "exact_lifetime_sha256":digest((*flat(L.atoms),*flat(A.original),*flat(signed_lifetime(raw)),*L.moment)),
            "bank_bands":bank,"frame_transport":frames,
            "overlap":{"shift":shift,"shared_drift":vec(W.shared_drift),"drift_bound":vec(W.drift_bound),
                "inclusion_exclusion":vec(W.inclusion_exclusion),
                "exact_sha256":digest((*W.merge_left,*W.merge_right,*W.merge_union,*W.inclusion_exclusion,*W.shared_drift,*W.drift_bound))}})
    assert n in cases[2]["seam_starts"]
    assert len({c["gamma_lanes_sha256"] for c in cases})==1
    bad=list(lock.scaled);bad[1]+=o.Q
    assert history(o,d,scaled=bad).force_mismatches==2
    try:completed_words(o,d,scaled=bad)
    except ValueError:pass
    else:raise AssertionError("mutation not rejected")
    return {"X":X,"I":[o.start,o.end],"N":o.N,"ports":len(o.ports),
        "prescribed_M":M,"probe_depth":d,"probe_M":16**d,"mutation_force_mismatches":2,"cases":cases}

def delayed(k,d):
    cycle=debruijn16(k);N=len(cycle)+d-1
    words=tuple(sum(cycle[(i+j)%len(cycle)]*16**(d-1-j) for j in range(d)) for i in range(N))
    L=lifetime(align(words,d))
    assert L.atoms[k]==CAP and all(a==(0,0,0,0) for j,a in enumerate(L.atoms) if j!=k)
    return {"order":k,"depth":d,"birth":str(F(k,d)),"lifetime":str(sum(L.moment)),
        "atom_sha256":digest(flat(L.atoms))}

if __name__=="__main__":
    print(json.dumps({"parent":"82a1549fa583d1c062c096c2eaa2ac078c85e627",
        "scope":"exact finite cyclic bands and target alignment; conservative bank, integer weights, off-schedule deeper calibration",
        "cases":[run(X) for X in (2112,3520,4992)],
        "delayed_symmetry_break_controls":[delayed(k,5) for k in (1,2,3)]},indent=2,sort_keys=True))
