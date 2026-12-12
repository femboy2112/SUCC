"""Y1 and Y3 finite checks. The p=2 partial sum uses only the constructed subset."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json


checks = Counter()


def check(key, ok):
    if not ok:
        raise ArithmeticError(key)
    checks[key] += 1


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def test(word, b, r, X, holdout=False):
    m, s = len(word), sum(word)
    c = sum(2**j*3**sum(word[j+1:]) for j in range(m) if word[j])
    q = 3**(s+r)
    D = 2*q
    e0 = 2*m+4
    Y = (pow(2, -m, q)*(3**s*b+c)) % q
    powers = {pow(2, e, 3*q): e for e in range(e0, e0+D)}
    check("unit_order", len(powers) == D and pow(2, D, 3*q) == 1)
    values, odd, exps = Counter(), set(), set()
    for v in range(1, 4*X+1):
        if not v % 3:
            continue
        e = powers[(1+3*Y)*pow(v, -1, 3*q) % (3*q)]
        exps.add(e)
        y, rem = divmod((v << e)-1, 3)
        n, rem2 = divmod((y << m)-c, 3**s)
        check("positive_congruence", rem == rem2 == 0 and n > 0 and n % 3**r == b)
        z = n
        for bit in word:
            check("parity", z % 2 == bit)
            z = T(z)
        check("literal_mark", z == y and n <= (v << (m+e0+D-1)))
        if holdout:
            check("halving_block", T(y) == v << (e-1))
        else:
            for _ in range(e):
                z = T(z)
            check("literal_unit", z == v)
        values[n] += 1
        if v % 2:
            check("odd_unique", n not in odd and (3*y+1) & -(3*y+1) == 2**e)
            odd.add(n)
    if X*4 >= 3*q:
        check("shortened_bank_misses", e0+D-1 in exps)
    check("bounded_multiplicity", max(values.values()) <= D)
    if not holdout:
        L = 1 << (m+e0+D-1)
        right = F(3, 4*D*(4*L)**2)*sum(F(1, z*z) for z in range(1, X+1))
        check("finite_weight", sum(F(1, n*n) for n in values) >= right)
    return max(values.values()), max(n.bit_length() for n in values)


if __name__ == "__main__":
    max_mult = 0
    for m in range(5):
        for word in product(range(2), repeat=m):
            for r in range(3):
                for b in range(3**r):
                    mult, _ = test(word, b, r, 12)
                    max_mult = max(mult, max_mult)
    check("all_unit_collision", max_mult > 1)
    holdouts = [test(tuple(map(int, w)), b, r, 7, True)
                for w, b, r in [("111111", 7, 2), ("10001110110", 4, 2),
                                 ("0100100010001000", 62, 4)]]
    print(json.dumps(dict(checks=dict(checks), max_multiplicity=max_mult,
                          held_out_multiplicity_bits=holdouts,
                          scope="exact Y1 and finite weight controls only"),
                     indent=2, sort_keys=True))
