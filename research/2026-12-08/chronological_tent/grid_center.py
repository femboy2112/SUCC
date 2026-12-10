"""Certified source-tail brackets, without evaluating pi."""
import json
import math
from fractions import Fraction as Q

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def row(n):
    return sum(Q(c, 8*n+j) for j, c in LANES)


def brackets(n, l, end):
    first = [Q(1,8*n+j) for j,_ in LANES]
    last = [Q(1,8*l+j) for j,_ in LANES]
    total = Q(0)
    for i in range(end+1):
        moment = sum(c*(a-b) for (_,c),a,b in zip(LANES,first,last))
        assert moment>0
        new = total + (-1)**i * moment/15**(i+1)
        lo,hi = sorted((total,new))
        yield i, lo, hi
        total = new
        for c,(j,_) in enumerate(LANES):
            first[c] *= Q(8*(i+1),8*n+j+8*(i+1))
            last[c] *= Q(8*(i+1),8*l+j+8*(i+1))


def history(l):
    return math.lcm(3,*range(1,2*l,2))


def direct_bracket(n,l):
    length=2*n+25
    raw=sum((row(n+i)-row(l+i))/16**(i+1) for i in range(length))
    return raw,raw+Q(8,15*16**length)


def report():
    records=[]
    containment=wrong=0
    for n in (8,17,43,79):
        for h in (1,n//2,n):
            l=n+h
            H=history(l)
            dlo,dhi=direct_bracket(n,l)
            depth=None
            first=None
            prev_lo,prev_hi=Q(-1),Q(1)
            for k,lo,hi in brackets(n,l,n):
                assert prev_lo<=lo<hi<=prev_hi
                assert lo<dlo<dhi<hi
                containment+=1
                prev_lo,prev_hi=lo,hi
                if k==0:
                    first=hi
                    assert first==(row(n)-row(l))/15
                if k==1:
                    wrong+=int(dhi < first < first + hi-lo)
                if depth is None and lo*H//1==hi*H//1 and round(lo*H)==round(hi*H):
                    depth=k
            assert hi-lo<=Q(4,15*60**n)<Q(1,H)
            assert depth is not None
            records.append({"n":n,"h":h,"grid_bits":H.bit_length(),
                            "first_certified_floor_and_nearest_p":depth})
    print(json.dumps({"nested_brackets_contain_independent_tail":containment,
                      "wrong_sign_corrections_rejected":wrong,"pairs":records},indent=2))


if __name__=="__main__":
    report()
