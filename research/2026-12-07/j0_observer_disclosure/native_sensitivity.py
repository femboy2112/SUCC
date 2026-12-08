"""Finite comparisons in the uncalibrated-turn family, using exact fractions."""
from fractions import Fraction as F
from itertools import product
import json


def value(a, t):
    return 4*(1-t)/((1+(a-1)*t*t)*(1-t+a*t*t))


def run():
    cases = 0
    for denom in range(2, 24):
        for num in range(1, denom+1):
            a = F(num, denom)
            if a < F(1, 3):
                continue
            for j in (2, 5, 11, 27):
                t = F(1, 2**j)
                q = 1 - t + a*t*t
                n = 1 + (a-1)*t*t
                h = value(a,t)
                assert n*q*(h-4)/(4*t*t) == 1-2*a+(a-1)*t-a*(a-1)*t*t
                assert abs(a-F(1,2)) <= abs(h-4)/(8*t*t)+t/3
                if a == F(1,2):
                    p = 4-2*t**3-t**4-t**5
                    assert h == 16*p/(16-t**8)
                    assert abs((h-4)/t**3) <= 4
                cases += 1
    banks = 0
    for B, L in product((3, 8, 19, 41), (4, 16)):
        t = F(1,4*B*(L+1))
        error = t*t/B
        eligible = {F(p,q) for q in range(1,B+1) for p in range(q+1)
                    if F(1,3)<=F(p,q)<=1 and abs(value(F(p,q),t)-4)<=L*t**3+error}
        assert eligible == {F(1,2)}
        banks += 1
    for k in (0, 1, 8, 16, 29, 43, 73, 65543):
        d = 8*k+4
        kick = F(1,d)-F(2,d+1)+F(1,d+2)
        assert kick == F(2,d*(d+1)*(d+2)) and kick>0
        assert (4*kick).numerator%2 and (4*kick).denominator%2
    rival = F(3,4)
    native_gain = [abs((value(rival,t)-4)/t**3) for t in (F(1,1024), F(1,2048))]
    assert native_gain[1] > F(199,100)*native_gain[0]
    return {"scale_comparisons":cases, "bounded_rational_banks":banks,
            "different_grammar_odd_unit_checks":8, "rival_doubled_gain_exceeds":"199/100"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
