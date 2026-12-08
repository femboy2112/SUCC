"""Reconstruct the chronological state before checking against future readings."""
from fractions import Fraction as F
import json
from math import comb


def poly(j,m):
    alpha=F(j,8)
    ratio=F(1)
    coeff=[]
    for k in range(m+1):
        coeff.append((-1)**k*comb(m,k)*ratio)
        ratio *= (m+alpha+k)/(alpha+k)
    return [a/coeff[-1] for a in coeff]


def lane(j,m):
    p=poly(j,m)
    read=[F(1,8*i+j) for i in range(m)]
    power=[F(1)]+[F(0)]*(m-1)
    output=[F(0)]
    for n in range(2*m+1):
        output.append(16*output[-1]+sum(a*b for a,b in zip(power,read)))
        top=power[-1]
        power=[a-top*b for a,b in zip([0]+power[:-1],p)]
    # Only the independent oracle below uses the subsequent lane readings.
    actual=[F(0)]
    for n in range(2*m+1):
        actual.append(16*actual[-1]+F(1,8*n+j))
    assert actual[:-1]==output[:-1]
    defect=sum(a*b*F(1,8*(r+s)+j)
               for r,a in enumerate(p) for s,b in enumerate(p))
    assert actual[-1]-output[-1]==defect and defect>0
    return output,actual,defect


def main():
    rows=[]
    for m in (1,2,4,8,16,24):
        tapes=[lane(j,m) for j in (1,4,5,6)]
        weights=(4,-2,-1,-1)
        for i in range(2*m+1):
            rebuilt=sum(w*t[0][i] for w,t in zip(weights,tapes))
            source=sum(w*t[1][i] for w,t in zip(weights,tapes))
            assert rebuilt==source
        # Change lane 1 alone; its Gaussian moment law is represented by the quotient.
        comp=sum(w*t[0 if k==0 else 1][-1] for k,(w,t) in enumerate(zip(weights,tapes)))
        original=sum(w*t[1][-1] for w,t in zip(weights,tapes))
        assert original-comp==4*tapes[0][2]
        rows.append(dict(per_lane_readings=m,last_exact_clock=2*m,
                         first_distinguishable_clock=2*m+1,
                         signed_defect=str(original-comp)))
    print(json.dumps(rows,indent=2))


if __name__=='__main__':
    main()
