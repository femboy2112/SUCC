"""Finite interval cover with its terminal remainder, and exact cost of addresses."""
from fractions import Fraction
from math import isqrt, prod
import json
from dyadic_pulses import packet, row, OFFSETS


def run():
    # Use only relative place values: absolute 16^k exponents cancel in this calculation.
    J=4
    start=16**J
    clocks=[n for n in range(start, start+41) if n%(isqrt(J-1)+1)==0]
    clocks=[start-1]+clocks
    places=[16**(k-clocks[0]) for k in clocks]
    widths=[places[i]//places[i-1] for i in range(1,len(places))]
    assert prod(widths)==places[-1]
    # Every exact child has width q_i if its finite terminal remainder is this large.
    remainders=[None]*len(clocks)
    remainders[-1]=Fraction(packet(clocks[-1]),places[-1])
    strict=0
    for i in reversed(range(1,len(clocks))):
        qi=Fraction(packet(clocks[i]),places[i])
        assert remainders[i]>=qi
        strict+=remainders[i]>qi
        remainders[i-1]=(widths[i-1]-1)*qi+remainders[i]
    tests=0
    for part in range(65):
        target=remainders[0]*part/64
        for i,radix in enumerate(widths,1):
            unit=Fraction(packet(clocks[i]),places[i])
            digit=min(radix-1,int(target//unit))
            assert 0<=digit<radix
            target-=digit*unit
            assert 0<=target<=remainders[i]
            gain=1-Fraction(digit*prod(8*clocks[i]+j for j in OFFSETS),16**(10*J))
            for a in row(clocks[i]):
                delta=(gain-1)*a
                assert gain>0 and delta.denominator & (delta.denominator-1)==0
            tests+=1
    # Frozen decreasing payload can make an internal gap.
    assert (widths[-1]-1)*Fraction(1,places[-1])+Fraction(1,places[-1]) < Fraction(2,places[-2])
    return dict(gates=len(widths),cover_decisions=tests,strict_internal_overlaps=strict,
                telescoped_instruction_bits=places[-1].bit_length()-1, reversed_growth_gap=True)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
