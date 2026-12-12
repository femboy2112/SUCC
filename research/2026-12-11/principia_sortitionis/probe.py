"""Exact stdlib checks for PRINCIPIA SORTITIONIS; no pi digits are inputs."""
from fractions import Fraction as Q
from math import factorial

C = (4, 4, 4, 2, 1)
F = {0: Q(4), 3: Q(-2), 4: Q(-1), 5: Q(-1)}
D = {0: Q(1), 8: Q(-1, 16)}
A = Q(1, 2)


def mul(p, q):
    out = {}
    for i, x in p.items():
        for j, y in q.items():
            out[i+j] = out.get(i+j, Q()) + x*y
    return out


def integral(p, e=0, a=A):
    return sum((v*a**(i+e+1)/(i+e+1) for i, v in p.items()), Q())


def inner(p, q):
    return integral(mul(p, q))


def solve(M, y):
    aug = [list(row)+[v] for row, v in zip(M, y)]
    n = len(aug)
    for i in range(n):
        j = next(j for j in range(i, n) if aug[j][i])
        aug[i], aug[j] = aug[j], aug[i]
        t = aug[i][i]
        aug[i] = [v/t for v in aug[i]]
        for j in range(n):
            if j != i:
                t = aug[j][i]
                aug[j] = [x-t*z for x, z in zip(aug[j], aug[i])]
    return [row[-1] for row in aug]


def direction(d):
    basis = [{i+j: v for j, v in D.items()} for i in range(d)]
    weights = solve([[inner(x, y) for y in basis] for x in basis],
                    [inner(x, F) for x in basis])
    p = dict(F)
    for x, w in zip(basis, weights):
        for i, v in x.items():
            p[i] = p.get(i, Q()) - w*v
    norm = inner(F, p)
    assert norm > 0
    p = {i: v/norm for i, v in p.items() if v}
    dp = mul(D, p)
    bound = sum((abs(v)*A**i for i, v in dp.items()), Q())
    return p, dp, max(Q(1), bound)


def q(k, j):
    return Q(1, (8*k+j+1)*(8*k+j+2))


def forcing(k):
    return Q(4, 8*k+1)-Q(2, 8*k+4)-Q(1, 8*k+5)-Q(1, 8*k+6)


def positive(k):
    return sum((c*q(k, j) for j, c in enumerate(C)), Q())


def frac(x):
    return x % 1


def pi_box(tol):
    n, total = 0, Q()
    while True:
        error = Q(16, 16**n*(8*n+1)*(8*n+2))
        if error < tol:
            return total, total+error
        total += forcing(n)/16**n
        n += 1


def machin_box(n):
    def atan(b):
        s = sum((Q((-1)**k, (2*k+1)*b**(2*k+1)) for k in range(n)), Q())
        t = s+Q((-1)**n, (2*n+1)*b**(2*n+1))
        return min(s, t), max(s, t)
    a, b = atan(5)
    c, d = atan(239)
    return 16*a-4*d, 16*b-4*c


def clock_tail(n, extra=12):
    s = sum((forcing(n+k)/16**(k+1) for k in range(extra)), Q())
    return s, s+Q(1, 16**extra*(8*(n+extra)+1)*(8*(n+extra)+2))


def threshold(word, n):
    """Conditional acceptance interval of a nonzero depth-n hex prefix."""
    digits = [(word//16**(n-1-k)) % 16 for k in range(n)]
    k = next(i for i, v in enumerate(digits) if v)
    mark = digits[k]-1
    j = next(j for j in range(5) if mark < sum(C[:j+1]))
    scale = 16**(n-k-1)
    suffix = word % scale
    return max(Q(), min(Q(1), scale*q(k, j)-suffix))


def main():
    counts = dict(forcing=0, prefix=0, boundary=0, moments=0, shadow=0, controls=0)
    for k in range(256):
        assert positive(k) == forcing(k)
        assert 0 < positive(k) <= Q(15, (8*k+1)*(8*k+2))
        counts['forcing'] += 2
    for n in range(1, 5):
        vals = [threshold(w, n) for w in range(1, 16**n)]
        raw = sum((16**(n-1-k)*forcing(k) for k in range(n)), Q())
        front = sum((v for v in vals if 0 < v < 1), Q())
        expected = sum((c*frac(16**(n-1-k)*q(k,j)) for k in range(n)
                        for j,c in enumerate(C)), Q())
        assert sum(vals, Q()) == raw
        assert front == expected and frac(front) == frac(raw)
        assert sum(0 < v < 1 for v in vals) <= 15*n
        counts['prefix'] += len(vals)
        counts['boundary'] += 3
    for n in range(1, 65):
        raw = sum((16**(n-1-k)*forcing(k) for k in range(n)), Q())
        res = sum((c*Q(pow(16,n-1-k,(8*k+j+1)*(8*k+j+2)),
                        (8*k+j+1)*(8*k+j+2)) for k in range(n)
                   for j,c in enumerate(C)), Q())
        assert frac(raw) == frac(res)
        lo, hi = clock_tail(n)
        assert 0 < lo <= hi <= Q(1,(8*n+1)*(8*n+2))
        counts['boundary'] += 2
    # L=1: preserve every moment e<8 (more than the required six).
    # Five finite corrections plus one lookahead direction for error budgets.
    ds = [direction(8+i) for i in range(6)]
    delta = Q(1, 4)
    budgets = [delta/2**(i+1) for i in range(6)]
    lo, hi = pi_box(budgets[0]/(4*ds[0][2]))
    target = (lo+hi)/2
    assert Q(3) < target < Q(4)
    s = Q()
    coeff = []
    for i in range(5):
        p, dp, bound = ds[i]
        assert inner(F,p) == 1
        for e in range(8+i):
            assert integral(dp,e) == 0
            counts['moments'] += 1
        # Discriminating mutation: adding a nonzero constant breaks first moment.
        assert integral(dp,0)+Q(1,17)*integral(D,0) != 0
        counts['controls'] += 1
        tol = min(budgets[i]/(4*bound), budgets[i+1]/(4*ds[i+1][2]), Q(1,2**(i+1)))
        lo, hi = pi_box(tol)
        new_s = target-(lo+hi)/2
        a = new_s-s
        assert abs(a)*bound <= budgets[i]
        coeff.append(a)
        s = new_s
        # Independent alternating-series certificate for actual target error.
        ml, mh = machin_box(100)
        assert ml <= hi and lo <= mh
        assert max(abs(ml+s-target), abs(mh+s-target)) < tol
        counts['shadow'] += 3
    for e in range(24):
        perturb = sum((c*integral(dp,e) for c,(_,dp,_) in zip(coeff,ds)), Q())
        assert abs(perturb) <= delta*A**(e+1)/(e+1)
        if e < 8:
            assert perturb == 0
        counts['shadow'] += 1+(e<8)
    assert sum(abs(c)*d[2] for c,d in zip(coeff,ds)) <= delta
    assert Q(752,225) == Q(16,15)*forcing(0)  # simple rational shadow
    counts['controls'] += 2
    print('PASS exact finite checks:', counts, 'total=', sum(counts.values()))
    print('rational shadow target:', target)
    print('five corrections absolute uniform bound <= 1/4; last target error <', float(tol))
    print('finite checks only; infinite construction follows from the proof')


if __name__ == '__main__':
    main()
