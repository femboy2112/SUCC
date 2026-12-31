"""Deterministic compact and full native source replays."""
import argparse,json,sys
from dataclasses import asdict,is_dataclass
from hashlib import sha256
from itertools import product
from collections import Counter
sys.set_int_max_str_digits(0)
from observational_succ.talisman_bridge_dynamics import *
from observational_succ.talisman_ehhs import layout

def cv(x):
    if isinstance(x,F):return str(x)
    if is_dataclass(x):return cv(asdict(x))
    if isinstance(x,dict):return {str(k):cv(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [cv(v) for v in x]
    if isinstance(x,(set,frozenset)):return [cv(v) for v in sorted(x)]
    return x

def digest(x):return sha256(json.dumps(cv(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def root_motion(D):
    k=1
    while 3**k<=max(len(D["old_weights"]),len(D["new_weights"])):k+=1
    R={x for x in layout(STAR,STAR)["boundary"] if not x[0]}
    g=geometry_motion(STAR,STAR,R,R,3**k,3**k,D["old_weights"],D["new_weights"])
    assert g["entropy2_log_argument"]==D["entropy2_log_argument"]
    return dict(code_dimension=3**k,rank_trace=D["rank_trace"],purities=D["purities"],
                geometry_ratio=g["entropy2_log_argument"],message_dimension=len(D["message_alphabet"]),
                projected_determinism=D["deterministic_projection"],mergers=D["mergers"],splits=D["splits"],
                signed_current=D["signed_current"],excluded_current=D["excluded_current"],
                remaining_current=D["remaining_current"],lag_s1=time_dirichlet(D,1),
                lag_remaining_s1=time_dirichlet(D,1,remaining=True),digest=digest(D))

def run(full):
    births=[];gamma=[];pp=[];virtual=[];silent=[]
    for ell in (3,4):
        t=gamma_birth_flow(ell,include_rows=True)
        record=dict(level=ell,support=t["support"],steps=t["steps"],pad_digest=digest(t["pad"]),digest=digest(t))
        if full:record["full"]=t
        births.append(record)
    edits=[]
    for ell in range(1,7):
        for z in product((0,1),repeat=ell):
            R={i for i,b in enumerate(z) if b}
            for i in range(ell):
                t=cut_motion(ell,R,ell,R^{i})
                edits.append((ell,z,i,t["entropy2_log_argument"]))
            for b in (0,1):
                t=cut_motion(ell,R,ell+1,R|({ell} if b else set()))
                edits.append((ell,z,"append",b,t["entropy2_log_argument"]))
    for m in (5,6,7):
        t=gamma_motion(m);r=dict(epoch=m,digest=digest(t),charts={})
        for chart,c in t["charts"].items():
            records=[root_motion(z["motion"]) for z in c["cells"]]
            refinement=c["refinement"]
            k=1
            while 3**k<=max(len(z["weights"]) for z in refinement):k+=1
            R={x for x in layout(STAR,STAR)["boundary"] if x[0]==0}
            for a,b in zip(refinement,refinement[1:]):
                G=geometry_motion(STAR,STAR,R,R,3**k,3**k,a["weights"],b["weights"])
                assert G["entropy2_log_argument"]==b["entropy2_log_argument"]
            r["charts"][chart]=dict(cells=len(records),source_edges=sum(z["motion"]["n"] for z in c["cells"]),
                 sign_counts=dict(Counter("increase" if z["geometry_ratio"]>1 else "decrease" if z["geometry_ratio"]<1 else "equal" for z in records)),
                 records=records,refinement=tuple({k:v for k,v in z.items() if k not in ("weights","counts")} for z in refinement),
                 refinement_code_dimension=3**k)
        if full:r["full"]=t
        gamma.append(r)
    for x,d in [(x,d) for x in (1,3,27,703,10087) for d in (2,3)]+[(6171,4)]:
        t=pp_motion(x,96,d);r=dict(seed=x,depth=d,edges=len(t["rows"]),digest=digest(t),
                                   no_freshness=t["source"]["freshness"],recharge=t["source"]["tape"]["recharge"])
        if t["motion"]:r["root"]=root_motion(t["motion"])
        if full:r["full"]=t
        pp.append(r)
    for x,n,d in ((1,6,4),(27,12,8),(703,18,10),(6171,20,16),(27,30,32)):
        t=virtual_shadow(x,n,d)
        v=valuation_aperture(x,n,d,enumerate_limit=256)
        r=dict(seed=x,turns=n,depth=d,valuation_sum=v["valuation_sum"],necessary_side_bits=v["necessary_side_bits"],
               possible_endpoint_residues=v["possible_endpoint_residues"],shadow_terminal=t["shadow"][-1],
               original_terminal=t["original"][-1],checked=len(v["representatives"]),
               enumeration_complete=v["enumeration_complete"],digest=digest((t,v)))
        if full:r.update(shadow=t,aperture=v)
        virtual.append(r)
    for r in (4,5,8):
        L=silent_parameter(r);T=native_recharge(2**(L+1)-1,L+2+r)
        pulse=next(z for z in T["rows"] if z["raw_edge"][0]==L+1)
        assert pulse["volume"]["inert_contrast"]==r
        record=dict(R=r,L=L,capped=pulse["volume"]["inert_kernel"],uncensored=pulse["uncensored_inert"],
                    freshness=pulse["fresh_factor"],digest=digest(T))
        if full:record["payload"]=T
        silent.append(record)
    x=dict(enumerate((0,0,1,1)));clock=dict(enumerate(range(4)))
    controls=[report_motion(x,dict(enumerate(z)),2,clock) for z in ((0,0,0,0),(0,1,1,0))]
    assert Counter(r[5] for r in controls[0]["rail"])==Counter(r[5] for r in controls[1]["rail"])
    return cv(dict(gaps=[gap_motion(g) for g in range(1,9)],insertions=[split_gap(a,b) for a,b in product(range(1,5),repeat=2)],
                   birth_flows=births,cut_edits=len(edits),cut_edit_digest=digest(edits),gamma=gamma,pp=pp,
                   virtual=virtual,silent_controls=silent,nonclosure=controls,projection_counterexamples=[projection_counterexample(d) for d in range(3,11)]))

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");args=p.parse_args()
    print(json.dumps(run(args.full),sort_keys=True,indent=2))
