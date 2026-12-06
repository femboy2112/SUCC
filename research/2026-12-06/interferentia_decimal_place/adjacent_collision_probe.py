"""Exact adjacent collisions of single-state local depth and significand words."""
import json
from fractions import Fraction

TAPS = ((1, 4), (4, -2), (5, -1), (6, -1))


def depth_2(x):
    return (x & -x).bit_length()-1


def depth_5(x):
    v = 0
    while x % 5 == 0:
        x //= 5
        v += 1
    return v


def shell(n):
    power, k = 1, 0
    while power*5 <= 8*n:
        power *= 5
        k += 1
    return k


def residue(x, modulus):
    return x.numerator*pow(x.denominator, -1, modulus) % modulus


def dyadic_state(n, bits):
    modulus = 2**bits
    state = 0
    for shift in range(min(n, (bits+3)//4)):
        clock = n-shift
        a = 120*clock**2-89*clock+16
        b = (2*clock-1)*(4*clock-1)*(8*clock-7)*(8*clock-3)
        state += 16**shift*a*pow(b, -1, modulus)
    return state % modulus


def compatible(u, bits):
    m = 16*u
    return dyadic_state(m, bits+4)//16 == dyadic_state(m-1, bits)


def root_residue(bits):
    u = 1
    for j in range(2, bits+1):
        candidates = [v for v in (u, u+2**(j-1)) if compatible(v, j)]
        assert len(candidates) == 1
        u = candidates[0]
    return u


def quiet(m, digits):
    k = shell(m)
    if shell(m-1) != k or k < max(2, digits):
        return False
    threshold = 5**(k-max(2,digits)+1)
    return all((8*m-8+j) % threshold != 0 for j, _ in TAPS)


def local_word(selected, n, a, b):
    source = selected / 16**(n-1)
    denominator = source.denominator
    d = depth_2(denominator)-depth_2(source.numerator)
    k = depth_5(denominator)-depth_5(source.numerator)
    assert d >= 0 and k >= 1
    return (d, k, residue(2**d*source, 2**a), residue(5**k*source, 5**b))


def main():
    examples = []
    for a, b in ((1,1), (3,2), (5,3), (7,4), (9,4)):
        u = root_residue(a)
        period = 2**a
        m = 16*u
        while not quiet(m, b):
            m += 16*period
        assert compatible(m//16, a)
        # An adjacent odd u outside the chosen class still matches the depths.
        rival = m+32 if a>1 else None
        if rival:
            assert not compatible(rival//16, a)
        examples.append((m, a, b))
    requested = {n+d for n, _, _ in examples for d in (-1,0)}
    saved = {}
    state = Fraction(0)
    for n in range(1, max(requested)+1):
        # Independent literal source, without the local digit or inverse oracle.
        state = 16*state + sum(Fraction(w, 8*n-8+j) for j,w in TAPS)
        if n in requested:
            saved[n] = state
    rows = []
    for m,a,b in examples:
        x,y = saved[m-1], saved[m]
        lhs, rhs = local_word(x,m-1,a,b), local_word(y,m,a,b)
        assert lhs == rhs
        delta = y-x
        assert depth_5(delta.denominator)-depth_5(delta.numerator) == lhs[1]-1
        assert x % 1 != y % 1
        rows.append(dict(upper_clock=m, two_digits=a, five_digits=b,
                         depths=list(lhs[:2]), significand_words=list(lhs[2:])))
    checks = 0
    for a in range(1,9):
        r = root_residue(a)
        for u in range(1, 2**a+1, 2):
            assert compatible(u,a) == (u==r)
            checks += 1
    return dict(dyadic_class_checks=checks, literal_collisions=rows)


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
