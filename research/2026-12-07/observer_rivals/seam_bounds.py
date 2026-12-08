"""Exact arithmetic for the near-seam pair test and the large-prime cutoff."""
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import isqrt
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"ordinal_carrier"))
from critical_packet_probe import compiled, grade


def distance(z):
    residue=z%1
    return min(residue,1-residue)


@cache
def primes(n):
    return [p for p in range(8*n+1,8*n+grade(n),4)
            if all(p%i for i in range(2,isqrt(p)+1))]


def run():
    clocks=range(20,81)
    raw={n:compiled(n,grade(n)) for n in clocks}
    odd={n:x.denominator//(x.denominator&-x.denominator) for n,x in raw.items()}
    assert all(primes(n) and all(odd[n]%p==0 for p in primes(n)) for n in clocks)
    precision=Fraction(1,256)
    pair_checks=0
    beyond=0
    for n in clocks:
        seed=-raw[n]/16**(n-1)
        reduced_odd=seed.denominator//(seed.denominator & -seed.denominator)
        assert reduced_odd==odd[n]
        hits=[m for m in clocks if distance(raw[m]+16**(m-1)*seed)<=precision]
        for i,j in combinations(hits,2):
            assert distance(raw[j]-16**(j-i)*raw[i]) <= (1+16**(j-i))*precision
            pair_checks+=1
        for m in clocks:
            if m>n and max(primes(m))>16*n:
                assert distance(raw[m]+16**(m-1)*seed)>0
                beyond+=1
    frozen=Fraction(1,15)
    assert all(distance(16**(n-1)*frozen-frozen)==0 for n in clocks)
    assert pair_checks and beyond
    return dict(first=clocks.start,last=clocks.stop-1,epsilon="1/256",
                exact_witnesses=sum(len(primes(n)) for n in clocks),
                near_pair_constraints=pair_checks,forbidden_later_seams=beyond,
                constant_offset_permanent_seams=len(clocks))


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
