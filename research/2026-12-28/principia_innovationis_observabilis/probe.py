"""Marked prefix quadratic and genuinely prequential completed-digit tests.

Finite probe weights are integers. Off-schedule depth 2 is diagnostic.
No empirical prediction result certifies the asymptotic selected gate.
"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
import json

from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states,origin_trace
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import history,readout_words,seam_control,diagonal_packet
from observational_succ.talisman_memory import completed_words,seam_threshold,entropy
from observational_succ.talisman_innovation import (
    BASE,quadratic,refinement_gain,prime_ward,prequential,ladder,
    seam_transport,check_chronological_words,hot_word_lower,suffix_guard,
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
def transport_info(T,transcript):
    H=entropy(transcript)
    assert float(sum(T.before_gain))<=2*H+1e-10
    assert float(sum(T.after_gain))<=2*H+1e-10
    return {"transcript_entropy":show(H),
      "sum_before":show(sum(T.before)),"sum_after":show(sum(T.after)),
      "before_gain":show(sum(T.before_gain)),"after_gain":show(sum(T.after_gain)),
      "exact_sha256":digest((*T.before,*T.after,*T.marked,*T.before_gain,*T.after_gain))}


def run(X):
    o=Overlap.replay(certified_bank(X));M=aperture(X);d=2
    A=source_states(o);B=literal_force_lock(o,16**d,X//8);P,n=seam_control(o)
    weights=tuple(range(1,len(o.ports)+1))
    outs=[]
    for name,tape in (("source",A),("historical_wrong_entry_lock",B.scaled),("full_grid_seam",P)):
        H=history(o,d,scaled=tape);assert H.force_mismatches==0
        C=completed_words(o,d,scaled=tape)
        assert check_chronological_words(C.completed,d)
        suffix_q=suffix_guard(C.completed,d)
        assert C.raw==H.words[-1]
        S=tuple(tuple(r[i] for r in H.seams) for i in range(o.N))
        R=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(C.raw,C.completed,C.carry))
        transports={
            "direct_primary":transport_info(seam_transport(C.raw,readout_words(H),S,d),S),
            "fixed_start_projection":transport_info(seam_transport(C.raw,H.projection_words[-1],H.projection_thresholds,d),H.projection_thresholds),
            "completion":transport_info(seam_transport(C.raw,C.completed,R,d),R)}
        levels=[]
        for j,((w,e),(z,f)) in enumerate(zip(ladder(C.raw,d),ladder(C.completed,d))):
            Q=prime_ward(o,w,e,weights,direct=True)
            online=prequential(z,f)
            assert online.empirical_bias==suffix_q[j]
            assert online.empirical_bias-online.online_advantage==online.exact_regret/o.N
            # The ordinal index is an explicit leakage diagnostic: full
            # marked identity predicts perfectly on a fitted finite tape.
            G=refinement_gain(z,tuple(zip(z,range(o.N))),f)
            assert G.refined==BASE
            levels.append({"depth":j,"raw_quadratic":show(Q.quadratic),
                "prime_signed":show(Q.signed_pair),"primary_subtraction":show(Q.primary_subtraction),
                "self_restoration":show(Q.self_restoration),"integer_weight_epsilon":show(Q.epsilon),
                "completed_quadratic":show(online.empirical_bias),
                "chronological_online_advantage":show(online.online_advantage),
                "regret_per_start":show(online.exact_regret/o.N),
                "regret_upper_per_start":show(online.upper_regret/o.N),
                "clock_identity_leakage_gain":show(G.gain),
                "exact_energy_sha256":digest((Q.quadratic,Q.signed_pair,Q.primary_subtraction,Q.self_restoration,
                    online.empirical_bias,online.cumulative_loss,online.hindsight_loss,online.exact_regret,online.upper_regret)),
                "prequential_forecasts_and_scores_sha256":digest((*[x for p in online.forecasts for x in p],*online.losses))})
        alpha,floor,actual=hot_word_lower(C.raw,d)
        packets=tuple(diagonal_packet(o,t,j,scaled=tape)
            for t in (o.start,o.end-d) for j in range(1,d+1))
        outs.append({"name":name,"unwrapped_sha256":digest(tape),"raw_sha256":digest(C.raw),
            "completed_and_unwrapped_carry_sha256":digest((*C.completed,*C.carry)),
            "gamma_signed_lanes_sha256":digest(x for p in packets for x in p.signed_lanes),
            "gamma_winding_sha256":digest(p.winding_overflow for p in packets),
            "constant_origin":len(set(origin_trace(o,tape)))==1,"seam_starts":list(H.seam_starts),
            "max_raw_word_fiber":max(Counter(C.raw).values()),"hot_mass":show(alpha),
            "hot_word_lower":show(floor),"mean_raw_quadratic":show(actual),
            "levels":levels,"transports":transports})
    assert len({o["gamma_signed_lanes_sha256"] for o in outs})==1
    assert n in outs[2]["seam_starts"]
    bad=list(B.scaled);bad[1]+=o.Q
    assert history(o,d,scaled=bad).force_mismatches==2
    try:completed_words(o,d,scaled=bad)
    except ValueError:pass
    else:raise AssertionError("mutation not detected")
    return {"X":X,"I":[o.start,o.end],"N":o.N,"ports":len(o.ports),"prescribed_M":M,
            "probe_M":16**d,"probe_depth":d,"plus_Q_force_mismatches":2,"cases":outs}

def signed_guard():
    o=Overlap.replay((257,));Q=prime_ward(o,(0,)*o.N,tuple(n%4 for n in range(o.start,o.end+1)),(1,),direct=True)
    assert Q.signed_pair<0<Q.quadratic
    return {"p":257,"N":o.N,"order":o.ports[0].order,"quadratic":str(Q.quadratic),
            "signed_pair":str(Q.signed_pair),"primary_subtraction":str(Q.primary_subtraction),
            "self_restoration":str(Q.self_restoration)}

if __name__=="__main__":
    print(json.dumps({"parent":"4cde87c2b5e70af23279ca1a1c7fba2fa9785564",
      "scope":"exact finite projections and prequential scores; conservative bank/finite integer weights; off-schedule deeper level",
      "cases":[run(X) for X in (1664,2944,4416)],"signed_graph_negative_control":signed_guard()},indent=2,sort_keys=True))
