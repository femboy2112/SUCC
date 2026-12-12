from itertools import product
from collections import deque
from math import log2

def T(n): return (3*n+1)//2 if n&1 else n//2

def C(n,k=3):
    n=k*n+1
    while n%2==0:n//=2
    return n

def v3(n):
    r=0
    while n%3==0 and n:
        n//=3;r+=1
    return r

def reverse(y,w):
    for e in reversed(w):
        y=2*y-e
        if e:
            if y%3:return None
            y//=3
        if y<=0 or y%2!=e:return None
    return y

counts={'inverse':0,'aperture':0,'leaf':0}
for m in range(1,6):
    for w in product((0,1),repeat=m):
        s=sum(w)
        M=3**(s+2)
        # Deliberately use brute succession of the rail, not the modular inverse compiler.
        y=0
        found={}
        for t in range(1,M+1):
            y=4*y+1
            x=reverse(y,w)
            if x is not None:
                assert x%9 not in found
                z=x
                for e in w:
                    assert z%2==e
                    z=T(z)
                assert z==y
                for _ in range(2*t):z=T(z)
                assert z==1
                found[x%9]=x
                counts['inverse']+=1
        assert len(found)==9
# Independent graph BFS, rather than online union-find, for finite filtration.
for H in range(1,1024):
    odds=list(range(1,H+1,2));adj={x:[] for x in odds}
    exits=set()
    for x in odds:
        y=C(x)
        if y>H:exits.add(x)
        else:adj[x].append(y);adj[y].append(x)
    seen=set();comps=closed=0
    for x in odds:
        if x in seen:continue
        q=[x];seen.add(x);out=0
        while q:
            n=q.pop();out+=n in exits
            for y in adj[n]:
                if y not in seen:seen.add(y);q.append(y)
        assert out<=1
        comps+=1;closed+=out==0
    assert comps==len(exits)+closed
    assert exits=={x for x in odds if x%4==3 and 3*x+1>2*H}
    counts['aperture']+=1
for y in range(1,4096,2):
    if y%3==0:continue
    # Find all admissible unit children from the first six valuations.
    children=[((2**a*y-1)//3,a) for a in range(1,7) if (2**a*y-1)%3==0 and ((2**a*y-1)//3)%3!=0]
    assert len(children)==2 and 3*children[0][0]<16*y and 3*children[1][0]<64*y
    a=next(a for a in range(1,19) if (2**a*y-16)%27==0)
    v=(2**a*y-1)//3; z=(2*v-1)//3
    assert z%12==3 and C(C(z))==y and 9*z<2**19*y
    counts['leaf']+=1
print('PASS independent brute reverse / BFS / leaf search',counts,'total',sum(counts.values()))
