"""Deterministic exact probes; bounded census is not a universal proof."""
import json
from collections import defaultdict
from itertools import product
from math import comb
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]))
from extremal_pascal import *


def independent_inverse(n,V,y):
    """Direct legal backwards tree with fixed total V; no carry buckets."""
    if n==0:
        if V==0:
            yield y,()
        return
    for a in range(1,V-n+2):
        x,r=divmod((y<<a)-1,3)
        if r or x<1 or x%2==0:
            continue
        for z,w in independent_inverse(n-1,V-a,x):
            yield z,w+(a,)


def division_step(x):
    p=3*x+1;a=0
    while p%2==0:
        p//=2;a+=1
    return a,p


def census(lo,hi,N):
    forward=[0]*(N+1);extremal=[0]*(N+1)
    first=[None]*(N+1);min_ext=[None]*(N+1)
    rejected=[];rejection_count=0
    for x in range(lo,hi+1,2):
        y=x;c=V=0;w=[];safe=True
        for i in range(1,N+1):
            a,y=division_step(y);c=3*c+2**V;V+=a;w.append(a)
            if y<x:break
            assert 55*i-34*V>0
            forward[i]+=1
            if first[i] is None:first[i]=x
            if safe:
                b=bucket(i,V,c%3**i)
                assert b is not None
                if b.carry>c:
                    safe=False;rejection_count+=1
                    if len(rejected)<8:
                        rejected.append(row(x,tuple(w)))
                else:
                    extremal[i]+=1
                    if min_ext[i] is None:min_ext[i]=x
    return dict(lo=lo,hi=hi,N=N,forward=forward[1:],extremal=extremal[1:],
                min_forward=first[1:],min_extremal=min_ext[1:],
                rejections=rejection_count,sample=rejected)


