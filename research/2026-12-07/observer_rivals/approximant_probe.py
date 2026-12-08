"""Check genuine dyadic plateaus against the separately enclosed real orbit."""
from fractions import Fraction
from math import ceil
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"ordinal_disclosure"))
from packet_decoder_probe import model_numerators, read_streams


def valuation(integer):
    absolute=abs(integer)
    return (absolute & -absolute).bit_length()-1


def run():
    first, last, digits=17, 181, 212
    packet=model_numerators(range(first,last+1))
    register={n:byte_floor//256+1 for n,byte_floor in packet.items()}
    approximant={n:Fraction(value,16**(n-1)) for n,value in register.items()}
    (hex_digits,_),guard=read_streams(digits)
    reference=3*16**digits+int(hex_digits,16)
    pi_low,pi_high=(Fraction(reference+i,16**digits) for i in (0,1))
    assert pi_high-pi_low==Fraction(1,16**digits)
    resets=[n for n in range(first,last) if register[n+1]!=16*register[n]]
    quiet=sum(register[n+1]==16*register[n] for n in range(first,last))
    mutations,plateau_checks,dyadic_hits=0,0,[]
    for r,s in zip(resets,resets[1:]):
        c=register[r+1]-16*register[r]
        assert -15<=c<=2 and c!=0
        denominator=16**r//(2**valuation(c))
        for n in range(r+1,s+1):
            value=register[n]
            assert approximant[n]==approximant[s] and approximant[n].denominator==denominator
            assert ceil(Fraction(denominator.bit_length()-1,4))==r
            assert valuation(value)==4*(n-r-1)+valuation(c)
            assert abs((pi_low-approximant[n])*16**(s-1))>Fraction(1,512)
            assert abs((pi_high-approximant[n])*16**(s-1))<1
            for pi_bound in [pi_low,pi_high]:
                real=abs(pi_bound*16**(n-1)-value)
                assert real/2**valuation(value)==denominator*abs(pi_bound-approximant[n])
            mutations+=int(Fraction(value-1,16**(n-1)).denominator!=denominator)
            plateau_checks+=1
    for k in range(4*first,4*(last-1)+1):
        den=2**k
        numerator=round(pi_low*den)
        if numerator%2==0 or max(abs(den*p-numerator) for p in (pi_low,pi_high))>=Fraction(1,256):
            continue
        n=1+(k+3)//4
        assert approximant[n]==Fraction(numerator,den)
        dyadic_hits.append([k,n])
    reads=0
    for n in range(first,last-24):
        for delay in (1,2,5,12,24):
            ring=16**delay
            true_phase=pi_low*16**(n-1)
            g=Fraction(register[n+delay]%ring,ring)
            error=(true_phase-g)%1
            assert min(error,1-error)<Fraction(1,ring)
            reads+=1
    assert quiet and mutations and dyadic_hits
    return dict(first=first,last=last,independent_pi_hex_digits=digits,guard=guard,
                total_resets=len(resets),quiet=quiet,complete_plateau_clocks=plateau_checks,
                largest_complete_gap=max(s-r for r,s in zip(resets,resets[1:])),
                uncentered_denominator_misses=mutations,dyadic_approximation_hits=dyadic_hits,
                later_residue_present_phase_checks=reads)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
