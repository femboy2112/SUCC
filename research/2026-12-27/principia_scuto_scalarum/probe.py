"""Exact bipolar switch probes and prepaid adversarial suffix family."""
from pathlib import Path
import sys,json,itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from staircase import *
def literal(x):
    z=3*x+1;a=0
    while z%2==0:z//=2;a+=1
    return a,z
def run_probe():
    checks=dict(stair=0,switch=0,safety=0,mixed=0,real=0,preload=0,pair=0,excursion=0)
    tables=[]
    for x in range(3,4000,2):
        for a in (1,2):
            row=run(x,a);z=x;ss=[x]
            while literal(z)[0]==a:
                _,z=literal(z);ss.append(z)
            assert tuple(ss)==row["states"]
            checks["stair"]+=1
            if a==2 and x in (17,33,65,129,513):tables.append(row)
        r=run(x,2)
        for m in (3,5,9,27,x):
            assert staircase_safe(m,x)["safe"]==all(z>=m for z in r["states"])
            checks["safety"]+=1
        if x%4==3:
            row=switch(x)
            # direct whole switched block; literal next mode and exact ternary switch
            z=x
            for a in row["signal"]["w"]:
                aa,z=literal(z);assert a==aa
            assert z==row["z"] and literal(z)[0]==row["exit_a"]
            if row["r"]:
                assert v(row["peak"]-1,3)==0 and v(row["z"]-1,3)==row["r"]
            checks["switch"]+=1
    # Exhaust all small suffix words, including arbitrary high valuations.
    mixed_counts=[]
    for d in (0,1,2,3):
        for n in range(4):
            for w in itertools.product((1,2,3,4),repeat=n):
                h=preload(d,w);R=reserve_profile(w);low=min(R)
                assert Q(3,2)**h*low>=Q(3,2)**d
                if h>1:assert Q(3,2)**(h-1)*low<Q(3,2)**d
                checks["preload"]+=1
                for t in (0,1):
                    r=mixed_shield(d,w,h,t);x=r["x"]
                    assert rejection(x,len(r["word"]),d) is None
                    assert all(real_lower_bound(x,z,d) for z in r["states"][h:])
                    checks["mixed"]+=1
                    checks["real"]+=len(r["states"][h:])
                    if t==0 and w in ((2,2,1),(4,1,2),(1,2,1)):mixed_counts.append(r)
    # Specific long ground runs and arbitrary suffix switching.
    controls=[]
    for d,w in ((5,(2,)*8+(1,)),(6,(2,)*6+(1,)*4+(2,)*7+(3,)),
                (7,(1,2)*12),(6,(15,2,1,7,2,2))):
        r=mixed_shield(d,w);assert rejection(r["x"],len(r["word"]),d) is None
        controls.append(r);checks["mixed"]+=1
    # Very large horizons: literal actual words, theorem supplies inverse exclusion.
    for d,w in ((40,(2,)*40+(1,)*3+(2,)*20),(100,(1,2,3,2)*30)):
        r=mixed_shield(d,w);controls.append(r)
    witnesses=[switch_receipt(x) for x in (3,7,15,27,31,63,127,255,511)]
    # Complete sign gate and exact two-block cycle form, bounded h,r scan.
    pair_counts=dict(expanding=0,contracting=0,cycle=0)
    for h in range(1,41):
        for r in range(1,81):
            F=pair_form(h,r);D=deck((1,)*h+(2,)*r)
            assert (D.P,D.H,D.s.C)==(F["P"],F["H"],F["C"])
            pair_counts["contracting" if F["gap"]>0 else "expanding"]+=1
            pair_counts["cycle"]+=int(F["cycle_source"] is not None)
            for q in (0,1):
                x=2*(D.U+D.P*q)+1
                y=2*(D.W+D.H*q)+1
                if F["gap"]>0:assert y<=x
                else:assert y>x
                if y==x:assert x==F["cycle_source"]
                checks["pair"]+=1
    # One growth block followed by arbitrary >=2 labels, exact real gate.
    excursions=[]
    for h in range(1,6):
        for n in range(1,5):
            for tail in itertools.product((2,3,4,5),repeat=n):
                D=deck((1,)*h+tail)
                x=2*D.U+1
                E=one_excursion(x,h,tail);checks["excursion"]+=1
                if h==3 and tail in ((2,2,2,2),(2,4,2,3),(5,2,2,2)):excursions.append(E)
    # actual paired Gamma carries and signed Talisman raw operands.
    lanes=[]
    for w in witnesses:
        lanes.extend([w["q"],w["t"],w["h"],w["r"],w["signal"]["B"],w["signal"]["D"]])
    epoch,turns=paid_ternary(lanes,2)
    assert all(int(Q(p)*9)==x%9 for _,x,p in turns)
    # Ternary characters reset at the actual switch; not a persisted growing resource.
    return dict(status="PASS: bipolar staircases and prepaid mixed shields",checks=checks,
                tables=tables,witnesses=witnesses,mixed_samples=mixed_counts,controls=controls,pair_counts=pair_counts,excursions=excursions,
                epoch=epoch,paid_turns=turns)
if __name__=="__main__":print(json.dumps(run_probe(),separators=(",",":")))
