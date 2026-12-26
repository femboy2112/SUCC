"""Exact cycle holonomy and signed far debt; separate two-place Collatz controls."""
from collections import Counter,defaultdict,deque
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from math import gcd,lcm
from importlib.util import spec_from_file_location,module_from_spec
import gzip,hashlib,json,sys
if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
def load(name,path):
    s=spec_from_file_location(name,path);m=module_from_spec(s);s.loader.exec_module(m);return m
PC=load("cm_pc",ROOT.parent/"principia_permeabilitatis_causalis/probe.py")
IC=PC.IC
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def vecsum(v,q):return [sum(t[i] for t in v) for i in range(q)]
def solve(A,B):
    """Exact full-rank multi-RHS elimination, including empty cycle basis."""
    n=len(A)
    if not n:return []
    q=len(B[0]);M=[list(map(F,a))+list(map(F,b)) for a,b in zip(A,B)]
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        M[i],M[j]=M[j],M[i];d=M[i][i];M[i]=[x/d for x in M[i]]
        for j in range(n):
            if j!=i and M[j][i]:
                d=M[j][i];M[j]=[x-d*y for x,y in zip(M[j],M[i])]
    X=[r[n:] for r in M]
    assert all(sum(A[i][j]*X[j][k] for j in range(n))==B[i][k] for i in range(n) for k in range(q))
    return X
