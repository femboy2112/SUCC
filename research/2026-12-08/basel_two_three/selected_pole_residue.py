"""Exact residue and separated prime witnesses on the original BBP binary/ternary bank."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod
from random import Random
import json


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def kick(n):
    return sum(F(w,8*(n-1)+d) for d,w in ((1,4),(4,-2),(5,-1),(6,-1)))


def main():
    shells=(8,16,32,64,85)
    raw=[F(0)]
    for n in range(1,2*max(shells)+1):
        raw.append((16*raw[-1]+15*kick(n))%1)
    primes=[p for p in range(17,16*max(shells)+1,8) if prime(p)]
    rng=Random(1736)
    rows=[]
    for b in shells:
        labels={}
        cap=b//8
        for n in range(b,2*b):
            for i in range(4):
                for j in range(cap+1):
                    labels[n,i,j]=((2**i)*(3**j)*raw[n])%1
        size=len(labels)
        assert len(set(labels.values()))==size==4*b*(cap+1)
        signed={x: (1 if key[-1]==0 else -1) for key,x in labels.items() if key[-1]<2}
        assert sum(F(w,4*b)**2 for w in signed.values())==F(1,2*b)
        keys=list(labels)
        comparisons=(combinations(keys,2) if b<=16 else
                     (rng.sample(keys,2) for _ in range(460)))
        tests=0
        min_bits=None
        for first,second in comparisons:
            (m,i0,j0),(n,i,j)=sorted((first,second))
            h=n-m
            denominator=(labels[first]-labels[second]).denominator
            if 16*h>m:
                witnesses=[p for p in primes if 8*m<p<=8*n-8]
                assert denominator%prod(witnesses)==0
            else:
                k=2**(4*h+i)*3**j-2**i0*3**j0
                assert k
                for p in primes:
                    if 5*m < p <= 7*m and p<=8*m-7:
                        assert (k%p!=0)==(denominator%p==0)
            tests+=1
            bits=denominator.bit_length()-1
            min_bits=bits if min_bits is None else min(min_bits,bits)
        for n in (b,2*b-2):
            alias=(16*raw[n]-raw[n+1])%1
            assert alias==(-15*kick(n+1))%1
            assert prod(8*n+d for d in (1,4,5,6))%alias.denominator==0
        rows.append({"B":b,"ternary_last_exponent":cap,"distinct_atoms":size,
                     "pair_witness_checks":tests,"minimum_checked_floor_log2_den":min_bits,
                     "signed_tripling_pole_residue":str(F(1,2*b))})
    print(json.dumps({"actual_shells":rows},indent=2))


if __name__=="__main__":
    main()
