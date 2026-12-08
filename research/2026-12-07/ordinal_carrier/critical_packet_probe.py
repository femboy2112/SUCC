"""Exact adaptive and common-grade BBP packet return controls."""
import json
from fractions import Fraction
from functools import cache
from math import lcm

CASES = (8,16,32,48,60,63,64,65,76,80,95,96)
TAPS = ((1,4), (4,-2), (5,-1), (6,-1))


def grade(n):
    return 4*n-(n.bit_length()-1)//2


def literal_states():
    states = [Fraction(0)]
    for n in range(1,max(CASES)+1):
        force = sum(Fraction(w,8*(n-1)+j) for j,w in TAPS)
        states.append(16*states[-1]+force)
    return states


@cache
def coefficients(j):
    # After dividing by 2^(j+3), these multiply x^(j+k).
    choose = 1
    row = []
    for k in range(j+2):
        row.append((-1)**k*choose*2**(j+1-k))
        choose = choose*(j+1-k)//(k+1)
    row[-1] -= 1
    return row


MAX_GRADE = max(map(grade,CASES))
DEN = lcm(*range(1,8*max(CASES)+2*MAX_GRADE+3))
UNITS = [0]+[DEN//i for i in range(1,8*max(CASES)+2*MAX_GRADE+3)]


@cache
def packet_moment(M,h):
    # Sum all grades j<M. DEN clears the integral of every monomial.
    numerator = 0
    for j in range(M):
        n_j = sum(c*UNITS[h+j+k+1] for k,c in enumerate(coefficients(j)))
        numerator = 2*numerator+n_j
    return Fraction(numerator,DEN*2**(M+2))


def compiled(n,M):
    return 16**n*packet_moment(M,0)-packet_moment(M,8*n)


def run():
    states = literal_states()
    errors = {n:states[n]-compiled(n,grade(n)) for n in CASES}
    for e in errors.values():
        assert Fraction(1,40)<e<Fraction(1,8)
    # A regular step, the jump between scales, and a true 16-step return.
    same = errors[65]-errors[64]
    jump = errors[64]-errors[63]
    adaptive_16 = errors[80]-errors[64]
    common_16 = states[80]-compiled(80,grade(64))-errors[64]
    crossing_16 = errors[76]-errors[60]
    assert abs(same)<Fraction(1,100) and jump>Fraction(1,40)
    assert abs(adaptive_16)<Fraction(1,50) and crossing_16>Fraction(1,40)
    assert common_16>2**50
    # First grades and exact positive values from the separate two-loop expression.
    for j in range(10):
        for x in (Fraction(1,5),Fraction(2,3),Fraction(1)):
            bare = sum(c*x**(j+k) for k,c in enumerate(coefficients(j)))/2**(j+3)
            u,v = x-x*x/2,x*x/2
            direct = (1-x)/4*sum(u**k*v**(j-k) for k in range(j+1))
            assert bare == direct
    # The asymptotic tolerance is never used to accept a ledger or decide a seam.
    return dict(grade_checks=30,real_comparisons=len(errors),
                state_error_display={n:float(e) for n,e in errors.items()},
                regular_step_display=float(same),scale_crossing_display=float(jump),
                adaptive_lag16_display=float(adaptive_16),
                crossing_lag16_display=float(crossing_16),
                common_grade_lag16_exceeds=2**50)


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
