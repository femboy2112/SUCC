"""Exact interval-capacity probe; includes the lower offset bound."""
from fractions import Fraction
from math import gcd
import json
from pathlib import Path

checks=0

def shortcut(x):
    assert x.denominator%2
    return (3*x+1)/2 if x.numerator%2 else x/2

def primitive_cycle_seed(m,n,k):
    x=m;weight=0;steps=0
    for i in range(n):
        b=x&1;weight+=b;x=(3*x+1)//2 if b else x//2;steps+=1
        if x<m:return False,steps,'below_minimum'
        if x==m:return (i+1==n and weight==k),steps,('return' if i+1==n and weight==k else 'shorter_or_wrong_weight')
    return False,steps,'no_return'

def packing_ok(n,k,m):
    lhs=1;rhs=2**n;a=m;i=0
    while i<k:
        if a%2 and a%3:
            lhs*=3*a+1;rhs*=a;i+=1
        a+=1
    return lhs>=rhs

def scalar_ok(n,k,m):
    return (3*m+1)**k>=2**n*m**k

def exact_bound(n,k,fn):
    global checks
    if not fn(n,k,1):checks+=1;return 0
    a=1;b=2
    while fn(n,k,b):a=b;b*=2;checks+=1
    while a+1<b:
        c=(a+b)//2
        if fn(n,k,c):a=c
        else:b=c
        checks+=1
    assert fn(n,k,a) and not fn(n,k,a+1)
    checks+=2
    return a

nodes=[]
for n,k in [(5,3),(8,5),(16,10),(27,17),(46,29),(65,41),(485,306)]:
    assert 2**n>3**k
    a=exact_bound(n,k,scalar_ok);b=exact_bound(n,k,packing_ok)
    D=2**n-3**k;L=(3**k-2**k+D-1)//D
    assert (L-1)*D < 3**k-2**k <= L*D
    checks+=1
    cand=[m for m in range(max(7,L),b+1) if m%12 in (7,11)]
    results=[];count_steps=0;cycles=[]
    causes={}
    for m in cand:
        yes,steps,cause=primitive_cycle_seed(m,n,k)
        count_steps+=steps;causes[cause]=causes.get(cause,0)+1
        checks+=steps
        if yes:cycles.append(m)
        if n==8:results.append(dict(seed=m,steps=steps,reason=cause))
    nodes.append(dict(n=n,k=k,lower_min=L,scalar_max=a,packing_max=b,candidates=len(cand),updates=count_steps,cycles=cycles,rejection_counts=causes,details=results))
# Hostile: rotation orbit longer than the nonzero unit-residue class set can
# have forced collisions without hitting residue zero.
cycle=[Fraction(z,5) for z in (19,31,49,76,38)]
for a,b in zip(cycle,cycle[1:]+cycle[:1]):
    assert shortcut(a)==b;checks+=1
assert len(cycle)==5 and len({x.numerator%5 for x in cycle})==3
assert all(x.denominator==5 for x in cycle);checks+=2
# Exact offset rotation for that whole rational cycle.
words=['11100','11001','10011','00111','01110']
def c(w):
    a=0
    for j,z in enumerate(w):a=3*a+2**j if z=='1' else a
    return a
for w,x in zip(words,cycle):
    assert Fraction(c(w),5)==x
    wr=w[1:]+w[:1];b=int(w[0]);assert 2*c(wr)==3**b*c(w)+b*5
    checks+=2
out=dict(exact_check_invocations=checks,nodes=nodes,rational_hostile_cycle=[str(x) for x in cycle],hostile_unit_residues=[x.numerator%5 for x in cycle])
print(json.dumps(out,indent=2))
