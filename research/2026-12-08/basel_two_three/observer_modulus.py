"""Check transverse BBP cylinder norms, parity density and successor quadrature."""
from fractions import Fraction as F
from functools import reduce
from math import gcd, isqrt
import json

LANES = ((1, 4), (4, -2), (5, -1), (6, -1))


def valuation(a, p):
    if not a:
        return float("inf")
    if isinstance(a, F):
        return valuation(a.numerator, p) - valuation(a.denominator, p)
    a, v = abs(a), 0
    while not a % p:
        v += 1
        a //= p
    return v


def fold(modulus, n=0):
    numerators = [0] * modulus
    # Reverse traversal builds the source polynomial without a modular inverse.
    radial = 1
    for r in reversed(range(modulus)):
        for j, w in LANES:
            numerators[(8*(n+r)+j) % modulus] += radial*w
        radial *= 16
    return numerators, radial-1


def birth(p):
    e = next(i for i in range(1,p) if pow(16,i,p) == 1)
    for u in (1,2,4,8):
        index = e*u
        first = 1 - pow(2,index,p) if index % 2 else (1 - pow(2,index//2,p))**2
        real, imag = 1, 0
        for _ in range(index):
            real, imag = (real-imag) % p, (real+imag) % p
        second = 1 - 2*real + pow(2,index,p)
        if first*second % p == 0:
            return e,index
    raise AssertionError(("pole order not found", p))


def local_cell(p, k, d, n, parity, address):
    q = p**k
    indices = [(w, ((address-j)*pow(8, -1, q)-n) % q)
               for j,w in LANES if j % d == parity]
    return F(sum(w*16**(q-1-r) for w,r in indices),16**q-1)


def main():
    primes = [p for p in range(3,100)
              if all(p % i for i in range(2,isqrt(p)+1))]
    thresholds = {p:birth(p) for p in primes}
    norm_checks = 0
    shifted = 0
    for modulus in range(2,131):
        nums, den = fold(modulus)
        assert not sum(nums)
        observed = den // reduce(gcd, nums, den)
        for p,(_,threshold) in thresholds.items():
            expected = valuation(den,p) if modulus%threshold==0 else 0
            assert valuation(observed,p) == expected
            norm_checks += 1
        if modulus in (2,4,7,9,10,16,28,36,99,127):
            n=29
            actual, denominator = fold(modulus,n)
            assert denominator == den
            assert all(actual[(8*n+a)%modulus] == val for a,val in enumerate(nums))
            shifted += modulus
    assert thresholds[43] == (7,28)
    assert thresholds[37] == thresholds[73] == (9,9)
    assert thresholds[3][1]==4 and thresholds[5][1]==2

    density_checks = 0
    direct_cells = 0
    for p in (3,5):
        for d in (1,2,4,8):
            for n in (0,11):
                for b in range(d):
                    for a in (-11,0,19):
                        last = None
                        for k in range(5):
                            q=p**k
                            value = local_cell(p,k,d,n,b,a)
                            if k<=2:
                                nums,den=fold(d*q,n)
                                location=next(x for x in range(b,d*q,d) if (x-a)%q==0)
                                assert value==F(nums[location],den)
                                direct_cells+=1
                            if d==2:
                                if p==3:
                                    assert valuation(value,p)>=0
                                else:
                                    assert valuation(value,p)==-k-1
                            if k:
                                assert valuation(q*value-last,p)>=k-1
                                density_checks+=1
                            last=q*value

    tested=0
    for q in (1,2,3,5,7,13,16,25,27,49):
        for j,w in LANES:
            n=3
            nums,den=fold(8*q,n)
            weights=[16**r*F(nums[(8*(n+r)+j)%(8*q)],den) for r in range(q)]
            assert len(set(weights))==1 and weights[0]!=0
            assert sum(v*F(2*r+1,2)**2 for r,v in enumerate(weights))/sum(weights)==F(q*q,3)-F(1,12)
            assert F(sum(r*(r+1)//2 for r in range(q)),2*q)==F(q*q,12)-F(1,12)
            u=F(1,4)
            twin=sum((F(2*r+1,2)**2+u*u) for r in range(q))/q
            assert twin == F(q*q,3)-F(1,12)+u*u
            tested+=1
    print(json.dumps({
        "odd_prime_modulus_norm_checks":norm_checks,
        "moduli_in_norm_scan":[2,130],
        "shifted_clock_cell_checks":shifted,
        "single_cell_inverse_vs_direct":direct_cells,
        "density_successive_precision_checks":density_checks,
        "exact_quadrature_and_changed_two_node_tests":tested,
        "radix_order_and_first_bad_modulus":{str(p):list(thresholds[p]) for p in (3,5,7,17,37,43,73)},
        "parity_modulus_2":[str(F(i,15)) for i in (-3,3)],
    },indent=2))


if __name__ == "__main__":
    main()
