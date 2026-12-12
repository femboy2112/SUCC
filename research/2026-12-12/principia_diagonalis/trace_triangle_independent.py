from collections import Counter
from fractions import Fraction
from itertools import product

B,G=65536,64
S=1<<(B+G)
N=(B+G)//4
lo=0
for j in range(1,N+1):
    scale=1<<(B+G-4*j)
    lo += sum((a*scale)//(8*j-k) for a,k in [(4,7),(-2,4),(-1,3),(-1,2)])
prefix=lo>>G
assert prefix==(lo+4*N+1)>>G
# Independent implementation of alternating-series upper and lower bounds.
def atan(q, factor):
    n=0; power=q; lower=upper=0
    while (den:=factor*(2*n+1)*power)<=S:
        scaled=(-1 if n%2 else 1)*S
        lower+=scaled//den; upper+=-((-scaled)//den)
        n+=1;power*=q*q
    if n%2: lower-=1
    else: upper+=1
    return lower,upper,n
l,h,n=atan(5,1);u,v,k=atan(239,4)
assert prefix==(l-v)>>G==(h-u)>>G
bits=f'{prefix:0{B}b}'
assert hex(prefix)[-32:]=='d9ce6f36322e5f0e999505ec4777d1d2'
# Use trailing run lengths, independently of the affine state recurrence.
last=None;run=0;states=[];seen=set()
for b in bits:
    states.append(None if len(seen)<2 else 0 if run%2==0 else 1 if last=='0' else 2)
    run=run+1 if b==last else 1;last=b;seen.add(b)
states.append(0 if run%2==0 else 1 if last=='0' else 2)
trans=((1,2),(0,2),(1,0))
assert all(trans[s][int(bits[j])]==states[j+1] for j,s in enumerate(states[:-1]) if s is not None)
def tv(counts,support,total):
    return Fraction(sum(abs(c*support-total) for c in counts.values())+(support-len(counts))*total,2*total*support)
rows=[];checks=0
for m,L in product((1,2,4,8),(4,8,12)):
    js=range(49152,65536-m+1);total=len(js)
    words=Counter(bits[j:j+m] for j in js)
    paths=Counter(tuple(states[j:j+m+1]) for j in js)
    longer=Counter(bits[j-L:j+m] for j in js)
    d=tv(words,2**m,total);p=tv(paths,3*2**m,total);D=tv(longer,2**(L+m),total)
    assert d<=p<=D+Fraction(2,2**L)
    rows.append((m,L,float(p),float(D+Fraction(2,2**L))));checks+=1
# Verify the exact sharp return word for depths not included in the JS search.
for r in range(1,101):
    for e in [0,1]:
        x=Fraction(-1,2)
        for b in [e]+[1]*(r-1)+[0]:
            x=(3*x+1)/2 if b else x/2
        assert x+Fraction(1,2)==Fraction(3**r,2**(r+2))
print({'certified_bits':B,'bbp_terms':N,'machin_terms':(n,k),'holdout_counts':dict(Counter(states[49152:65536])),'stronger_transfer_checks':checks,'sharp_return_checks':200,'rows':rows})