def graph(rows,q,centered=False,R=2):
    # rows (clock,A,B,target,p); center to exact prime grid or uniform.
    assert rows and len({r[0] for r in rows})==len(rows)
    edges=sorted({(r[1],r[2]) for r in rows},key=repr)
    E=len(edges);idx={e:i for i,e in enumerate(edges)}
    cells=[[] for _ in edges];raw=[]
    for t,a,b,x,p in rows:
        v=PC.grid(p,q) if centered else [F(1,q)]*q
        z=[F(i==x)-v[i] for i in range(q)]
        e=idx[a,b];cells[e].append(z);raw.append((t,e,z))
    w=[len(c) for c in cells];N=len(rows)
    m=[[x/n for x in vecsum(c,q)] for n,c in zip(w,cells)]
    ends=[((0,a),(1,b)) for a,b in edges]
    vertices=sorted({v for e in ends for v in e},key=repr)
    adj=defaultdict(list);non=[];parent={v:v for v in vertices}
    def find(v):
        while parent[v]!=v:v=parent[v]
        return v
    for e,(a,b) in enumerate(ends):
        x,y=find(a),find(b)
        if x==y:non.append(e)
        else:parent[x]=y;adj[a].append((b,e));adj[b].append((a,e))
    components=defaultdict(list)
    for e,(a,b) in enumerate(ends):components[find(a)].append(e)
    cycles=[]
    for e in non:
        a,b=ends[e];pr={b:None};todo=deque([b])
        while a not in pr:
            v=todo.popleft()
            for y,f in adj[v]:
                if y not in pr:pr[y]=(v,f);todo.append(y)
        C=[0]*E;C[e]=1;v=a
        while v!=b:
            u,f=pr[v];C[f]=1 if ends[f]==(u,v) else -1;v=u
        cycles.append(C)
    L=len(cycles)
    assert L==E-len(vertices)+len(components)
    for C in cycles:
        for v in vertices:
            assert sum(C[e]*(int(v==a)-int(v==b)) for e,(a,b) in enumerate(ends))==0
    gram=[[sum(F(c[e]*d[e],w[e]) for e in range(E)) for d in cycles] for c in cycles]
    hol=[vecsum([[C[e]*x for x in m[e]] for e in range(E)],q) for C in cycles]
    alpha=solve(gram,hol);flux=[[sum(C[e]*a[i] for C,a in zip(cycles,alpha)) for i in range(q)] for e in range(E)]
    res=[[F(x,w[e]) for x in f] for e,f in enumerate(flux)]
    add=[[x-y for x,y in zip(a,b)] for a,b in zip(m,res)]
    # Independently recover additive potentials on each spanning tree.
    pot={}
    for v in vertices:
        if v in pot:continue
        pot[v]=[F(0)]*q;todo=deque([v])
        while todo:
            a=todo.popleft()
            for b,e in adj[a]:
                if b in pot:continue
                sign=1 if ends[e]==(a,b) else -1
                pot[b]=[x-sign*y for x,y in zip(pot[a],add[e])];todo.append(b)
    for e,(a,b) in enumerate(ends):
        assert add[e]==[x-y for x,y in zip(pot[a],pot[b])]
    assert all(all(x==0 for x in vecsum([[z*(int(v==a)-int(v==b)) for z in flux[e]] for e,(a,b) in enumerate(ends)],q)) for v in vertices)
    energy=lambda arr:F(q,N)*sum(n*dot(x,x) for n,x in zip(w,arr))
    D=energy(m);S=energy(res);P=energy(add)
    assert D==S+P==P+F(q,N)*sum(dot(h,a) for h,a in zip(hol,alpha))
    assert sum(w[e]*dot(add[e],res[e]) for e in range(E))==0
    base=F(0)
    for es in components.values():
        n=sum(w[e] for e in es);v=vecsum([[w[e]*x for x in m[e]] for e in es],q)
        base+=F(q,N*n)*dot(v,v)
    assert 0<=base<=P<=D
    # Exact projected signed chronological ledger: K=C G^-1 C^T/(w_e w_f).
    inv=solve(gram,[[int(i==j) for j in range(L)] for i in range(L)])
    Cinv=[[sum(c[e]*inv[i][j] for i,c in enumerate(cycles)) for j in range(L)] for e in range(E)]
    coeff=[[F(sum(Cinv[e][j]*d[f] for j,d in enumerate(cycles)),w[e]*w[f]) for f in range(E)] for e in range(E)]
    diag=F(0);near=F(0);far=F(0)
    for i,(t,e,z) in enumerate(raw):
        diag+=F(q,N)*coeff[e][e]*dot(z,z)
        for u,f,v in raw[:i]:
            val=F(2*q,N)*coeff[e][f]*dot(z,v)
            if abs(t-u)<=R:near+=val
            else:far+=val
    assert S==diag+near+far
    fac=2 if centered else 1
    assert 0<=diag<=F(fac*q*E,N) and abs(near)<=F(2*fac*q*R*E,N)
    # Projection singleton check: actual numerical support is not a prediction policy.
    return dict(N=N,q=q,centered=centered,R=R,E=E,V=len(vertices),components=len(components),
        cycle_rank=L,debt=D,common=base,additive=P-base,synergy=S,diag=diag,near=near,far=far,
        edges=edges,weights=w,means=m,cycles=cycles,gram=gram,holonomy=hol,flux=flux)
def ctr(H,g,m,n):
    T=lcm(H,g);d=T//H;a=T//g
    assert g%m==g%n==0
    rows=[(u,u%m,u%n,(a*u)%d,d) for u in range(g)]
    x=graph(rows,d)
    h,k=gcd(m,d),gcd(n,d);c=gcd(h,k)
    expected=lcm(h,k)-h-k+c
    assert x["synergy"]==expected
    return dict(H=H,g=g,m=m,n=n,delta=d,synergy=x["synergy"],rank=x["cycle_rank"])
def controls():
    xor=graph([(i, a,b,a^b,2) for i,(a,b) in enumerate(product(range(2),repeat=2))],2)
    assert xor["synergy"]==1 and xor["additive"]==xor["common"]==0
    forest=graph([(0,0,0,0,2),(1,0,1,1,2),(2,1,1,0,2)],2)
    assert forest["cycle_rank"]==forest["synergy"]==0
    diff=graph([(i,a,b,a,2) for i,(a,b) in enumerate(product(range(2),repeat=2))],2)
    assert diff["cycle_rank"]==1 and diff["synergy"]==0
    return dict(xor=xor,forest=forest,additive=diff,crt=[ctr(*a) for a in [(1,15,3,5),(15,21,3,7),(9,27,3,9),(3,15,3,5)]])
