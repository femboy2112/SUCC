from math import isqrt, lcm
from collections import Counter
import json

# Independent local arithmetic replay. No large global denominator and no digits.
counts=Counter()
def check(x,k):
    if not x:raise AssertionError(k)
    counts[k]+=1

def vp2_term(c,d,p):
    # p^2 c/d reduced mod p; in these horizons v_p(d)<=2.
    if d%(p*p):return 0
    assert d%(p*p*p)
    return c*pow(d//(p*p),-1,p)%p

def local_force(n,p):
    return sum(vp2_term(c,d,p) for c,d in ((4,8*n-7),(-2,8*n-4),(-1,8*n-3),(-1,8*n-2)))%p
rows=[]
for B,ps in ((8192,(271,263)),(32768,(523,521,541)),(65536,(751,743))):
    states=[0]*len(ps);labels=set();births=[(p*p+7)//8 for p in ps]
    for n in range(1,2*B):
        for i,p in enumerate(ps):
            f=local_force(n,p)
            check(f==(4 if n==births[i] else 0),'independent square force')
            states[i]=(16*states[i]+f)%p
            check(states[i]==(0 if n<births[i] else 4*pow(16,n-births[i],p)%p),'independent local recurrence')
        if n>=B+B//4:
            tag=tuple(states);check(tag not in labels,'distinct actual source labels');labels.add(tag)
    check(len(labels)==3*B//4,'tail cardinality')
    # exact normalized character energy on the product additive group is 1/|J|.
    rows.append(dict(B=B,primes=list(ps),labels=len(labels),exact_trace_energy=f'1/{len(labels)}'))
print(json.dumps(dict(checks=sum(counts.values()),counts=dict(counts),rows=rows),indent=2,sort_keys=True))
