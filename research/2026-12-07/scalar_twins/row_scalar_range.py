"""Exact controls for row reweighting, finite alphabets and local height."""
from fractions import Fraction as Q
from itertools import product
from math import ceil, gcd
from functools import cache
import json


@cache
def raw(n):
    return sum(Q(c,8*n+j) for j,c in zip((1,4,5,6),(4,-2,-1,-1)))


def weight(n):
    return raw(n)/16**n


def close_rational_endpoint():
    # Read the four-tap series directly. The upper bound uses |r_n|<=8.
    high=110
    reference=sum(weight(n) for n in range(high+1))
    width=Q(8,15*16**high)
    pi_lo,pi_hi=reference,reference+width
    target=Q(round(reference*16**18),16**18)
    current=0
    schedule=[]
    for n in range(2,11):
        eps=Q(1,2**(n+1)**2)
        next_eps=Q(1,2**(n+2)**2)
        guard=(37*73*43)**(n-1)
        scale=weight(n)
        capacity=weight(n+1)*next_eps
        denominator=guard*ceil(64*scale/capacity)+1
        numerator=guard*round((target-reference-current)*denominator/(scale*guard))
        if numerator==0:
            numerator+=guard
        shift=Q(numerator,denominator)
        assert 0<abs(shift)<eps and shift.denominator*eps>guard
        assert gcd(shift.denominator,guard)==1 and shift.numerator%guard==0
        current+=scale*shift
        assert max(abs(target-current-p) for p in (pi_lo,pi_hi))<capacity/2
        schedule.append(dict(clock=n,denominator_bits=shift.denominator.bit_length()))
    return schedule


def alphabet_tests():
    checks=0
    for t,n,m in product((0,1,3),(8,16,64,257,1024),(15,16,17,18)):
        v=lambda idx: weight(idx)/(idx+1)**t
        ratios=sum(v(n+j)/v(n) for j in range(1,9))
        lo,hi=(m-1)*ratios,(m-1)*(ratios+v(n+8)/(15*v(n)))
        assert lo<hi
        if m<=16:
            assert hi<1
        if m>=17 and n>=257:
            assert lo>1
        checks+=1
    # Check lower separation of all level-3 endpoints for the critical 16 letters.
    weights=[weight(n)/(n+1) for n in range(43,46)]
    partials=sorted(sum(val*w for val,w in zip(row,weights))
                    for row in product(range(16),repeat=3))
    assert min(b-a for a,b in zip(partials,partials[1:]))==weights[-1]
    return checks


def frozen_window():
    # Exact phase coupling for the Fourier proof, without evaluating trig.
    # Pick theta in [1/40,1/2], and compare polynomial-envelope weights to a frozen block.
    rows=[]
    for t in (0,2):
        for n in (256,4096,65536):
            # Strip the common radix factors to avoid allocating 16^n.
            amp=lambda k: raw(k)/(k+1)**t
            length=2 if n<=4096 else 3
            theta=Q(1,7)
            errors=[theta*16**j*(amp(n-j)/amp(n)-1) for j in range(length)]
            assert min(errors)>=0
            # Each coupled digit contributes at most 15 times its coefficient error.
            worst=15*sum(errors)
            assert worst<150*16**length*length/n
            exact_grid=16**length
            assert sum(16**j*15 for j in range(length))==exact_grid-1
            rows.append(dict(clock=n,power=t,digits=length,
                             grid_cardinality=exact_grid,
                             max_phase_error_upper_ppm=ceil(10**6*worst)))
    # Three frozen coefficients 1,16,256 sum to 0 mod 7. Uniform marginals
    # coupled by copying one digit concentrate at one residue, unlike the grid.
    independent=[0]*7
    copied=[0]*7
    for digits in product(range(16),repeat=3):
        independent[sum(a*16**j for j,a in enumerate(digits))%7]+=1
    for a in range(16):
        copied[a*(1+16+256)%7]+=1
    assert max(independent)-min(independent)==1 and copied==[16,0,0,0,0,0,0]
    return dict(windows=rows, independent_mod7=independent, copied_mod7=copied)


if __name__=="__main__":
    print(json.dumps(dict(rational_replay=close_rational_endpoint(),
                          alphabet_checks=alphabet_tests(),separated_grid_size=4096,
                          fourier_grid_controls=frozen_window()),indent=2))
