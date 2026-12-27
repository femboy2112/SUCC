"""Deterministic exact validation; finite cover only, no Collatz proof."""
import argparse, random, hashlib, json
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import pingpong as p

def direct(m):
    z=6*m+4;a=0
    while z%2==0:z//=2;a+=1
    return (z-1)//2,a

def literal(m,labels):
    for a in labels:
        m,v=direct(m)
        assert a==v
    return m

def digest(rows):
    h=hashlib.sha256()
    for r in rows:h.update((json.dumps(r,separators=(",",":"),default=str)+"\n").encode())
    return h.hexdigest()

def cover_probe(depth,cap,ad,ac):
    out,stats=p.cover(depth,cap,ad,ac)
    levels={};maxV=max(w.V for w,_,_ in out);intervals=[];rows=[]
    for w,v,s in out:
        assert s["uniform"] and s["A"]>=0 and s["B"]>0
        # Independent literal tests for every cylinder at q=0 and 1.
        for q in (0,1):
            a=w.source(q);b=v.source(s["factor"]*q+s["offset"])
            assert a>b and literal(a,w.labels)==literal(b,v.labels)
        # Reverse suffix bits into a standard prefix-free dyadic interval.
        r=int(f"{w.U:0{w.V}b}"[::-1],2);scale=2**(maxV-w.V)
        intervals.append((r*scale,(r+1)*scale));levels.setdefault(w.V,set()).add(w.U)
        rows.append((w.labels,w.V,w.U,w.W,v.labels,v.V,v.U,v.W,s["A"],s["B"]))
    intervals.sort()
    assert all(a[1]<=b[0] for a,b in zip(intervals,intervals[1:]))
    mass=F(sum(b-a for a,b in intervals),2**maxV)
    assert mass==stats[-1]["cumulative_mass"]
    brute=sum(any(m%2**V in us for V,us in levels.items()) for m in range(100001))
    assert brute==p.count_cover(out,100000)
    return dict(depth=depth,exponent_cap=cap,alternative_depth=ad,alternative_cap=ac,
                cylinders=len(out),mass=str(mass),stats=stats,largest_binary_depth=maxV,
                covered_index_0_to_100000=brute,covered_index_0_to_1000000=p.count_cover(out,1000000),
                covered_index_0_to_2pow64_minus1=p.count_cover(out,2**64-1),
                rows_sha256=digest(rows))

def run():
    rng=random.Random(992871);hold=[];hostile=[];anchor=[];gamma=[];count=Counter()
    for _ in range(2048):
        m=rng.getrandbits(rng.randrange(1,257))
        rows=p.exhaustion(m)
        if not rows:continue
        w=rows[-1]["word"];end=rows[-1]["turn"]["end"]
        assert w.U==m and w.W==end and rows[-1]["q"]==0
        assert literal(m,w.labels)==end
        assert all(r["q"]>0 for r in rows[:-1])
        count["lower" if end<m else "higher" if end>m else "equal"]+=1
        count["root"]+=end==0
        hold.append((m,end,w.labels,w.V))
    for r in range(1,257):
        m=2**r-1;rows=p.exhaustion(m);end=rows[-1]["turn"]["end"]
        assert end==3**r-1 and len(rows)==r
        assert literal(m,(1,)*r)==end
        hostile.append((r,m,end))
    for _ in range(128):
        m=rng.getrandbits(rng.randrange(1,45))
        if (2*m+1)%3==0:m+=1
        if (2*m+1)%3==0:m+=1
        rows=p.journal(m,12,False);a=p.anchor_bridge(m,rows)
        anchor.append((m,a["y1"],a["B"],a["V"],a["margin"]))
        g=p.gamma_channels(rows,F(3,2),F(1,64))
        gamma.append((m,digest([(k,[str(x) for x in v]) for k,v in g["transformed"].items()])))
    src=list(p.DB.CC.talisman_rows(p.DB.TC.SK.CT.birth_bound(4)))[-1]
    N,Y,Z,_,_=list(p.DB.TC.SK.primal_source_rows(src[0]))[-1]
    assert N==src[0] and 15*(Y+Z)==src[1]
    seam=[]
    # Symbolic 79/59 family; both sources remain units for q not leading to 3|source.
    w=p.word((1,1,1,3));v=p.word((1,2,1))
    for q in range(256):
        j=p.merger_at(w,v,q);m,z=j["left"],j["right"]
        if (2*m+1)%3==0 or (2*z+1)%3==0:continue
        a=p.journal(m,w.n);b=p.journal(z,v.n)
        t,read=p.talisman_seam(m,a,z,b,src)
        assert t["merged"] and read["decoded"]==0
        seam.append((q,m,z,j["end"],read["modulus"]))
    for delta in (-81,81):
        read=p.DB.masked_seam(delta,81,src,81,9)
        assert read["odd"]==0 and read["decoded"]==delta
    # Direct-only null and matched merger cover; independent larger holdout cap.
    small_direct=cover_probe(10,8,0,1)
    small=cover_probe(10,8,4,8)
    large=cover_probe(14,10,4,10)
    return dict(seed=992871,exhaustion=dict(draws=2048,nonzero=len(hold),counts=count,
                rows_sha256=digest(hold)),hostile=dict(count=len(hostile),rows_sha256=digest(hostile)),
                anchor=dict(count=len(anchor),rows_sha256=digest(anchor)),
                gamma=dict(count=len(gamma),rows_sha256=digest(gamma)),
                talisman=dict(count=len(seam),rows_sha256=digest(seam),alias_controls=[-81,81]),
                covers=[small_direct,small,large],
                status="PROVED LOCAL identities; finite exact cover; COLLATZ OPEN")

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--receipt",type=Path);args=ap.parse_args()
    result=run();s=json.dumps(result,indent=2,default=str)+"\n"
    if args.receipt:args.receipt.write_text(s)
    print(s)
