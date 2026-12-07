from fractions import Fraction as F
from collections import Counter
from math import gcd
checks=0
for b in [2,4,16]:
    q=b**3
    out=[]
    for j in range(q):
        x=F(j,q); a=j//(q//b)
        y=x if a==0 else b*x-int(b*x)
        out.append(y)
        recovered=y if a==0 else (a+y)/b
        assert recovered==x
        checks+=1
    count=sum(y<F(1,b) for y in out)
    assert F(count,q)==F(2*b-1,b*b)
    print('adaptive',b,'grid',q,'selected first-bin probability',F(count,q),'vs Haar',F(1,b))
for q in [17,19,31]:
    b=16**4
    pairs=Counter(((s+u)%q,(b*s+u)%q) for s in range(q) for u in range(q))
    assert len(pairs)==q*q//gcd(b-1,q)
    assert set(pairs.values())=={gcd(b-1,q)}
    for s in range(q):
        for u in range(q):
            a=(s+u)%q; c=(b*s+u)%q; d=(b*b*s+u)%q
            assert (d-(b+1)*c+b*a)%q==0
            assert (a-u)%q==s
            checks+=2
    print('pair',q,len(pairs),'structural relation exact')
print('exact independent finite checks',checks)
