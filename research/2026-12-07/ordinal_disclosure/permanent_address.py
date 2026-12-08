"""Exact periodic-address decoding at three blind lags; small-shell calibration."""
from collections import defaultdict
from fractions import Fraction
from math import lcm, prod
import json


def floor_log(base, cutoff):
    e, power = 0, 1
    while power * base <= cutoff:
        e, power = e+1, power*base
    return e


def vp(n,p):
    count = 0
    while n%p == 0:
        count += 1
        n //= p
    return count


def order(p):
    n, v = 1, 16 % p
    while v != 1:
        n += 1
        v = 16*v % p
    return n


def check(B, primes):
    k = len(primes)+1
    theta = Fraction(2*k+1, 2*k*(k+1))
    M = lcm(4, *(order(p) for p in primes))
    ss = {p:floor_log(p**theta.denominator,B**theta.numerator) for p in primes}
    delta = M * prod(p**(ss[p]-vp(16**M-1,p)) for p in primes)
    cells = defaultdict(list)
    for n in range(B+(-B)%4,2*B,4):
        cells[n%delta].append(n)
    out = dict(shell=B, delta=delta, cell_sizes=sorted(map(len,cells.values())), primes={})
    for p in primes:
        Q = p**floor_log(p,8*B)
        birth, d = (Q+7)//8, 16
        w = {1:4, 5:-1}[Q%8]
        nu = vp(16**d-1,p)
        den = Q // p**nu
        period = den // p**ss[p]
        checks, max_list = 0,0
        for clocks in cells.values():
            for delay in (0,137,10**100+39):
                full = [(w*((16**d-1)//p**nu)*pow(16,n+delay-birth,den))%den for n in clocks]
                for e in range(floor_log(p,den)-ss[p]+1):
                    word = [(v%(p**(ss[p]+e)))//(p**ss[p]) for v in full]
                    groups = defaultdict(list)
                    for j,a in enumerate(word):
                        groups[a].append(j)
                    expected = {tuple(range(j,len(clocks),p**e))
                                for j in range(min(len(clocks),p**e))}
                    assert expected == {tuple(g) for g in groups.values()}
                    checks += 1
                max_list = max(max_list,max(map(len,groups.values())))
        out['primes'][p] = dict(address=Q, exact_index_period=period,
                                exact_partition_checks=checks, max_terminal_list=max_list)
    return out


if __name__ == '__main__':
    rows = [check(25000,(5,13)),check(1000,(5,))]
    assert all(p['max_terminal_list']==1 for p in rows[0]['primes'].values())
    assert rows[1]['primes'][5]['max_terminal_list']==2
    print(json.dumps(rows,indent=2))
