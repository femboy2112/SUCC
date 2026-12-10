"""Exact adjoint, binary and first-clock checks for the native lane Jacobi filters."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, lcm
import json

LANES=((1,4),(4,-2),(5,-1),(6,-1))


def valuation(x):
    n,d=x.numerator,x.denominator
    return (n & -n).bit_length()-(d & -d).bit_length() if n else None


def polysum(polynomial,x):
    total=0
    for coefficient in reversed(polynomial):
        total=total*x+coefficient
    return total


@lru_cache(None)
def jacobi(j,m):
    a=F(j,8)
    coeff=[F(1)]
    for k in range(m):
        coeff.append(-coeff[-1]*(m-k)*(m+a+k)/((k+1)*(a+k)))
    norm=polysum(coeff,16)
    assert valuation(norm)==0
    return [x/norm for x in coeff]


@lru_cache(None)
def lane_history(j,n):
    u=[F(0)]
    for i in range(n):
        u.append(16*u[-1]+F(1,8*i+j))
    return u


@lru_cache(None)
def estimate(m):
    answer=0
    for j,w in LANES:
        p=jacobi(j,m)
        ray=sum(c*u for c,u in zip(p,lane_history(j,m)))
        assert valuation(ray)==-valuation(F(j))
        answer+=w*ray
    assert valuation(answer)==4*m-2*m.bit_count()-1
    return answer


def cheb_at_16(m):
    old,current=1,31
    for _ in range(1,m):
        old,current=current,62*current-old
    return current if m else old


def moment(j,p):
    return sum(c*F(1,8*i+j) for i,c in enumerate(p))


def source_bracket(ticks):
    lo=sum(F(w,16**(k+1)*(8*k+j)) for k in range(ticks) for j,w in LANES)
    return lo,lo+F(4,15*16**ticks)


def certificates():
    tests=0
    for m in range(1,14):
        for j,w in LANES:
            p=jacobi(j,m)
            assert polysum(p,16)==1
            for t in range(m):
                assert moment(j,[0]*t+p)==0
                tests+=1
            # The squared/linear residual identity is witnessed by an exact
            # polynomial quotient and zero derivative-free source moment.
            square=[F(0)]*(2*m+1)
            for i,c in enumerate(p):
                for k,d in enumerate(p):
                    square[i+k]+=c*d
            diff=[(p[k] if k<len(p) else 0)-x for k,x in enumerate(square)]
            quot=[F(0)]*(len(diff)-1)
            for k in range(len(quot)-1,-1,-1):
                quot[k]=-diff[k+1]+(16*quot[k+1] if k+1<len(quot) else 0)
            assert 16*quot[0]==diff[0] and moment(j,quot)==0
    delayed=0
    for m in range(1,13):
        for j,_ in LANES:
            a=F(j,8)
            t=valuation(F(a.denominator))
            normed=jacobi(j,m)
            for h in (0,1,2,5,11):
                z=a-h-1
                value=sum(c/(8*(z+i)) for i,c in enumerate(normed))
                order=2*t*m+2*valuation(F(factorial(m)))-valuation(F(j))
                assert valuation(value)==order+valuation(F(comb(h+m,m)))
                delayed+=1
    lower,upper=source_bracket(600)
    for m in range(1,33):
        a=cheb_at_16(m)
        en=estimate(m)
        assert 0 < F(15,131072*m**4*a*a) <= lower-en <= upper-en <= F(4,15*a*a)
    rows=[]
    for n in (64,97,160,257):
        H=lcm(3,*range(1,2*n,2))
        m=1
        while 4*16**n*H>=15*cheb_at_16(m)**2:
            m+=1
        # Check every earlier degree, using a common independent enclosure.
        first=None
        for k in range(1,m+1):
            lo,hi=(lower-estimate(k))*16**n*H,(upper-estimate(k))*16**n*H
            assert lo>0 and (hi<1 or lo>1)
            if hi<1 and first is None:
                first=k
        assert first is not None
        val=valuation(estimate(first))
        rows.append(dict(target=n,first_measured_subcell_order=first,
                         sufficient_uniform_order=m,extra_binary_bits=val,
                         target_grid_bits=H.bit_length()))
    return dict(orthogonality_moments=tests,zero_quotient_moments=52,
                delayed_pole_binary_valuations=delayed,
                signed_error_brackets=32,clock_costs=rows)


if __name__=='__main__':
    print(json.dumps(certificates(),indent=2))
