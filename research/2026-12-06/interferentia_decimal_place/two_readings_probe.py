"""Read the physical BBP state back from two rational dilation defects."""
import json
from fractions import Fraction
from math import lcm
from decimal_clock import states


def v5(q):
    def count(x):
        if x == 0:
            raise ValueError("valuation at zero")
        v = 0
        while x % 5 == 0:
            v += 1
            x //= 5
        return v
    return count(q.numerator)-count(q.denominator)


def check():
    horizon = 96
    raw = list(states(25*horizon))
    H = [x / 16**max(n-1,0) for n,x in enumerate(raw)]
    D = [(5*H[5*j]-H[j])/25 for j in range(5*horizon+1)]
    L = 1
    wrong_weight = 0
    for n in range(1,horizon+1):
        assert D[n] > D[n+1]
        for a in range(8*n-7,8*n+1):
            L = lcm(L,a)
        approximation = 16**(n-1)*(Fraction(125,4)*D[5*n]-25*D[n])
        difference = approximation-raw[n]
        assert difference == Fraction(25*16**(n-1),4)*(H[25*n]-H[5*n])
        assert 0 < L*difference < Fraction(25,60*(5*n+1)**2)
        assert (L*raw[n]).denominator == 1
        assert Fraction((L*approximation)//1,L) == raw[n]
        wrong_weight += int(Fraction((L*16**(n-1)*(31*D[5*n]-25*D[n]))//1,L) != raw[n])
    assert wrong_weight == horizon
    terms = 0
    for n in (1,2,3,5,11,25,37,43,73):
        p_power, total = 1, H[n]
        while 5*p_power*n < len(H):
            next_term = 25*p_power*D[p_power*n]
            assert v5(next_term) == 2+2*v5(Fraction(p_power))+v5(Fraction(n))
            total += next_term
            p_power *= 5
            assert total == p_power*H[p_power*n]
            terms += 1
    return dict(exact_original_states_recovered=horizon, wrong_weight_rejections=wrong_weight,
                positive_clock_monotonicity_checks=horizon, finite_boundary_identities=terms, physical_lookahead=25*horizon)


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
