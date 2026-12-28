"""Exact history/prime-overflow refinement, arithmetic controls, rank balances.

Finite test bank and integer weights only. Depth 2,3 are off schedule at
the chosen X. All entropy calculations summarize exact counted fibers.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import log
import json
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states,origin_trace
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history,readout_words,rank_split,seam_control,diagonal_packet
from observational_succ.talisman_memory import entropy


def digest(xs):
    h=sha256()
    for x in xs:
        x=F(x)
        for v in (int(x<0),abs(x.numerator),x.denominator):
            b=v.to_bytes(max(1,(v.bit_length()+7)//8),"big")
            h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()


def flat(rows):return (x for row in rows for x in row)
def show(x):return round(float(x),9)
def cond(y,x):return entropy(tuple(zip(x,y)))-entropy(tuple(x))


def run(X):
    o=Overlap.replay(certified_bank(X));M=aperture(X);d=3
    A=source_states(o);lock=literal_force_lock(o,16**d,X//8)
    P,n=seam_control(o);weights=tuple(range(1,len(o.ports)+1))
    cases=[]
    for name,tape in (("source",A),("historical_wrong_entry_lock",lock.scaled),
                      ("full_grid_positive_seam",P)):
        H=history(o,d,scaled=tape);assert H.force_mismatches==0 and H.bound.certified
        assert set(H.seam_starts)<=set(H.contact_starts)
        E=H.words[-1];R=readout_words(H)
        threshold=H.projection_thresholds
        assert len(threshold)==o.N
        seam_depth=tuple(next((j+1 for j,row in enumerate(H.seams) if row[i]),0)
                         for i in range(o.N))
        assert all(sum(row[i] for row in H.seams)<=1 for i in range(o.N))
        pe=H.projection_words[-1]
        assert all(e-p==int(t>0) for e,p,t in zip(E,pe,threshold))
        mismatch=tuple(o.start+i for i,(e,f) in enumerate(zip(E,R)) if e!=f)
        assert mismatch==H.seam_starts
        # Actual information seen at a prefix, accessible coarse bank
        # bucket, and the still-unrealized exact complementary residue.
        levels=[]
        for j in range(d):
            W=H.words[j];C=H.complements[j];B=H.primary[j]
            D=tuple(v%16 for v in H.words[j+1]);Fread=H.readouts[j]
            accessible=tuple(16*b//o.Q for b in B)
            WA=tuple(zip(W,accessible));WAC=tuple(zip(W,accessible,C))
            WC=tuple(zip(W,C))
            assert len(set(zip(WAC,B,D)))==len(set(zip(WAC,B)))
            h=cond(D,W);ha=cond(D,WA);hac=cond(D,WAC);hf=cond(Fread,W)
            assert abs(cond(Fread,WC))<1e-10
            assert -1e-10<=hac<=ha+1e-10<=h+2e-10
            alpha=sum(H.seams[j])/o.N
            binary=0 if alpha in (0,1) else -alpha*log(alpha)-(1-alpha)*log(1-alpha)
            assert abs(h-hf)<=binary+1e-10
            assert hac<=binary+1e-10
            levels.append({"d":j,"raw_conditional_entropy":show(h),"carried_readout_entropy":show(hf),
                "accessible_predictive_information":show(h-ha),
                "hidden_complement_reveal":show(ha-hac),"direct_primary_information":show(hac),
                "seams":sum(H.seams[j]),"seam_binary_entropy":show(binary)})
        square_packets=tuple(diagonal_packet(o,n,j,scaled=tape)
            for n in (o.start,o.start+1,o.end-d) for j in range(1,d+1))
        lanes_digest=digest(x for p in square_packets for x in p.signed_lanes)
        split=rank_split(o,H.words[1],H.words[2],weights)
        ea=log(16**d)-entropy(E);eb=log(16**d)-entropy(R)
        if name=="historical_wrong_entry_lock":
            assert Counter(E)[16**d-1]>=X//8+1
        if name=="full_grid_positive_seam":assert n in H.seam_starts
        cases.append({"name":name,"full_unwrapped_tape_sha256":digest(tape),
             "depth_words_sha256":digest(flat(H.words)),
             "fully_carried_complement_sha256":digest(flat(H.complements)),
             "primary_sha256":digest(flat(H.primary)),
             "readout_and_seam_sha256":digest((*flat(H.readouts),*flat(H.seams))),
             "fixed_start_projection_and_threshold_sha256":digest((*flat(H.projection_words),*threshold)),
             "direct_seam_transcript_entropy":show(entropy(seam_depth)),
             "projection_threshold_entropy":show(entropy(threshold)),
             "projection_nonzero_threshold_starts":[o.start+i for i,t in enumerate(threshold) if t],
             "fixed_start_projection_deficit":show(log(16**d)-entropy(pe)),
             "constant_origin":len(set(origin_trace(o,tape)))==1,
             "sampled_diagonal_signed_lane_sha256":lanes_digest,
             "sampled_diagonal_winding_overflow_sha256":digest(p.winding_overflow for p in square_packets),
             "seam_starts":list(H.seam_starts),"contact_starts":list(H.contact_starts),
             "raw_deficit_at_probe_depth":show(ea),"readout_deficit_at_probe_depth":show(eb),
             "largest_word_fiber":max(Counter(E).values()),
             "levels":levels,"rank_split":{
                 "cross_rank":show(split.cross_rank),"compression":show(split.compression),
                 "net_rank_release":show(split.parent_rank-split.child_rank),
                 "true_time_release":show(split.cross_time),
                 "exact_sha256":digest((split.cross_rank,split.compression,split.cross_time,
                                      split.parent_rank,split.child_rank,split.parent_time,split.child_time))}})
    assert len({c["sampled_diagonal_signed_lane_sha256"] for c in cases})==1
    bad=list(lock.scaled);bad[1]+=o.Q
    assert history(o,d,scaled=bad).force_mismatches==2
    return {"X":X,"I":[o.start,o.end],"N":o.N,"ports":len(o.ports),
        "prescribed_M":M,"probe_d":d,"probe_M":16**d,
        "contact_repulsion":H.bound.repulsion,"max_contact_starts":H.bound.max_starts,
        "bound_rational_sha256":digest((H.bound.epsilon,H.bound.radius)),
        "interior_diagonals":H.internal_diagonals,"positive_seam_target":n,
        "single_row_plus_Q_force_mismatches":2,"cases":cases}

if __name__=="__main__":
    print(json.dumps({"parent":"df540196a20860489e368a0da9bb27af3412f98d",
        "scope":"exact arithmetic, finite conservative bank, integer rank weights, off-schedule deeper refinement diagnostics",
        "cases":[run(X) for X in (1984,2688,3840)]},indent=2,sort_keys=True))
