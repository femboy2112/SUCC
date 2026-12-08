"""Exact scalar BBP moment bounds and finite precision/height diagnostics."""
from fractions import Fraction as F
from math import comb
import json


def source(k):
    return F(4,8*k+1)-F(2,8*k+4)-F(1,8*k+5)-F(1,8*k+6)


def v2(q):
    def val(n):
        return (abs(n)&-abs(n)).bit_length()-1
    return val(q.numerator)-val(q.denominator)


def evaluate(p,x):
    return sum(c*x**j for j,c in enumerate(p))


def gauss(mom,k):
    # Monic orthogonal polynomial from its positive-definite k by k Hankel system.
    if k==0:
        return F(0)
    a=[[mom[i+j] for j in range(k)]+[-mom[i+k]] for i in range(k)]
    for i in range(k):
        pivot=a[i][i]
        assert pivot>0
        a[i]=[t/pivot for t in a[i]]
        for j in range(i+1,k):
            factor=a[j][i]
            a[j]=[v-factor*w for v,w in zip(a[j],a[i])]
    p=[F(0)]*k+[F(1)]
    for i in reversed(range(k)):
        p[i]=a[i][-1]-sum(a[i][j]*p[j] for j in range(i+1,k))
    assert all(sum(p[j]*mom[i+j] for j in range(k+1))==0 for i in range(k))
    den=evaluate(p,16)
    # (p(16)-p(u))/(16-u) integrated from the known moments.
    return sum(p[j]*sum(16**(j-1-i)*mom[i] for i in range(j))
               for j in range(1,k+1))/den


def bounds(mom,k):
    lo=gauss(mom,k)
    weighted=[mom[j+1]-mom[j+2] for j in range(2*k-2)]
    hi=(mom[0]-mom[1])/16+mom[1]/15-gauss(weighted,k-1)/240
    return lo,hi


def main():
    moments=[source(i) for i in range(80)]
    coarse=sum(m/16**(i+1) for i,m in enumerate(moments))
    remainder=moments[-1]/(15*16**len(moments))
    rows=[]
    for k in range(1,15):
        lo,hi=bounds(moments[:2*k],k)
        assert lo<coarse<coarse+remainder<hi
        assert k==1 or prev_lo<lo<hi<prev_hi
        prev_lo,prev_hi=lo,hi
        rows.append(dict(order=k,taps=2*k,lo_v2=v2(lo),hi_v2=v2(hi),
                         lo_den_bits=lo.denominator.bit_length(),
                         hi_den_bits=hi.denominator.bit_length(),
                         width_floor_binary_bits=(1/(hi-lo)).__floor__().bit_length()-1))
    atoms=[F(1,5),F(3,7),F(4,5)]
    masses=[F(1,3),F(1,2),F(1,6)]
    raw=[sum(w*u**i for w,u in zip(masses,atoms)) for i in range(6)]
    exact=sum(w/(16-u) for w,u in zip(masses,atoms))
    assert gauss(raw,3)==exact
    # Four atoms including both endpoints are integrated by the order-three
    # upper certificate. Positive interior nodes give strict lower error.
    nodes=[F(0),F(1,4),F(2,3),F(1)]
    weights=[F(1,10),F(1,5),F(1,2),F(1,5)]
    raw=[sum(w*u**i for w,u in zip(weights,nodes)) for i in range(6)]
    exact=sum(w/(16-u) for w,u in zip(weights,nodes))
    lower,upper=bounds(raw,3)
    assert lower<exact==upper
    print(json.dumps(dict(exact_atomic_endpoint_controls=2,source_approximants=rows),indent=2))


if __name__=="__main__":
    main()
