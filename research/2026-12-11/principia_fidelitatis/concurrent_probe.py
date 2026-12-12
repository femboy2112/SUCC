"""Concurrent TE/AN crosswalk: independent exact threshold and rescue-clock controls."""
from collections import Counter, defaultdict
from math import prod

counts = Counter()
for ms in ((3,5,7),(3,5,7,11),(5,7,11,13,17)):
    for W in range(2,41):
        dist = [sum(d%p!=0 for p in ms) for d in range(W)]
        full = min(dist[1:])
        for cut in range(1,W):
            assert min(dist[b-a] for a in range(cut) for b in range(cut,W))==full
            counts['threshold distance cuts']+=1


def words(m,w=(),K=0):
    if len(w)==m:
        yield w
        return
    a=1
    while 2**(K+a)<3**(len(w)+1):
        yield from words(m,w+(a,),K+a)
        a+=1


def odd_step(x):
    z=3*x+1
    a=(z&-z).bit_length()-1
    return z>>a,a


for m in range(1,10):
    B=3**m
    inverse={}
    z=0
    for ell in range(B):
        assert z not in inverse
        inverse[z]=ell
        z=(4*z+1)%B
    assert len(inverse)==B and z==0
    for q in range(1,m+1):
        coarse={}
        for y,ell in inverse.items():
            u,v=y%3**q,ell%3**q
            assert coarse.setdefault(u,v)==v
        assert len(set(coarse.values()))==3**q
        counts['rescue quotient isometries']+=1
    p=[defaultdict(int) for _ in range(m+1)]
    r=[defaultdict(int) for _ in range(m+1)]
    for w in words(m):
        K=sum(w);A=2**K
        C=sum(3**(m-1-j)*2**sum(w[:j]) for j in range(m))
        Y=C*pow(A,-1,B)%B
        ell=inverse[Y]
        L=ell+max(0,(m-ell+B-1)//B)*B
        y=(4**L-1)//3
        x,rem=divmod(A*y-C,B)
        assert rem==0 and x>0 and x%2==1
        for a in w:
            x,b=odd_step(x)
            assert a==b
        assert x==y and odd_step(y)==(1,2*L)
        wt=2**((B.bit_length()-1)-K)
        for q in range(m+1):
            p[q][Y%3**q]+=wt
            r[q][ell%3**q]+=wt
        counts['terminating deficient-word lifts']+=1
    for q in range(1,m+1):
        assert sorted(p[q].values())==sorted(r[q].values())
        a=3*sum(v*v for v in p[q].values())-sum(v*v for v in p[q-1].values())
        b=3*sum(v*v for v in r[q].values())-sum(v*v for v in r[q-1].values())
        assert a==b
        counts['rescue max-atom and primitive-power invariance']+=1
print(dict(sorted(counts.items())))
