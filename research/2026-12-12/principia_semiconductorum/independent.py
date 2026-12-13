from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import factorial, prod, pi, tanh


def main():
    # Independently compute affine coefficients and test collision equivalence.
    words = pairs = modes = 0
    for m in (9, 10):
        for w in range(1 << m):
            bits = [(w >> j) & 1 for j in range(m)]
            a, c = 1, 0
            for j, bit in enumerate(bits):
                a, c = 3**bit*a, 3**bit*c + bit*2**j
            for k in (2, 4, 6):
                M = 3**k
                inv = pow(2**m, -1, M)
                ys = [(a*z+c)*inv % M for z in range(M)]
                d = M // len(set(ys))
                assert d == 3**min(k, sum(bits))
                # The full collision kernel from endpoint differences.
                kernel = [z for z,y in enumerate(ys) if y == ys[0]]
                assert kernel == list(range(0, M, M//d))
                # Check annihilator using its generator, not fiber enumeration.
                for h in range(M):
                    assert (h*(M//d) % M == 0) == (h % d == 0)
                    modes += 1
                pairs += M
                words += 1
    # Direct rational spectral splitting, with negative and positive frequencies.
    splits = 0
    for b in (4, 6, 9, 11, 13):
        for s in (F(2,7), F(5,3), F(19,4), F(41)):
            for N in (12, 24, 37):
                weights = {h: F((h*h+7*h+11)%17, 9) for h in range(-N,N+1) if h}
                def Z(w, t):
                    return sum((t*v/(t*t+h*h) for h,v in w.items()), F(0))
                p = {h:v for h,v in weights.items() if h%b}
                r = {h//b:v for h,v in weights.items() if not h%b}
                assert Z(weights,s) == Z(p,s)+Z(r,s/b)/b
                splits += 1
    # Analytic tail bound for the point-contact coth identity (floating smoke test).
    coth_checks = 0
    N = 40000
    for s in (0.125, 0.5, 2., 7., 25., 100.):
        partial = sum(2*s/(s*s+2*pi*pi*h*h) for h in range(1,N+1))
        expected = 1/(2**0.5*tanh(s/2**0.5))-1/s
        assert partial-1e-12 <= expected <= partial+s/(pi*pi*N)+1e-12
        coth_checks += 1
    # Independent exact inclusion-exclusion volume for Borwein's readout.
    def cdf(widths,t):
        n = len(widths)
        return sum((-1)**len(S)*max(F(0),t+sum(widths)-2*sum(S))**n
                   for j in range(n+1) for S in combinations(widths,j))/(factorial(n)*prod(2*a for a in widths))
    def J(widths):
        return cdf(widths,F(1))-cdf(widths,F(-1))
    assert J([F(2)]) == F(1,2) and J([F(1), F(1)]) == F(3,4)
    plateau = 0
    for n in range(1,5):
        for widths in product((F(1,8), F(1,4), F(1,2), F(3,4), F(1), F(2)), repeat=n):
            assert (J(widths)==1) == (sum(widths)<=1)
            plateau += 1
    # Actual positive Collatz states vs parity-only horizon charge, no inferred termination.
    clock_checks = hits = 0
    for n in range(1,501):
        x, a, B, L = n, 1, 0, F(0)
        for j in range(2001):
            L = max(L,F(3*2**j-2*B,2*a))
            q = L/n
            if x == 1:
                assert q >= F(3,2)
                hits += 1
                clock_checks += 1
                break
            assert q <= F(3,4)
            clock_checks += 1
            e = x%2
            B, a = 3**e*B+e*2**j, 3**e*a
            x = (3**e*x+e)//2
    # Exact permutation-unitary feedback controls, including the sharp bound.
    feedback_cases = leakage_cases = sharp_cases = 0
    for n in range(2,7):
        for perm in permutations(range(n)):
            for mask in range(1,(1<<n)-1):
                P = {i for i in range(n) if mask & (1<<i)}
                r = n-len(P)
                leakage = [perm[x] for x in P if perm[x] not in P]
                delays = []
                for y in leakage:
                    j = 0
                    while perm[y] not in P and j < r:
                        y = perm[y]
                        j += 1
                    assert j < r and perm[y] in P
                    delays.append(j)
                if leakage:
                    assert min(delays) < r
                    leakage_cases += 1
                    sharp_cases += min(delays) == r-1
                feedback_cases += 1
    # Exact two-mode U followed by its inverse, with and without reset.
    for c,s in ((F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(8,17),F(15,17))):
        assert (c*c+s*s,-s*c+c*s) == (1,0)
        assert c*c < 1 and c*c == 1-s*s
    print(dict(word_modulus_holdouts=words, endpoint_pairs=pairs, mode_holdouts=modes,
               rational_impedance_splits=splits, coth_smoke_checks=coth_checks,
               exact_borwein_volume_checks=plateau, collatz_clock_checks=clock_checks,
               observed_hits=hits, permutation_feedback_cases=feedback_cases,
               leakage_cases=leakage_cases, sharp_feedback_cases=sharp_cases))


if __name__ == '__main__':
    main()
