from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm
from random import Random
import json

counts=Counter()
def check(cond, key):
    if not cond: raise AssertionError(key)
    counts[key]+=1

# Two-counter algebra on a single positive-frequency rail.
def down(h,p): return h//p if h is not None and h%p==0 else None
def up(h,p): return None if h is None else h*p
for h in range(1,10001):
    for p in (2,3):
        check(down(up(h,p),p)==h,'shift left inverse')
        check(up(down(h,p),p)==(h if h%p==0 else None),'primitive boundary')
        check((h*p)**2==p*p*h*h,'Laplacian energy scaling')
    check(down(up(h,3),2)==up(down(h,2),3),'double commutation')
    check(down(up(h,2),3)==up(down(h,3),2),'double commutation')
for a,b,e,f in product(range(6),repeat=4):
    if e: check((a+1)+(e-1)==a+e,'resource conservation')
    if f: check((b+1)+(f-1)==b+f,'resource conservation')
rng=Random(1729)
for _ in range(100):
    program=[(rng.choice(('inc','dec')),rng.randrange(2),rng.randrange(6),rng.randrange(6)) for _ in range(5)]+[('halt',0,5,5)]
    for _ in range(12):
        a,b=rng.randrange(9),rng.randrange(9); pc=rng.randrange(6); qc=pc
        h=5*2**a*3**b
        for _ in range(50):
            op,i,j,k=program[pc]; x=[a,b]
            if op=='inc': x[i]+=1; pc=j
            elif op=='dec':
                if x[i]: x[i]-=1; pc=k
                else: pc=j
            a,b=x
            op,i,j,k=program[qc]; p=(2,3)[i]
            if op=='inc': h*=p; qc=j
            elif op=='dec':
                if h%p==0: h//=p; qc=k
                else: qc=j
            check(pc==qc and h==5*2**a*3**b,'native program step')

# Literal zero-seeded BBP rational recurrence and exact local phase components.
def prime(n): return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def forcing(n): return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)
N=511
forces=[Q(0)]+[forcing(n) for n in range(1,N+1)]
u=[Q(0)]
for n in range(1,N+1):
    s=8*n-7
    check(forces[n]==Q(6,s*(s+3))+Q(4,s*(s+4))+Q(5,s*(s+5)),'BBP positive split')
    u.append((16*u[-1]+forces[n])%1)

def residue(a,p):
    return a.numerator*pow(a.denominator,-1,p)%p

def block_lengths(B,ts):
    cuts=[B]+[t for t in ts if B<t<2*B]+[2*B]
    return [y-x for x,y in zip(cuts,cuts[1:])]

shells=[]
for B in (8,16,32,64,128,256):
    nmax=2*B-1
    M=lcm(*(x.denominator for x in forces[:nmax+1])); k=0
    for n in range(1,nmax+1):
        k=(16*k+int(M*forces[n]))%M
        check(Q(k,M)==u[n],'BBP integer-grid replay')
    births={}
    for t in range(B+1,2*B):
        for p,c in ((8*t-7,4),(8*t-3,-1)):
            if p<=8*B or not prime(p):continue
            check(M%p==0 and M%(p*p)!=0,'fresh prime conductor')
            check([n for n in range(1,nmax+1) if forces[n].denominator%p==0]==[t],'unique force birth')
            for n in range(B,2*B):
                expected=0 if n<t else c*pow(16,n-t,p)%p
                check(residue(p*u[n],p)==expected,'actual local phase')
            births.setdefault(t,(p,c))
    ts=sorted(births); L=block_lengths(B,ts); pmin=min((p for p,c in births.values()),default=8*B+1)
    if ts:
        # Each block contributes a log/order-limited exact frame.
        selected=[]
        for i,t in enumerate(ts):
            p,c=births[t]; end=ts[i+1] if i+1<len(ts) else 2*B
            seen=set()
            for n in range(t,end):
                a=residue(p*u[n],p)
                if a in seen:break
                seen.add(a);selected.append(n)
        # All frame pairs have a differing fresh-prime coordinate.
        for i,n in enumerate(selected):
            for m in selected[i+1:]:
                check(any(residue(p*(u[n]-u[m]),p)!=0 for p,c in births.values()),'Galois frame pair')
        for i,n in enumerate(range(B,2*B)):
            for m in range(n+1,2*B):
                crossing=[t for t in ts if n<t<=m]
                if crossing:
                    p,c=births[crossing[-1]]
                    check(residue(p*(u[m]-u[n]),p)!=0,'Galois cross-block pair')
    else:selected=[]
    # Exact full Galois trace via prime-power Ramanujan factors (not floating phases).
    trace=None
    if B<=64:
        primes=[p for p in range(2,16*B) if prime(p)]
        def trace_factor(d):
            val=Q(1)
            for p in primes:
                if d%p==0:
                    d//=p
                    if d%p==0:return Q(0)
                    val*=Q(-1,p-1)
                if d==1:return val
            assert d==1
            return val
        total=Q(B)
        for n in range(B,2*B):
            for m in range(n+1,2*B):total+=2*trace_factor((u[m]-u[n]).denominator)
        trace=total/B**2
        check(0<=trace<=Q(sum(x*x for x in L),B*B)+Q(1,pmin-1),'exact full Galois trace bound')
    shells.append(dict(B=B,births=len(ts),max_block=max(L),frame=len(selected),trace=str(trace) if trace is not None else None))

