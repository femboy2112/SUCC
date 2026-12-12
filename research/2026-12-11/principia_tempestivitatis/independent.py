from itertools import product
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import gcd

# Independently build a de Bruijn cycle by Euler traversal (not necklace recursion).
def debruijn(b,k):
    n=b**(k-1); nxt=[0]*n; stack=[(0,None)]; out=[]
    while stack:
        v,a=stack[-1]
        if nxt[v]<b:
            d=nxt[v];nxt[v]+=1;stack.append(((v*b+d)%n,d))
        else:
            _,d=stack.pop()
            if d is not None:out.append(d)
    return out[::-1]
cycles=0
for b,maxk in ((2,8),(3,5),(4,4),(16,3)):
    for k in range(1,maxk+1):
        d=debruijn(b,k);N=len(d);assert N==b**k
        for L in range(k+1):
            count=Counter(tuple(d[(i+j)%N] for j in range(L+1)) for i in range(N))
            f=Counter()
            for word,c in count.items():f[word[1:]]+=c
            E=b*sum((Q(c*c,N*f[word[1:]]) for word,c in count.items()),Q(0))-1
            assert E==(0 if L<k else b-1);cycles+=1
print('independent Euler-cycle energy levels:',cycles)

# Exact probability recurrence with absorbing first-hit event, on (n,K), not word enumeration.
stop=[]
for cap,depth,lam in product((6,8,10,12,14),(4,8,12),(2,3)):
    alive={0:Q(1)};mass=Q(0)
    for n in range(1,depth+1):
        nxt=defaultdict(Q)
        for K,p in alive.items():
            for a in range(1,cap-K+1):
                J=K+a;v=p*Q(1,2**a)
                if Q(5,3)**n*Q(3,4)**J>=lam:mass+=v
                else:nxt[J]+=v
        alive=nxt
    assert mass<=Q(1,lam) and (mass*2**cap).denominator==1
    stop.append((cap,depth,lam,int(mass*2**cap)))
print('first-hit recurrence rows:',stop)

# Source rescue: compute exponent by iterative ternary lifting, then literal integer walk.
def coeff(w):
    K=C=0
    for a in w:C=3*C+2**K;K+=a
    return 2**K,3**len(w),C

def walk(x,m):
    w=[]
    for _ in range(m):
        y=3*x+1;a=(y&-y).bit_length()-1;w.append(a);x=y>>a
    return tuple(w),x

def lift_exponent(target,m):
    e=0;period=1
    for k in range(1,m+1):
        mod=3**(k+1)
        choices=[e+j*period for j in range(3) if pow(4,e+j*period,mod)==target%mod]
        assert len(choices)==1;e=choices[0];period*=3
    return e
nwords=nseeds=0;maxbits=0;examples=[]
for m in range(1,7):
    for w in product(range(1,4),repeat=m):
        A,B,C=coeff(w);r=C*pow(A,-1,B)%B;target=1+3*r
        e=lift_exponent(target,m)
        # compare to direct search (a separate route on the finite residue group)
        assert e==next(j for j in range(B) if pow(4,j,3*B)==target)
        l=e+B*((m-e+B-1)//B)
        assert m<=l<m+B
        for j in (0,1):
            v=l+j*B;y=(4**v-1)//3;num=A*y-C
            assert num%B==0;x=num//B
            assert x>0 and x%2==1 and walk(x,m+1)==(w+(2*v,),1)
            maxbits=max(maxbits,x.bit_length());nseeds+=1
            if j==0 and w in ((1,1,1,1),(1,2),(3,1,2)):examples.append((w,l,x,y))
        nwords+=1
print('rescue words:',nwords,'actual positive rescue seeds:',nseeds,'max bits:',maxbits)
print('rescue examples:',examples)

# Confirm sharp modular threshold split with noncoprime anchors.
count=0
for D,q,N in product(range(1,17),range(1,21),range(2,17)):
    p=q//gcd(D,q)
    for r in range(1,N):
        lo={D*j%q for j in range(r)};hi={D*j%q for j in range(r,N)}
        assert bool(lo&hi)==(p<N);count+=1
print('noncoprime threshold cuts:',count)
