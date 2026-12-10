"""Exact finite echoes for the BBP innovation-width tent and rational-grid controls."""
import json
import sys
from fractions import Fraction as F
from math import gcd
from pathlib import Path


def near(t,q):
    r = t%q
    return min(r,q-r)


def echo(t,w,q):
    u,dist = near(w,q),near(t,q)
    return F(2*(q*max(0,u-dist)-u*u),q*q)


def bern(t,q):
    r=t%q
    return F(1,6)-F(r*(q-r),q*q)


def order(base,q):
    t=base%q
    for r in range(1,max(2,q+1)):
        if t==1%q:
            return r
        t=t*base%q
    raise ValueError("non-unit")


def jordan_pairs(d):
    return sum(gcd(gcd(a,b),d)==1 for a in range(d) for b in range(d))


def controls():
    for q in (17,32):
        for t in range(q):
            for w in range(q):
                assert echo(t,w,q)==2*bern(t,q)-bern(t+w,q)-bern(t-w,q)
    rows=[]
    for q in (1,9,15,37,43,73,77):
        period=order(16,q)
        corrs=[]
        for lag in range(period):
            a=16*(16**lag-1)
            # The two cross terms integrate to zero under independent Haar I.
            direct=2*sum(bern(a*x,q) for x in range(q))/q
            assert direct==F(gcd(a,q)**2,3*q*q)
            corrs.append(direct)
        alpha=sum(corrs)/period
        divisor=F(1,3*q*q)*sum(F(jordan_pairs(d),order(16,d))
                                for d in range(1,q+1) if q%d==0)
        assert alpha==divisor
        rows.append({"q":q,"period":period,"time_atom":str(alpha),
                     "first_lag":str(corrs[1%period])})
    return rows


def interval(value,width):
    lo,hi=10**6*(value-width),10**6*(value+width)
    return [lo.numerator//lo.denominator,-(-hi.numerator//hi.denominator)]


def main():
    date=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
    sys.path.insert(0,str(date/'opposed_green_reflection'))
    from diagonal_drift import convergents
    shells=(33,83,197)
    ps=convergents(2*max(shells)+1)
    grid=2**48
    tape=[]
    for n in range(2*max(shells)):
        i=16**(n+1)*(ps[n+1]-ps[n])
        x=15*(16**n)*ps[n]+i
        tape.append((int(grid*((16*x)%1)),int(grid*((10*i)%1))))
    lags=(0,1,2,3,5,8,13)
    rows=[]
    for b in shells:
        costs=[]
        for lag in lags:
            value=sum(echo(tape[n+lag][0]-tape[n][0],tape[n][1],grid)
                      for n in range(b,2*b-lag))/b
            costs.append(interval(value,F(6,grid)))
        rows.append({"B":b,"moving_tent_micro":costs})
    print(json.dumps({"algebra_grid_checks":17**2+32**2,"rational_time_spectra":controls(),
                      "lags":lags,"bbp":rows,"binary_enclosure_bits":48},indent=2))


if __name__=='__main__':
    main()
