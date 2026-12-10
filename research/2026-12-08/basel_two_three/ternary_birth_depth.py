"""Ternary birth gaps and true p-primary depths on the projected BBP source."""
import json
from fractions import Fraction


LANES = ((1,4), (4,-2), (5,-1), (6,-1))


def valuation(n):
    if not n:
        raise ValueError("zero has no finite valuation")
    order = 0
    while n % 3 == 0:
        n //= 3
        order += 1
    return order


def depths(last):
    scale = 1
    order = 0
    while scale <= 8*last:
        scale *= 3
        order += 1
    modulus = 3*scale
    state = 0
    result = [0]
    for n in range(1, last+1):
        state *= 16
        for j, w in LANES:
            address = 8*(n-1)+j
            v = valuation(address)
            unit = address // (3**v)
            state += 15*w*(scale//(3**v))*pow(unit,-1,modulus)
        state %= modulus
        result.append(max(0,order-valuation(state)) if state else 0)
    return result


def exact_comparison(data):
    state = Fraction()
    for n in range(1,129):
        state = 16*state + sum(Fraction(w,8*(n-1)+j) for j,w in LANES)
        assert valuation((15*state).denominator) == data[n]
        if n==1:
            assert state == Fraction(47,15)
    assert data[:3] == [0,0,1]


def gap_word(q):
    births = sorted((c*pow(8,-1,q))%q for c in (7,4,3,2))
    return births, [b-a for a,b in zip(births,births[1:]+[q+births[0]])]


def main():
    data = depths(131071)
    exact_comparison(data)
    for a in range(1,10):
        q = 3**(a+1)
        u, rem = divmod(q,8)
        births,gaps = gap_word(q)
        expected = [3*u,u,u,3*u+1] if rem==1 else [u+1,u,3*u+1,3*u+1]
        assert gaps==expected
        for n in range(1,len(data)):
            if n%q in births:
                assert data[n]>=a or data[n-1]>=a
            else:
                assert (data[n]>=a)==(data[n-1]>=a)
        higher,higher_gaps = gap_word(243*q)
        assert all(pos%q in births for pos in higher)
        assert min(higher_gaps)>=30*q
    rows = []
    for b in (257,1024,4096,16384,65536):
        vals = data[b:2*b]
        counts = [vals.count(a) for a in range(max(vals)+1)]
        rows.append({"B":b,"depth_histogram_starting_at_zero":counts,
                     "sum_depth":sum(vals),"tripling_depth_drop_count":b-counts[0]})
    print(json.dumps({"exact_rational_prefix":128,"independent_birth_levels":9,
                      "last_clock":len(data)-1,"shells":rows},indent=2))


if __name__ == "__main__":
    main()
