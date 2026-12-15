"""Exact domain and mutation controls for central-node universal descent."""
from collections import Counter
from fractions import Fraction
from math import log
import json

C=Counter()
examples={}
for seed in range(1,4097):
    x=seed;k=q=0;earlier_descent=False
    m=seed if seed%2 else seed+1
    for n in range(1,65):
        z=x
        if z%2:
            k+=1;q+=z>1;x=(3*z+1)//2
        else:
            x=z//2
        assert x*2**n<=seed*4**k
        C['universal_ratio']+=1
        assert x*2**n*6**q<=seed*4**k*5**q
        C['quantitative_discount']+=1
        if n>2*k:
            assert x<seed;C['lower_half_descent']+=1
        if n==2*k:
            assert (x>=seed)==(seed in (1,2))
            C['central_exact_exceptions']+=1
            if seed>2:
                assert 6*x<=5*seed;C['central_five_sixths']+=1
        if seed>2 and 10**k<=3**k*2**n:
            assert x<seed;C['wider_cone']+=1
        if not earlier_descent:
            assert x*2**n*m**k<=seed*(3*m+1)**k
            C['seed_sensitive_barrier']+=1
        earlier_descent |= x<seed
# Rational central hostile model, preserving exact parity by odd numerator.
x=Fraction(5,7);record=[x];bits=[]
for i in range(4):
    b=x.numerator%2;bits.append(b)
    x=(3*x+1)/2 if b else x/2
    record.append(x)
assert bits==[1,1,0,0] and x==record[0]
assert record[1]/record[0]>2
C['rational_control']+=3
# Source mutations and sharp bound.
assert (5*3+1)//2//2==4>3
assert (3*3+3)//2//2==3
assert ((6//2)*3+1)//2==5
C['source_and_sharpness_controls']+=3
# Marked 31 trajectory: check surplus never reaches zero after starting.
x=31;k=0;minsurplus=None;hit1=None
for n in range(1,201):
    if x%2:k+=1;x=(3*x+1)//2
    else:x//=2
    d=2*k-n
    minsurplus=d if minsurplus is None else min(minsurplus,d)
    if x==1 and hit1 is None:hit1=(n,k,d)
assert minsurplus>0 and hit1==(67,39,11)
C['31_no_central_prefix']+=2
print(json.dumps({'checks':dict(C),'total':sum(C.values()),
 'beta':log(2)/log(Fraction(10,3)),
 'rational_control':[str(y) for y in record],
 '31_first_one':hit1,'31_min_parity_surplus_through_200':minsurplus},indent=2,sort_keys=True))
