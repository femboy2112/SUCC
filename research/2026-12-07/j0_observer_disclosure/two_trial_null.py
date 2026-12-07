"""Rational comparisons, unknown-origin recovery and finite search."""
from fractions import Fraction as F
from itertools import product
import json


def radial(a, x):
    return 1 + x/(1+x+a*x*x)


def contrast(a, c):
    x=F(1, 2)
    while c*x*x >= 1:
        x/=2
    return radial(a,1/(c*x))-radial(a,x)


def sign(x):
    return (x>0)-(x<0)


def locate(a, candidates):
    count=0
    while len(candidates)>1:
        mid=len(candidates)//2
        c=candidates[mid]
        diff=contrast(a,c)
        count+=1
        if diff==0:
            return c,count
        candidates=candidates[:mid] if diff>0 else candidates[mid+1:]
    return candidates[0],count


def run():
    bank=sorted({F(n,d) for d in range(1,32) for n in range(1,d+1) if 4*n>d})
    durations=[]
    for a in bank:
        low,high=radial(a,F(1)),radial(a,F(2))
        assert high-low==(1-2*a)/((a+2)*(4*a+3))
        assert sign(high-low)==sign(F(1,2)-a)
        if a>=F(1,3) and a!=F(1,2):
            assert abs(high-low)>=F(1,21*a.denominator)
        answer,steps=locate(a,bank)
        assert answer==a
        durations.append(steps)
    assert max(durations)==len(bank).bit_length()-1
    for size in (1, 2, 3, 4, 7, 8, 16, 29, 31, 32):
        small=bank[:size]
        assert max(locate(a,small)[1] for a in small)==size.bit_length()-1
    trials=0
    for a,b,x in product(bank[::17], (F(2),F(3,2),F(16)), (F(1,5),F(1),F(3),F(37,43))):
        T=[1/(radial(a,x*b**n)-1)-1 for n in range(3)]
        assert T[2]==(b+1/b)*T[1]-T[0]
        assert (T[1]-T[0]/b)*(b*T[0]-T[1])/(b-1/b)**2==a
        trials+=1
    # A tie at unlabelled doubling clocks also occurs at another parameter.
    assert radial(F(2),F(1,2))==radial(F(2),F(1))
    assert radial(F(2),F(1))!=F(7,5)
    order_checks=0
    clocks=(F(1,7),F(1,2),F(1),F(2),F(3),F(7))
    for c,level in product((F(1),F(2),F(5)), (F(1,2),F(1),F(4,3))):
        B=c*level
        def excess(x):
            return 1/(c/x+B+c*x/2)
        for x,y in product(clocks, repeat=2):
            assert sign(excess(y)-excess(x))==sign(radial(F(1,2),y)-radial(F(1,2),x))
            order_checks+=1
        assert (excess(F(1))/excess(F(3))==F(17,15)) == (B==c)
    return {"ordinal_comparisons_on_broader_grammar":order_checks,"ordered_rational_candidates":len(bank),"maximum_comparisons":max(durations),
            "unknown_origin_invariants":trials,"genuine_equal_readings":["7/5","7/5"],
            "false_tie_without_absolute_clock":str(radial(F(2),F(1)))}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
