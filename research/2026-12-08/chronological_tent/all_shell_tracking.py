"""Certify narrow-tube far pairs on every shell 64 <= B <= 65535."""
import argparse
import json
from fractions import Fraction as F
from math import isqrt, lcm

LANES = ((1,4),(4,-2),(5,-1),(6,-1))
BITS = 96
GRID = 1 << BITS


def injection(n):
    return sum((F(c,8*(n-1)+j) for j,c in LANES), F(0))


def tail(n, count=24):
    return sum((injection(n+j)/16**j for j in range(1,count+1)), F(0))


def circle(x):
    x %= 1
    return min(x,1-x)


def completed_grid(last):
    rows = last+40
    scale = 16**rows
    anchor = 0
    for k in range(rows):
        anchor += sum(c*(scale//(8*k+j)) for j,c in LANES)
        scale >>= 4
    # Each signed floor costs <=8 per row. The geometric tail costs <9.
    assert (8*rows+9)*GRID < 16**(rows-last)
    raw = anchor.to_bytes((anchor.bit_length()+7)//8, 'little')
    points = [None]
    for n in range(1,last+1):
        shift = 4*(rows-n+1)-BITS
        i, offset = divmod(shift,8)
        points.append((int.from_bytes(raw[i:i+13], 'little') >> offset) % GRID)
    return points


def prime_prefix(last):
    sieve = bytearray([1])*(2*last+1)
    sieve[:2] = b'\x00\x00'
    for p in range(2,isqrt(2*last)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((2*last-p*p)//p+1)
    result=[0]
    for n in range(1,last+1):
        result.append(result[-1]+sieve[2*n-1])
    return result


def end_start(d, h, low, high):
    """Last allowed shell start, or low-1 for an empty set."""
    a,b=low-1,high+1
    while b-a>1:
        mid=(a+b)//2
        if mid.bit_length()*mid**3*d <= h:
            a=mid
        else:
            b=mid
    return a


def exact_distances(pairs):
    needed={clock for pair in pairs for clock in pair}
    raw=F(0)
    hist=1
    states={}
    for n in range(1,max(needed,default=0)+1):
        raw=(16*raw+injection(n)) % 1
        hist=lcm(hist,3,2*n-1)
        if n in needed:
            k=(hist*raw).__floor__()
            states[n]=(k,hist)
    distances={}
    for n,m in pairs:
        kn,hn=states[n]
        km,hm=states[m]
        assert hm%hn == 0
        R=(km-(hm//hn)*kn)%hm
        distances[n,m]=circle(F(R,hm)-(injection(n+1)-injection(m+1))/15)
    return distances


def main(max_shell):
    first=64
    if max_shell < first:
        raise ValueError("max-shell must be at least 64")
    last=2*max_shell-1
    points=completed_grid(last)
    history=lcm(3,*range(1,2*first,2))
    primes=prime_prefix(last)
    candidates=set()
    k=first
    while k <= max_shell:
        end=min(2*k-1,max_shell)
        order=sorted(range(k,2*end),key=points.__getitem__)
        values=[points[n] for n in order]
        size=len(order)
        values.extend(x+GRID for x in values[:])
        # Largest completed-gap radius on this entire octave.
        cap=GRID*(F(1,k*k*k.bit_length())+F(1,10*k**3)+F(1,history))+4
        for i in range(size):
            j=i+1
            while j<i+size and values[j]-values[i]<=cap:
                n,m=sorted((order[i],order[j%size]))
                if max(k,m//2+1)<=min(n,end):
                    candidates.add((n,m))
                j+=1
        k*=2

    error=F(4,GRID)+F(2,15*16**24)+F(1,history)
    estimated={}
    ambiguous=[]
    for n,m in sorted(candidates):
        g=(injection(n+1)-injection(m+1))/15
        d=circle(F(points[m]-points[n],GRID)+tail(n)-tail(m)-g)
        low=max(first,m//2+1)
        high=min(n,max_shell,(primes[m]-primes[n])**5-1)
        if low>high:
            continue
        lower=end_start(d+error,m-n,low,high)
        upper=end_start(max(0,d-error),m-n,low,high)
        if lower != upper:
            ambiguous.append((n,m))
        if upper >= low:
            estimated[n,m]=(low,high,lower,upper)
    # Verify all positive or ambiguous cases directly from the selected integer
    # CRT numerator by a second implementation, independent of the anchor.
    exact=exact_distances(estimated)
    events=[]
    coverage=[0]*(max_shell+2)
    for (n,m),(lo,hi,lower,upper) in estimated.items():
        stop=end_start(exact[n,m],m-n,lo,hi)
        assert lower <= stop <= upper
        if stop>=lo:
            events.append({"clocks":[n,m],"shell_starts":[lo,stop]})
            coverage[lo]+=1
            coverage[stop+1]-=1
    active=ever=memberships=peak=0
    for b in range(first,max_shell+1):
        active+=coverage[b]
        ever+=active>0
        memberships+=active
        peak=max(peak,active)
    print(json.dumps({"first_shell":first,"last_shell":max_shell,
                      "distinct_grid_candidates":len(candidates),
                      "ambiguous_interval_endpoints":len(ambiguous),
                      "exact_selected_pairs":events,"shells_with_hits":ever,
                      "unordered_pair_shell_memberships":memberships,
                      "max_unordered_hits_in_one_shell":peak},indent=2))


if __name__ == "__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--max-shell",type=int,default=65535)
    main(cli.parse_args().max_shell)
