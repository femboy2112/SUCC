from collections import Counter
from fractions import Fraction
from itertools import product


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def first_hits(x, cutoff):
    for n in range(cutoff+1):
        if x==1:
            return n
        x=step(x)
    return None


def parent_layer(layer):
    return {x for y in layer for x in (2*y, (2*y-1)//3)
            if x>1 and step(x)==y}


N=15
layers=[{1}]
for n in range(N):
    layers.append(parent_layer(layers[-1]))
forward=[set() for _ in range(N+1)]
for x in range(1,2**N+1):
    t=first_hits(x,N)
    if t is not None:
        forward[t].add(x)
assert layers==forward
print('PASS literal forward vs inverse layer sets:',2**N,'addresses,',N+1,'layers')

# First-hit arithmetic and exact reverse-digit cylinder transport.
checks=0
for n,layer in enumerate(layers):
    for x in layer:
        y=x; b=[]; odd=[]
        for j in range(n):
            b.append(y%2)
            if y%2:
                odd.append(y)
            y=step(y)
        assert y==1 and len(set(odd))==len(odd)
        s=len(odd)
        correction=Fraction(2**n,3**s*x)
        prod=Fraction(1)
        for y in odd:
            prod*=Fraction(3*y+1,3*y)
        assert correction==prod
        if n:
            r=Fraction(sum(b[j]*2**j for j in range(n)),2**n)
            old=Fraction(sum(b[j]*2**(j-1) for j in range(1,n)),2**(n-1))
            assert r==old+Fraction(b[0],2**n)
        checks+=1
print('PASS exact logarithmic ledger and reverse cylinders:',checks,'seeds')

# Enumerate the finite partition product for the missing subset at a cutoff;
# use convolution with each individual geometric series, not in-place DP.
M=96
checks=0
for n in range(N+1):
    cert=set().union(*layers[:n+1])
    lane=list(range(3,M+1,12))
    missing=[x for x in lane if x not in cert]
    q=[1]+[0]*M
    for d in missing:
        q=[sum(q[j-k] for k in range(0,j+1,d)) for j in range(M+1)]
    if missing:
        assert all(c==0 for c in q[1:missing[0]]) and q[missing[0]]==1
    # logarithmic derivative recurrence with independent divisor-count sums
    a=[0]+[sum(d for d in missing if j%d==0) for j in range(1,M+1)]
    for j in range(1,M+1):
        assert j*q[j]==sum(a[k]*q[j-k] for k in range(1,j+1))
        checks+=1
print('PASS finite relative partition recurrence:',checks,'coefficients')
