from collections import defaultdict, Counter
from fractions import Fraction as F
from math import log, lcm, isqrt
import json

counts = Counter()
def ck(x, name):
    assert x, name
    counts[name] += 1

D = 1080
N = D+8
S = 16**N
guard = 16**8
lo = hi = 0
p = S//16
for n in range(1,N+1):
    a = 8*n-7
    for c,j in ((6,3),(4,4),(5,5)):
        den = a*(a+j)
        lo += c*p//den
        hi += (c*p+den-1)//den
    p //= 16
prefix = lo//guard
ck(prefix == (hi+1)//guard, 'BBP_interval')
def atan(q):
    p,j,L,H = q,0,0,0
    while p*(2*j+1)<=S:
        den=p*(2*j+1); a=S//den; c=(S+den-1)//den
        if j%2==0: L+=a; H+=c
        else: L-=c; H-=a
        p*=q*q; j+=1
    return L-1,H+1
a,c=atan(5),atan(239)
ck((4*a[0]-c[1])//(4*guard)==prefix==(4*a[1]-c[0])//(4*guard),'Machin_interval')
tape=[int(c,16) for c in format(prefix,'x').zfill(D)]
ck(tape[:12]==[int(c,16) for c in '3243f6a8885a'],'prefix_sanity')

def group(t,start,B,L,b):
    v=[tuple(t[start+n+1:start+n+L+1]) for n in range(B)]
    j=t[start:start+B]; g=defaultdict(lambda:[[] for _ in range(b)])
    for n,(a,c) in enumerate(zip(j,v)): g[c][a].append(n)
    return g,j,v

def greedy(A,B,H):
    i=j=0; p=[]
    while i<len(A) and j<len(B):
        a,b=A[i],B[j]
        if a<b-H: i+=1
        elif b<a-H: j+=1
        else: p.append((a,b)); i+=1; j+=1
    return p

def opt(data,H,b,verify=False):
    g,j,v=data; B=len(j); pairs=[]; ds=0
    for a in g.values():
        for i in range(b):
            A,C=a[i],a[(i+1)%b]; pairs+=greedy(A,C,H)
            s=0; mn=mx=0
            for _,d in sorted([(n,1) for n in A]+[(n,-1) for n in C]):
                s+=d; mn=min(mn,s); mx=max(mx,s)
            ds+=mx-mn
    if verify:
        ck(len({n for n,m in pairs})==len({m for n,m in pairs})==len(pairs),'distinct_matching')
        lag=defaultdict(list)
        for n,m in pairs:
            ck(v[n]==v[m] and j[m]==(j[n]+1)%b and abs(m-n)<=H,'matching_edge')
            lag[m-n].append(n)
        for A in lag.values():
            A.sort()
            ck(all(y-x>=len(v[0])+1 for x,y in zip(A,A[1:])),'lag_spacing')
        ck(B-len(pairs)<=(1+(B-1)//(2*H+1))*ds,'interval_Hall_bound')
    return pairs

def cycles(data,b):
    g,j,v=data; B=len(j); U=list(range(B)); good=set()
    for a in g.values():
        for i in range(min(map(len,a))):
            for k in range(b): U[a[k][i]]=a[(k+1)%b][i]; good.add(a[k][i])
    ck(len(set(U))==B,'unitary_permutation')
    for n in range(B):
        x=n
        for _ in range(b): x=U[x]
        ck(x==n,'finite_order')
        ck((j[U[n]]-j[n])%b==(1 if n in good else 0) and v[n]==v[U[n]],'digit_Weyl_echo')
    return len(good)

def hall(data,H,b):
    _,j,v=data; B=len(j)
    adj=[sum(1<<m for m in range(B) if abs(m-n)<=H and v[n]==v[m] and j[m]==(j[n]+1)%b) for n in range(B)]
    d=0
    for mask in range(1<<B):
        near=0
        for n in range(B):
            if mask>>n&1: near|=adj[n]
        d=max(d,mask.bit_count()-near.bit_count())
    ck(sum(x.bit_count() for x in adj)<=B*(B-d),'uniform_fractional_Hall')
    return B-d

def h2(x): return -x*log(x)-(1-x)*log(1-x) if 0<x<1 else 0

def entropy(data):
    g,j,_=data; B=len(j); H=0
    for a in g.values():
        N=sum(map(len,a))
        H-=sum(len(x)/B*log(len(x)/N) for x in a if x)
    return H

def cut(t,start,data,H,R,P,b):
    _,j,v=data; B=len(j); L=len(v[0]); cross,off=min((sum((n-o)//R!=(m-o)//R for n,m in P),o) for o in range(R))
    ck(cross*R<=len(P)*H,'cut_average')
    n=0; h=0; eps=0; inside=0
    while n<B:
        m=min(B,((n-off)//R+1)*R+off); k=m-n
        g=group(t,start+n,k,L,b)
        h+=k/B*entropy(g); eps+=min(k,L)/B; inside+=len(opt(g,k,b)); n=m
    ck(inside>=len(P)-cross,'retained_internal')
    d=min(1-1/b,(b*b//4)/b*(1-len(P)/B+H/R))
    ck(h+1e-10>=log(b)-d*log(b)-h2(d),'entropy_lower_numeric')
    ck(h<=log(R)/(L+1)+eps*log(b)+h2(eps)+1e-10,'entropy_upper_numeric')

for mask in range(64):
    t=[(mask>>i)&1 for i in range(6)]*2
    for L in range(4):
        g=group(t,0,6,L,2); C=cycles(g,2); M=len(opt(g,5,2))
        ck(C==M,'binary_cycle_sandwich')
        for H in (1,2,5):
            P=opt(g,H,2,True); ck(len(P)==hall(g,H,2),'greedy_Hall_exact'); cut(t,0,g,H,3,P,2)
rows=[]
for B in (32,64,128,256,512):
    for L in (0,1,2,3,4,6):
        g=group(tape,B,B,L,16); M=len(opt(g,B-1,16,True)); C=cycles(g,16)
        ck(B-M<=B-C<=15*(B-M),'cycle_sandwich')
        local={}
        for H in sorted(set(x for x in (1,4,16,64,128,B-1) if x<B)):
            P=opt(g,H,16,True); ck(len(P)<=M,'local_subset'); local[H]=len(P)
            if H<B/2 and H<=16: cut(tape,B,g,H,2*H,P,16)
        R=B//4; w=[tuple(tape[B+i:B+i+L+1]) for i in range(B)]
        num=16**(L+1)*sum(sum(c*c for c in Counter(w[s:s+R]).values()) for s in range(B-R+1))-R*R*(B-R+1)
        den=R*R*(B-R+1); miss=B-len(opt(g,R-1,16))-2*R
        ck(num>=0 and (miss<=0 or miss*miss*den<=B*B*num),'collision_bound')
        rows.append(dict(B=B,L=L,M=M,C=C,local=local,chi=float(F(num,den)),R=R))

def db(b,k):
    a=[0]*(b*k+1); out=[]
    def rec(t,p):
        if t>k:
            if k%p==0: out.extend(a[1:p+1])
        else:
            a[t]=a[t-p]; rec(t+1,p)
            for j in range(a[t-p]+1,b): a[t]=j; rec(t+1,t)
    rec(1,1); return out
sharp=[]
for b,k in ((2,4),(2,8),(3,4),(4,3),(16,2),(16,3)):
    t=db(b,k); B=len(t); g=group(t*2,0,B,k-1,b)
    ck(B==b**k and cycles(g,b)==B and len(opt(g,B-1,b))==B,'debruijn_full')
    ck(len(opt(group(t*2,0,B,k,b),B-1,b))==0,'debruijn_deep')
    lo,hi=0,B-1
    while lo<hi:
        m=(lo+hi)//2
        if len(opt(g,m,b))==B: hi=m
        else: lo=m+1
    sharp.append(dict(b=b,k=k,B=B,min_full_lag=lo))

def force(n): return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)
for n in range(32,48):
    fs=[F(0)]; Q=1
    for t in range(1,7):
        r=force(n+t); ck(r.denominator%2==1,'odd_denominator'); Q=lcm(Q,r.denominator); fs.append(16*fs[-1]+r)
        for s in range(1,t):
            A=(16**t-1)*fs[s]-(16**s-1)*fs[t]; ck(Q%A.denominator==0,'short_span_denominator')
            for j in (1,2,15):
                r=(A-F(j,16))%1; ck(min(r,1-r)>=F(1,16*Q),'colored_separator')
print(json.dumps(dict(scope='standalone Python; exact integer/rational except explicitly numeric entropy checks; no selected asymptotic claim',certified_hex_digits=D,BBP_terms=N,counts=dict(counts),rows=rows,sharp=sharp),indent=2))
