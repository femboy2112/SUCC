"""Uniform selected occupancy of distinct odd states above a prescribed floor.

Proof and units in OCCUPATION.md. No orbit database or floating-point tests.
"""
from fractions import Fraction as F
from bisect import bisect_right
from hashlib import sha256
import json
import sys


def profile(q, p, x, powers):
    """Upper slot q*2^p. Count length-p shortened parity words by odd weight."""
    if q << p <= x:
        return [0]*(p+1)
    old = [0,1]  # first letter odd
    for j in range(2,p+1):
        # State after j must be < (q*2^(p-j)+1)*3^k and at least x.
        start = max(1,min(j+1,bisect_right(powers,x//((q << (p-j))+1))))
        old = [0]*start+[a+b for a,b in zip(old[start-1:],old[start:]+[0])]
    return old


def envelope(b, limit, t=3, units=True, recursive=True):
    """Prefix counts below w*2^(d-t), summed by exact layer differences."""
    if not 1 <= t < b < limit:
        raise ValueError("1 <= precision < floor exponent < cutoff")
    x, W = 1<<b, 1<<t
    powers = [3**k for k in range(limit+1)]
    all_states = [0]*(b+1)
    mass = F()
    rows = []
    for d in range(b+1, limit+1):
        p = d-t
        hist = {}
        for q in range(1,W+1):
            bucket = [0]*(d+1)
            for k,count in enumerate(profile(q,p,x,powers)):
                if count:
                    top = q*powers[k]+(powers[k] >> k)
                    bucket[min(d,top.bit_length())] += count
            hist[q] = bucket
        for w in range(W//2+1,W+1):
            high = [0]*(d+1)
            for q in range(w,0,-1):
                if not units or (w-q)%3 != 2:
                    high = [a+c for a,c in zip(high,hist[q])]
            left = sum(high)
            candidates = [(left,-1)]
            for a in range(d):
                left -= high[a]
                cap = all_states[a] if recursive else max(0,(1<<a)-x)
                candidates.append((left+cap,a))
            value,cut = min(candidates)
            value += p  # possible unshiftable shortened positions
            mass += F(value,(1<<p)*w*(w-1))
            rows.append((d,w,value,cut))
        all_states.append(all_states[-1]+value)
    return mass,rows


def tail(limit):
    if limit < 5 or limit%5:
        raise ValueError("positive multiple of five")
    h = limit//5
    def geo(q):
        return q**h/(1-q)
    r = F(1,32)
    return (5*geo(F(3125,3456))+6*geo(F(27,32))
            +5*geo(r)*(h+r/(1-r)))


def report(full=False):
    b,limit = 70,450
    initial,rows = envelope(b,limit)
    rest = tail(limit)
    total = initial+rest
    # Exp(t) <= (1-t/32)^(-32), and include first odd seed separately.
    cap = (1-(total+F(1,1<<b))/96)**-32
    assert total < F(7,20) and cap < F(9,8)
    out = dict(b=b,limit=limit,t=3,layers=len(rows),
               initial=initial,tail=rest,total=total,
               reciprocal_millionths_upper=-(-10**6*total//1),
               product_millionths_upper=-(-10**6*cap//1),
               product_below_9_over_8=cap<F(9,8),
               layers_sha256=sha256(json.dumps(rows).encode()).hexdigest())
    if full:
        out["rows"] = rows
    return out


if __name__ == "__main__":
    print(json.dumps(report("--full" in sys.argv),indent=2,sort_keys=True,
                     default=lambda q:[q.numerator,q.denominator]))
