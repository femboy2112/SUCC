"""Reflected prime-factor ratios and a balanced completion of observed CRT lines."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
import json


def multiplier(primes):
    return prod((F(-p*p,p+1) for p in primes), start=F(1))


def line(x,y,p):
    x,y=x%p,y%p
    if x:
        return y*pow(x,-1,p)%p
    if y:
        return p
    return None


def choose(x,y):
    i,j=line(x,y,2),line(x,y,3)
    if i is not None:
        return (i, j if j is not None else i)
    if j is None:
        return 2,3
    candidates=[r for r in range(3) if r!=j] if j<3 else [0,1]
    scale=x%3 or y%3
    return candidates[scale-1],j


def main():
    primes=(2,3,5,7,11,13,17,19,23,29,31,37)
    integers=[]
    for n in range(1,len(primes)+1):
        for group in combinations(primes,n):
            m=multiplier(group)
            if m.denominator==1:
                integers.append((list(group),int(m)))
    assert integers==[([2,3],3)]
    counts=Counter()
    by_zeros=Counter()
    for x,y in product(range(6),repeat=2):
        i,j=choose(x,y)
        for p,output in ((2,i),(3,j)):
            genuine=line(x,y,p)
            assert genuine is None or output==genuine
        counts[i,j]+=1
        by_zeros[(line(x,y,2) is None,line(x,y,3) is None)]+=1
    assert len(counts)==12 and set(counts.values())=={3}
    # Ignoring which vector occupied a ternary line cannot supply all completions.
    wrong=Counter((line(x,y,2) or 0,line(x,y,3) or 0) for x,y in product(range(6),repeat=2))
    assert len(set(wrong.values()))>1
    # Average over all second-level extensions. On a remaining null vector
    # the eventual first line still has uniform odds in that local place.
    marginal_errors=[F(0),F(0)]
    either=F(0)
    for x,y in product(range(36),repeat=2):
        guessed=choose(x%6,y%6)
        probs=[]
        for idx,p in enumerate((2,3)):
            a,b=x%(p*p),y%(p*p)
            if not (a or b):
                probabilities=F(p,p+1)
            else:
                if a%p==0 and b%p==0:
                    a,b=a//p,b//p
                probabilities=F(line(a,b,p)!=guessed[idx])
            probs.append(probabilities)
            marginal_errors[idx]+=probabilities/F(36**2)
        either+=(1-(1-probs[0])*(1-probs[1]))/F(36**2)
    assert marginal_errors==[F(1,6),F(1,12)] and either==F(17,72)
    repeated=[]
    for c in range(1,15):
        if c%2:
            a,b=2*c+1,(3*c+1)//2
            signed=multiplier([2]*a+[3]*b+[5]*c)
            assert abs(signed)==2*5**(2*c)
            repeated.append([a,b,c,2*c,int(signed)])
    print(json.dumps({"nonempty_prime_sets_checked":2**len(primes)-1,
                      "integer_reflection_multipliers":integers,
                      "balanced_input_count":sum(counts.values()),
                      "output_fibers":[counts[i,j] for i,j in sorted(counts)],
                      "state_counts_by_zero_components":[by_zeros[i,j] for i,j in
                            ((False,False),(False,True),(True,False),(True,True))],
                      "eventual_first_level_disagreement":[str(x) for x in [*marginal_errors,either]],
                      "repeated_first_three":repeated[:3]},indent=2))


if __name__=="__main__":
    main()
