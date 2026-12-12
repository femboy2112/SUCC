"""Independent integer replay: direct gap and base-64 decoding."""
from itertools import product
from math import comb

def A(n):
    h = 3*n+1
    return h//(h&-h)

def L(y):
    k = next(k for k in range(1,7) if pow(2,k,9)*y%9==1)
    return (2**k*y-1)//3

def S(m):
    q = m//3
    while q%128==71:
        q=(q-7)//64
    return 3*q

sideways=cores=0
for n in range(1,32768,2):
    y=A(n)
    m=n
    for j in range(3):
        if m%3==0: break
        m=4*m+1
    assert m%3==0 and A(m)==y
    assert S(m)==L(y) and A(S(m))==y
    sideways+=1;cores+=1
# Independently enumerate shallow root certificates via the original odd inverse rule.
current={1};all_live={1};leaves=set();counts=[]
for depth in range(5):
    child=set()
    for y in current:
        # Exactly the primitive leaf plus two additional radix-64 copies.
        m=L(y)
        for j in range(3):
            assert m%3==0 and m not in leaves
            leaves.add(m)
            x=m
            for _ in range(depth+1):x=A(x)
            assert x==1
            m=64*m+21
        if depth<4:
            for k in range(1,13):
                h=2**k*y-1
                if h%3:continue
                x=h//3
                if x%3==0 or x==1:continue
                assert x not in all_live and x not in child
                child.add(x)
    counts.append(len(current));all_live.update(child);current=child
assert len(leaves)==768 and len(all_live)==256
# Construct a terminating exact lift of every parity word up to length 6,
# at every ternary residue mod 3 and 9, with direct discrete-log search.
lifts=replays=0
for b in range(1,7):
    for w in product((0,1),repeat=b):
        s=sum(w);B=sum(e*2**j*3**sum(w[j+1:]) for j,e in enumerate(w));P=2**b;G=3**s
        for r in (1,2):
            M=3**(s+r);z=0;times={}
            for t in range(M):times[z]=t;z=(4*z+1)%M
            assert len(times)==M
            for a in range(3**r):
                h=((B+G*a)*pow(P,-1,M))%M
                t=times[h]
                t+=(max(0,(s+2-t+M-1)//M))*M
                Y=(4**t-1)//3
                X=(P*Y-B)//G
                assert X>0 and G*X==P*Y-B and X%3**r==a
                x=X
                for e in w:
                    assert x%2==e
                    x=(3*x+1)//2 if e else x//2
                    replays+=1
                assert x==Y and A(Y)==1
                lifts+=1
# Independently count depth <=3 among odd multiples of three under 65536.
hist=[0,0,0,0]
for m in range(3,65536,6):
    x=m
    for d in range(1,4):
        x=A(x)
        if x==1:
            hist[d]+=1;break
assert hist==[0,2,8,13]
# Integer bound for shallow word count at dyadic X=2^L, H=floor(L/4).
for b in range(4,513):
    H=b//4;T=b+2*H
    assert sum(comb(T,m) for m in range(1,H+1))*4**T <= 5**T*4**H
print(dict(sideways=sideways,cores=cores,grammar_depths=counts,leaves=len(leaves),mixed_lifts=lifts,shortened_replays=replays,shallow_counts=hist,count_bounds=509))
