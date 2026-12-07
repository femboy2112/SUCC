"""Check odd-place arithmetic, expiration and the Fourier calibration independently."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import isqrt, prod
import json

OFFSETS = (1, 4, 5, 6)
WEIGHTS = (4, -2, -1, -1)


def row(k):
    return [Fraction(w, 8*k+j) for j,w in zip(OFFSETS, WEIGHTS)]


def packet(k):
    return 960*k*k+1208*k+376


def odd_part(n):
    return n//(n & -n)


def check_arithmetic():
    original = corrected = difference = Fraction(0)
    same_odd = expired = genuine = last_visible = 0
    J=4
    scale=16**(10*J)
    for k in range(16**J, 16**J+161):
        terms=row(k)
        common=prod(8*k+j for j in OFFSETS)
        assert common*sum(terms)==packet(k)
        flag=int(k%2==0 and k%7!=0)
        gain=1-flag*Fraction(common,scale)
        assert 0<gain<=1
        for term in terms:
            twin=gain*term
            assert odd_part((twin-term).denominator)==1
            assert odd_part(twin.denominator)==odd_part(term.denominator)
            same_odd+=1
        original=16*original+sum(terms)
        corrected=16*corrected+gain*sum(terms)
        difference=16*difference-flag*Fraction(packet(k),scale)
        assert corrected-original==difference and odd_part(difference.denominator)==1
        if flag:
            pulse=Fraction(packet(k),scale)
            assert (16**(10*J)*pulse).denominator==1
            expired+=1
            last_visible+=int((16**(10*J-1)*pulse).denominator>1)
        genuine+=1
    assert last_visible>0
    return dict(genuine_transitions=genuine, matching_odd_denominators=same_odd,
                expired_pulses=expired,visible_one_tick_earlier=last_visible)


def energy(freqs):
    # Integer Fourier coefficients of 4^m times the squared product.
    coeff={0:1}
    for f in freqs:
        new=Counter()
        for k,v in coeff.items():
            new[k-f]+=v
            new[k]+=2*v
            new[k+f]+=v
        coeff=new
    return Fraction(coeff[0],4**len(freqs))


def check_instrument():
    counts=0
    for size in range(1,7):
        for chosen in combinations(range(7),size):
            assert energy([16**s for s in chosen])==Fraction(1,2**size)
            counts+=1
    assert energy([1]*4)==Fraction(35,128) and energy([1]*4)!=Fraction(1,16)
    comparisons=0
    for J in (4,17,40,121,256):
        B=16**J
        stride=isqrt(J-1)+1
        for n in (B+11*J+7, 3*B+123, 15*B-2):
            t=Fraction(n,B)
            active=[s for s in range(J//2) if (n-8*J-s)%stride==0]
            assert len(active)>=(J//2)//stride
            for s in active:
                k=n-8*J-s
                exact=Fraction(16**s*packet(k),B*B)
                proxy=960*16**s*t*t
                assert abs(exact-proxy)<=Fraction(320000*16**s*J,B)
                comparisons+=1
    return dict(lacunary_integrals=counts, repeated_frequency_control="35/128 vs 1/16",
                genuine_profile_enclosures=comparisons)


if __name__=="__main__":
    print(json.dumps({**check_arithmetic(),**check_instrument()},indent=2))
