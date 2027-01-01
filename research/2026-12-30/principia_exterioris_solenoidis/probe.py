"""Exact inherited SF/PP/RHB/RH executions, compact or full marked receipts."""
from argparse import ArgumentParser
from dataclasses import asdict,is_dataclass
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from pathlib import Path
from random import Random
import json,sys
import exterior as EX

ROOT=Path(__file__).resolve().parents[3]
def load(name,path):
    s=spec_from_file_location(name,ROOT/path);m=module_from_spec(s)
    sys.modules[s.name]=m;s.loader.exec_module(m);return m

def plain(x):
    if isinstance(x,Q):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [plain(v) for v in x]
    return x

def digest(x):return sha256(json.dumps(plain(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def main():
    ap=ArgumentParser();ap.add_argument("--full",action="store_true");args=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    SF=load("ex_probe_sf","research/2026-12-27/principia_solenoidis_fibonacciani/fibonacci_solenoid.py")
    RH=load("ex_probe_rh","research/2026-12-30/principia_recyclationis_horizontis/recycling.py")
    RHB=RH.RHB
    ww,mm=SF.fibonacci_blocks(16)
    marks=[EX.Word.from_labels(w).compare_native(m) for w,m in zip(ww,mm)]
    fib=[]
    for k in range(2,17):
        a=EX.order_seam(marks[k],marks[k-1])
        assert a["commutator"]==SF.quarter_commutator(mm[k],mm[k-1])[0]
        assert a["normalized"]==Q((-1)**k,8)
        v=dict(k=k,rank=(marks[k].n,marks[k].P),normalized=a["normalized"],
               trace=marks[k].normalized.z.trace(),paired=EX.paired_cover(marks[k].normalized.z,3),
               seam_digest=digest(a))
        if args.full:v["seam"]=a
        fib.append(v)
    relay=[]
    for h in (1,2,4):
        f=SF.relay_family(h);w,v=map(EX.Word.from_labels,(f["w"],f["u"]))
        e=EX.equal_rank(w,v)
        terms=[Q(w.P-w.H,2)*t["transport"] for t in f["seam"]["terms"]]
        assert sum(terms)==e["area"]
        g=RHB.gamma((0,)+tuple(terms),1,1)
        assert g[-1]==e["area"] and RHB.gamma(g,-1,1)==(0,)+tuple(terms)
        l=RH.EA.history((f["x"]-1)//2,w.n)[0][-1]
        r=RH.EA.history((f["z"]-1)//2,v.n)[0][-1]
        o=EX.origin_exterior(l,r)
        assert o["source_gap"]==e["source_gap"]==2
        relay.append(dict(h=h,exterior=e,terms=terms,gamma=g,origin=o,native=f))
    # Actual paid small seam and exact unpaid deep arithmetic aperture kept distinct.
    l=RH.EA.history(6,1)[0][-1];r=RH.EA.history(1,1)[0][-1]
    paid=EX.origin_exterior(l,r);raw=int(paid["raw"]);n=l.word.n+r.word.n;m=3
    epoch=RHB.first_birth(3,n+m)
    family=RHB.masked_family(epoch,((3,n+m),),{"origin-det":raw})
    actual=int(family.rows[0][1][0]*3**(n+m))
    assert EX.decode_origin(actual,n,m,12)==paid["source_gap"]==10
    try:RHB.masked_family(epoch-1,((3,n+m),),{"origin-det":raw})
    except ValueError:pass
    else:raise AssertionError("underpaid accepted")
    deep=RH.bank_cut(27,37)["receipt"];late=EX.origin_exterior(deep["left"],deep["right"])
    silence=[];pulses={}
    for R in (1,3,5,8):
        d=RH.silent_prefix(R);p=d["pulse"];pulses[R]=p
        r=EX.pp_crossing(p)
        assert EX.vp(r["local_area"],2)==2*R
        arr=RH.inverse_census(d["terminal"],d["source"],d["cut"])
        assert [(v.source,v.depth) for v in arr]==[(d["source"],d["cut"])]
        v=dict(R=R,parameters=d["parameters"],source=d["source"],cut=d["cut"],exhaustion=d["exhaustion"],
               pulse=r,arrival=arr[0],credit=0,full_native_digest=digest(d))
        if args.full:v["native"]=d
        silence.append(v)
    epoch2=RHB.first_birth(3,4)
    alias=[RHB.paid_aperture(pulses[R],4,4,epoch2) for R in (5,8)]
    assert all(alias[0][k]==alias[1][k] for k in ("binary","ternary","aperture"))
    rng=Random(963270);hold=[];steps=0;switches=0;stops=0
    for _ in range(128):
        x=2*rng.randrange(1,2**32)+1;h=rng.randrange(1,4);n=rng.randrange(8,40)
        t=RHB.self_lag(x,h,n);r=EX.pp_tape(t)
        w=EX.word_area_tape(t.left_frames[-1].word.labels,x)
        states=tuple(f.x for f in t.left_frames);assert states==tuple(w["states"])
        S=tuple(f.S for f in w["words"]);i=w["impulses"]
        assert RHB.gamma(i,1,9)==S and RHB.gamma(S,-1,9)==i
        steps+=len(t.steps);switches+=sum(e.switched for e in t.steps);stops+=t.stopped is not None
        v=dict(source=x,lag=h,cut=n,stop=t.stopped,recharge=r["recharge"],loss=r["signed_loss"],
               area=r["area"],height=r["height"],central=w["area"][-1],real_bound=w["bound"],
               pair_digest=digest(r),native_digest=digest(t),word_digest=digest(w))
        if args.full:v.update(exterior=r,native=t,word=w)
        hold.append(v)
    result=dict(scope="Exact finite native observations; no global Collatz or selected BBP bound",
                fibonacci=fib,relay=relay,paid_origin=dict(mark=paid,epoch=epoch,raw_residue=actual,decoded=10),
                deep_origin_unpaid=late,silent=silence,paid_alias=alias,
                holdouts=hold,steps=steps,switches=switches,stops=stops)
    print(json.dumps(plain(result),sort_keys=True,indent=2))

if __name__=="__main__":main()
