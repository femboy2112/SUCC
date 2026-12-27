"""Independent exact probes; complete finite runtime shells and bounded merger sieve."""
import argparse,csv,hashlib,json,random
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import bipolar as b

def digest(rows):
    h=hashlib.sha256()
    for r in rows:h.update((json.dumps(r,sort_keys=True,separators=(",",":"),default=str)+"\n").encode())
    return h.hexdigest()

def direct_T(y):
    n=3*y+1;a=0
    while not n%2:n//=2;a+=1
    return n,a

def direct_ordinary(x,cap=10000):
    n=x;path=[n];seen={n}
    while n!=1 and len(path)<=cap:
        n=n//2 if n%2==0 else 3*n+1
        if n in seen:return None
        path.append(n);seen.add(n)
    return path if n==1 else None

def run(limit=250000,depth=55,export=None):
    rng=random.Random(202612262103)
    S=b.root_shells(depth);seen=set();rows=[];h=hashlib.sha256()
    for L,s in enumerate(S):
        old=set(S[L-1]) if L else set()
        for i,x in enumerate(s):
            assert x not in seen
            if L:assert (x//2 if x%2==0 else 3*x+1) in old
            h.update((json.dumps((L,i,x),separators=(",",":"))+"\n").encode())
        seen.update(s)
        assert max(s)==2**L
        rows.append((L,len(s),s[0],s[-1],sum(y%6==4 and y!=4 for y in s),(len(s)-1).bit_length()))
    shell_digest=h.hexdigest()
    partition=[]
    for s in (F(1,2),F(1),F(3,2),F(3)):
        for q in (F(1,64),F(1,3)):
            lo,hi=b.runtime_partition(S,s,q)
            partition.append((str(s),str(q),str(lo),str(hi-lo)))
    replay=[]
    for _ in range(4096):
        L=rng.randrange(depth+1);i=rng.randrange(len(S[L]));x=S[L][i]
        path=direct_ordinary(x)
        assert path is not None and len(path)-1==L
        bits=tuple(y%2 for y in path[:-1])
        assert b.decode_code(bits)==x and b.decode_frame(b.framed_code(bits))==x
        assert b.decode_atom(b.atom_code(L,i,S),S)==(L,i,x)
        replay.append((L,i,x,digest(path)))
    # Exact finite merger reduction, not assumed global induction or density.
    unit_seeds=[x for x in range(1,limit+1,2) if x%3]
    component,component_edges=b.components(unit_seeds,6)
    rooted_forward=sum(component.rooted(x) for x in unit_seeds)
    forward_vertices=len(component.parent)
    bank=b.inverse_bank(4,6);certified={1};missing=[];blocked=[];sieve=[];direct_count=0;merged_count=0;extra=0
    examples=[]
    for y in range(5,limit+1,2):
        if y%3==0:continue
        z=y;w=[];direct=None
        for j in range(1,7):
            z,a=direct_T(z);w.append(a)
            if z<y:direct=z;break
        if direct is not None:direct_count+=1
        m=b.smaller_merger(y,6,bank)
        if m:
            merged_count+=1
            assert m["smaller"]<y
            # Independent replay of selected prefix and alternative (no CC.apply).
            for source,word in ((y,m["prefix"]),(m["smaller"],m["alternative"])):
                z=source
                for a in word:z,v=direct_T(z);assert a==v
                assert z==m["terminal"]
            z=m["smaller"]
            for a in m["alternative"]:
                v,aa=direct_T(z);assert aa==a;component.link(z,v,a);z=v
            if direct is None:
                extra+=1
                if len(examples)<12:examples.append(m)
        smaller=[v for v in (direct,m["smaller"] if m else None) if v is not None]
        if any(v in certified for v in smaller):certified.add(y)
        elif smaller:blocked.append(y)
        else:missing.append(y)
        sieve.append((y,direct,m["smaller"] if m else None,m["terminal"] if m else None,y in certified))
    # Fresh holdouts, independent direct path, exact Q cocycle and first envelope crossing.
    holds=[];unresolved=[];first_envelope=Counter();gamma=[];seams=[];hostile=[]
    for _ in range(1024):
        y=2*rng.randrange(10**6,10**11)+1
        if y%3==0:y+=2
        x,_=b.TC.representative(y);rst=b.word(x,512);z=b.aggregate(x,rst)
        direct=direct_ordinary(y)
        if direct is None or z["end"]!=21:
            unresolved.append((y,z["end"],len(rst)));continue
        assert z["n"]+z["V"]==len(direct)-1
        # Check exact first passage of envelope online. This is only a sufficient
        # descent-or-revisit test, and observed trajectories are separately verified.
        G=F(1);P=1;H=1;m=y;dist={y};first=None;cross=None;repeat=False
        for k,r in enumerate(rst,1):
            G*=F(3*m+1,3*m);m+=2
            if m%3==0:m+=2
            P*=2**r["v"];H*=3
            t=r["common_target"]
            repeat|=t in dist;dist.add(t)
            if first is None and t<y:first=k
            if cross is None and P*G.denominator>H*G.numerator:
                cross=k
                assert first is not None or repeat
        assert first is not None and not repeat
        first_envelope["same" if cross==first else "later" if cross is not None else "none"]+=1
        holds.append((y,len(rst),z["V"],z["B"],first,cross,str(z["margin"]),str(z["precision"])))
    # Hostile all-canonical a=3^r,6 runs, independently generated in fresh address apertures.
    for _ in range(128):
        r=rng.randrange(1,65);ap=rng.randrange(1,12);k=rng.randrange(3**ap)
        q=3**(ap+1);m=2**(r+8);x0=b.TC.chart(k,ap)
        residue=(2**r*(152*pow(3,-r,256)%256)-3)%m
        x=x0+q*((residue-x0)*pow(q,-1,m)%m)
        if x<=21:x+=q*m
        word=b.word(x,r+1);z=b.aggregate(x,word)
        assert [t["a"] for t in word]==[3]*r+[6]
        assert z["end"]>x and z["Z"]<=z["rate"]*(z["y0"]-1)
        hostile.append((r,ap,k,x,z["end"],z["y0"],z["y1"],str(z["margin"])))
    # Actual merger geometry using prior canonical parent map and full seam.
    tree=b.TC.rooted_bank([b.TC.representative(2*n+1)[0] for n in range(1,500) if (2*n+1)%3])
    pop=list(tree["parent"])
    q=81;source=list(b.CC.talisman_rows(b.TC.SK.CT.birth_bound(4)))[-1]
    N,Y,Z,_,_=list(b.TC.SK.primal_source_rows(source[0]))[-1]
    assert N==source[0] and 15*(Y+Z)==source[1]
    for _ in range(128):
        x,y=rng.sample(pop,2);m=b.TC.geometry(tree,x,y)["common"]
        d1=tree["rank"][x]-tree["rank"][m];d2=tree["rank"][y]-tree["rank"][m]
        a=b.aggregate(x,b.word(x,d1));c=b.aggregate(y,b.word(y,d2))
        seam=b.merge(a,c);assert seam["merged"] and a["end"]==c["end"]==m
        L=seam["bound"];n=(2*L).bit_length()+1
        decoded=b.masked_seam(seam["delta"],L,source,q,n)
        assert decoded["decoded"]==0
        # Odd aperture alias, complementary binary readout restores signed residual.
        for v in (-q,q):
            fake=b.masked_seam(v,max(L,q),source,q,(2*max(L,q)).bit_length()+1)
            assert fake["odd"]==0 and fake["decoded"]==v
        assert seam["runtime_difference"]==tree["weight"][x]-tree["weight"][y]
        seams.append((x,y,m,d1,d2,seam["runtime_difference"],n))
    # Full formal factor channel histories, actual GC inverse.
    for x in (9,27,63,405):
        r=b.word(x,128)
        for s in (F(1,2),F(3,2),F(2)):
            for q in (F(1,64),F(2,3)):
                g=b.gamma_tokens(s,q,r)
                for key,val in g.items():
                    assert b.GC.apply(-s,q,val)==[z["tokens"].get(key,F()) for z in r]
                gamma.append((x,str(s),str(q),len(g),digest([(key,[str(v) for v in val]) for key,val in sorted(g.items())])))
    if export:
        export.mkdir(parents=True,exist_ok=True)
        with open(export/"runtime_atoms.csv","w",newline="") as f:
            w=csv.writer(f);w.writerow(("ordinary_runtime","atom_index","integer"))
            for L,s in enumerate(S):
                w.writerows((L,i,x) for i,x in enumerate(s))
        with open(export/"merger_sieve.csv","w",newline="") as f:
            w=csv.writer(f);w.writerow(("unit","direct_smaller","merger_smaller","terminal","induction_certified"));w.writerows(sieve)
    return dict(max_runtime=depth,shell_vertices=len(seen),shell_sha256=shell_digest,
        shell_rows=rows,partition=partition,shell_replays=len(replay),shell_replay_sha256=digest(replay),
        unit_seed_limit=limit,unit_seed_count=len(sieve)+1,prefix_cap=6,inverse_depth=4,valuation_cap=6,
        direct_reductions=direct_count,merger_reductions=merged_count,additional_merger_only=extra,
        induction_certified=len(certified),component_forward_edges=component_edges,
        component_forward_vertices=forward_vertices,component_forward_certified=rooted_forward,
        component_with_inverse_vertices=len(component.parent),
        component_with_inverse_certified=sum(component.rooted(x) for x in unit_seeds),
        unresolved_no_witness_count=len(missing),
        unresolved_blocked_count=len(blocked),unresolved_no_witness_first=missing[:30],
        unresolved_blocked_first=blocked[:30],sieve_sha256=digest(sieve),merger_only_examples=examples,
        random_holdouts=len(holds),holdouts_unresolved=unresolved,holdout_sha256=digest(holds),
        first_descent_vs_envelope=dict(first_envelope),hostile_count=len(hostile),hostile_sha256=digest(hostile),
        hostile_first=hostile[0],seam_count=len(seams),seam_sha256=digest(seams),gamma=gamma,
        note="All finite scopes; shell rows are exhaustive inverse shells, not all integers. Sieve certification only through already certified strictly smaller units; no universal descent claim.")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--limit",type=int,default=250000);p.add_argument("--depth",type=int,default=55)
    p.add_argument("--export",type=Path);p.add_argument("--receipt",type=Path,default=Path(__file__).with_name("receipt.json"))
    a=p.parse_args();r=run(a.limit,a.depth,a.export);a.receipt.write_text(json.dumps(r,indent=2,default=str)+"\n")
    print(json.dumps({k:v for k,v in r.items() if k not in ("shell_rows","gamma","merger_only_examples")},indent=2))
