"""Exact gauge and higher-chronology receipts; no numerical proof of normality."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import pi
import cmath
import json

NATIVE=((0,3,F(2)),(0,4,F(1)),(0,5,F(1)))
# The 0→3→4→0 cycle and an inserted vertex 2 are legitimate pole gauges.
CYCLE=((0,3,F(7)),(3,4,F(7)),(0,4,F(-7)))
REFINED=((0,2,F(2)),(2,3,F(2)),(0,4,F(1)),(0,5,F(1)))+CYCLE


def boundary(edges):
    div=defaultdict(F)
    for a,b,v in edges:
        assert a<b
        div[a]+=v
        div[b]-=v
    return {k:v for k,v in sorted(div.items()) if v}


def source(edges,s):
    return sum((v*(F(1,s+a)-F(1,s+b)) for a,b,v in edges),F(0))


def field(edges,t):
    return sum((v for a,b,v in edges if a<=t<b),F(0))


def r(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def gauge_history(bits):
    """All of the raw state, not just the fractional projected carry."""
    u,v,g=F(0),F(0),F(0)
    rows=[]
    for n,bit in enumerate(bits,1):
        next_g=bit*F(1,(n+1)**2)
        kick=r(n)+next_g-16*g
        u=16*u+r(n)
        v=16*v+kick
        rows.append((n,u,v,next_g,kick))
        g=next_g
    return rows


def conditional_tail(bits,n,end):
    # Test exact finite endpoint transport; finite closure at end is g_end=0.
    return sum((F(1,16**(j-n))*bits[j-1] for j in range(n+1,end+1)),F(0))


def phase(x):
    # Reduce exactly before floating: high lags make the raw phase huge.
    return cmath.exp(2j*pi*float(x%1))


def chirp(n,ks,h=1):
    return h*sum((k*16**i*r(n-i) for i,k in ks),F(0))


def differences(f,n,offsets):
    return sum(((-1)**(len(offsets)-sum(bits))*f(n+sum(b*d for b,d in zip(bits,offsets)))
                for bits in product((0,1),repeat=len(offsets))),F(0))


def bank(B,K,epsilon=F(1,4)):
    # Avoid floating boundary decisions, for the exact rational epsilon.
    lo=2+epsilon
    out=[]
    i=1
    while 16**i<=B**K:
        if 16**(i*lo.denominator)>=B**lo.numerator:
            out.append(i)
        i+=1
    return out


def grid(B,j):
    # ceil(j log_16 B) exactly, via doubling for modest finite diagnostics.
    p,g=1,0
    target=B**j
    while p<target:
        g+=1
        p*=16
    return max(1,g)


def bank_product(n,indices,h=1):
    val=1.
    for i in indices:
        # cos absolute is 1-periodic, so exact residue reduction is safe.
        val*=abs(__import__("math").cos(pi*float((h*16**i*r(n-i))%1)))
    return val


def finite_conditional_pair(n,m,prefix,coins,theta):
    """Full enumeration of fresh choices; prefix is an exact rational state."""
    assert n<m and len(coins)==m-n
    # theta deterministic phase difference measured in turns
    values=[]
    for bits in product((0,1),repeat=sum(coins)):
        choices=iter(bits)
        u=prefix
        for j,is_coin in zip(range(n+1,m+1),coins):
            u=16*u+(next(choices) if is_coin else 1)*r(j)
        values.append(phase(u-prefix+theta))
    direct=sum(values)/len(values)
    fact=phase((16**(m-n)-1)*prefix+theta)
    for j,is_coin in zip(range(n+1,m+1),coins):
        a=phase(16**(m-j)*r(j))
        fact*=((1+a)/2 if is_coin else a)
    return direct,fact


def receipt():
    gs=gauge_history([int(n%3==0) for n in range(1,51)]+[0])
    assert all(v-u==g for n,u,v,g,c in gs) and gs[-1][3]==0
    # Show higher-order signed differences exactly on modest held-out windows.
    cases=[]
    for B,K in ((256,5),(1024,6)):
        lags=bank(B,K)
        ks=[(lags[-1],1),(lags[-2],-1),(lags[0],1)]
        vals=[]
        for depth in (0,1,2,3):
            delta=differences(lambda x:chirp(x,ks),B,[3,5,7][:depth])
            vals.append({"depth":depth,"sign":1 if delta>0 else -1,
                         "denominator_bits":delta.denominator.bit_length()})
        # These are finite stage-grid illustrations, not certified asymptotic stage thresholds.
        g=grid(B,2)
        counts=[sum(i%g==rho for i in lags) for rho in range(g)]
        cases.append({"B":B,"K":K,"grid":g,"lags":lags,"min_bank_marks":min(counts),
                      "differences":vals})
    a,b=finite_conditional_pair(11,16,F(31,47),[True,False,True,True,False],F(123,97))
    return {"scope":"integer/rational identities and floating diagnostics; asymptotic stage thresholds not instantiated",
            "pole_boundary":[[k,str(v)] for k,v in boundary(REFINED).items()],
            "gauge_ticks":len(gs),"closed_endpoint":gs[-1][1]==gs[-1][2],
            "higher_chirps":cases,"conditional_factor_error":round(abs(a-b),15)}


if __name__=="__main__":
    print(json.dumps(receipt(),sort_keys=True,indent=2))
