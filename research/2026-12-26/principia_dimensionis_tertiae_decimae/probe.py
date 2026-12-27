"""Deterministic independent exact receipt, no physical or global proof."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
import hashlib,json,random
import dimensionis as D
V=D.V

def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()
def vector(v):return [(k,str(x)) for k,x in sorted(v.items())]

def receipt():
    central=[]
    for p in (1,8,12,13,14):
        for m in range(1,13):
            L=lambda j,x:V.matter_L(2*p,j,x,True)
            x=V.comm(lambda s:L(m,s),lambda s:L(-m,s),V.ket())
            y=V.comm(lambda s:V.ghost_L(m,s,2),lambda s:V.ghost_L(-m,s,2),V.ket())
            assert x==V.scale(V.ket(),Q(2*p*(m**3-m),12))
            assert y==V.scale(V.ket(),V.ghost_vacuum_cocycle(2,m))
            assert not V.vir_residual(lambda j,s:V.total_L(p,j,s),D.anomaly(p),m,-m,V.ket(((),())))
            central.append((p,m,vector(x),vector(y)))
    rng=random.Random(0xDEC13)
    matter=[];ghost=[]
    for _ in range(192):
        d=2*rng.choice((1,2,7,13,17));m,n=[rng.randrange(-5,6) for _ in range(2)]
        s=tuple(sorted((rng.randrange(d),rng.randrange(1,6)) for _ in range(rng.randrange(0,5))))
        a=V.matter_L(d,m,s);b=V.matter_split(d,m,s);assert a==b
        L=lambda j,x:V.matter_L(d,j,x,True)
        assert not V.vir_residual(L,d,m,n,V.ket(s))
        t=L(m,s);assert all(V.charge(z)==V.charge(s) for z in t)
        matter.append((d,m,n,s,vector(a),vector(t)))
        lam=rng.randrange(1,6);pool=[(k,j) for k in ("b","c") for j in range(-6,7) if V.creates(k,j,lam)]
        g=tuple(sorted(rng.sample(pool,rng.randrange(0,6))))
        GL=lambda j,x:V.ghost_L(j,x,lam)
        assert not V.vir_residual(GL,V.ghost_charge(lam),m,n,V.ket(g))
        ghost.append((lam,m,n,g,vector(GL(m,g))))
    loops=[];scan=[]
    for n in range(1,9):
        hits=Counter();total=0
        for a in range(n,2*n+1):
            for w in D.GT.compositions(a,n):
                total+=1;r=D.loop(w)
                if r is None:continue
                ar=D.word_anomaly(w)
                assert ar["c"]<=0 and (ar["c"]==0)==(r["x"]==1)
                hits[(1 if r["x"]>0 else -1,ar["c"])]+=1
                loops.append((w,r["x"],ar["E"],ar["L1"],ar["c"]))
        assert total==comb(2*n,n)
        scan.append(dict(n=n,words=total,hits=[(sgn,c,k) for (sgn,c),k in sorted(hits.items())]))
    signed=[]
    for _ in range(256):
        x=(2*rng.randrange(2**60)+1)*rng.choice((-1,1));n=rng.randrange(10,31)
        w,xs=D.signed_trace(x,n);z=D.GT.address(D.GT.mark(w))
        q=((x-1)//2-z["U"])//z["word"].P
        r=D.decode_signed(*D.signed_report(w,q))
        assert r["states"]==xs
        signed.append((w,q,xs,r["mark"].C,r["E"],r["L1"]))
    add=[]
    for w in ((1,),(2,),(3,),(2,2),(1,3),(1,2),(8,16),(16,8),(2,1,2),(5,1,3)):
        a=D.word_anomaly(w)
        for m in (2,3):
            L=lambda j,x:D.word_L(w,j,x)
            v=V.ket(D.word_vacuum(w))
            c=V.comm(lambda x:L(m,x),lambda x:L(-m,x),v)
            assert c==V.scale(v,Q(a["c"]*(m**3-m),12));add.append((w,m,a,vector(c)))
    seams=[]
    for d,N in ((1,6),(2,5),(4,3),(13,2)):
        b=V.coeval(d,N)
        norm=sum(v*v*V.norm(a)*V.norm(c) for (a,c),v in b.items())
        assert norm==len(b)
        for m in (-3,-2,-1,0,1,2,3):
            s=V.seam_action(d,m,b)
            assert all(max(V.level(a),V.level(c))>N for a,c in s)
            seams.append((d,N,m,len(b),len(s),digest(vector(s))))
    src=D.C.native_source();transport=[]
    for w in ((1,),(2,),(1,2),(8,16),(16,8),(2,1,3,4,2),(1,3,1,7)):
        for q in (-27,0,19):
            g=D.signed_gamma(w,q,((0,1),(0,2),(1,1)))
            p=D.signed_ports(w,q,src);assert p["q"]==q and p["x"]==g["record"]["x"]
            transport.append((w,q,g["raw"],g["signed"],g["phase"],p))
    cyclo=[]
    for a,b in product(range(24),repeat=2):
        z=D.mul24(D.zeta(a),D.zeta(b));assert z==D.zeta(a+b)
        cyclo.append((a,b,z))
    root=[D.root_lift(k) for k in range(-3,4)]
    return dict(scope="algebraic marked extension, not physical string or global proof",
        central=dict(count=len(central),digest=digest(central),p13_m2=[13,-13]),
        fresh_matter=dict(count=len(matter),digest=digest(matter)),
        fresh_ghost=dict(count=len(ghost),digest=digest(ghost)),
        cycle_census=dict(word_count=sum(x["words"] for x in scan),loop_words=len(loops),rows=scan,digest=digest(loops)),
        fresh_signed_seeds=dict(count=len(signed),digest=digest(signed)),
        word_anomaly=dict(count=len(add),digest=digest(add),
            examples=[dict(word=w,**D.word_anomaly(w)) for w in ((1,),(2,),(2,2),(2,1),(1,3),(1,2))]),
        source_transport=dict(count=len(transport),digest=digest(transport)),
        seam=dict(count=len(seams),rows=seams,digest=digest(seams)),
        cyclotomic_product=dict(count=len(cyclo),digest=digest(cyclo)),
        root_lift=root,
        exact_central_selection=dict(p12=D.anomaly(12),p13=D.anomaly(13),p14=D.anomaly(14)),
        source_boundary="read-only pinned parent partial mirror; root gates unverified")

if __name__=="__main__":print(json.dumps(receipt(),indent=2,sort_keys=True,default=str))
