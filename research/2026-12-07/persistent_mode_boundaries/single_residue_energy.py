"""Exact Riesz register controls. Finite polynomial arithmetic and a rational orbit."""
from collections import defaultdict
from fractions import Fraction
from itertools import product
import json


def multiply(left, right):
    out = defaultdict(Fraction)
    for i, x in left.items():
        for j, y in right.items():
            out[i+j] += x*y
    return {k: v for k, v in out.items() if v}


def add_in_place(left, right):
    for k, v in right.items():
        left[k] = left.get(k, 0) + v


def polynomial_controls():
    b, t = 16, Fraction(1, 4)
    a = 1 + t*t/2
    cases = signed_terms = collisions = 0
    for h in (1, 2, -5, 43):
        base = {0: Fraction(1)}
        for length in range(1, 7):
            full = multiply(base, {0: 1, h*b**(length-1): t/2, -h*b**(length-1): t/2})
            assert sum(x*x for x in full.values()) == a**length
            routed = {h+b*k for k in base}
            digit_set = {h*(1+b*sum(e*b**i for i, e in enumerate(word)))
                         for word in product((-1, 0, 1), repeat=length-1)}
            assert routed == digit_set and len(routed) == 3**(length-1)
            assert all(k % b == h % b for k in routed)
            assert max(map(abs, routed)) == abs(h)*(1+b*(b**(length-1)-1)//(b-1))
            telescope = {0: Fraction(1)}
            for j in range(length):
                shift = b**(length-1-j)
                term = {-h*shift: t/2, h*shift: t/2}
                for i in range(j):
                    stride = h*b**(i+1)*shift
                    term = multiply(term, {0: 1, -stride: t/2, stride: t/2})
                add_in_place(telescope, term)
            assert telescope == full
            # Dropping the b-clock routes the product into wrong residue classes.
            collisions += len({h+k for k in base} - routed)
            cases += 1
            signed_terms += len(routed)
            base = full
    assert collisions
    return {'polynomial_identities': cases, 'routed_character_checks': signed_terms,
            'missing_radix_shift_off_support': collisions}


def clock_controls():
    # The chronological identity holds for any real bounded observable.
    # A rational sawtooth gives an independent test of the finite endpoint cost.
    b, t = 16, Fraction(1, 4)
    checks = detectable = 0
    for modulus in (7, 13, 17, 43):
        # An exact bounded real observable on a finite rational orbit.
        values = [Fraction(2*pow(b, n, modulus), modulus)-1 for n in range(150)]
        for first, nrows in ((1, 11), (7, 23), (19, 47)):
            for length in range(1, 7):
                def value(n, j):
                    prob = Fraction(1)
                    for k in range(j):
                        prob *= 1+t*values[n+k]
                    return prob
                block = range(first, first+nrows)
                lhs = sum(value(n, length)-1 for n in block)
                exact = Fraction(0)
                aligned = Fraction(0)
                for j in range(length):
                    lag = length-1-j
                    exact += t*sum(values[n+lag]*value(n+lag+1, j) for n in block)
                    aligned += t*sum(values[n]*value(n+1, j) for n in block)
                assert exact == lhs
                assert abs(exact-aligned) <= 2*t*length**2*(1+t)**length
                checks += 1
                detectable += (exact != aligned)
    assert detectable
    return {'finite_shell_clock_checks': checks, 'omitted_endpoint_differences': detectable}


if __name__ == '__main__':
    print(json.dumps({'polynomials': polynomial_controls(), 'clocks': clock_controls()}, indent=2))
