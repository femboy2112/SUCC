# (1) GA defect gap D_m on negative cycles; (2) positive rational anchors with T-states < 3 or in (1,2)
from fractions import Fraction as Fr
import math, itertools
def T(y):  # shortened T map on Z_(2) rationals (odd denominators)
    num,den=y.numerator,y.denominator
    return (3*y+1)/2 if num%2 else y/2, num%2
def first_fail(x,mmax=2000):
    y=Fr(x); r=Fr(1); s=0
    for m in range(mmax):
        D=r*r*(y-1)*(y-2)
        if D < Fr(2,9)*x*x: return m
        y,odd=T(y); r = r*Fr(2,3) if odd else r*2
    return None
print("defect-gap first failure m for -1,-5,-17:",[first_fail(x) for x in (-1,-5,-17)])
# positive anchors: word w (Syracuse gaps), x_w=C/(2^K-3^j)>0; T-orbit over one period
def anchor(w):
    C=0;K=0
    for a in w: C=3*C+(1<<K);K+=a
    return Fr(C,(1<<K)-3**len(w))
bad_lt3=[];bad_D=[]
for j in range(1,7):
  for K in range(math.ceil(j*math.log2(3)),j*math.ceil(math.log2(3))+8):
    for comp in itertools.combinations(range(1,K),j-1):
        w=[b-a for a,b in zip((0,)+comp,comp+(K,))]
        if (1<<K)<=3**j: continue
        x=anchor(w)
        if x.denominator==1: continue
        y=x; r=Fr(1); states=[]
        for m in range(K):
            states.append(y)
            D=r*r*(y-1)*(y-2)
            if D < Fr(2,9)*x*x and len(bad_D)<5 and min(states)>=0: bad_D.append((tuple(w),str(x),m,str(y),float(D)))
            y,odd=T(y); r = r*Fr(2,3) if odd else r*2
        assert y==x
        if min(states)<3 and len(bad_lt3)<5: bad_lt3.append((tuple(w),str(x),str(min(states))))
print("positive non-integral anchors with a T-state < 3:",bad_lt3)
print("positive non-integral anchors violating D_m>=(2/9)x^2 within one period:",bad_D)
