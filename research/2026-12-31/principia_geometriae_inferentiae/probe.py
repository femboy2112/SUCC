"""Exact deterministic native source receipts. --out writes canonical raw
JSON, with complete source/carry per packet, for deterministic gzip archival."""
import argparse, json
from hashlib import sha256
from dataclasses import is_dataclass,fields
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.likelihood_geometry import *
from observational_succ.talisman_carry_coherence import native_carry_pairs,pp_carry_current,STATES,transition
from observational_succ.causal_bayes import initial,advance,observe
from observational_succ.noncommuting_proof_transport import Instrument,finite_future_equivalence

def plain(x):
    if isinstance(x,Q):return str(x)
    if is_dataclass(x):return {f.name:plain(getattr(x,f.name)) for f in fields(x)}
    if isinstance(x,dict):return {str(k):plain(v) for k,v in sorted(x.items(),key=lambda a:repr(a[0]))}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    if isinstance(x,(set,frozenset)):return [plain(v) for v in sorted(x,key=repr)]
    return x

def byte(x):return json.dumps(plain(x),sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()
def digest(x):return sha256(byte(x)).hexdigest()

def main():
    # Preregistered contrast: equal-cover reference implies zero tower defect;
    # an unequal fibre under re-uniformization does not. Word lengths / sums
    # alone fail to predict offset-dependent ternary endpoint.
    b=gamma_birth_geometry(4);p=affine_pad_geometry(2)
    c=collatz_census(3,6,2);c2=collatz_census(2,5,3)
    # Independent actual native RZ time windows, not independent underlying source.
    r6=native_carry_pairs(6,4);r7=native_carry_pairs(7,4)
    def cases(raw):
        return tuple((r["mark"],STATES.index(r["rail"][0]["outgoing"]),
                     STATES.index(r["rail"][2]["outgoing"])) for r in raw["rows"])
    t,h=empirical_rows(cases(r6),4,4),empirical_rows(cases(r7),4,4)
    assert set(w for w,*_ in t["cases"]).isdisjoint(w for w,*_ in h["cases"])
    ref=transition(3)
    base=conditional_brier(ref,h["cases"]);learned=conditional_brier(t["kernel"],h["cases"])
    touched=tuple((i,innovation(ref[i],r)) for i,r in enumerate(t["kernel"]) if r is not None)
    shift=tuple((i,innovation(a,b)) for i,(a,b) in enumerate(zip(t["kernel"],h["kernel"])) if a is not None and b is not None)
    # Actual fixed-source PP record: a conditional occurrence law, no claimed
    # transferability or model-derived next-step frequencies.
    pp=pp_carry_current(27,12,3)
    pp_chart=empirical_rows(tuple((r["mark"],STATES.index(r["before"]),STATES.index(r["after"]))
                                   for r in pp["rows"]),4,4)
    def field(d):
        return FiniteCarrier(4,(Instrument("x",(0,0,1,1),d,(True,)*4),
                                Instrument("y",(0,1,0,1),d,(True,)*4)),
                             "two paid readouts","two-bit basis")
    frozen=field((0,0,0,0));live=field((0,1,2,3))
    g1,g2=experiment_geometry(frozen),experiment_geometry(live)
    a=(Q(1,2),0,0,Q(1,2));z=(0,Q(1,2),Q(1,2),0)
    assert g1["rank"]==3 and g2["rank"]==4
    assert predict_geometry(g1,a)==predict_geometry(g1,z)
    assert predict_geometry(g2,a)!=predict_geometry(g2,z)
    for g in (g1,g2):
        assert all(path_indicator(g["field"],w)==r for w,r in g["basis"])
    # Full paid marked update after x: y's target likelihood changes from flat to deterministic.
    prior=initial(live,(Q(1,4),)*4,version="v1")
    ch1=transport_chart(live,prior,(0,1,1,0),"y")
    post=observe(advance(live,prior,"x"),0)["branch"]["posterior"]
    ch2=transport_chart(live,post,(0,1,1,0),"y")
    moving=full_fisher((Q(1,2),)*2,((Q(1,2),)*2,)*2,(0,0),((1,-1),(-1,1)))
    # Structural nonidentifiability of a moving channel from report marginal.
    assert moving["visible"]==0 and moving["joint"]==4
    packet=dict(reference=dict(gamma=b,pad=p,collatz=c,collatz_holdout=c2,
                   equal_K=(collatz_cylinder((1,2),2),collatz_cylinder((2,1),2)),
                   destructive=g1,nondestructive=g2,prior_a=a,prior_b=z,
                   invisible_signed_current=innovation(a,z),before=ch1,after=ch2,fisher=moving,
                   metric_destructive=experiment_metric(g1,(Q(1,4),)*4,g1["null"][0]),
                   metric_live=experiment_metric(g2,(Q(1,4),)*4,g1["null"][0]),
                   pp=pp,pp_chart=pp_chart),
                selected_train=dict(native=r6,chart=t,reference_defect=touched),
                selected_holdout=dict(native=r7,chart=h,reference=base,learned=learned,shift=shift))
    receipt=dict(scope="complete finite reference laws and separately declared selected occurrence laws",
        gamma=dict(rows=len(b["native"]["rows"]),fibre_sizes=tuple(len(g["refinement"]["raw"][0][1]) for g in b["levels"]),
                   likelihood=Q(1,3),path_mass=b["evidence"]["odds"][-1]),
        pad=dict(rows=len(p["rows"]),single_likelihood=Q(1,9),pair_posterior_point_mass=True),
        collatz=tuple(dict(m=x["m"],D=x["D"],d=x["d"],rows=len(x["rows"]),
                           paid_mass=1-x["censor_mass"],censor_mass=x["censor_mass"],
                           cylinders=len(x["predictions"]),source_conditionals=len(x["source_conditionals"]))
                      for x in (c,c2)),
        equal_K=dict(words=((1,2),(2,1)),mass=Q(1,8),endpoint_mod9=(4,2)),
        selected=dict(train_count=len(t["cases"]),holdout_count=len(h["cases"]),
                      train_counts=t["counts"],holdout_counts=h["counts"],
                      reference_brier=base["mean"],learned_brier=learned["mean"],
                      reference_coverage=base["coverage"],learned_coverage=learned["coverage"],
                      learned_worse=learned["mean"]>base["mean"]),
        pingpong=dict(rows=len(pp["rows"]),counts=pp_chart["counts"]),
        experiment=dict(destructive_rank=g1["rank"],nondestructive_rank=g2["rank"],
                        pure_equivalent_pairs=finite_future_equivalence(frozen),null=g1["null"],
                        destructive_metric=packet["reference"]["metric_destructive"]["metric"],
                        nondestructive_metric=packet["reference"]["metric_live"]["metric"]),
        history=dict(before=ch1["chart"]["kernel"],after=ch2["chart"]["kernel"]),
        fisher=dict(prior=moving["prior"],conditional=moving["conditional"],
                    joint=moving["joint"],visible=moving["visible"],fibres=moving["fibres"]),
        packet_sha256={k:digest(v) for k,v in packet.items()})
    return receipt,packet

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path);args=ap.parse_args()
    r,p=main()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
        for k,v in p.items():
            (args.out/(k+".json")).write_bytes(byte(v))
    print(json.dumps(plain(r),sort_keys=True,indent=2))