def source():
    src=IC.lc(384);prev=0;records=[]
    for r in src:
        if r["delta"]>1:
            n=r["n"];p=r["delta"]
            if n>1 and n*2-1==p:
                records.append((n,p,r["d"],PC.floor(4*r["oldv"]),prev,r["oldk"]%3))
            prev=PC.floor(F(4*r["d"],p))
    tables=[]
    for q in (4,16):
        for name in ("anchor_prior","deck_anchor_prior","same_mark"):
            rows=[]
            for n,p,d,a,b,c in records:
                if name=="anchor_prior":A,B=a,b
                elif name=="deck_anchor_prior":A,B=(c,a),(c,b)
                else:A=B=a
                rows.append((n,A,B,q*d//p,p))
            train=[r for r in rows if r[0]<=256];hold=[r for r in rows if r[0]>256]
            for split,rs in (("train",train),("holdout",hold)):
                raw=graph(rs,q);cen=graph(rs,q,True)
                # reverse triangle inequality without floating square roots.
                eps=F(q,min(r[-1] for r in rs))
                a,b=raw["synergy"],cen["synergy"]
                # |sqrt(a)-sqrt(b)| <= eps <=> a+b-eps² <= 2 sqrt(ab)
                assert a+b<=eps*eps or (a+b-eps*eps)**2<=4*a*b
                fits={}
                if split=="holdout":
                    for mode in ("A","B","joint"):
                        def fmt(v):
                            return [(n,a if mode=="A" else b if mode=="B" else (a,b),x,p) for n,a,b,x,p in v]
                        fits[mode]=PC.fit(fmt(train),fmt(hold),q,1)
                tables.append(dict(q=q,name=name,split=split,raw=raw,centered=cen,fit=fits))
    return dict(row_sha=[PC.sha(r) for r in src],records=records,tables=tables)
def v2(n):
    assert n>0
    return (n&-n).bit_length()-1
def step(n):
    assert n>0 and n%2
    a=v2(3*n+1);return (3*n+1)//2**a,a
def back(y):
    assert y>0 and y%2 and y%3
    ans=[]
    for a in range(1,7):
        z=2**a*y-1
        if z%3==0 and z%9:
            x=z//3
            assert x>0 and x%2 and x%3 and step(x)==(y,a)
            ans.append((x,a))
    assert len(ans)==2
    return ans
def residue_back(y,m):
    assert m>=2 and y%3
    ans=[(a,((2**a*y-1)//3)%(3**(m-1))) for a in range(1,7)
         if (2**a*y-1)%3==0 and (2**a*y-1)%9]
    assert len(ans)==2
    return ans
def cylinder(word):
    A=0;B=0
    for a in word:
        assert a>=1
        B=3*B+2**A;A+=a
    k=len(word);D=2**A;C=3**k
    x=((D-B)*pow(C,-1,2*D))%(2*D)
    y=(C*x+B)//D
    assert x%2 and y%2 and x>0 and y>0
    return A,B,x,y
def three_code(word,m):
    q=3**m;y=0
    for a in word:y=(3*y+1)*pow(2,-a,q)%q
    return y
def finite_uniform(m):
    q=3**m;cnt=Counter({0:1});mult=[pow(2,-a,q) for a in range(1,7)]
    for _ in range(m):
        nxt=Counter()
        for x,w in cnt.items():
            for b in mult:nxt[(3*x+1)*b%q]+=w
        cnt=nxt
    expected=3*2**(m-1)
    assert set(cnt)=={x for x in range(q) if x%3} and set(cnt.values())=={expected}
    return dict(m=m,states=len(cnt),multiplicity=expected,words=6**m)
def geom_law(m):
    q=3**m;L=2*3**(m-1);z=2**L-1
    aweights=[(pow(2,-a,q),F(2**(L-a),z)) for a in range(1,L+1)]
    cnt={0:F(1)}
    for _ in range(m):
        nxt=defaultdict(F)
        for x,w in cnt.items():
            for b,v in aweights:nxt[(3*x+1)*b%q]+=w*v
        cnt=nxt
    bound=F(2,3)*F(40,63)**(m-1)
    assert sum(cnt.values())==1 and max(cnt.values())<=bound
    return dict(m=m,max=max(cnt.values()),bound=bound,law=sorted(cnt.items()))
def collatz():
    local=[]
    for y in range(1,500,2):
        if y%3:local.append(dict(y=y,branches=back(y)))
    tree=[]
    for root in (1,5,7,11,27+2):
        bank={root:()};levels=[]
        for k in range(1,9):
            nxt={}
            for y,w in bank.items():
                for x,a in back(y):
                    assert x not in nxt;nxt[x]=(a,)+w
            assert len(nxt)==2**k
            levels.append(dict(k=k,count=len(nxt),max=max(nxt),min=min(nxt),
                               sha=PC.sha(sorted(nxt.items()))))
            bank=nxt
        tree.append(dict(root=root,levels=levels))
    words=[]
    for k in range(1,5):
        for w in product(range(1,5),repeat=k):
            A,B,x,y=cylinder(w);u=x
            for a in w:u,b=step(u);assert a==b
            assert u==y and y%3**k==three_code(w,k)
            words.append((w,A,B,x,y))
    locks=[]
    for m in range(1,6):
        q=3**m;L=2*3**(m-1)
        for r in range(1,q):
            if r%3:
                aa=[a for a in range(1,L+1) if (pow(2,a,q)*r-3*r-1)%q==0]
                assert len(aa)==1 and (aa[0]==1)==(r==q-1)
                locks.append((m,r,aa[0]))
    # matched but noninteger rational periodic code, and generalized 5x+1 countercycle.
    assert (3*F(1,5)+1)/8==F(1,5)
    x=13;cycle=[]
    for _ in range(3):
        a=v2(5*x+1);y=(5*x+1)//2**a;cycle.append((x,a,y));x=y
    assert x==13
    return dict(local=local,tree=tree,words_sha=PC.sha(words),word_count=len(words),
                locks=locks,uniform=[finite_uniform(m) for m in range(1,9)],
                geometric=[geom_law(m) for m in range(1,5)],hostile_cycle=cycle)
def main():
    src=source();ctrl=controls();co=collatz()
    summary=dict(source_N=len(src["row_sha"]),first_births=len(src["records"]),tables=len(src["tables"]),
                 holdout=[dict(q=t["q"],name=t["name"],N=t["raw"]["N"],rank=t["raw"]["cycle_rank"],debt=t["raw"]["debt"],
                               synergy=t["raw"]["synergy"],far=t["raw"]["far"],
                               hits={k:v["hits"] for k,v in t["fit"].items()}) for t in src["tables"] if t["split"]=="holdout"],
                 controls=dict(xor=ctrl["xor"]["synergy"],forest=ctrl["forest"]["synergy"],crt=ctrl["crt"]),
                 positive_inverse_roots=len(co["local"]),inverse_trees=len(co["tree"]),finite_words=co["word_count"],
                 mod_locks=len(co["locks"]),uniform=co["uniform"],geom=[{k:v for k,v in g.items() if k!="law"} for g in co["geometric"]])
    raw=PC.canonical(dict(source=src,controls=ctrl,collatz=co));z=gzip.compress(raw,mtime=0)
    parts=[]
    for i,pos in enumerate(range(0,len(z),48000)):
        name=f"receipt.json.gz.part{i:02d}";b=z[pos:pos+48000];(ROOT/name).write_bytes(b)
        parts.append(dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    (ROOT/"RECEIPT_MANIFEST.json").write_text(json.dumps(dict(parts=parts,raw_sha256=hashlib.sha256(raw).hexdigest(),gzip_sha256=hashlib.sha256(z).hexdigest(),bytes=len(z)),indent=2)+"\n")
    (ROOT/"RESULTS.json").write_text(json.dumps(PC.enc(summary),indent=2)+"\n")
    print(json.dumps(PC.enc(summary),indent=2))
if __name__=="__main__":main()
