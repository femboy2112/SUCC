"""Enclose the signed Chebyshev moment using the four original rational lanes."""
from fractions import Fraction as F
from math import lcm
import json


def forcing(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def main():
    orders={j**4:j for j in range(1,6)}
    max_order=max(orders)
    rows=2*max_order+10
    grid=lcm(*range(1,8*rows+1))
    state=0
    states=[state]
    for i in range(1,rows+1):
        f=forcing(i)
        assert grid%f.denominator==0
        state=16*state+f.numerator*(grid//f.denominator)
        if i<=max_order:
            states.append(state)
    # x=pi/16 lies between U_rows/16^rows and a positive geometric extension.
    den=16**rows
    low=F(state,grid*den)
    high=low+F(1,15*den)
    previous=[1]
    current=[-1,2]
    a,b=1,31
    out=[]
    for m in range(1,max_order+1):
        if m in orders:
            actual=F(sum(c*x for c,x in zip(current,states)),grid)
            ends=sorted(((-1)**m*orders[m]*(b*x-actual) for x in (low,high)))
            lo=(ends[0]*10**7).__floor__()
            hi=(ends[1]*10**7).__ceil__()
            assert lo>0 and hi-lo<=2
            out.append({"order":m,"scaled_signed_moment_times_1e7":[lo,hi]})
        upcoming=[0]*(len(current)+1)
        for j,c in enumerate(current):
            upcoming[j]-=2*c
            upcoming[j+1]+=4*c
        for j,c in enumerate(previous):
            upcoming[j]-=c
        previous,current=current,upcoming
        a,b=b,62*b-a
    print(json.dumps(out,indent=2))


if __name__=="__main__":
    main()
