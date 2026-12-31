"""Exact parent probes. --full includes every marked record (not just checksums)."""
from argparse import ArgumentParser
from dataclasses import asdict,is_dataclass
from fractions import Fraction as Q
from hashlib import sha256
from random import Random
import json,sys
import calorimetry as C

def plain(x):
    if isinstance(x,Q):return str(x)
    if is_dataclass(x):return plain(asdict(x))
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [plain(v) for v in x]
    return x

def digest(x):return sha256(json.dumps(plain(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def reference(q,d):
    EX=C.EX;G=[]
    if q==2:
        G=[(t,EX.vp(t,2)) for t in range(2**d)]
    elif q==3:
        a=[EX.ZERO];b=EX.ONE
        for j in range(d):
            a=[z+b.scale(t) for z in a for t in range(3)]
            b=b*EX.BETA
        G=[(z,EX.beta_depth(z)) for z in a]
        # Representatives are actually pairwise distinct modulo the full deck.
        assert all((v:=EX.beta_depth(z-y)) is not None and v<d for i,z in enumerate(a) for y in a[:i])
    elif q==4:
        a=[EX.E(A,B) for A in range(2**d) for B in range(2**d)]
        G=[(z,None if z==EX.ZERO else min(EX.vp(t,2) for t in (z.a,z.b) if t)) for z in a]
        for z,v in G:
            mark=EX.norm_marks(z)
            assert mark["binary"]==v
    assert len(G)==q**d
    rows=[]
    for z,v in G:
        s=C.shell(q,v,d)
        if q==2:assert s["shell"]==EX.shells(z,2,d)
        if q==3:assert s["shell"]==tuple(EX.ramified_shell(z,j) for j in range(1,d+1))
        rows.append((Q(1,q**d),v,z))
    r=C.aggregate(q,d,rows)
    ref=C.uniform_reference(q,d)
    for k in ("charges","signed","energy","corrected","mixed","N_rail","endpoint_energy"):
        assert r[k]==ref["law"][k]
    return dict(q=q,depth=d,actual=r,reference=ref)

def main():
    ap=ArgumentParser();ap.add_argument("--full",action="store_true");args=ap.parse_args()
    if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
    RH=C.load("rad_native_rh","research/2026-12-30/principia_recyclationis_horizontis/recycling.py");RHB=RH.RHB
    SF=C.load("rad_native_sf","research/2026-12-27/principia_solenoidis_fibonacciani/fibonacci_solenoid.py")
    refs=[]
    for q,d in ((2,7),(3,4),(4,4)):
        f=reference(q,d);r=f["actual"];row=dict(q=q,d=d,count=q**d,energy=r["energy"],mixed=r["mixed"],rail=r["N_rail"],digest=digest(f))
        if args.full:row["full"]=f
        refs.append(row)
    # Native SF: signed orientation and quadratic calorimeter must not be confused.
    _,mm=SF.fibonacci_blocks(15)
    words=[C.EX.Word.from_labels(w).compare_native(m) for w,m in zip(SF.fibonacci_blocks(15)[0],mm)]
    fib=[]
    for k in range(2,len(words)):
        r=C.EX.order_seam(words[k],words[k-1]);rev=C.EX.order_seam(words[k-1],words[k])
        z=r["normalized"]
        assert z==-rev["normalized"]==Q((-1)**k,8) and z*z==Q(1,64)
        row=dict(k=k,area=z,square=z*z,reverse=rev["normalized"],digest=digest((r,rev)))
        if args.full:row["full"]=(r,rev)
        fib.append(row)
    # Hostile aperture alias and silent origin bank; complete heat vs fixed cut.
    silent=[]
    for R in (1,3,5,8):
        n=RH.silent_prefix(R);e=n["pulse"];f=C.local_crossing(e);cut=C.local_crossing(e,(4,5))
        arr=RH.inverse_census(n["terminal"],n["source"],n["cut"]);real=C.silent_area(n)
        assert [(x.source,x.depth) for x in arr]==[(n["source"],n["cut"])]
        assert f["channels"][0]["net"]==R and f["channels"][1]["net"]==-4
        a=cut["channels"][0]
        if R>=4:assert not a["complete"] and a["net"]==3
        row=dict(R=R,source=n["source"],cut=n["cut"],credit=0,heat2=f["channels"][0]["net"],
                 beta=f["channels"][1]["net"],clipped=a["net"],censored=not a["complete"],real_variation=real["variation"],real_heat=real["heat"],
                 rho_L=real["rho_L"],digest=digest((n,f,cut,arr,real)))
        if args.full:row["full"]=(n,f,cut,arr,real)
        silent.append(row)
    # Actual co-terminal bank payment; compare exact origin exterior and aperture.
    bank=[]
    for x,n in ((13,1),(27,37)):
        b=RH.bank_cut(x,n);o=C.EX.origin_exterior(b["receipt"]["left"],b["receipt"]["right"])
        assert o["source_gap"]==x-b["least"]
        row=dict(source=x,cut=n,least=b["least"],gap=o["source_gap"],digest=digest((b,o)))
        if args.full:row["full"]=(b,o)
        bank.append(row)
    rng=Random(61814593);hold=[];edges=mergers=distinct=0
    # Explicit actual root, mixed lag, fixed source across several chronological cuts.
    cases=[(3,1,8),(27,1,12),(27,1,37),(27,1,70),(27,3,30),(13,1,5)]
    cases += [(2*rng.randrange(1,2**27)+1,rng.randrange(1,5),rng.randrange(5,34)) for _ in range(96)]
    for x,h,n in cases:
        t=RHB.self_lag(x,h,n)
        if t.source==t.rival:
            # A root reached inside the anchor: stop receipt, never an artificial finite recharge.
            assert t.stopped==0
            row=dict(source=x,lag=h,cut=n,stop=0,digest=digest(t))
            if args.full:row["full"]=t
        else:
            f=C.lag_budget(t);edges+=len(f["edges"]);mergers+=sum(r["merged"] for r in f["edges"])
            distinct+=sum(r["chronology"]["distinct_nonroot"] for r in f["rails"])
            a,b=f["rails"]
            # Rate 9 on both fully marked words; integrate and invert separately.
            for r in (a,b):
                w=r["chronology"]["tape"];S=tuple(z.S for z in w["words"]);I=w["impulses"]
                assert RHB.gamma(I,1,9)==S and RHB.gamma(S,-1,9)==I
            row=dict(source=x,lag=h,cut=n,stop=t.stopped,N=f["N"],heat2=f["gain2"],beta=f["signed_beta"],
                     areas=[r["chronology"]["variation"] for r in f["rails"]],
                     heats=[r["chronology"]["heat"] for r in f["rails"]],cap9=f["cap9"],
                     deficits=[r["deficit"] for r in f["rails"]],digest=digest(f))
            if args.full:row["full"]=f
        hold.append(row)
    res=dict(scope="exact native finite parent probes; no fixed-source infinite claim",reference=refs,
             fibonacci=fib,silent=silent,bank=bank,holdouts=hold,edges=edges,mergers=mergers,distinct_rails=distinct)
    print(json.dumps(plain(res),sort_keys=True,indent=2))

if __name__=="__main__":main()
