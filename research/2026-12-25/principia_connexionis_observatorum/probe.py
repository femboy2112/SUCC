"""Exact finite bridge and carry ledger; --full regenerates raw paths."""
import argparse,hashlib,json,sys
from fractions import Fraction as F
import connection as C
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
def enc(x):
    if isinstance(x,F):return [x.numerator,x.denominator]
    raise TypeError(type(x))
def dump(x):return json.dumps(x,default=enc,sort_keys=True,separators=(",",":"))
def digest(x):return hashlib.sha256(dump(json.loads(dump(x))).encode()).hexdigest()
def shrink(x,k,full):
    x[k+"_sha256"]=digest(x[k])
    if not full:del x[k]
def build(full=False):
    rows,null,births,v=C.recover(320)
    stats=[C.bridge_stats(s,d) for s in (F(1,2),F(1),F(7,3),F(6)) for d in range(1,9)]
    banks=[];corr=[];summaries=[];dynamic=[]
    for n,h,s0 in [(64,1,F(1,2)),(127,-3,F(2)),(192,1,F(3)),(320,-1,F(5,2))]:
        hb=C.horizon_bound(v,n,h);d=hb["d"];i=hb["start"]
        for kind,s in (("ordinary",s0),("affine",hb["s"])):
            aff=kind=="affine"
            r=C.path_bank(v,i,d,h,s,aff,v[i]["P"] if aff else F())
            box=C.phase_box(r)
            dp=C.dynamic_bridge(v,i,d,h,s,aff,v[i]["P"] if aff else F())
            assert dp==C.aggregated_paths(r);dynamic.append(dp)
            if aff:assert box[1]<=hb["modulus_squared_upper"]
            banks.append(dict(n=n,h=h,s=s,d=d,kind=kind,paths=r,box=box))
            summaries.append(dict(n=n,h=h,s=s,d=d,kind=kind,box=box,contrast=hb["contrast"],
                                  cap=hb["modulus_squared_upper"] if aff else None))
            for z in r:
                cr=C.corrected_route(v,i,z["length"],z["labels"],aff)
                assert cr["output"]==cr["expected"];corr.append(cr)
    # Longer independent holdout bridge; not the matched log-horizon case.
    for aff in (False,True):
        i,d,h,s=241,5,-2,F(7,3)
        r=C.path_bank(v,i,d,h,s,aff,v[i]["P"] if aff else F())
        dp=C.dynamic_bridge(v,i,d,h,s,aff,v[i]["P"] if aff else F())
        assert dp==C.aggregated_paths(r);dynamic.append(dp)
        for z in r:
            cr=C.corrected_route(v,i,z["length"],z["labels"],aff)
            assert cr["output"]==cr["expected"];corr.append(cr)
        banks.append(dict(n=i+d,h=h,s=s,d=d,kind="holdout_affine" if aff else "holdout_ordinary",paths=r,box=C.phase_box(r)))
    seed=-v[-1]["P"]/16**(len(v)-1)
    control=C.gauge_controls(v,36,[2,1,2],["P","Q","P"],seed)
    sv=C.shifted(v,seed);a=C.source_defects(v,sv)
    assert a["anchor"]==seed and not any(a["defects"])
    b=next(x for x in births if x["t"]>20)
    ed=C.SUP.E.admission(rows,null,b,(b["d"]+1)%b["p"],len(v)-1)
    assert not ed["literal_range"]
    lv=C.late_edit(v,b["t"],ed["delta"]);e=C.source_defects(v,lv)
    assert e["anchor"]==0 and e["defects"][b["t"]-1]==ed["delta"]
    assert sum(bool(x) for x in e["defects"])==1
    assert all(z["delta"]==w["delta"] for z,w in zip(v,lv))
    out=dict(scope="actual source; labelled comparison paths not selected BBP trajectory",clocks=len(v)-1,birth_count=len(births),
             source=rows,null=null,births=births,vertices=v,stats=stats,banks=banks,dynamic=dynamic,corrections=corr,
             gauge=control,seed_defects=a,late_edit=ed,late_defects=e,shifted_vertices=sv,edited_vertices=lv,
             summaries=summaries,paths=sum(len(x["paths"]) for x in banks))
    for k in ("source","null","births","vertices","stats","banks","dynamic","corrections","gauge","seed_defects","late_edit","late_defects","shifted_vertices","edited_vertices"):
        shrink(out,k,full)
    return out
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(dump(build(a.full)))
