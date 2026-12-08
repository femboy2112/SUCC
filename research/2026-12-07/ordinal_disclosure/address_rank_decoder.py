"""Exact delayed rank decoding on genuine LD-04 source-address fibers."""
from itertools import product
from math import gcd, lcm
import json

BANK = (5, 37)
DELAYS = (0, 1, 43, 10**30)


def valuation(n, p):
    t = 0
    while n % p == 0:
        n //= p
        t += 1
    return t


def floor_log(n, p):
    t, power = 0, 1
    while power * p <= n:
        t += 1
        power *= p
    return t


def order(a, p):
    t, x = 1, a % p
    while x != 1:
        t += 1
        x = a*x % p
    return t


def lifted_period_rank(word, unit, g, p, s, e):
    """Recover t mod p^e one native digit at a time."""
    full = unit % (p**s) + word * p**s
    known, place = 0, 1
    for depth in range(e):
        lower = p**(s+depth)
        modulus = lower*p
        approx = unit * pow(g, known, modulus) % modulus
        difference = full - approx
        assert difference % lower == 0
        movement = (pow(g, place, modulus)-1)//lower
        digit = (difference//lower * pow(approx*movement, -1, p)) % p
        known += place * digit
        place *= p
    return known


def run(shell):
    stride = lcm(4, *(order(16,p) for p in BANK))
    settings = []
    step = stride
    for p in BANK:
        k = floor_log(8*shell,p)
        s = floor_log(shell**7,p**24)
        c = valuation(16**stride-1,p)
        nu = valuation(16**16-1,p)
        address = p**k
        birth = (address+7)//8
        tap = {1:4, 5:-1}[address % 8]
        assert birth <= shell and gcd(tap,p)==1 and s>=c
        step *= p**(s-c)
        settings.append((p,k,s,nu,birth,tap))
    rows = []
    counts = dict(source_vs_rotation=0, native_decodes=0, collision_witnesses=0,
                  joint_precision_fibers=0, crt_decodes=0)
    first = shell + (-shell)%4
    for start in (first,first+4*(step//12),first+step-4):
        assert start-step < shell <= start
        length = 1+(2*shell-1-start)//step
        columns = []
        single_bounds = []
        for p,k,s,nu,birth,tap in settings:
            r, source_den = k-nu, p**k
            den, low_mod = p**r, p**s
            g = pow(16,step,den)
            assert valuation(g-1,p)==s
            e_needed = 0
            while p**e_needed < length:
                e_needed += 1
            assert 1<=e_needed<=r-s
            single_bounds.append(dict(p=p,source_address=source_den,available=r,
                                      known_digits=s,exact_extra=e_needed,
                                      first_insufficient_pair=[0,p**(e_needed-1)]))
            # A return built independently as later and earlier single-address terms.
            def native(n, mod=source_den):
                return (tap*(pow(16,n+16-birth,mod)-pow(16,n-birth,mod)) % mod)//(p**nu)
            old = native(start)
            for delay in DELAYS:
                unit = old*pow(16,delay,den) % den
                value = unit
                image = [dict() for _ in range(e_needed+1)]
                for j in range(length):
                    n = start + j*step
                    assert value == native(n+delay) and value % low_mod == unit % low_mod
                    counts["source_vs_rotation"] += 1
                    for e, by_label in enumerate(image):
                        extra = (value//low_mod) % (p**e)
                        decoded = lifted_period_rank(extra,unit,g,p,s,e)
                        assert decoded == j%(p**e)
                        assert by_label.setdefault(extra,decoded)==decoded
                        counts["native_decodes"] += 1
                    value = value*g % den
                assert [len(x) for x in image] == [min(length,p**e) for e in range(e_needed+1)]
                offset = p**(e_needed-1)
                a, b = native(start+delay), native(start+delay+step*offset)
                assert a%(low_mod*offset)==b%(low_mod*offset)
                assert a%(low_mod*offset*p)!=b%(low_mod*offset*p)
                counts["collision_witnesses"] += 1
            columns.append((p,s,e_needed))
        # Exact precision frontiers of the two simultaneous ports.
        minimal = []
        for e,f in product(range(columns[0][2]+1),range(columns[1][2]+1)):
            d1,d2 = BANK[0]**e,BANK[1]**f
            period = d1*d2
            observed = set()
            for j in range(length):
                z1,z2 = j%d1,j%d2
                rank = (z1+d1*((z2-z1)*pow(d1,-1,d2)%d2)) % period if d2>1 else z1
                assert rank == j%period
                observed.add((z1,z2))
                counts["crt_decodes"] += 1
            assert len(observed)==min(period,length)
            counts["joint_precision_fibers"] += 1
            if period>=length and (e==0 or period//BANK[0]<length) and (f==0 or period//BANK[1]<length):
                minimal.append([e,f])
            if period<length:
                assert (0%d1,0%d2)==(period%d1,period%d2)
        rows.append(dict(first=start,length=length,primes=single_bounds,minimal_joint_frontier=minimal))
    return dict(shell=shell,address_step=step,delays_physical=[str(x) for x in DELAYS],rows=rows,
                checks=counts)


if __name__=="__main__":
    print(json.dumps([run(2**19),run(2**20)],indent=2))
