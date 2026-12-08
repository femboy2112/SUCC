"""Recover each hidden local digit from separated harmonic arcs and a rational register."""
from fractions import Fraction
from math import ceil, floor
from pathlib import Path
import sys
import json

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ordinal_disclosure"))
from packet_decoder_probe import model_numerators, read_streams


def arc_distance(x, a, b):
    return min(max(a-(x+shift), x+shift-b, 0) for shift in (-15,0,15))


def local_digits(h):
    m=ceil(Fraction(h,16))
    return [{k%15 for k in range(m)}, {k%15 for k in range(h-m,h)}]


def test():
    refiners=[]
    for h in range(1,257):
        sides=local_digits(h)
        assert sides[0].isdisjoint(sides[1])==(2*ceil(Fraction(h,16))<=1+(h-1)%15)
        # Every edge and every open interval between neighboring cuts is checked.
        edges=sorted({Fraction(0),Fraction(1,16),Fraction(15,16),Fraction(1)}|
                     {Fraction(k,h) for k in range(h+1)})
        observed=[set(),set()]
        for l,r in zip(edges,edges[1:]):
            for s in [l,(l+r)/2]:
                d=floor(16*s)
                if d in (0,15): observed[d==15].add(floor(h*s)%15)
        assert observed==sides
        if sides[0].isdisjoint(sides[1]): refiners.append(h)
    assert 2 in refiners and 16 not in refiners
    report={}
    rows=[(37,Fraction(75,16),7,Fraction(19,8)),
          (43,Fraction(165,16),13,2),(73,Fraction(135,16),13,2)]
    for h,a,b,expected in rows:
        assert min(a-Fraction(h,16),15-b)==expected
    first,last,digits=16,197,205
    z=model_numerators(range(first,last+4))
    (text,_),guard=read_streams(digits)
    low=Fraction(3*16**digits+int(text,16),16**digits)
    high=low+Fraction(1,16**digits)
    resets=0
    stays=[0,0]
    for n in range(first,last+1):
        y=low*16**(n-1)%1
        err=(high-low)*16**(n-1)
        j=floor(15*y)
        s=15*y-j
        d=floor(16*s)
        assert floor(15*(y+err))==j and floor(16*(s+15*err))==d
        next_j=floor(15*(16*y%1))
        assert (next_j-j)%15==d%15
        if d not in (0,15):
            resets+=1
            continue
        stays[d==15]+=1
        recorded=Fraction((z[n+3]//256+1)%4096,4096)
        for h,a,b,_ in rows:
            hard=(floor(15*(h*y%1))-h*j)%15
            assert hard in local_digits(h)[d==15] and hard not in local_digits(h)[d!=15]
            proxy=(15*h*recorded-h*j)%15
            left=arc_distance(proxy,0,Fraction(h,16))
            right=arc_distance(proxy,a,b)
            assert (left>right)==(d==15) and left!=right
            report[h]=report.get(h,0)+1
    assert all(stays)
    return dict(harmonics_classified=256,separating_harmonics=refiners,
                first=first,last=last,distinct_nonstay_digits_decoded=resets,
                ambiguous_zero_or_F_counts=stays,three_tick_exact_decisions=report,pi_guard=guard)


if __name__=="__main__":
    print(json.dumps(test(),indent=2))
