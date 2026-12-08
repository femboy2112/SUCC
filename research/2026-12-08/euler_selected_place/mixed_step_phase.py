"""Exact low-bit and finite-period controls for mixed BBP clock differences."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement
from math import factorial
import json

PRECISION = 100
MODULUS = 1 << PRECISION


def v2(x):
    return (x & -x).bit_length()-1 if x else PRECISION


def mod(x):
    return x.numerator * pow(x.denominator, -1, MODULUS) % MODULUS


@lru_cache(None)
def fresh(n):
    return mod(Fraction(4,8*n-7)-Fraction(2,8*n-4)
               -Fraction(1,8*n-3)-Fraction(1,8*n-2))


@lru_cache(None)
def green(n):
    return sum(fresh(n-j) << (4*j) for j in range((PRECISION+3)//4)) % MODULUS


def stencil(steps):
    coefficients = Counter({0:1})
    for s in steps:
        updated = Counter()
        for i,c in coefficients.items():
            updated[i+s] += c
            updated[i] -= c
        coefficients = updated
    return [(i,c) for i,c in coefficients.items() if c]


def mixed(tape, n, terms):
    return sum(c*tape(n+i) for i,c in terms) % MODULUS


def leading(steps):
    k = len(steps)
    return k-1+v2(factorial(k))+sum(v2(s) for s in steps)


def run():
    tape = [0]
    for n in range(1,132):
        tape.append((16*tape[-1]+fresh(n))%MODULUS)
    assert all(green(i)==v for i,v in enumerate(tape))
    exact_checks = root_checks = permutations = located = 0
    roots = []
    for k in range(1,9):
        for steps in combinations_with_replacement((1,2,3,4),k):
            terms = stencil(steps)
            e = leading(steps)
            exceptional = k%2==0 and sum(s%2==0 for s in steps)%2==1
            vals = [mixed(tape.__getitem__,n,terms) for n in range(64)]
            if not exceptional:
                assert all(v2(x)==e for x in vals)
                exact_checks += len(vals)
                continue
            divisor = 1 << (e+1)
            assert all(x%divisor==0 for x in vals)
            quotient = [x//divisor for x in vals]
            assert sorted(v%64 for v in quotient)==list(range(64))
            root = next(n for n,x in enumerate(quotient) if x%64==0)
            for n,v in enumerate(quotient):
                assert min(v2(v),6)==min(v2(n-root),6)
            root_checks += len(vals)
            permutations += 1
            middle = (1-sum(steps))//2
            assert v2(mixed(green,middle,terms))==e+min(k,5)
            assert v2(mixed(fresh,middle,terms))==e+k
            located += 1
            if steps == (1,)*(k-1)+(2,):
                alpha = root
                for j in range(6,12):
                    if (mixed(green,alpha,terms)//divisor) >> j & 1:
                        alpha += 1 << j
                    assert mixed(green,alpha,terms)%(divisor << (j+1))==0
                roots.append(dict(steps=steps,center=middle,root_mod_4096=alpha,
                                  center_distance_v2=v2(alpha-middle),
                                  direct_fresh_center_excess=k-1))
    assert [r['center_distance_v2'] for r in roots]==[1,3,4,4]
    return dict(binary_working_bits=PRECISION,forward_green_agreements=len(tape),
                exact_nontied_valuations=exact_checks,root_distance_valuations=root_checks,
                complete_64_clock_permutations=permutations,
                center_and_no_past_comparisons=located,examples=roots)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
