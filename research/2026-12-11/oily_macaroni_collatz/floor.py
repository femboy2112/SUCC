"""Exact finite checks of the shrinking floor bound and target cut in FLOOR.md."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import comb
import json


checks = Counter()


def check(name, condition):
    if not condition:
        raise ArithmeticError(name)
    checks[name] += 1


def counts(n):
    R = [1, 2, 4, 8, 16]
    d = F(39, 20)
    check("tail_constants", 3**5 < 2**8 and F(5, 2)**8 < d**8*F(3, 2)**5
          and F(3, 2)**10 < 2**8
          and 6/d+F(5, 2) < 6 and 5 <= d**5/2)
    for i in range(5, n+1):
        # Walk down the exceptional binomial tail from the top.
        j, term, s, power = i, 1, 0, 3**i
        while power > 1 << (i-2):
            s += term
            term = term*j//(i-j+1)
            power //= 3
            j -= 1
        if i <= 48:
            check("two_binomial_counts", s == sum(comb(i, u) for u in range(i+1)
                                                  if 3**u > 2**(i-2)))
        R.append(min(1 << i, R[-1]+i+s))
        check("tail_majorant", R[i] <= 6*d**i and s <= 2*d**i)
    B = [0]*(n+1)
    B[n] = 6*d*(d/2)**n/(1-d/2)
    for j in range(n-1, -1, -1):
        B[j] = B[j+1]+F(R[j+1], 1 << j)
    return R, B


def ceil_scaled(v, scale=10**12):
    return (v.numerator*scale+v.denominator-1)//v.denominator


def path(x, stop):
    u, K, C, prod = x, 0, 0, F(1)
    inputs = set()
    for m in range(1, stop+1):
        if u in inputs or u < x:
            return
        inputs.add(u)
        prod *= F(3*u+1, 3*u)
        t = 3*u+1
        e = (t & -t).bit_length()-1
        C = 3*C+(1 << K)
        K += e
        u = t >> e
        check("product", prod == 1+F(C, 3**m*x))
        check("pullback", (u << K)-C == x*3**m)
        check("wrong_clock", (u << (K+1))-C != x*3**m)
        yield m, u, K, prod


def replay():
    R, B = counts(1024)
    shells, high = [], []
    for k in range(2, 17):
        X = 1 << k
        seen = defaultdict(Counter)
        survivors = Counter()
        for x in range(X+1, 2*X, 2):
            for m, y, K, prod in path(x, 3*k):
                if y >= x and m in (k, 2*k, 3*k):
                    seen[m][y % 3**m] += 1
                    survivors[m] += 1
        shells.append(dict(k=k, at_k_2k_3k=[
            [survivors[m], len(seen[m]), max(seen[m].values(), default=0)]
            for m in (k, 2*k, 3*k)]))
    for x in (1, 3, 27, 97, 703, 871, 6171, 77031, 837799, 2**59-1):
        y = x
        simple = set()
        while y not in simple and len(simple) < 2000:
            simple.add(y)
            y = (3*y+1)//2 if y % 2 else y//2
        for k in range(80):
            check("simple_count", sum(u <= (1 << k) for u in simple) <= R[k])
    for k in (64, 128, 256, 512, 768):
        x = (1 << (k+1))-1
        for m, y, K, prod in path(x, k):
            check("mersenne", K == m and y+1 == 3**m*(1 << (k+1-m)))
            check("linear_product_control", 1-1/prod <= B[k]/3)
            if B[k] < 3:
                check("rational_buffer", prod <= 1/(1-B[k]/3))
        high.append(dict(k=k, B_upper_times_1e12_rounded_up=ceil_scaled(B[k])))
    for i in (10, 100, 1000):
        check("fixed_point_breaks_simple_bound", F(4, 3)**i > 1+i/3)
    # Repeat beats even the uniform D4 product cap for simple lists.
    check("repeat_control", F(4, 3)**1000 > 3**202)
    print(json.dumps(dict(scope="finite witnesses and certified tail bounds",
                          checks=dict(checks), R_16=R[16], cutoff=1024,
                          upper=high, shells=shells,
                          columns=["starts", "occupied", "largest fibre"]),
                     indent=2, sort_keys=True))


if __name__ == "__main__":
    replay()
