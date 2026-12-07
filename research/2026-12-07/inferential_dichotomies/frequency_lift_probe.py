"""Certify opposite completed responses at the very same finite raw BBP trace."""
import json
from fractions import Fraction
from math import lcm

from real_frequency_probe import depth, forcing


def convergent_above(rational, bound):
    u,v = rational.numerator,rational.denominator
    a0,a1 = 0,1
    q0,q1 = 1,0
    while v:
        term,rem=divmod(u,v)
        a0,a1=a1,term*a1+a0
        q0,q1=q1,term*q1+q0
        if q1>bound:
            return a1,q1
        u,v=v,rem
    raise ValueError("more BBP precision required")


def circle_abs(x):
    rem = x % 1
    return min(rem,1-rem)


def lifts(B,lag):
    end=2*B+lag
    E=1
    raw=[Fraction()]
    for n in range(1,end+1):
        E=lcm(E,8*n-7,8*n-3,4*n-1,2*n-1)
        raw.append(16*raw[-1]+forcing(n))
    places = (5,37,73)
    E=lcm(E,*(p**depth(8*end,p) for p in places))
    # A modest fixed precision fixture uses the same multiplier construction.
    Q=125*37*73
    assert E%Q==0
    H=E//Q
    delta=Fraction(1,16**(2*B)*B**3)
    target_mod=25
    initial_terms=64
    attempts=0
    while True:
        attempts+=1
        partial=sum((forcing(n)/16**(n-1) for n in range(1,initial_terms+1)),Fraction())
        # Remaining true positive BBP terms are less than 5 times 16^(-N).
        real_scale=Fraction(16**lag-1,16)
        x=real_scale*partial
        error=real_scale*5/16**initial_terms
        try:
            a,q=convergent_above((E*x)%1,4/delta)
        except ValueError:
            initial_terms*=2
            continue
        chosen=[]
        for target in (Fraction(),Fraction(1,target_mod)):
            nearest=round(q*(target-H*x))
            m=(nearest*pow(a,-1,q))%q
            L=H+m*E
            paid=circle_abs(L*x-target)+L*error
            chosen.append((L,paid))
        if max(err for _,err in chosen)<delta:
            break
        initial_terms*=2
    first,second=(x[0] for x in chosen)
    assert first!=second and first%E==second%E==H
    for n in range(B,2*B):
        value=raw[n+lag]-raw[n]
        for j in (1,2,3):
            assert (j*first*value)%1 == (j*second*value)%1 == (j*H*value)%1
            assert j*16**n*max(err for _,err in chosen) < Fraction(j,B**3)
    # Exact equispaced law of the completed benchmark. End effects remain.
    period=5
    for start in range(B,2*B-period+1,period):
        orbit=[pow(16,n,target_mod) for n in range(start,start+period)]
        assert sorted(orbit)==[1,6,11,16,21]
    # Replacing the distributed lift by the locked lift fails its own target.
    assert circle_abs(first*x-Fraction(1,target_mod))-first*error>delta
    return dict(B=B,lag=lag,exact_raw_character_comparisons=3*B,
                pi_prefix_terms=initial_terms,precision_rounds=attempts,
                frequency_bits=[L.bit_length() for L,_ in chosen],
                endpoint_error_scaled_by_16_to_2B_less_than=f"1/{B**3}",
                complete_benchmark_cycles=B//period)


if __name__=='__main__':
    print(json.dumps([lifts(B,lag) for B,lag in ((42,1),(73,3),(149,16))],indent=2))