def run_probe():
    checks=defaultdict(int);rank_tables=[];binary_losses=[];rank_chamber=[]
    # Exhaust independent literal compositions and all occupied ternary buckets.
    # Separate negative probe on unoccupied buckets in short windows.
    for n in range(1,8):
        for V in range(n,n+6):
            cell=rank_cell(n,V)
            assert len(cell)==comb(V-1,n-1)
            assert (min(cell),max(cell))==carry_range(n,V)
            bins=defaultdict(list)
            for c,w in cell.items():bins[c%3**n].append((c,w))
            assert len(bins)<=2*3**(n-1)
            for r,cs in bins.items():
                m=bucket(n,V,r)
                assert (m.carry,m.word)==max(cs)
                assert m.count==len(cs)
                assert sorted(fibre(n,V,r))==sorted(cs)
                checks["bucket"]+=1;checks["word"]+=len(cs)
                if len(cs)>1:
                    c,w=min(cs);d,u=max(cs)
                    f=meet(w,u);assert f is not None
                    assert f["x"]-f["z"]==(d-c)//3**n
                    i,p=least_first_difference(w,u)
                    assert (d-c)%2**p==0 and (d-c)%2**(p+1)!=0
                    checks["collision"]+=1
                    if set(w)<={1,2}:binary_losses.append(w)
            if n<=4:
                for r in range(3**n):
                    assert (bucket(n,V,r) is None)==(r not in bins)
                    checks["empty_or_occupied"]+=1
            if n in (3,5,7):
                rank_tables.append(dict(n=n,V=V,words=len(cell),occupied=len(bins),
                                        losing=len(cell)-len(bins)))
    # Complete FR chamber by rank, using compositions rather than recurrence.
    for n in range(1,14):
        total=loss=0;Vmax=(55*n-1)//34
        for V in range(n,Vmax+1):
            cell=rank_cell(n,V);occupied=len({c%3**n for c in cell})
            total+=len(cell);loss+=len(cell)-occupied
        assert total==comb(Vmax,n)
        rank_chamber.append(dict(n=n,Vmax=Vmax,words=total,losing=loss,
                                 terminal_slots=2*3**(n-1)))
    assert (Q(3,2)**34*Q(14,27)**21)<1
    assert (Q(5,2)**21*Q(5,3)**34)<3**34
    # True clock-matched small family and underpaid raw carrier.
    w=(1,3,3);u=(2,4,1)
    tiny=row(51,w);assert tiny["minimum"]==49 and tiny["gap"]==54
    assert tiny["winner"]==u
    # The decisive forward-no-descent witness, inside the Fibonacci chamber.
    w=(1,)*7+(2,5,1,1,3)
    u=(2,1,2,1,4,1,2,1,1,1,2,1)
    x=2815;R=row(x,w)
    assert R["winner"]==u and R["minimum"]==2809 and R["y"]==2855
    assert R["gap"]==6*3**12 and R["fib34"]==14
    I=safe_interval(w)
    assert I["first"]==x and I["upper"] is None
    families=[fibre_witness(w,u,q) for q in (0,1,2,97,10**6)]
    for f in families:
        assert min(f["left"])==f["left"][0] and f["left"][0]-f["right"][0]==6
        assert not safe_extremal(f["left"][0],12)
        checks["family"]+=1
    # Independently reverse actual endpoints with the exact same clock.
    # This also checks the counts, not just the selected comparison.
    for x,w in [(51,(1,3,3)),(49,(2,4,1)),(2815,w),(2809,u),
                (27,(1,2,1,1,1,1)),(129,(2,2,2)),(3,(1,4,2,2))]:
        R0=row(x,w);pre=list(independent_inverse(len(w),sum(w),R0["y"]))
        assert len(pre)==R0["multiplicity"]
        assert min(pre)==(R0["minimum"],R0["winner"])
        checks["independent_inverse"]+=len(pre)
    # Source-relative floor: a second comparator via literal forward replay.
    for n in range(1,5):
        for V in range(n,n+5):
            for w0 in words(n,V):
                I0=safe_interval(w0,13,511)
                first=None
                for x0 in range(13,512,2):
                    y=x0
                    for a in w0:
                        aa,y=division_step(y)
                        if aa!=a or y<x0:break
                    else:
                        first=x0;break
                assert first==(None if I0 is None else I0["first"])
                checks["interval"]+=1
    for h,s in product(range(1,9),repeat=2):
        staircase_swap(h,s)
        checks["switch_nonmerge"]+=1
    seam_records=[]
    for d in range(3):
        for a in (1,2,3):
            for b in (a+1,a+2,a+6,a+18,a+54):
                for suf in ((),(1,2)):
                    seam=adjacent_seam((1,)*d,a,b,suf)
                    checks["adjacent_seam"]+=1
                    if seam["intersects"] and a==1 and not suf:
                        seam_records.append(seam)
    switch_records=[switch(x) for x in (7,15,27,2815)]
    staircase_records=[run(x,2) for x in (17,33,129)]
    # Moving maximum-carry survivors and a rooted eternal extremal (3).
    shields=[]
    for n in range(1,65):
        x=2**(n+1)-1;R0=row(x,(1,)*n)
        assert R0["multiplicity"]==1 and R0["minimum"]==x
        assert min(R0["states"])==x
        checks["moving_shield"]+=1
        if n in (1,4,16,64):shields.append(R0)
    root3=history(3,16)
    assert all(r["displacement"]==0 for r in root3) and root3[2]["y"]==1
    # Gamma/Talisman: cleared gap versus quotient. Paid depths differ.
    histories=[gamma_gap(51,3),gamma_gap(2815,12),gamma_gap(3,8)]
    raw=[0,tiny["gap"]];quot=[0,tiny["displacement"]]
    epochs={};reads={}
    for d,vals in ((1,quot),(3,raw),(4,raw),(2,[0,R["displacement"],R["gap"],
                                              R["C"],R["M"],R["B"],R["D"]])):
        e,t=paid_ternary(vals,d);epochs[str(d)]=e;reads[str(d)]=t
        assert [int(Q(p)*3**d) for _,_,p in t]==[v%3**d for v in vals]
        checks["paid"]+=len(vals)
    assert reads["3"][0][2]==reads["3"][1][2]
    assert reads["4"][0][2]!=reads["4"][1][2]
    # Finite core calibration and exact minimum over uncapped source frontier.
    core=[]
    for x in range(1,13,2):
        z=x;trace=[z]
        while z!=1:
            _,z=division_step(z);trace.append(z)
            assert len(trace)<100
        core.append(trace);checks["small_core"]+=1
    frontier=[]
    for n in (*range(1,41),45,50):
        f=minimum_frontier(n)
        x=13
        while not safe_extremal(x,n):
            x+=2
        assert f["source"]==x
        frontier.append(f);checks["frontier"]+=1
    # Independent holdout seed windows, declared caps, no extrapolation.
    training=census(13,50001,20)
    holdout=census(50003,100001,20)
    assert training["sample"][0]["states"][0]==2815
    return dict(status="PASS: exact carry-extremal Pascal fibres",
                checks=dict(checks),rank_tables=rank_tables,
                fibonacci_chamber=rank_chamber,binary_losses_in_small_ranks=binary_losses,
                tiny=tiny,family=families,decisive=R,history=histories,
                switch=switch_records,staircase=staircase_records,seams=seam_records,
                shields=shields,root3=root3,epochs=epochs,paid=reads,
                census=training,holdout=holdout,core=core,frontier=frontier)


if __name__=="__main__":
    print(json.dumps(run_probe(),separators=(",",":")))
