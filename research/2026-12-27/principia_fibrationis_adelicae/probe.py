"""Exact controls, finite source scans, and symbolic real/adelic adversaries."""
from pathlib import Path
import sys,json,itertools
from math import comb
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from fibration import *
def literal(x):
    z=3*x+1;a=0
    while z%2==0:z//=2;a+=1
    return a,z
def run():
    checks=dict(norm=0,window=0,words=0,deck=0,ancestor=0,rule=0,gate=0,cycle=0,ray=0,shield=0)
    for k,a,b in itertools.product(range(-30,31),range(4),range(4)):
        x=Q(k,2**a*3**b);n=abs(k)
        if n:
            for p in (2,3):
                while n%p==0:n//=p
        assert s_norm(x)==n;checks["norm"]+=1
    try:s_norm(Q(1,5))
    except ValueError:pass
    else:raise AssertionError("non-S-integral control")
    for b,m in itertools.product(range(4),repeat=2):
        for r,t in itertools.product(range(2**b),range(3**m)):
            lo,hi=Q(-41,3),Q(61,2)
            z=window(lo,hi,r,b,t,m)
            brute=[x for x in range(-13,31) if lo<=x<=hi and x%2**b==r and x%3**m==t]
            assert z["count"]==len(brute)
            if brute:assert (z["first"],z["last"])==(brute[0],brute[-1])
            checks["window"]+=1
    assert window(128,255,5,4,6,2)["first"]==213
    banks=[]
    for n in range(1,9):
        ws=list(bounded_words(n));assert len(ws)==comb(2*n-1,n);checks["words"]+=len(ws)
        B=bank(n);banks.append(dict(n=n,words=len(ws),terminal_classes=len(B),space=3**n,split_champions=sum(a!=b for a,b in B.values())))
        # Compare two champions to independent exhaustive evaluation at q=0,1,3.
        for w in ws:
            d=deck(w)
            for q in (0,1,3):
                pair=B[d.W][q>0];assert pair.U+pair.P*q<=d.U+d.P*q
                checks["deck"]+=1
    # Literal forward table of ALL smaller ancestors in a finite endpoint cap.
    cap=1001;D=7;mins=[{} for _ in range(D+1)]
    for z in range(1,cap+1,2):
        y=z
        for d in range(1,D+1):
            a,y=literal(y)
            if y>z and y<=cap:
                mins[d][y]=min(z,mins[d].get(y,z))
    for y in range(1,cap+1,2):
        for d in range(1,D+1):
            t=minimum_exact_depth(y,d)
            assert (None if t is None else t[0])==mins[d].get(y)
            if t:
                z,row=t;assert row.s.V<2*d and decode_terminal(row.s.w,y)[0]==z
            checks["ancestor"]+=1
    # Symbolic rule vs literal replay, including q=0, nonintegral, negative slopes.
    controls=[]
    for w in itertools.product((1,2,3),repeat=3):
        full=deck(w)
        for i in range(4):
            for d in range(1,4):
                for alt in bounded_words(d):
                    R=forbidden(w,i,alt)
                    for q in (0,1,2,3,4,5,8,9,26,27,100):
                        x=2*(full.U+full.P*q)+1;y=x
                        for _ in range(i):_,y=literal(y)
                        z=y
                        ok=True
                        for a in reversed(alt):
                            z,r=divmod(2**a*z-1,3)
                            if r:ok=False;break
                        assert in_rule(q,R)==(ok and z<x)
                        checks["rule"]+=1
                    if R and R["M"]>1 and len(controls)<8:controls.append(R)
    # Pinned native Gamma / paid masks / root gate. Actual windows verified;
    # no claim of predictive real bound, floor/strict boundary negative control.
    histories=[gamma_receipt(x,50) for x in (3,7,9,15,19,27,31,41,85,113,213)]
    gates=[];charges=[]
    for h in histories:
        for i in range(len(h["w"])+1):
            w=h["w"][:i];s=Signal.word(w);k=(h["x"]-1)//2
            e=Q(k)+Q(s.B,s.H);l=(h["states"][i]-1)//2
            for b,m in ((0,0),(1,1),(2,2),(3,1)):
                R=zero_gate(h["x"],w,b,m,e)
                assert R["accepted"]==(l==0)
                checks["gate"]+=1
            charges.append(l)
        gates.append(zero_gate(h["x"],h["w"],2,2,abs(Q((h["x"]-1)//2)+Q(Signal.word(h["w"]).B,Signal.word(h["w"]).H))))
    strict=zero_gate(73,(),2,2,36)
    assert strict["mask"] and not strict["accepted"] and strict["upper"]==strict["limit"]
    try:zero_gate(73,(),2,2,35)
    except ValueError:pass
    else:raise AssertionError("false real bound accepted")
    from observational_succ.ascensio_observers import first_birth
    try:first_birth(2,2)
    except ValueError:pass
    else:raise AssertionError("native Talisman unexpectedly provides binary conductor")
    binary_masks=[q%4 for q in charges]  # direct binary read, NOT Talisman
    epoch,turns=paid_ternary(charges,2)
    assert all(int(Q(t)*9)==q%9 for _,q,t in turns)
    # Exact finite cycle word forms, all detected ones below this finite domain root.
    cycles=[]
    for n in range(1,6):
        for w in itertools.product((1,2,3,4),repeat=n):
            r=cycle_form(w);checks["cycle"]+=1
            if r:assert r["x"]==1;cycles.append(r)
    # Natural source-ordered scans: no-descent versus sideways frontier.
    scan=[]
    caps=(10001,100001);hs=(0,1,2,4,8,16,24);ds=(0,1,2,3,4,6,8)
    counts={(cap,h,d):0 for cap in caps for h in hs for d in ds}
    first={key:[] for key in counts}
    for x in range(3,max(caps)+1,2):
        y=x;fail={d:None for d in ds}
        for i in range(max(hs)+1):
            z=y
            for d in range(max(ds)+1):
                if d:
                    t=minimum_exact_depth(y,d)
                    if t:z=min(z,t[0])
                if d in fail and fail[d] is None and z<x:fail[d]=i
            if all(t is not None for t in fail.values()):break
            if i<max(hs):_,y=literal(y)
        for cap in caps:
            if x>cap:continue
            for h in hs:
                for d in ds:
                    if fail[d] is None or fail[d]>h:
                        key=(cap,h,d);counts[key]+=1
                        if len(first[key])<5:first[key].append(x)
        if x<101:
            for d in ds:
                for h in hs:
                    assert (rejection(x,h,d) is None)==(fail[d] is None or fail[d]>h)
    for cap in caps:
        for h in hs:
            scan.append(dict(cap=cap,h=h,depths=ds,counts=[counts[cap,h,d] for d in ds],
                             first=[first[cap,h,d] for d in ds]))
    # Entire unbounded source classes surviving the finite filter: exact symbolic ray
    # formula with independent actual trajectory/reverse-minimum evaluation.
    rays=[]
    for h,d in ((1,2),(2,3),(4,4),(8,5)):
        R=asymptotic_rays((1,)*h,d);rays.append(R)
        assert R["rays"]
        D=deck((1,)*h)
        for r in range(R["M"]):
            q=R["Q0"]+(r-R["Q0"])%R["M"]
            for offset in (0,2*R["M"]):
                x=2*(D.U+D.P*(q+offset))+1
                assert (rejection(x,h,d) is None)==(r in R["rays"])
                checks["ray"]+=1
    # Exact virtual-zero shield. Independent brute actual inverse comparisons
    # for all bounded competitor labels, plus arbitrary-large horizon witnesses.
    shields=[];virtual=[]
    for h,d in ((1,1),(2,2),(3,4),(6,5),(12,6),(24,7)):
        for t in (0,1,7):
            m=shielded_source(h,d,t);assert rejection(m,h,d) is None
            y=m
            for i in range(h+1):
                if i:
                    a,y=literal(y);assert a==1
                for n in range(1,d+1):
                    for w in bounded_words(n):
                        if ((y-1)//2)%3**n!=deck(w).W:continue
                        row=virtual_witness(m,i,d,w);assert row["ancestor"]>=m
                        checks["shield"]+=1
                        if i==2 and n>i and len(virtual)<8:virtual.append(row)
            shields.append(dict(h=h,d=d,t=t,m=m,final=y))
    # Large explicit family: no exhaustive bank claimed at depth 40/100.
    for h,d in ((40,40),(100,100)):
        m=shielded_source(h,d);y=m
        for _ in range(h):
            a,y=literal(y);assert a==1
        shields.append(dict(h=h,d=d,m=m,final=y,mode="closed-form theorem, literal forward prefix only"))
    # Actual sideways improvements at 31 and 63.
    improvements=[]
    for x in (31,41,63):
        a=rejection(x,100,8);b=rejection(x,100,0)
        assert a and b and a["i"]<b["i"]
        improvements.append(dict(sideways=a,forward=b))
    # 27 is hard at this aperture, not a putative exception.
    r=rejection(27,50,8)
    assert r is not None
    baseline=rejection(27,50,0)
    assert baseline is not None and r["i"]<=baseline["i"]
    return dict(status="PASS: least-component-source forms and adelic pullbacks",
                checks=checks,banks=banks,controls=controls,gates=gates,histories=histories,paid_epoch=epoch,
                paid_turns=turns,binary_masks=binary_masks,strict_gate=strict,cycle_forms=cycles,scan=scan,rays=rays,shields=shields,virtual=virtual,improvements=improvements,sideways27=r,forward27=baseline)
if __name__=="__main__":print(json.dumps(run(),separators=(",",":")))
