from fractions import Fraction as Q
from itertools import product, combinations
from collections import Counter

def step(x):
    y=3*x+1; a=0
    while y%2==0: y//=2; a+=1
    return a,y

def walk(x,m):
    w=[]
    for _ in range(m): a,x=step(x);w.append(a)
    return tuple(w),x

words=[(1,2),(2,1),(2,2),(1,3)]
rows=[]
for w in words:
    k=sum(w)
    for t in (0,1):
        x=next(x for x in range(1,5*2**(k+1),2) if x%5==t and walk(x,2)[0]==w)
        y=walk(x,2)[1]; rows.append((k,y%3,t,x,y,w))
print('actual cube:',rows)
for cols in combinations(range(3),2):
    a=Counter(tuple(r[i] for i in cols) for r in rows if (r[0]+r[1]+r[2])%2==0)
    b=Counter(tuple(r[i] for i in cols) for r in rows if (r[0]+r[1]+r[2])%2==1)
    assert a==b and len(a)==4

# Independent arithmetic interval reconstruction: brute force legal pairs, not inverse syndrome algorithm.
count=0
for x in range(1,80,2):
    for m in range(1,5):
        w,y=walk(x,m); K=sum(w); A=2**(K+1); B=2*3**m
        for e in [-2,-1,0,1,2]:
            ex=e*(A//8); ey=e*(B//8)
            # one bank trusted; other may be arbitrarily corrupted. Enumerate candidate congruence via direct stepping.
            if abs(ex)<A//2:
                xx=x+ex; low=max(1,xx-A//2+1); hi=xx+A//2
                # brute force for bounded manageable aperture
                if A<=4096:
                    matches=[n for n in range(low|1,hi,2) if walk(n,m)[0]==w]
                    assert matches==[x];count+=1
            if abs(ey)<B//2:
                yy=y+ey; low=max(1,yy-B//2+1); hi=yy+B//2
                # exact inverse word by reverse steps
                matches=[]
                for n in range(low|1,hi,2):
                    q=n
                    for a in reversed(w):
                        z=2**a*q-1
                        if z%3 or z//3<1 or z//3%2==0:break
                        q=z//3
                    else: matches.append((q,n))
                assert matches==[(x,y)];count+=1
print('independent repair cases:',count)
# Verify finite rounds modulo b: internal wrap counts, then actual noncyclic shell.
for b in (2,3,4,16):
    triple=Counter()
    for a,c in product(range(b),repeat=2):
        t=(-a-c)%b
        for w in [(a,c,t),(c,t,a),(t,a,c)]: triple[w]+=1
    assert len(triple)==b*b and set(triple.values())=={3}
    for cols in combinations(range(3),2):
        p=Counter()
        for w,n in triple.items(): p[tuple(w[i] for i in cols)]+=n
        assert len(p)==b*b and set(p.values())=={3}
    print('cyclic control b=',b,'triples=',len(triple))
# exact 2d noncommuting repair energy eigenvalues via trace/determinant
H=[[Q(16,25),Q(-12,25)],[Q(-12,25),Q(34,25)]]
assert sum(H[i][i] for i in range(2))==2
assert H[0][0]*H[1][1]-H[0][1]*H[1][0]==Q(16,25)
assert (1-Q(3,5))*(1+Q(3,5))==Q(16,25)
print('projector block eigenvalues: 2/5,8/5')
