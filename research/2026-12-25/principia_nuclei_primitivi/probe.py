"""Finite primitive forest kernel. No prime table is input to the generator."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import factorial, isqrt, prod
from pathlib import Path
import gzip, hashlib, json

ROOT=Path(__file__).resolve().parent
LEAF="()"

@lru_cache(None)
def parts(code):
    depth=start=0; out=[]
    for i,c in enumerate(code):
        if c=="(":depth+=1
        elif c==")":depth-=1
        else:raise ValueError("alphabet")
        if depth<0:raise ValueError("unbalanced")
        if depth==0:out.append(code[start:i+1]);start=i+1
    if depth:raise ValueError("unbalanced")
    return tuple(out)

def join(a,b):return "".join(sorted(parts(a)+parts(b)))

def isprime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

@lru_cache(None)
def decode(code):
    ps=parts(code)
    if ps!=tuple(sorted(ps)):raise ValueError("noncanonical order")
    n=1
    for t in ps:
        p=1+decode(t[1:-1])
        if not isprime(p):raise ValueError("composite node")
        n*=p
    return n

def leaves(code):return code.count(LEAF)
def nodes(code):return code.count("(")

def build(H):
    """Only prior-grade prime divisors; never call factor, isprime or decode."""
    shells=[{1:""}]; births=[{}]; prior=[]; witnesses=[]
    for h in range(1,H+1):
        new={}; pnew={}
        # Each odd-prime candidate is 1+2x from exact prior shell.
        for x,s in sorted(shells[h-1].items()):
            c=2*x+1; code="("+join(LEAF,s)+")"
            q=next((q for q in prior if q*q<=c and c%q==0),None)
            if q is None:pnew[c]=code
            witnesses.append([h,x,c,q])
        if h==1:pnew[2]=LEAF
        new.update(pnew)
        # Generate products solely from earlier shells.
        for i in range(1,h//2+1):
            for a,s in shells[i].items():
                for b,t in shells[h-i].items():
                    n=a*b; code=join(s,t)
                    if n in new:assert new[n]==code
                    new[n]=code
        assert not (set(new)&set().union(*(set(g) for g in shells)))
        assert all(leaves(s)==h and 2**h<=n<=3**h for n,s in new.items())
        births.append(pnew); shells.append(new); prior=sorted(prior+list(pnew))
    return shells,births,witnesses

@lru_cache(None)
def value(code):
    # Pure evaluation of already generated forests; not a primality oracle.
    return prod(1+value(t[1:-1]) for t in parts(code))

def subforests(code):
    states=[(1,"","")]
    for t,e in sorted(Counter(parts(code)).items()):
        p=value(t)
        states=[(d*p**k,join(used,t*k),join(rest,t*(e-k)))
                for d,used,rest in states for k in range(e+1)]
    return states

def rank_build(K):
    layers=[{1:""}]; prior=[]; edges=[]; rejects=[]
    for k in range(K):
        nxt={}; new_primes=set()
        # Guard knowledge strictly from rank <= k, frozen during this layer.
        for n,s in sorted(layers[k].items()):
            for d,used,rest in subforests(s):
                p=d+1
                q=next((q for q in prior if q*q<=p and p%q==0),None)
                if q is not None:
                    rejects.append([k,n,d,p,q]);continue
                m=n//d*p; code=join(rest,"("+used+")")
                assert nodes(code)==k+1 and value(code)==m and m<=2**(k+1)
                if m in nxt:assert nxt[m]==code
                nxt[m]=code
                edges.append([k,n,d,m])
                if len(parts(code))==1:new_primes.add(m)
        assert not (set(nxt)&set().union(*(set(g) for g in layers)))
        layers.append(nxt);prior=sorted(set(prior)|new_primes)
    return layers,edges,rejects

def independent(H):
    """Different construction: ordinary least-factor sieve, numerical order."""
    lim=3**H; spf=list(range(lim+1))
    for p in range(2,isqrt(lim)+1):
        if spf[p]==p:
            for n in range(p*p,lim+1,p):
                if spf[n]==n:spf[n]=p
    hs=[0]*(lim+1); ls=[0]*(lim+1); cs=[""]*(lim+1)
    for n in range(2,lim+1):
        p=spf[n]
        if p==n:
            hs[n]=1 if n==2 else hs[n-1]
            ls[n]=1+ls[n-1];cs[n]="("+cs[n-1]+")"
        else:
            m=n//p;hs[n]=hs[p]+hs[m];ls[n]=ls[p]+ls[m];cs[n]=join(cs[p],cs[m])
    return spf,hs,ls,cs

def unfold(code,i):
    ps=list(parts(code));t=ps.pop(i)
    return join("".join(ps),t[1:-1])

def phi_forest(code):
    ps=parts(code); c=Counter(ps); out=""
    for t,e in c.items():
        out=join(out,t*(e-1));out=join(out,t[1:-1])
    return out

def hook(code):
    h=1
    for t in parts(code):
        h*=nodes(t)*hook(t[1:-1])
    return h

def schedules(code):
    return factorial(nodes(code))//hook(code)

def collatz_record(n,code,bank):
    w=3*n+1; c=bank[w]; ps=list(parts(c))
    a=ps.count(LEAF); assert a>=1
    t="".join(p for p in ps if p!=LEAF); y=w//2**a
    assert t==bank[y] and decode(t)==y and (2**a*y-1)//3==n
    return [n,code,w,c,a,y,t]

def run(H=10):
    shells,births,witnesses=build(H)
    rank_layers,rank_edges,rank_rejects=rank_build(14)
    spf,hs,ls,cs=independent(H)
    bank={n:s for g in shells for n,s in g.items()}
    expected={n for n in range(1,len(hs)) if hs[n]<=H}
    assert set(bank)==expected
    rank_bank={n:s for g in rank_layers for n,s in g.items()}
    assert set(rank_bank)=={n for n in range(1,2**14+1) if ls[n]<=14}
    assert all(cs[n]==s and nodes(s)==ls[n] for n,s in rank_bank.items())
    for k,n,d,m in rank_edges:
        assert d and n%d==0 and spf[d+1]==d+1 and m==n//d*(d+1)
    for k,n,d,p,q in rank_rejects:
        assert p%q==0 and spf[q]==q and ls[q]<=k
    for h,x,c,q in witnesses:
        if q is None:assert spf[c]==c
        else:assert c%q==0 and spf[q]==q and hs[q]<h
    phi_checks=unfold_checks=0; paths=[]
    for n,s in sorted(bank.items()):
        h=hs[n];L=ls[n]
        assert s==cs[n] and decode(s)==n and leaves(s)==h and nodes(s)==L
        assert h<=L<=2*h
        fs=Counter();m=n
        while m>1:p=spf[m];fs[p]+=1;m//=p
        assert decode(phi_forest(s))==prod((p-1)*p**(e-1) for p,e in fs.items())
        assert nodes(phi_forest(s))==L-len(fs)
        phi_checks+=1
        for i,t in enumerate(parts(s)):
            next_s=unfold(s,i);p=decode(t)
            assert decode(next_s)==n//p*(p-1) and nodes(next_s)==L-1
            unfold_checks+=1
        # One canonical root path per address (retain actual integer states).
        seq=[n];cur=s
        while cur:cur=unfold(cur,0);seq.append(decode(cur))
        assert len(seq)==L+1 and seq[-1]==1
        paths.append([n,s,L,seq])
    # Euler product using only birth multiplicities vs full generated shells.
    coeff=[1]+[0]*H
    for h in range(1,H+1):
        for _ in births[h]:
            for k in range(h,H+1):coeff[k]+=coeff[k-h]
    counts=list(map(len,shells)); assert coeff==counts
    # All source shells with a proven lookahead cap 3^(h+1)+1 < 2^(H+1).
    k=max(h for h in range(H+1) if 3**(h+1)+1<2**(H+1))
    records=[collatz_record(n,s,bank) for h in range(k+1) for n,s in sorted(shells[h].items()) if n%2]
    # Additional directed edge checks wherever both operands exist in the bank.
    all_edges=[collatz_record(n,s,bank) for n,s in sorted(bank.items()) if n%2 and 3*n+1 in bank]
    result=dict(rank_max=14,rank_counts=list(map(len,rank_layers)),rank_integers=len(rank_bank),rank_kernel_edges=len(rank_edges),rank_rejected_wraps=len(rank_rejects),H=H,counts=counts,birth_counts=list(map(len,births)),integers=len(bank),
                independent_numerical_range=len(hs)-1,composite_birth_rejections=sum(q is not None for h,x,c,q in witnesses),
                prime_birth_candidates=len(witnesses),phi_checks=phi_checks,primitive_edges=unfold_checks,
                full_collatz_source_height=k,full_collatz_edges=len(records),all_in_bank_collatz_edges=len(all_edges),
                primitive_examples={str(n):[bank[n],hs[n],ls[n],schedules(bank[n])] for n in (1,2,3,4,5,6,7,9,13,27,43)})
    data=dict(rank_layers=[sorted(g.items()) for g in rank_layers],rank_edges=rank_edges,rank_rejects=rank_rejects,shells=[sorted(g.items()) for g in shells],births=[sorted(g.items()) for g in births],birth_witnesses=witnesses,root_paths=paths,complete_collatz_edges=records,all_in_bank_collatz_edges=all_edges)
    raw=gzip.compress(json.dumps(data,sort_keys=True,separators=(",",":")).encode(),mtime=0)
    pieces=[]
    for i in range(0,len(raw),480000):
        filename=f"receipt.json.gz.part{i//480000:02d}"; b=raw[i:i+480000];(ROOT/filename).write_bytes(b)
        pieces.append(dict(file=filename,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
    manifest=dict(bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),parts=pieces)
    for name,value in (("RESULTS.json",result),("RECEIPT_MANIFEST.json",manifest)):
        (ROOT/name).write_text(json.dumps(value,indent=2,sort_keys=True)+"\n")
    print(json.dumps(result,sort_keys=True))

if __name__=="__main__":run()