# Exact subgroup criterion for extra odd-modulus Collatz anchor; test all labels.
def coeff(w):
    A=1; C=0
    for a in w:C=3*C+A;A*=2**a
    return A,3**len(w),C

def walk(x,m):
    w=[]
    for _ in range(m):
        y=3*x+1;a=(y&-y).bit_length()-1;w.append(a);x=y>>a
    return tuple(w),x
anchors=[]
for m in range(1,5):
    for w in product((1,2,3),repeat=m):
        A,D,C=coeff(w)
        for q in (1,3,5,7,9,11,15,21,27):
            M=3*D*q; v=1; logs={}
            while v not in logs:logs[v]=len(logs);v=v*4%M
            check(v==1 and len(logs)%D==0,'rescue exponent subgroup')
            allowed=[]
            for r in range(q):
                target=(1+3*(C+D*r)*pow(A,-1,M))%M
                if target not in logs:continue
                ell=logs[target]
                if ell<m:ell+=((m-ell+len(logs)-1)//len(logs))*len(logs)
                y=(4**ell-1)//3;x=(A*y-C)//D
                check((A*y-C)%D==0 and x>0 and x%2==1 and x%q==r,'anchored rescue legality')
                check(walk(x,m+1)==(w+(2*ell,),1),'actual anchored rescue')
                allowed.append(r)
            check(len(allowed)==len(logs)//D,'exact allowed-anchor count')
            if q in (1,3,9,27):check(len(allowed)==q,'full ternary anchor coverage')
            if w==(1,2):anchors.append(dict(word=list(w),q=q,allowed=allowed,order=len(logs)))

# Flow conservation with adaptive routing and bounded residuals (exact rational).
for _ in range(100):
    mu=[Q(1,3)]*3; orig=mu[:]
    values=[[Q(rng.randrange(-10,11),7) for _ in range(3)] for _ in range(5)]
    debt=Q(0)
    for t in range(4):
        K=[]
        for _ in range(3):
            row=[rng.randrange(1,10) for _ in range(3)];K.append([Q(v,sum(row)) for v in row])
        r=[values[t][i]-sum(K[i][j]*values[t+1][j] for j in range(3)) for i in range(3)]
        debt+=sum(mu[i]*r[i] for i in range(3))
        mu=[sum(mu[i]*K[i][j] for i in range(3)) for j in range(3)]
    check(sum(orig[i]*values[0][i] for i in range(3))==debt+sum(mu[i]*values[-1][i] for i in range(3)),'rail telescoping')

# Bell contraction and energy-intertwiner test before normalizing amplitudes.
for d in range(2,8):
    for _ in range(30):
        A=[[rng.randrange(-4,5) for _ in range(d)] for _ in range(d)]
        x=[rng.randrange(-4,5) for _ in range(d)]
        # unnormalized EPR pair sum_i |i> |i>, Bell bra sum_j <j|<j|.
        out=[sum((x[j]*A[k][i] if j==i else 0) for j in range(d) for i in range(d)) for k in range(d)]
        check(out==[sum(A[k][i]*x[i] for i in range(d)) for k in range(d)],'Bell rail contraction')
        hin=list(range(d));hout=list(reversed(hin))
        left=[[hout[k]*A[k][i]-hin[i]*A[k][i] for i in range(d)] for k in range(d)]
        check(left==[[(hout[k]-hin[i])*A[k][i] for i in range(d)] for k in range(d)],'energy intertwiner defect')

print(json.dumps(dict(checks=sum(counts.values()),counts=dict(counts),shells=shells,anchors=anchors),indent=2,sort_keys=True))
