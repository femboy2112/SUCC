"""Exact acquisition fixtures and marked native RZ transfer. --out writes
canonical raw carry; earlier full m6/m7 source tapes are inherited from GI."""
import argparse,json,sys
from pathlib import Path
from dataclasses import fields,is_dataclass
from hashlib import sha256
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from observational_succ.causal_identification import *
from observational_succ.causal_bayes import initial
from observational_succ.likelihood_geometry import exact_words
from observational_succ.talisman_carry_coherence import native_carry_pairs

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
    n=4;I=(0,1,2,3);E=(0,0,0,0);T=(True,)*4
    x=(0,0,1,1);y=(0,1,0,1);target=(0,1,1,0)
    f=FiniteCarrier(n,(Instrument("x",x,E,T),Instrument("y",y,E,T)),"two-bit paid source","basis")
    a=Instrument("keepx",x,I,T);g=grant(f,(a,))
    old=cost_geometry(f,{"x":1,"y":1});new=cost_geometry(g,{"x":1,"y":1,"keepx":1})
    ac=acquisition(f,g)
    b=initial(f,(Q(1,4),)*4,version="v1")
    use={name:Q(1,20) for name in ("x","y","keepx")}
    cheap=acquisition_plan(f,b,target,(a,),use,{"keepx":Q(1,10)},3)
    costly=acquisition_plan(f,b,target,(a,),use,{"keepx":Q(1,2)},3)
    too_short=acquisition_plan(f,b,target,(a,),use,{"keepx":Q(1,10)},2)
    live=FiniteCarrier(n,(Instrument("x",x,I,T),Instrument("y",y,I,T)),"two-bit preserving source","basis")
    m=macro(live,"paired",("x","y"));live2=grant(live,(m["instrument"],))
    paid=cost_geometry(live2,{"x":1,"y":1,"paired":2});compiled=cost_geometry(live2,{"x":1,"y":1,"paired":1})
    idle=FiniteCarrier(n,(Instrument("idle",E,I,T),),"two-bit library","basis")
    xa,ya=live.actions
    # Fixed typed candidate menus; rank gains not a submodular set function.
    synth=tuple(acquisition(idle,grant(idle,z)) for z in ((xa,),(ya,),(xa,ya)))
    offset=[];sharp=[]
    for K in range(1,10):
        for mlen in range(1,K+1):
            for w in exact_words(mlen,K):
                if sum(w)!=K:continue
                z=offset_rail(w);D=K-1
                dec=decode_offset(mlen,K,z["C"],D);assert dec==w
                seed=z["seed"]+2**(K+1)*3
                assert actual_word(seed,mlen)[0]==w
                offset.append(dict(rail=z,precision=D,residue=z["C"]%2**D,decoded=dec,
                                   audit_seed=seed,audit=actual_word(seed,mlen)))
            if 1<mlen<K:
                pair=((1,)*(mlen-2)+(K-mlen,2),(1,)*(mlen-2)+(K-mlen+1,1))
                z=separating_precision(*pair);assert z["precision"]==K-1
                sharp.append(z)
    pair=((1,3,3),(2,4,1));collision=separating_precision(*pair)
    assert residue(collision["left"]["affine"].offset,3)==residue(collision["right"]["affine"].offset,3)==11
    # Registered feature library, prices are design units not runtime.
    # Base first carry; candidates: third carry, source cut, first s digit,
    # first t digit, second-coordinate carry. No determinant as a read.
    # m6/m7 raw tape from GI is inherited verbatim; m8 new chronology retained here.
    def rows(raw):
        return tuple((r["mark"],(r["rail"][0]["outgoing"],r["rail"][2]["outgoing"],
             r["source_cut"],r["rail"][0]["ports"][0],r["rail"][0]["ports"][1],
             r["rail"][1]["outgoing"]),int(r["determinant"]>0)) for r in raw["rows"])
    r6,r7,r8=(native_carry_pairs(i,4) for i in (6,7,8))
    train=static_select(rows(r6),(0,),(1,2,3,4,5),{i:Q(1,40) for i in range(1,6)},Q(1,20))
    base=train["choices"][0]["partition"];best=train["best"]["partition"]
    def audit(raw):
        b=static_partition(rows(raw),base["features"]);p=static_partition(rows(raw),best["features"])
        tr0,tr1=frozen_transfer(base,b),frozen_transfer(best,p)
        a={r[0]:r[-1] for r in tr0["scored"]};z={r[0]:r[-1] for r in tr1["scored"]}
        common=sorted(a.keys()&z.keys());missing=sorted(set(w for w,*_ in p["rows"])-set(a)-set(z))
        # If new chart abstains, fallback to baseline if paid. Evaluate paired
        # common baseline-covered marks separately; do not compare different coverages as equal.
        fallback=tuple((w,z.get(w,a[w]),w in z) for w in sorted(a))
        return dict(base=b,selected=p,frozen_base=tr0,frozen_selected=tr1,
                    paired=tuple((w,a[w],z[w]) for w in common),
                    paired_base=sum(a[w] for w in common)/len(common),
                    paired_selected=sum(z[w] for w in common)/len(common),
                    baseline_covered_fallback=fallback,
                    baseline_covered_fallback_mean=sum(x[1] for x in fallback)/len(fallback),
                    jointly_unpaid=tuple(missing))
    h7,h8=audit(r7),audit(r8)
    native=dict(train=train,transfer7=h7,transfer8=h8,
                inherited_raw={"m6":"GI selected_train.json.gz","m7":"GI selected_holdout.json.gz.part-*"},
                inherited_raw_sha={"m6":digest(r6),"m7":digest(r7)})
    experiment=dict(acquisition=ac,old_cost=old,new_cost=new,old_birth=target_birth(old,target),
         new_birth=target_birth(new,target),plan_cheap=cheap,plan_expensive=costly,plan_short=too_short,
         macro=m,macro_gain=acquisition(live,live2),macro_paid=paid,macro_compiled=compiled,
         paid_birth=target_birth(paid,target),compiled_birth=target_birth(compiled,target),
         complementary=synth,offset=tuple(offset),sharp=tuple(sharp),collision=collision)
    packet=dict(experiment=experiment,selected=native,native_m8=r8)
    def compact(h):
        return dict(rows=len(h["base"]["rows"]),base_risk=h["base"]["risk"],selected_risk=h["selected"]["risk"],
                    base_coverage=h["frozen_base"]["coverage"],selected_coverage=h["frozen_selected"]["coverage"],
                    paired_rows=len(h["paired"]),paired_base=h["paired_base"],paired_selected=h["paired_selected"],
                    baseline_covered_fallback=h["baseline_covered_fallback_mean"],
                    base_frozen=h["frozen_base"]["mean"],unpaid_both=len(h["jointly_unpaid"]))
    r=dict(scope="finite paid operation models and retrospective chronological arithmetic charts",
           acquisition=dict(rank_before=ac["old"]["rank"],rank_after=ac["new"]["rank"],gain=ac["gain"],
                            before_target_cost=experiment["old_birth"]["cost"],after_target_cost=experiment["new_birth"]["cost"],
                            cheap=cheap["choice"],cheap_value=cheap["value"],expensive=costly["choice"],
                            short=too_short["choice"],macro_gain=experiment["macro_gain"]["gain"],
                            paid_macro_birth=experiment["paid_birth"]["cost"],compiled_macro_birth=experiment["compiled_birth"]["cost"],
                            complementarity=tuple(z["gain"] for z in synth)),
           decoder=dict(words=len(offset),sharp_classes=len(sharp),collision_words=pair,C=(31,85),endpoint_mod27=11,
                        minimum_pair_precision=collision["precision"],universal_precision="K-1"),
           training=dict(rows=len(base["rows"]),extra=train["best"]["extra"],price=train["best"]["price"],
                         base_risk=base["risk"],selected_risk=best["risk"],base_rank=base["rank"],selected_rank=best["rank"]),
           transfer7=compact(h7),transfer8=compact(h8),packet_sha256={k:digest(v) for k,v in packet.items()})
    return r,packet

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--out",type=Path);args=ap.parse_args()
    r,p=main()
    if args.out:
        args.out.mkdir(parents=True,exist_ok=True)
        for k,v in p.items():(args.out/(k+".json")).write_bytes(byte(v))
    print(json.dumps(plain(r),sort_keys=True,indent=2))
