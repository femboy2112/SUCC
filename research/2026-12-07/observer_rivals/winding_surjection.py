"""Certify the window of new odd denominator primes and test endpoint repair."""
from fractions import Fraction
from math import ceil, comb, floor, gcd, isqrt, prod
import json

from anchored_rivals import byte_fiber, grade, read_streams, state

BASE_COEFFS={0:4,3:-2,4:-1,5:-1}


def primes_upto(n):
    sieve=bytearray(b"\1")*(n+1)
    sieve[:2]=b"\0\0"
    for j in range(2,isqrt(n)+1):
        if sieve[j]:
            sieve[j*j::j]=b"\0"*((n-j*j)//j+1)
    return [p for p in range(2,n+1) if sieve[p]]


def finite_coefficient(m,d):
    answer=Fraction(0)
    for j in range(max(0,d//2),min(m,d+1)):
        r=d-j
        if r>j+1:
            continue
        answer+=Fraction((-1)**r*comb(j+1,r)-(r==j+1),4*2**r)
    return answer


def field_reduce(x,p):
    return x.numerator * pow(x.denominator,-1,p)%p


def denominator_rows():
    clocks=(3,4,5,8,14,15,16,17,31,32,42,60,63,64,65,79,95,96)
    primes=primes_upto(12*max(clocks))
    rows=[]
    for n in clocks:
        v,m=state(n),grade(n)
        certified,absent=[],[]
        for p in primes:
            if not 8*n<p<8*n+m:
                continue
            d=p-8*n-1
            c=Fraction(BASE_COEFFS.get(d%8,0),16**(d//8+1))
            assert c==finite_coefficient(m,d)
            if p%4==1:
                assert v.denominator%p==0 and v.denominator%(p*p)!=0
                assert field_reduce(p*v,p)==field_reduce(-c,p)!=0
                certified.append(p)
            else:
                assert c==0 and v.denominator%p
                absent.append(p)
        assert v.denominator%prod(certified)==0
        rows.append(dict(clock=n,first_prime=min(certified,default=None),
                         witnessed=len(certified),opposite_class_absent=len(absent),
                         product_bits=prod(certified).bit_length()))
    return rows


def output(v,t,j,left=False):
    x=v+16**(j+1)*t
    return (floor(x)-(left and x.denominator==1))%16


def fix_left_tape(start, seam_index, length):
    states=[state(start+j+1) for j in range(length)]
    t=(-states[seam_index]/16**(seam_index+1))%1
    canonical=[output(v,t,j) for j,v in enumerate(states)]
    target=[output(v,t,j,True) for j,v in enumerate(states)]
    seams=[j for j in range(length) if canonical[j]!=target[j]]
    assert seam_index in seams
    cut=seams[-1]+1
    # Fix the terminal phase while decoding target digits backwards.
    u=16**cut*t%1
    for j in reversed(range(cut)):
        h=(target[j]-floor(states[j]+u))%16
        u=(h+u)/16
    assert u!=t and 16**cut*(u-t)%1==0
    assert [output(v,u,j) for j,v in enumerate(states)]==target
    return dict(start=start,length=length,chosen_seam=seam_index,all_observed_seams=seams,
                repair_length=cut,coalescence_verified=True)


def escaped_denominators():
    # The completed beta is a terminating phase in the interior of the 5-byte anchor.
    precision=96
    (digits,_),_=read_streams(precision)
    pi_lo=Fraction(int(digits,16),16**precision)
    pi_hi=pi_lo+Fraction(1,16**precision)
    beta=Fraction(int("243f6a2",16),16**7)
    slo,shi=beta-pi_hi,beta-pi_lo
    a,b=byte_fiber(1,5)
    assert a<slo<=shi<b
    first=18
    rows=[]
    for length in (3,7,12,18):
        places=primes_upto(100)[:length]
        M=prod(p**length for p in places)
        radius=Fraction(1,32*16**(first+length))
        left,right=shi,slo+radius
        q=M*ceil(4/(right-left))+1
        seed=Fraction(M*(ceil(left*q/M)+1),q)
        assert a<left<seed<right<b and seed.denominator>1
        assert gcd(seed.denominator,M)==1 and seed.numerator%M==0
        assert [floor(state(n+1)+16**n*seed)%16 for n in range(first,first+length)]==[15]*length
        rows.append(dict(length=length,largest_protected_prime=places[-1],
                         reduced_denominator_bits=seed.denominator.bit_length()))
    return rows


def run():
    rows=denominator_rows()
    frozen=[]
    for length in (1,4,13,31):
        t=1-Fraction(1,16**length)
        assert [output(Fraction(0),t,j) for j in range(length)]==[15]*length
        assert output(Fraction(0),t,length)==0
        assert output(Fraction(0),Fraction(0),length)==0
        assert output(Fraction(0),Fraction(0),length,True)==15
        frozen.append(length)
    return dict(prime_witnesses=sum(r["witnessed"] for r in rows),
                excluded_class_checks=sum(r["opposite_class_absent"] for r in rows),
                escaped_denominators=escaped_denominators(),
                rows=rows,repairs=[fix_left_tape(9,4,14),fix_left_tape(53,9,19)],
                frozen_zero_polynomial_F_prefixes=frozen)


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
