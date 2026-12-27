"""Deterministic finite validation of the quotient; exact integer and rational checks."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import argparse,csv,json,random
import connectivity as c

def digest(rows):
    h=sha256()
    for row in rows:h.update((json.dumps(row,separators=(",",":"),sort_keys=True,default=str)+"\n").encode())
    return h.hexdigest()

def direct_T(x):
    y=3*x+1;a=0
    while y%2==0:y//=2;a+=1
    return y,a

def direct_R(x):
    y,a=direct_T(x)
    while y%3:y=4*y+1
    return y,a

def direct_ordinary(x,cap=10000):
    path=[x];seen={x}
    while x!=1 and len(path)<cap:
        x=3*x+1 if x%2 else x//2
        path.append(x)
        if x==1:break
        if x in seen:return None
        seen.add(x)
    return path if x==1 else None

def check(limit=250000,export=None):
    # Every odd anchor <= limit, plus canonical rep of every odd ternary unit <= limit.
    # Even seeds lift through their initial exact division prefix.
    seeds=list(range(3,limit+1,6))
    requested=seeds+[c.representative(y)[0] for y in range(1,limit+1,2) if y%3]
    bank=c.rooted_bank(requested)
    p=bank["parent"];rank=bank["rank"];weight=bank["weight"]
    ordinary=c.ordinary_lift(bank,seeds)
    op=ordinary["parent"];od=ordinary["rank"]
    # Attach only the original even prefix for each seed without changing certified core.
    unresolved=[]
    for n in range(1,limit+1):
        x=n;path=[]
        while x%2==0:path.append(x);x//=2
        if x not in od:
            unresolved.append(n);continue
        for y in reversed(path):
            assert op.setdefault(y,y//2)==y//2
            assert od.setdefault(y,1+od[y//2])==1+od[y//2]
        if x%3==0:
            assert od[x]==c.ordinary_distance(bank,x)
        else:
            a=c.representative(x)[0]
            assert od[x]==weight[a]
    for x,y in op.items():
        if x!=1:
            assert y==(3*x+1 if x%2 else x//2) and od[x]==od[y]+1
    # Extract exactly the original seed closure (excluding artificial anchors
    # used only for the quotient representation).
    closure={1}
    for n in range(2,limit+1):
        while n not in closure and n in op:
            closure.add(n);n=op[n]
    rng=random.Random(2026122621)
    paths=[];pairs=[]
    for _ in range(4096):
        n=rng.randrange(1,limit+1);path=direct_ordinary(n)
        if path is None or n not in od:raise AssertionError("replay unresolved")
        assert len(path)-1==od[n]
        assert all(op[x]==y for x,y in zip(path,path[1:]))
        paths.append((n,len(path)-1,digest(path)))
        m=rng.randrange(1,limit+1);other=direct_ordinary(m)
        a,b=set(path),set(other);g=c.ordinary_geometry(ordinary,n,m)
        assert len(a^b)==g["distance"]
        assert max(a&b,key=od.__getitem__)==g["common"]
        pairs.append((n,m,g["common"],g["distance"]))
    # Independent out-of-window holdouts; no presumed termination.
    hold=[];crt=[];failed=[]
    for _ in range(1024):
        x=6*rng.randrange(10**6,10**10)+3
        a=c.address(x,12);r=c.step(x);y,v=direct_R(x)
        assert (r["image"],r["a"])==(y,v)
        assert c.address_branch(a["index"],12,v)==c.address(y,13)["index"]
        f=c.fold(x);assert c.unfold(f["core"],f["winding"])==x
        path=direct_ordinary(x)
        if path is None:failed.append(x);continue
        hold.append((x, v, y, a["index"],len(path)-1,f["winding"]))
    for _ in range(256):
        depth=rng.randrange(1,13);k=rng.randrange(3**depth);r=rng.randrange(1,65)
        q=3**(depth+1);m=2**(r+3);x0=c.chart(k,depth)
        x=x0+q*((-3-x0)*pow(q,-1,m)%m)
        if x<=0:x+=q*m
        assert c.address(x,depth)["index"]==k
        y=x
        for _ in range(r):
            z,a=direct_R(y);assert a==3 and z>y;y=z
        # Same aperture allows actual root-branch valuation 6, via CRT.
        b=128;v0=21
        x1=x0+q*((v0-x0)*pow(q,-1,b)%b)
        if x1<=21:x1+=q*b
        z,a=direct_R(x1);assert a==6 and z<x1 and c.address(x1,depth)["index"]==k
        # Stronger hostile control: a=3 repeated r times then a=6, ending
        # at a=5. Every intermediate anchor is already canonical (Q=R).
        m2=2**(r+8);t=152*pow(3,-r,256)%256
        b0=(2**r*t-3)%m2
        x2=x0+q*((b0-x0)*pow(q,-1,m2)%m2)
        if x2<=21:x2+=q*m2
        assert c.address(x2,depth)["index"]==k
        u=x2
        for a in [3]*r+[6]:
            v,b=direct_R(u);assert b==a and c.fold(u)["core"]==u
            assert c.fold(v)["core"]==v and c.core_step(u)["core_image"]==v
            u=v
        assert direct_T(u)[1]==5 and u>x2
        crt.append((depth,k,r,x,y,x1,z,x2,u))
    # Exhaust branch cylinders independently by reducing direct formal affine branch.
    cylinders=0
    for a in range(1,25):
        for depth in range(5):
            q=3**depth;images=[]
            for k in range(q):
                images.append(c.address_branch(k,depth,a));cylinders+=1
            assert len(set(images))==q and len({v%3 for v in images})==1
    # Full Talisman source rows, actual primal projections and exact GC history.
    clock=c.SK.CT.birth_bound(6);row=list(c.CC.talisman_rows(clock))[-1]
    N,Y,Z,ang,rad=list(c.SK.primal_source_rows(clock))[-1]
    assert 15*(Y+Z)==row[1] and N==row[0]
    ports=[]
    for _ in range(64):
        x=6*rng.randrange(10**5,10**9)+3
        t=c.talisman_address(row,x,5)
        assert t["index"]==c.address(x,5)["index"]
        assert t["residue"]+3**6*t["quotient"]==x-21
        phase=c.CC.turn(row[1]+x-21,F(1,3**6))
        assert phase==(c.CC.turn(15*Y,F(1,3**6))+c.CC.turn(15*Z,F(1,3**6))+
                       c.CC.turn(x-21,F(1,3**6)))%1
        r=c.step(x);A,B,D=r["matrix"];h=F(rng.randrange(1,30),3**6)
        assert c.CC.turn(r["image"]-21,h)==(
            c.CC.turn(x-21,h*F(A,D))+c.CC.turn(B,h/D))%1
        ports.append((x,t["index"],t["residue"],t["quotient"],str(phase)))
    small=c.rooted_bank([3,9,15,63,405,1365,1725]);values={x:F(x-21,3) for x in small["parent"]}
    gamma=[]
    for s in (F(1,2),F(3,2),F(2),F(3)):
        for q in (F(1,64),F(2,3),F(1,16)):
            v=c.gamma_grounded(small,values,s,q)
            assert c.gamma_grounded(small,v,-s,q)==values
            for x in v:
                ray=c.ray(small,x)
                if ray:assert v[x]==c.GC.apply(s,q,[values[u] for u in ray[::-1]])[-1]
            gamma.append((str(s),str(q),digest(sorted(v.items()))))
    episode=[(r["x"],r["a"],r["image"]) for r in c.growth_episode(63)]
    assert episode[-1][-1]>63
    far=max(closure,key=lambda x:od[x]);far_seed=max((x for x in range(1,limit+1) if x in od),key=lambda x:od[x])
    rows=sorted((x,p[x],rank[x],weight[x]) for x in p)
    o_rows=sorted(((x,op[x],od[x]) for x in closure),key=lambda r:(r[2],r[0]))
    if export:
        export.mkdir(parents=True,exist_ok=True)
        for name,header,data in [
            ("canonical_rank.csv",("anchor","parent","quotient_rank","ordinary_successor_rank"),sorted(rows,key=lambda r:(r[2],r[0]))),
            ("ordinary_rank.csv",("integer","parent","ordinary_rank"),o_rows)]:
            with open(export/name,"w",newline="") as f:
                w=csv.writer(f);w.writerow(header);w.writerows(data)
    return dict(seed_limit=limit,requested_anchors=len(requested),anchor_seed_count=len(seeds),
        canonical_vertices=len(p),canonical_edges=len(p)-1,canonical_max_rank=max(rank.values()),
        canonical_sha256=digest(rows),ordinary_lift_vertices=len(op),original_seed_closure=len(closure),
        closure_edges=len(closure)-1,ordinary_closure_sha256=digest(o_rows),
        max_ordinary_value=max(closure),maximum_first_hit=[far_seed,od[far_seed]],max_closure_depth=[far,od[far]],
        closure_depth_histogram=sorted(Counter(od[x] for x in closure).items()),
        unresolved_anchors=bank["unresolved"],unresolved_seeds=unresolved,
        replay_count=len(paths),replay_sha256=digest(paths),triangulation_count=len(pairs),triangulation_sha256=digest(pairs),
        holdouts=len(hold),holdouts_unresolved=failed,holdouts_sha256=digest(hold),crt_hostile_pairs=len(crt),
        crt_sha256=digest(crt),branch_cylinder_checks=cylinders,
        growth_episode_63=episode,source_clock=clock,talisman_checks=len(ports),talisman_sha256=digest(ports),gamma=gamma,
        examples={"first_growth_episode":episode,"address_3":[c.address(3,h)["index"] for h in range(1,13)],
          "sample_Q_path":c.ray(small,c.fold(63)["core"]),"crt_example":crt[0]},
        note="Finite seed scope; all SHA-256 rows use canonical JSONL and default=str; root anchor 21 not an actual directed 1-21 cycle.")

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--limit",type=int,default=250000);ap.add_argument("--export",type=Path)
    ap.add_argument("--receipt",type=Path,default=Path(__file__).with_name("receipt.json"));args=ap.parse_args()
    result=check(args.limit,args.export);args.receipt.write_text(json.dumps(result,indent=2,default=str)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("closure_depth_histogram","gamma","examples")},indent=2))
