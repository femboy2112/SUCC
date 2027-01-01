"""Exact deterministic bounded replay. --full retains all raw marks/journals."""
import argparse,json,hashlib,sys
from dataclasses import asdict
from fractions import Fraction as F
from random import Random

from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_history import history,seam_control
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_memory import completed_words,seam_threshold
from observational_succ.talisman_existential import current_energy,origin_ledger
from observational_succ.talisman_logarithm import (
    formal_exp,formal_log,euler_log,prime_powers,gamma_coefficients,
    compression_certificate,negative_log_deck,compare_constants,
    log_energy,log_ward,log_transport,native_stride,port_journal,
    causal_log_score,chronological_form,log_matrix,solve_zero_mean,
)

# These are trusted, fixed-input computed integers, not arbitrarily supplied strings.
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)


def digest(x):
    return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()


def window(X,full):
    o=Overlap.replay(certified_bank(X))
    actual=source_states(o);d=2
    lock=literal_force_lock(o,16**d,X//8)
    seam,sc=seam_control(o)
    # Independent exact rational replay of original BBP prefix.
    u=F(0)
    for n in range(1,o.end+1):
        u=16*u+F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
        assert u*o.D==o.scaled[n]
    V=tuple(o.ports[0].label(n) for n in range(o.start,o.end+1))
    cases={}
    for name,tape in (("literal",actual),("historical_wrong_entry",lock.scaled),("full_grid_seam",seam)):
        hist=history(o,d,scaled=tape)
        wards=[asdict(log_ward(hist,j,V)) for j in range(d)]
        transport=[log_transport(o,hist,j,scaled=tape) for j in range(d)]
        done=completed_words(o,d,scaled=tape)
        threshold=tuple(seam_threshold(a,b,d,c) for a,b,c in zip(done.raw,done.completed,done.carry))
        causal=[causal_log_score(done.completed,d,j) for j in range(d)]
        edges=[]
        for h in (1,3,5):
            for n in (o.start,o.start+o.N//2,o.end-h):
                mark,carry,edge=native_stride(o,n,h,scaled=tape)
                assert edge.residual==0
                edges.append((tuple(asdict(x) for x in mark),carry,asdict(edge)))
        marked_unavailable=tuple(asdict(x) for x in port_journal(o,o.start,o.ports[0].p,2))
        assert not marked_unavailable[0]["available"]
        # Chronological form observes the actual completed last digits, not a
        # wrapped tape or a replacement model.
        chrono=chronological_form(tuple(F(x%16,15) for x in done.completed))
        entry_ledger=origin_ledger(o,tape)
        assert not any(entry_ledger[1][1:]) and len(set(entry_ledger[2]))==1
        raw={"origin_ledger":entry_ledger,"clock_interval":(o.start,o.end),"D":o.D,"Q":o.Q,"L":o.L,
            "original_prefix_scaled":o.scaled,"original_signed_taps":o.taps,
            "ports":tuple(asdict(p) for p in o.ports),"actual_scaled":tape,
            "history":asdict(hist),"completion":asdict(done),
            "completion_thresholds":threshold,"gamma_talisman_edges":edges,
            "unavailable_prime":marked_unavailable,
            "causal":tuple(asdict(x) for x in causal)}
        cases[name]={"raw_sha256":digest(raw),"origin_impulse_nonzero":bool(entry_ledger[1][0]),"ward":wards,"transport":transport,
            "causal":tuple((x.depth,x.pressure,x.prequential_advantage,x.regret) for x in causal),
            "boundary_pressure":chrono[1],"interior_pressure":chrono[0],
            "seams":hist.seam_starts,"completion_threshold_count":sum(x!=0 for x in threshold),
            "sum_pe":sum(x["pe_pressure"] for x in wards),
            "sum_log_upper":sum(x["pressure"] for x in wards),
            "sum_bias":sum(x["bias"] for x in wards)}
        if full:cases[name]["raw"]=raw
    assert sc in cases["full_grid_seam"]["seams"]
    bad=list(actual);bad[1]+=o.D
    _,_,e=native_stride(o,o.start,1,scaled=bad)
    assert e.residual==1 and e.predicted%1==e.end%1 and e.raw_current
    return {"X":X,"N":o.N,"bank":tuple(p.p for p in o.ports),
            "prescribed_aperture":aperture(X),"depth":d,
            "historic_entry_shift":lock.delta,"seam_clock":sc,"cases":cases,
            "winding_only_mutation":(e.residual, bool(e.raw_current), e.predicted%1==e.end%1)}


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--full",action="store_true");a=parser.parse_args()
    # Fresh cuts not used by unit tests. Exact coefficients rather than logs.
    fc=[]
    for N in (211,257,317):
        L=euler_log(N);J=(F(0),)+(F(1),)*N
        assert formal_log(J)==L and formal_exp(L)==J
        for alpha in (F(4,3),F(-3,2),F(5,2)):
            assert formal_exp(tuple(alpha*x for x in L))==gamma_coefficients(N,alpha)
        fc.append((N,len(prime_powers(N)),digest(L)))
    c,kappa,eps=compare_constants()
    rng=Random(617238);holds=0
    for m in (5,9,16,19):
        A=log_matrix(m,F(1,16),8)
        for _ in range(20):
            v=[F(rng.randrange(-21,22),rng.randrange(1,8)) for i in range(m-1)]
            v.append(-sum(v));pe=current_energy(v);lp=log_energy(v)
            x=solve_zero_mean(A,v)
            assert lp==c/(4*m)*sum(a*b for a,b in zip(v,x))
            z=sum(x*x for x in v)
            assert lp>=pe+c*z/(m*(1+4*c)) and lp/(1+eps)<=pe+c*z/m
            holds+=1
    total,ret,ext,return_tape,exit_tape=compression_certificate((3,-1,2,-4,1),4096)
    assert total==ret+ext
    decks=tuple(asdict(negative_log_deck((2,3,5,7,11),t))
                for t in ((0,0,0,0,0),(2,-1,1,0,0)))
    assert decks[0]["signed_product"]==decks[1]["signed_product"] and decks[0]["winding"]!=decks[1]["winding"]
    result={"formal_holdouts":fc,"log_green_holdouts":holds,
        "constants":{"q":F(1,16),"H":8,"c":c,"kappa":kappa,"tail_epsilon":eps},
        "negative_log_decks":decks,
        "compression":{"total":total,"radix_return":ret,"exit":ext,
                       "return_tape":return_tape,"exit_count":len(exit_tape),"exit_sha256":digest(exit_tape)},
        "windows":[window(X,a.full) for X in (1568,2336,3136)]}
    if a.full:result["compression"]["exit_tape"]=exit_tape
    print(json.dumps(result,sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()
