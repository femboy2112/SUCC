from collections import Counter
from fractions import Fraction as Q
from random import Random
from itertools import product

# Different implementation: polynomial registers represented by coefficient triples,
# interpreter uses a separate scalar branch loop, all computations integers.
def step(code, st):
    l, x, y = st
    op, i, a, b = code[l]
    if op == 'halt': return st
    r = [x, y]
    if op == 'inc':
        r[i] += 1
        return (a, *r)
    if not r[i]: return (a, *r)
    r[i] -= 1
    return (b, *r)

def poly(code, law):
    sectors = [Counter() for _ in code]
    for (l,x,y),v in law.items(): sectors[l][x,y] += v
    result = Counter()
    for l,(op,i,a,b) in enumerate(code):
        f=sectors[l]
        if op == 'halt':
            result.update({(l,*r):v for r,v in f.items()})
        elif op == 'inc':
            result.update({(a,r[0]+(i==0),r[1]+(i==1)):v for r,v in f.items()})
        else:
            result.update({(a,*r):v for r,v in f.items() if r[i]==0})
            result.update({(b,r[0]-(i==0),r[1]-(i==1)):v for r,v in f.items() if r[i]>0})
    return result
rng=Random(1729)
checks=0; counts=Counter()
for _ in range(100):
    code=[(rng.choice(['inc','dec']),rng.randrange(2),rng.randrange(6),rng.randrange(6)) for _ in range(5)]+[('halt',0,0,0)]
    law=Counter()
    for k in range(20): law[rng.randrange(6),rng.randrange(8),rng.randrange(8)]+=k+1
    for _ in range(20):
        target=Counter()
        for s,v in law.items():
            ns=step(code,s);target[ns]+=v;counts[code[s[0]][0]]+=1
        out=poly(code,law)
        assert target==out and sum(out.values())==sum(law.values());checks+=1
        law=out
print('independent program steps:',checks,'branch evaluations:',dict(sorted(counts.items())))
# Exact two-projection principal-angle calculation with rational Pythagorean coordinates.
angles=0
for u,v in product(range(2,31),range(1,30)):
    if v>=u: continue
    c=Q(u*u-v*v,u*u+v*v);s=Q(2*u*v,u*u+v*v);gamma=s/(1-c)
    H=((1-c*c,-c*s),(-c*s,2-s*s))
    assert c*c+s*s==1 and 1/(1-c)==(1+gamma*gamma)/2
    assert H[0][0]+H[1][1]==2 and H[0][0]*H[1][1]-H[1][0]*H[0][1]==1-c*c
    angles+=1
print('independent guard blocks:',angles)
# Nonuniform convergence countermodel: descent n->n-1, hitting GF q^n.
q=Q(9,10)
for n in range(1,80): assert 1-q**n==(1-q)*sum(q**k for k in range(n))
print('killed resolvent identity cases: 79')
# Literal Collatz time-of-first-hit: parity shortcut, no state cutoff.
def T(n): return n//2 if n%2==0 else (3*n+1)//2
hist=Counter()
for x in range(2,1001):
    n=x
    for k in range(1,201):
        n=T(n)
        if n==1:hist[k]+=1;break
print('collatz first-hit total:',sum(hist.values()),'max:',max(hist),'first ten:',sorted(hist.items())[:10])
