"""Reproduce blind history, precision, Zeno and analytic-fibre receipts."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
sys.set_int_max_str_digits(0)
from observational_succ.talisman_aperture_decoder import *
from observational_succ.talisman_entanglement import silent_parameter

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    if isinstance(x,(set,frozenset)):return [cv(v) for v in sorted(x)]
    return x
def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def run(full):
    sources=[];silent=[];refinements=[];zeno=[];spectral=[]
    for x,n,d in [(x,n,8) for x,n in product((1,3,5,27,703,10087),(6,12,24))]+[(6171,32,12),(12345,20,16)]:
        T=native_decoder(x,n,d,extra=160);t=T["source"];a=T["gamma"]["letters"];A=sum(a)
        exact=decode_full_paid(t["C_impulse_delta"],t["B_impulse_delta"],
                               [(i,t["states"][i]-t["states"][i+1]) for i in (0,1)])
        assert exact["origin"]==x and exact["states"]==t["states"]
        initial=T["cases"]["initial_current"]["decoder"]
        D=refine_decode(initial,paid_reports(t,n,d,delta=True),d,d)
        refinements.append(dict(seed=x,turns=n,rank_before=D["before_rank"],rank_after=D["after_rank"],removed=D["removed_rank"],digest=digest(D)))
        # Sharp fixed initial-precision control: both reports have stated depth.
        high=compile_history(a,paid_reports(t,n,d+A,indices=(0,)))
        low=compile_history(a,paid_reports(t,n,d+A-1,indices=(0,)))
        assert target(high,d,d)["rank"]==1 and target(low,d,d)["rank"]==2
        P=predict_next(T["cases"]["states_current"]["decoder"],d,d)
        if P["clock"]["known"] is not None:
            assert P["clock"]["known"]==a[n] and P["target"]==T["cases"]["states_next"]["target"]
        H=predict_next(compile_history(a[:n],paid_reports(t,n,d+A,indices=(0,))),d,d)
        assert H["clock"]["known"]==a[n] and H["target"]["unique"]
        assert target_residue(H["decoder"],d,d)==(t["states"][n+1]%2**d,t["states"][n+1]%3**d)
        # Encode signed impulse payload and separate opaque natural marks.
        signed=tuple(t["C_impulse_delta"])+tuple(t["B_impulse_delta"])
        cell=rail_cell(signed);assert decode_rail(cell["center"])==signed
        r=dict(seed=x,turns=n,depth=d,first_nonzero=T["gamma"]["first"],
               next_letter=a[n],exact_decoder_mode=exact["mode"],exact_decoded_origin=exact["origin"],
               separately_anchored_modular_word=T["anchor_required"],required_origin_dyadic_depth=d+A,
               minimal_precision_rank_pair=(target(low,d,d)["rank"],target(high,d,d)["rank"]),
               rail_code_bits=cell["length"],valuation_sum=A,source_digest=digest(t),
               no_future_letter_prediction=dict(clock=P["clock"],target=P["target"]),
               precise_no_future_prediction=dict(clock=H["clock"],target=H["target"]),
               cases={k:dict(paid_origin_exponents=z["decoder"]["origin_exponents"],
                             target=z["target"],actual_index_for_validation=z["actual_index_for_validation"],
                             actual_report_for_validation=z["actual_report_for_validation"])
                       for k,z in T["cases"].items()},digest=digest(T))
        if full:r.update(payload=T,exact_decoder=exact,refinement=D,rail_cell=cell,sharp_low=low,sharp_high=high,prefix_prediction=P,precise_prefix_prediction=H)
        sources.append(r)
    for R in (4,5,8):
        L=silent_parameter(R);t=lag_one(2**(L+1)-1,L+2+R)
        g=gamma_word(t["C_impulse_delta"],t["B_impulse_delta"]);assert g["letters"]==t["letters"]
        E=decode_full_paid(t["C_impulse_delta"],t["B_impulse_delta"],[(i,t["states"][i]-t["states"][i+1]) for i in (0,1)])
        assert E["origin"]==t["source"]
        row=dict(R=R,L=L,first_nonzero_clock=g["first"][0],decoded_letters=len(g["letters"]),
                 same_origin=True,recharge=t["recharge"],digest=digest(t))
        if full:row.update(source=t,gamma=g,exact=E)
        silent.append(row)
    for x in (1,3,5,27,85,703,10087,6171,12345):
        t=zeno_adelic_step(x,12);y=odd_arrow(x)[1];z=next(r for r in t["arrow_walk"] if r["bound_certified"])
        row=dict(seed=x,output=y,letter=t["real"]["letter"],certified_depth=z["depth"],digest=digest(t))
        if full:row["payload"]=t
        zeno.append(row)
    for a in ((),(2,),(1,2),(2,2,2),(4,1,3)):
        D=compile_history(a,());B=zeta_bracket(D,2,8);C=zeta_bracket(D,2,32)
        assert B["lower"]<=C["lower"]<=C["upper"]<=B["upper"]
        row=dict(letters=a,origin=(D["origin_residue"],D["origin_step"]),terminal=(D["terminal_base"],D["terminal_step"]),
                 s=2,bracket_width_ratio=(C["upper"]-C["lower"])/(B["upper"]-B["lower"]),digest=digest((D,B,C)))
        if full:row.update(decoder=D,brackets=(B,C))
        spectral.append(row)
    gamma=gamma_force_replay(128)
    cohorts=[conditional_cohort(R,L) for R,L in ((8,4),(16,12),(9,6),(24,18),(21,14))]
    result=dict(native_sources=sources,refinements=refinements,silent=silent,zeno=zeno,spectral=spectral,
                raw_gamma=dict(clock=128,rows=len(gamma["replay"]),digest=digest(gamma)),
                cohorts=[{k:v for k,v in r.items() if k!="rows"} for r in cohorts])
    if full:result.update(full_gamma=gamma,full_cohorts=cohorts)
    return cv(result)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(run(a.full),sort_keys=True,indent=2))
