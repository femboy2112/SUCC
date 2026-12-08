"""Exact integer ledgers on the zero-seeded four-tap return and binary controls."""
import argparse
import json
from collections import Counter
from fractions import Fraction
from math import isqrt, log2, prod

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))
PRIMES = (5, 37, 73)


def largest_power(base, bound):
    power = 1
    while power * base <= bound:
        power *= base
    return power


def envelope(bound):
    primes = bytearray([1]) * (bound + 1)
    for p in range(2, isqrt(bound) + 1):
        if primes[p]:
            primes[p*p::p] = bytes((bound-p*p)//p + 1)
    return prod(largest_power(p, bound) for p in range(2, bound+1) if primes[p])


def authentic_rows(shell, bins, lag=16):
    """Rows contain the path, native clock, actual labels and all three deep bins."""
    end = 2*shell + lag - 1
    max_depth = (shell-1).bit_length()
    word_mod = 2**max_depth
    common = envelope(8*end)
    full_mod = {p: largest_power(p, 8*end) for p in PRIMES}
    thresholds = {p: largest_power(p, 8*shell) for p in PRIMES}  # ell=1
    u = clock = plateau = 0
    deep = dict.fromkeys(PRIMES, 0)
    states = {}
    for n in range(1, end+1):
        if n > shell and any(8*n//t != 8*(n-1)//t or
                             largest_power(p, 8*n) != largest_power(p, 8*(n-1))
                             for p, t in thresholds.items()):
            plateau += 1
        force = Fraction(0)
        scaled = 0
        deep = {p: 16*x for p, x in deep.items()}
        for j, w in TAPS:
            address = 8*(n-1)+j
            force += Fraction(w, address)
            scaled += w*(common//address)
            for p in PRIMES:
                if address % thresholds[p] == 0:
                    unit, scale = address, full_mod[p]
                    while unit % p == 0:
                        unit //= p
                        scale //= p
                    deep[p] += w * scale * pow(unit, -1, full_mod[p])
        assert force.denominator % 2 == 1
        assert scaled * force.denominator == common * force.numerator
        clock = (16*clock + force.numerator*pow(force.denominator, -1, word_mod)) % word_mod
        u = (16*u + scaled) % common
        deep = {p: x % full_mod[p] for p,x in deep.items()}
        if n >= shell:
            states[n] = (u, clock, plateau, deep)
    rows = []
    for n in range(shell + (-shell)%4, 2*shell, 4):
        u, clock, initial, xd = states[n]
        v, _, final, yd = states[n+lag]
        delta = (v-u) % common
        raw = bins*delta//common
        primaries = {p: (yd[p]-xd[p]) % full_mod[p] for p in PRIMES}
        markers = []
        for p, x in primaries.items():
            scale = full_mod[p]//largest_power(p, 8*(n+lag))
            assert x % scale == 0
            markers.append((x//scale)%p)
            # The low digit at the available depth can also be read from the full return.
            primary_num = delta * pow(common//full_mod[p], -1, full_mod[p]) % full_mod[p]
            assert primary_num % scale == 0 and (primary_num//scale)%p == markers[-1]
        label = (initial, n%9, *markers) if initial == final else ("cut",n)
        parts = {}
        for p, x in primaries.items():
            a = bins*x//full_mod[p]
            s = bins*((delta-x*(common//full_mod[p])) % common)//common
            carry = (raw-a-s) % bins
            assert carry in (0,1)
            parts[p] = (a,s,carry,raw)
        rows.append((n, clock, label, parts))
    for r in range(max_depth+1):
        divisor = 1 << r
        classes = {(n%divisor, clock%divisor) for n,clock,_,_ in rows}
        assert len(classes) == len({n for n,_ in classes}) == len({w for _,w in classes})
    return rows, max_depth


def count_product(labels):
    return prod(n**n for n in Counter(labels).values())


def joint(left, right):
    return list(zip(left, right))


def entropy_factor(target, known):
    # Exactly 2^(N H(target|known)). All pass/fail comparisons use Fractions.
    return Fraction(count_product(known), count_product(joint(known, target)))


def display(factor, n):
    return round((log2(factor.numerator)-log2(factor.denominator))/n, 7)


def ledger(clock, fixed, a, s, carry, y, first, last):
    n = len(a)
    j = joint(s,carry)
    output = entropy_factor(y, [None]*n)
    rows = []
    for r in range(first,last+1):
        obs = joint(fixed,[w % (1<<r) for w in clock])
        ha = entropy_factor(a,obs)
        hj = entropy_factor(a,joint(obs,j))
        hs = entropy_factor(a,joint(obs,s))
        hyj = entropy_factor(y,joint(obs,j))
        assert hj == hyj
        debt = (ha/hj)/(output/hyj)
        assert debt == ha/output
        rows.append((ha, hs, ha/hs, debt, entropy_factor(y,obs)))
    assert rows[-1][0] == rows[-1][1] == 1
    gains, overlap, advantage = [], [], []
    for before,after in zip(rows,rows[1:]):
        gain, assisted = before[0]/after[0], before[1]/after[1]
        assert 1 <= gain <= 2**n and 1 <= assisted <= 2**n
        assert before[3]/after[3] == gain
        assert gain/assisted == before[2]/after[2]
        gains.append(gain)
        overlap.append(gain/assisted)
        advantage.append(gain/(before[4]/after[4]))
    assert prod(overlap) == rows[0][2] and prod(gains) == rows[0][0]
    assert prod(advantage)/(output/rows[0][4]) == rows[0][3]
    return dict(initial_carrier_bits=display(rows[0][0],n),
                initial_residual_information_bits=display(rows[0][2],n),
                carry_ones=sum(carry), gain_by_depth=[display(x,n) for x in gains],
                signed_overlap_by_depth=[display(x,n) for x in overlap],
                carrier_over_output_by_depth=[display(x,n) for x in advantage],
                negative_levels=sum(x<1 for x in overlap))


def controls():
    # Read masking bit y before target bit x. Revealing y creates dependence.
    clocks = range(4)
    a = [w//2 for w in clocks]
    s = [x^(w%2) for x,w in zip(a,clocks)]
    zero = [0]*4
    xor_test = ledger(clocks,zero,a,s,zero,[(x+t)%2 for x,t in zip(a,s)],0,2)
    assert xor_test["signed_overlap_by_depth"] == [-1,1]
    p = 5
    for residual, output_sizes in (([(-x)%p for x in range(p)],1),(list(range(p)),p)):
        a = list(range(p))
        output = [(x+t)%p for x,t in zip(a,residual)]
        assert len(set(output)) == output_sizes
        assert entropy_factor(a,[None]*p)/entropy_factor(a,residual) == p**p
    # A growing suffix can lock the output although every fixed prefix is independent.
    audit = []
    for k in (1,3,5):
        n = 2**(2*k)
        a = [w>>k for w in range(n)]
        prefix = [w % (2**k) for w in range(n)]
        s = [(-x)%(2**k) for x in a]
        assert entropy_factor(a,prefix) == (2**k)**n
        assert entropy_factor(a,s) == 1 and all((x+t)%(2**k)==0 for x,t in zip(a,s))
        audit.append(k)
    return dict(synergy_signed_levels=xor_test["signed_overlap_by_depth"],
                lock_copy_output_sizes=[1,p], independent_prefix_locked_suffix_lengths=audit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--shells", nargs="+", type=int, default=[2053,4099])
    args = parser.parse_args()
    result = {"controls":controls(), "shells":[]}
    for shell in args.shells:
        bins = 16
        data, last = authentic_rows(shell, bins)
        witness = [r[1] for r in data]
        fixed = [r[2] for r in data]
        by_prime = {}
        for p in PRIMES:
            a,s,c,y = zip(*(row[3][p] for row in data))
            by_prime[p] = ledger(witness, fixed, a,s,c,y,2,last)
            assert sum(c)>0  # Removing the sub-bin carry breaks actual additions.
        result["shells"].append(dict(shell=shell, bins=bins, count=len(data), first_depth=2,
                                     last_depth=last, cut=sum(k[0]=="cut" for k in fixed),
                                     primes=by_prime))
    print(json.dumps(result,indent=2))
