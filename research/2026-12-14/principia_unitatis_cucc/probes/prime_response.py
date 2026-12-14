"""BBP median, literal primary phases and matched completed-source controls.
Only Python integer and rational arithmetic. Run without -O.
"""
from fractions import Fraction as F
from math import isqrt, lcm
from itertools import combinations
import json

b = 16


def force(i):
    a = 8*i-7
    r = F(4, a)-F(2, a+3)-F(1, a+4)-F(1, a+5)
    assert r == sum(F(c, a*(a+d)) for c, d in ((6, 3), (4, 4), (5, 5)))
    return r


def orbit(n, seed=F(0)):
    x = [seed]
    for j in range(1, n+1):
        x.append(b*x[-1]+force(j))
    return x


def drop(x):
    t, u = x % 1, (b*x) % 1
    return t*(1-t)-u*(1-u)/(b*b)


def gap(X):
    return 2*sum(drop(x-y) for x, y in combinations(X, 2))/len(X)**2


def good(p):
    if any(p % j == 0 for j in range(2, isqrt(p)+1)):
        return False
    x, j = b % p, 1
    while x != 1:
        x, j = b*x % p, j+1
    return j**3 >= p


def extract(u, p):
    d, r = divmod(u.denominator, p)
    assert r == 0 and d % p
    return u.numerator*pow(d, -1, p) % p


def floor12(x):
    return int(x*10**12 // 1)


def shell(B):
    N = 2*B-1
    U = orbit(N)
    X = U[B:]
    q = [F(1, b**(N-j)) for j in range(B, N+1)]
    L = [F(0)]*B
    for j in reversed(range(B-1)):
        L[j] = (L[j+1]+force(B+j+1))/b
    assert all(L[i] == q[i]*U[N]-X[i] for i in range(B))
    assert 0 < L[0] < F(1, (8*B+1)**2)
    S = sorted(((L[j]-L[i])/(q[j]-q[i]), q[j]-q[i], i, j)
               for i, j in combinations(range(B), 2))
    half = sum(w for _, w, _, _ in S)/2
    total = F(0)
    for d, weight, i, j in S:
        total += weight
        if total >= half:
            break
    assert abs(d) <= F(16, 15)*L[0]
    def objective(t):
        return F(30, 16*B**2)*sum(w*abs(t-v) for v, w, _, _ in S)
    minimum = objective(d)
    # Brute independent bend evaluation on the small shells.
    if B <= 10:
        assert minimum == min(objective(t) for t, *_ in S)
    seed = (d-U[N])/b**N
    Z = orbit(N, seed)[B:]
    assert Z[i] == Z[j] and gap(Z) == minimum
    assert (minimum == 0) == (B == 2)
    actual = gap(X)
    assert minimum < objective(F(0)) < actual
    increment = 256*B**2*lcm(*range(1, 8*N+1))*b**(B-1)*(b**(j-i)-1)
    assert ((actual-minimum)*increment).denominator == 1
    D = 1
    while D < b**N * B**4:
        D *= 3
    R = orbit(N, F(round(seed*D), D))[B:]
    shifted = gap(R)
    assert minimum <= shifted <= minimum+F(15, 32*B**4)
    primes = [p for p in range(4*B+1, 8*B-6, 4) if good(p)]
    checks = 0
    for p in primes:
        for n, (x, r) in enumerate(zip(X, R), start=B):
            u = 4*pow(b, n-1, p) % p
            a = F(u, p)
            assert extract(x, p) == extract(r, p) == u
            assert all((v-a).denominator % p for v in (x, r))
            assert (x+a).denominator % p == 0  # reflected mutation
            checks += 1
    # Exact diagonal vs transverse Green action for a held pair of primes.
    pair = None
    if len(primes) >= 2:
        p, r = primes[0], primes[-1]
        def column(p):
            return [F(4*pow(b, n-1, p) % p, p) for n in range(B, N+1)]
        A, C = column(p), column(r)
        for V in (X, R):
            assert all(((v-a) % 1-(v-c) % 1-(c-a)) % 1 == 0
                       for a, c, v in zip(A, C, V))
            assert gap([a+((v-a) % 1) for v, a in zip(V, A)]) == gap(V)
        pair = [p, r, floor12(gap([a-c for a, c in zip(A, C)]))]
    return dict(B=B, contact=[B+i, B+j], primes=len(primes),
                primary_pairs=checks, raw_gap=floor12(actual),
                min_gap=floor12(minimum), wrong3_gap=floor12(shifted),
                B2_min=floor12(B**2*minimum), transverse=pair)


def matched(m):
    # Formal Dirichlet polynomials at common conductor (2N)^2.
    N = 6**m
    M = 2*N
    a, c = 2**(m+1), 3**m
    eps = isqrt(N)
    assert eps**2 == N
    E = {1: 1, a*a: a, c*c: c, M*M: M}
    H = {**E, N: eps, 2*N: -3*eps, 4*N: 2*eps}
    for D in (E, H):
        # M^s D(s) is invariant under s -> 1-s.
        assert all(F(v*M, n) == D[M*M//n] for n, v in D.items())
    for s in (0, 1):
        assert sum(F(v, n**s) for n, v in E.items()) == sum(
            F(v, n**s) for n, v in H.items())
    assert all(k >= N for k in H.keys()-E.keys())
    assert E.get(N, 0) == 0 and H[N] != H.get(2**m, 0)*H.get(3**m, 0)
    # Real coefficient delta of log derivative at s=8 expressed in
    # formal independent log 2 and log 3 coordinates, no transcendental sign test.
    def derivative(D, p):
        def val(n):
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            return k
        return -sum(F(v*val(n), n**8) for n, v in D.items())/sum(
            F(v, n**8) for n, v in D.items())
    dif = [derivative(H, p)-derivative(E, p) for p in (2, 3)]
    assert all(x < 0 for x in dif)
    return dict(N=N, conductor=M*M, delta_logN_units=-eps//isqrt(N),
                delta_b0_log2_log3=[str(x) for x in dif])


def contact_checks():
    # Orthogonal compact translates at integer log addresses. For v=u+/-T_log(n)u,
    # a contact at log(r) has off-diagonal overlap iff a/b = r.
    def reading(n, r, weight, double_density=False):
        def signed(sign):
            v = {1: 1, n: sign}
            return -2*weight*sum(v[a]*v[d] for a in v for d in v if a == d*r)
        coeff = F(signed(1)-signed(-1), 4)
        # exact sign and squared size in units of the specified log weight
        return (coeff < 0, coeff**2 / r**(2 if double_density else 1))
    assert reading(6, 6, 0) == reading(6, 7, 1) == (False, 0)
    assert reading(6, 6, 1) == (True, F(1, 6))
    assert reading(2, 2, 2) == (True, 2)
    assert reading(2, 2, 1) == (True, F(1, 2))
    assert reading(2, 2, 1, True) == (True, F(1, 4))


if __name__ == '__main__':
    assert __debug__
    assert gap([F(0)]*9) == 0
    assert gap([F(j, 16) for j in range(16)]) == F(85, 512)
    contact_checks()
    print(json.dumps(dict(
        scale="gap entries and transverse[2] floored in 1e-12 units",
        shells=[shell(B) for B in [2, 3, 5, 9, 17, 35, 71, 109]],
        matched=[matched(m) for m in [2, 4, 6]],
    ), indent=2))
