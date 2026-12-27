"""Exact successor/forest and coupled residue heat certificates."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from importlib.util import spec_from_file_location,module_from_spec
from itertools import product,combinations
from math import gcd,prod
from pathlib import Path
import gzip,hashlib,json

ROOT=Path(__file__).resolve().parent
def load(name,path):
    spec=spec_from_file_location(name,path);m=module_from_spec(spec);spec.loader.exec_module(m);return m
TG=load("cs_tg",ROOT.parent/"principia_transitionis_gradatae/probe.py")
NP=load("cs_np",ROOT.parent/"principia_nuclei_primitivi/probe.py")
factor=TG.factor

def clipped(n,p,e):
    r=0
    while r<e and n%p==0:n//=p;r+=1
    return r

def signed_raw(S):
    h,fs=S;a=Counter(dict(fs));a[2]=h
    for p,e in fs:
        for q,v in factor(p-1).items():a[q]-=e*v
    return {p:e for p,e in a.items() if e}

def ratio(S):
    h,fs=S
    return F(2)**h*prod((F(p,p-1)**e for p,e in fs),start=F(1))

def rank(A):return A[0]+sum(e for p,e in A[1])

def successor(m):
    a=TG.addr(m);b=TG.addr(m+1);S=TG.sub(b,a)
    raw=Counter(factor(m+1));raw.subtract(factor(m));raw={p:e for p,e in raw.items() if e}
    assert signed_raw(S)==raw and ratio(S)==F(m+1,m)
    assert gcd(m,m+1)==1
    assert sum(abs(e) for e in raw.values())==sum(factor(m).values())+sum(factor(m+1).values())
    return dict(m=m,before=a,after=b,S=S,L=rank(b)-rank(a),raw=sorted(raw.items()))

def collatz(n):
    m=3*n;w=m+1;a=TG.vp(w,2);y=w//2**a
    s=successor(m);S=s["S"]
    assert TG.sub(TG.addr(y),TG.addr(n))==TG.add((1-a,((3,1),)),S)
    assert rank(TG.addr(y))-rank(TG.addr(n))==2-a+s["L"]
    assert (2**a*y-1)//3==n
    return dict(n=n,y=y,a=a,successor=s)

def threshold_count(p,e,centers,rs):
    if len(centers)!=len(rs) or any(not 0<=r<=e for r in rs):raise ValueError("thresholds")
    for i,j in combinations(range(len(rs)),2):
        if (centers[i]-centers[j])%p**min(rs[i],rs[j]):return 0
    return p**(e-max(rs,default=0))

def atom(p,e,centers,rs):
    free=[i for i,r in enumerate(rs) if r<e];total=0
    for mask in range(1<<len(free)):
        th=list(rs);sign=1
        for j,i in enumerate(free):
            if mask>>j&1:th[i]+=1;sign=-sign
        total+=sign*threshold_count(p,e,centers,th)
    return total

def distribution(p,e,centers):
    q=p**e;counts=Counter(tuple(clipped(r-c,p,e) for c in centers) for r in range(q))
    for v,c in counts.items():assert atom(p,e,centers,v)==c
    assert sum(counts.values())==q
    # Nonnegative atoms partition by the threshold construction; exhaust smaller arrays explicitly.
    if (e+1)**len(centers)<=2000:
        for v in product(range(e+1),repeat=len(centers)):assert atom(p,e,centers,v)==counts[v]
    return counts

def log_add(c,n,weight):
    for p,e in factor(n).items():c[p]+=weight*e

def clean(c):return {p:v for p,v in c.items() if v}

def entropy(counts):
    """Exact coefficient vector of logarithms of primes for entropy of counts."""
    z=sum(counts.values());out=Counter()
    if not z:raise ValueError("empty distribution")
    log_add(out,z,F(1))
    for n in counts.values():
        if n:log_add(out,n,-F(n,z))
    return clean(out)

def vec_add(a,b,sign=1):
    out=Counter(a)
    for p,v in b.items():out[p]+=sign*v
    return clean(out)

def marginal(counts,which):
    out=Counter()
    for v,n in counts.items():out[which(v)]+=n
    return out

def heat(p,e,counts,centers):
    x=marginal(counts,lambda v:v[:-1]);y=marginal(counts,lambda v:v[-1])
    mi=vec_add(vec_add(entropy(x),entropy(y)),entropy(counts),-1)
    cond=vec_add(entropy(counts),entropy(x),-1)
    assert cond==vec_add(entropy(y),mi,-1)
    # h_b(1/p)*geometric survival sum.
    h1=entropy({0:p-1,1:1}); scale=sum((F(1,p**j) for j in range(e)),F(0))
    assert entropy(y)==clean({q:v*scale for q,v in h1.items()})
    assert len(centers)==len(next(iter(counts)))
    target=centers[-1];past=centers[:-1]
    d=max((clipped(target-c,p,e) for c in past),default=0)
    def hdepth(k):
        return clean({q:v*sum((F(1,p**j) for j in range(k)),F(0)) for q,v in h1.items()})
    if d==e:
        siblings=0; prediction={}
        assert mi==entropy(y)
    else:
        siblings=len({(c//p**d)%p for c in past if (c-target)%p**d==0})
        assert 0<=siblings<p
        other=entropy({0:p-siblings-1,1:1})
        local=vec_add(h1,{q:v*F(p-siblings,p) for q,v in other.items()},-1)
        expected_mi=vec_add(hdepth(d),{q:v*F(1,p**d) for q,v in local.items()})
        assert mi==expected_mi
        prediction={q:v*F(1,p**d) for q,v in vec_add(hdepth(e-d),local,-1).items()}
        # Conditional on the target prefix ball, verify the sibling formula directly.
        if d==0:
            binary=marginal(counts,lambda v:(int(any(v[:-1])),int(v[-1]>0)))
            a=marginal(binary,lambda v:v[0]);b=marginal(binary,lambda v:v[1])
            assert vec_add(vec_add(entropy(a),entropy(b)),entropy(binary),-1)==mi
    assert cond==clean(prediction)
    def pack(x):return [[p,str(v)] for p,v in sorted(x.items())]
    return dict(marginal=pack(entropy(y)),mi=pack(mi),conditional=pack(cond),nearest_depth=d,siblings=siblings)

def word_lift(word):
    n,A,C=1,0,0;marks=[(0,0)]
    for i,a in enumerate(word):
        if a<1:raise ValueError("positive exponent")
        power=3**(i+1);C=3*C+2**A
        rhs=2**(A+a)-power*n-C
        assert rhs%2**(A+1)==0
        k=(rhs//2**(A+1)*pow(power,-1,2**a))%2**a
        n+=2**(A+1)*k;A+=a;marks.append((A,C))
        assert 0<n<2**(A+1)
    return n,2**(A+1),marks

def replay(n,word):
    states=[n]
    for a in word:
        v=3*n+1
        assert TG.vp(v,2)==a
        n=v//2**a;states.append(n)
    return states

def word_cert(word,p,e):
    n,step,marks=word_lift(word);q=p**e
    centers=[-C*pow(3,-i,q)%q for i,(A,C) in enumerate(marks)]
    got=Counter()
    for j in range(1,q+1):
        x=n+step*j; states=replay(x,word)
        assert all(2**A*y==3**i*x+C for i,(y,(A,C)) in enumerate(zip(states,marks)))
        assert all(y%3 for y in states[1:])
        got[tuple(clipped(y,p,e) for y in states)]+=1
    expected=distribution(p,e,centers)
    assert got==expected
    collisions=[(i,j,min(e,clipped(c-d,p,e))) for i,c in enumerate(centers) for j,d in enumerate(centers) if i<j and (c-d)%p==0]
    differences=[Cj*3**i-Ci*3**j for i,(_,Ci) in enumerate(marks) for j,(_,Cj) in enumerate(marks) if i<j]
    assert all(z>0 for z in differences)
    assert bool(collisions)==any(z%p==0 for z in differences)
    return dict(word=word,p=p,e=e,seed=n,stride=step,marks=marks,centers=centers,differences=differences,collisions=collisions,
                table=[[v,c] for v,c in sorted(got.items())],heat=heat(p,e,got,centers),target_discriminant=prod(marks[-1][1]*3**i-Ci*3**(len(marks)-1) for i,(_,Ci) in enumerate(marks[:-1])))

def crt_cert(banks,centers,word=None):
    Q=prod(p**e for p,e in banks);counts=Counter()
    if word is not None:n,step,marks=word_lift(word)
    for r in range(Q):
        v=[r-c for c in centers] if word is None else replay(n+step*(r+1),word)
        counts[tuple(tuple(clipped(x,p,e) for x in v) for p,e in banks)]+=1
    if word is None:
        dist=[distribution(p,e,centers) for p,e in banks]
    else:
        dist=[distribution(p,e,[-C*pow(3,-i,p**e)%(p**e) for i,(A,C) in enumerate(marks)]) for p,e in banks]
    expected={tuple(x[0] for x in c):prod(x[1] for x in c) for c in product(*(d.items() for d in dist))}
    assert counts==expected
    return dict(banks=banks,centers=centers,word=word,Q=Q,table=[[v,c] for v,c in sorted(counts.items())])

def rotor(Q,m,B):
    b,r=divmod(m,Q);b0,r0=b,r
    lift=F(1)
    for j in range(B):
        assert Q*b+r==m+j
        lift*=F(m+j+1,m+j)
        b+=int(r==Q-1);r=(r+1)%Q
    assert (b,r)==divmod(m+B,Q) and lift==F(m+B,m)
    for j in range(B):
        b-=int(r==0);r=(r-1)%Q
    assert (b,r)==(b0,r0)
    return [Q,m,B,b0,r0,str(lift)]

def synchronize(banks):
    Q=prod(p**e for p,e in banks);N=max(p**e for p,e in banks)
    rows=[]
    for r in range(Q):
        residues=[]
        for p,e in banks:
            hit=next(j for j in range(N) if clipped(r+j,p,e)==e)
            residues.append((-hit)%(p**e))
        # CRT by direct residues, not an independently chosen phase.
        q=0
        for (p,e),v in zip(banks,residues):
            pe=p**e;Qp=Q//pe;q=(q+v*Qp*pow(Qp,-1,pe))%Q
        assert q==r
        rows.append([r,residues])
    return dict(banks=banks,Q=Q,N=N,rows=rows)

def root_shadow(k,h,Q,u=1):
    if k<1 or h<1 or Q<1 or Q%2==0 or u<1:raise ValueError("shadow marks")
    n=1+2**(2*k+h)*Q*u
    orbit=replay(n,[2]*k)
    assert orbit==[1+3**i*2**(2*(k-i)+h)*Q*u for i in range(k+1)]
    assert all(y>1 and y%(2**h*Q)==1 for y in orbit)
    a=TG.vp(3*orbit[-1]+1,2)
    if h==1 and u%2:assert a==1
    return dict(k=k,h=h,Q=Q,u=u,orbit=orbit,next_a=a)

def resonance():
    edge=collatz(1)
    assert edge["y"]==1 and edge["a"]==2 and edge["successor"]["S"]==(1,((3,-1),))
    states=[1,4,2,1];marks=[TG.addr(n) for n in states];delta=(0,())
    for a,b in zip(marks,marks[1:]):delta=TG.add(delta,TG.sub(b,a))
    assert delta==(0,())
    return dict(edge=edge,cycle=states,marks=marks,carry=delta,
                shadows=[root_shadow(k,h,Q) for k in (1,4,20,100) for h in (1,3,5) for Q in (1,35,105)])

def log_vec_bounds(vec):
    lo=hi=F(0)
    for q,v in vec.items():
        l,r=TG.log_bounds(q,16)
        lo+=v*(l if v>=0 else r);hi+=v*(r if v>=0 else l)
    return lo,hi

def tail_control(word,P):
    _,_,marks=word_lift(word);k=len(word)
    D=prod(marks[-1][1]*3**i-Ci*3**k for i,(_,Ci) in enumerate(marks[:-1]))
    assert P>=max(3,2*k) and D>0
    primes=[p for p in range(P+1,min(P+80,501)) if NP.isprime(p)]
    exceptional=[q for q in primes if D%q==0] # only measured exception primes; full integer D retained
    vec={}
    for p in primes:
        centers=[-C*pow(3,-i,p)%p for i,(_,C) in enumerate(marks)]
        d=distribution(p,1,centers)
        cert=heat(p,1,d,centers)
        assert bool(cert["nearest_depth"])==(D%p==0)
        vec=vec_add(vec,{q:F(v) for q,v in cert["mi"]})
    DL,DU=TG.log_bounds(D,16);lo,hi=log_vec_bounds(vec)
    bound=F(4*k,P)+2*DL/P
    assert hi<=bound
    return dict(word=word,P=P,D=D,exceptional=exceptional,measured=primes,mi=[[q,str(v)] for q,v in sorted(vec.items())],rigorous_upper=str(hi),bound_lower=str(bound))

def period_control(Q,N,start):
    raw=Counter((start+j)%Q for j in range(N))
    tv=sum((abs(F(raw[r],N)-F(1,Q)) for r in range(Q)),F(0))/2
    assert tv<=min(1,F(Q,2*N))
    return dict(Q=Q,N=N,start=start,tv=str(tv),counts=sorted(raw.items()))

def run():
    succ=[];edges=[];rot=[];families=[]
    spf,hs,ls,cs=NP.independent(9)
    for m in range(1,3001):
        s=successor(m);assert s["before"][0]==hs[m] and s["after"][0]==hs[m+1] and s["L"]==ls[m+1]-ls[m]
        # Independent canonical forest readout.
        s["forests"]=[cs[m],cs[m+1]]
        succ.append(s)
    for n in range(1,2000,2):edges.append(collatz(n))
    for t in range(4):
        k=2*3**t;m=2**k-1;n=m//3;s=collatz(n)
        assert s["y"]==1 and s["a"]==k and TG.vp(m,3)==t+1 and 2*s["successor"]["S"][0]>t+1
        families.append(dict(t=t,k=k,record=s))
    for q in (2,3,5,8,12,35,64,105):
        for m in (1,q-1,q,q+1,11*q+3):rot.append(rotor(q,m,q+3))
    raw=[]
    for p in (2,3,5,7,11,17):
        for e in (1,2,3):
            for centers in ([0,-1],[0,0,-1],[0,-p,-p*p],[0,2,7] if p>3 else [0,1,2]):
                d=distribution(p,e,centers)
                nc=len(set(c%p for c in centers))==len(centers)
                raw.append(dict(p=p,e=e,centers=centers,table=[[v,c] for v,c in sorted(d.items())],heat=heat(p,e,d,centers)))
    words=list(product((1,2,3),repeat=2))+list(product((1,2,3),repeat=3))+[(1,2,3,4,1),(2,2,2,2),(6,1,4,2),(1,1,1,1,1),(5,7,2,3),(12,1,2)]
    wr=[]
    for w in words:
        for p in (5,7,11,13):
            for e in (1,2):wr.append(word_cert(w,p,e))
    crts=[crt_cert([(2,3),(3,2),(5,1)],[0,1,7]),crt_cert([(5,2),(7,1)],[],(2,1,3,2)),crt_cert([(5,1),(7,2)],[],(1,1,1,2))]
    synch=[synchronize([(2,3),(3,2),(5,1)]),synchronize([(5,2),(7,1)])]
    parity=[]
    for e in range(1,11):
        d=Counter(clipped(3*n+1,2,e) for n in range(1,2**e,2))
        assert d==Counter({r:2**(e-1-r) for r in range(1,e)}|{e:1}) # exact overflow at e
        parity.append([e,sorted(d.items())])
    reson=resonance(); tails=[tail_control(w,P) for w in ((1,2,3),(2,2,2,2),(5,7,2,3),(1,1,1,1,1)) for P in (11,31)]
    periods=[period_control(Q,N,17) for Q in (35,72,175) for N in (14,117,1000)]
    data=dict(resonance=reson,tail_controls=tails,period_controls=periods,successors=succ,edges=edges,hot_root_family=families,rotors=rot,raw_tables=raw,word_tables=wr,crt=crts,sync=synch,dyadic=parity)
    results=dict(root_shadows=len(reson["shadows"]),tail_controls=len(tails),period_controls=len(periods),successors=len(succ),odd_edges=len(edges),hot_root_family=[[x["t"],x["k"],x["record"]["successor"]["S"][0]] for x in families],rotors=len(rot),raw_tables=len(raw),word_cases=len(wr),word_collisions=sum(bool(x["collisions"]) for x in wr),word_noncolliding=sum(not x["collisions"] for x in wr),target_collision=sum(x["heat"]["nearest_depth"]>0 for x in wr),past_only_collisions=sum(bool(x["collisions"]) and x["heat"]["nearest_depth"]==0 for x in wr),target_fully_known=sum(x["heat"]["nearest_depth"]==x["e"] for x in wr),word_replays=sum(x["p"]**x["e"] for x in wr),crt_cases=len(crts),crt_residues=sum(x["Q"] for x in crts),synchronized=sum(x["Q"] for x in synch),dyadic_clips=len(parity))
    b=gzip.compress(json.dumps(data,sort_keys=True,separators=(",",":")).encode(),mtime=0);pieces=[]
    for j in range(0,len(b),480000):
        f=f"receipt.json.gz.part{j//480000:02d}";bb=b[j:j+480000];(ROOT/f).write_bytes(bb);pieces.append(dict(file=f,bytes=len(bb),sha256=hashlib.sha256(bb).hexdigest()))
    manifest=dict(bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),parts=pieces)
    for k,v in (("RESULTS.json",results),("RECEIPT_MANIFEST.json",manifest)):(ROOT/k).write_text(json.dumps(v,sort_keys=True,indent=2)+"\n")
    print(json.dumps(results,sort_keys=True))

if __name__=="__main__":run()
