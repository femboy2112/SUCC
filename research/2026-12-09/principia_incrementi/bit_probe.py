"""Exact checks of the one-bit contraction. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
import json


checks = Counter()
T = range(-8, 24)
ALPHA = F(9, 10)
BETA = 480


def check(value, name):
    if not value:
        raise ArithmeticError(name)
    checks[name] += 1


def weight(i, sign):
    """Coefficient of the fine node i in d'_0 (-) or W'_0 (+)."""
    def hat(x):
        return F(max(16-abs(x), 0), 16)
    return hat(i-16)+sign*(hat(i)+hat(i-32))/2


def prefix(sign):
    # Coefficients on the even nodes left after subtracting the odd-row
    # prediction. The last even node belongs to the support of that prediction.
    a = F(0)
    out = []
    for t in range(-8, 25):
        a += weight(2*t, sign)-sign*(weight(2*t-1, sign)+weight(2*t+1, sign))/2
        out.append(a)
    check(out.pop() == 0, "constant even row")
    return out


L = [weight(2*t+1, -1) for t in T]
v = [weight(2*t+1, 1) for t in T]
minus, plus = prefix(-1), prefix(1)
c = [abs(x)+abs(y) for x, y in zip(minus, plus)]


def coefficients():
    check(min(v) == F(1, 32) and sum(v) == 16, "positive weights")
    check(all(x == x[::-1] for x in (L, v, c)), "stencil symmetry")
    pairs = []
    for i in range(16):
        cols = (i, i+16)
        check(sum(abs(L[k]) for k in cols) <= F(15, 16), "absolute column")
        A = sum(L[k]**2/v[k] for k in cols)
        B = sum(c[k]**2/v[k] for k in cols)
        check(A/ALPHA+B/BETA <= 1, "quadratic column")
        pairs.append((A, B))
    check(pairs == pairs[::-1], "column reflection")
    top = max(A/ALPHA+B/BETA for A, B in pairs)
    check(top == F(122369, 122400), "maximum certificate")
    check(any(A/ALPHA+B/479 > 1 for A, B in pairs), "479 fails column test")

    def half(values):
        check(all((32*x).denominator == 1 for x in values), "integer table")
        return [int(32*x) for x in values[:16]]

    return dict(offsets=[-8, 7], L_times_32=half(L), v_times_32=half(v),
                c_times_32=half(c), AB_offsets=[-8, -1], AB=pairs[:8],
                maximum=top, alpha=ALPHA, beta=BETA)


def scatter(s):
    """Push fine masses directly, independently of the interpolation hats."""
    out = [F(0)]*(len(s)//16)
    for i, x in enumerate(s):
        j, r = divmod(i, 16)
        out[j] += x*F(16-r, 16)
        out[(j+1) % len(out)] += x*F(r, 16)
    check(sum(out) == sum(s), "scatter total")
    return out


def over(x, w):
    if w == 0:
        check(x == 0, "zero denominator")
        return F(0)
    return x/w


def rows(s):
    e, o = s[::2], s[1::2]
    means = [(x+y)/2 for x, y in zip(e, e[1:]+e[:1])]
    d = [x-y for x, y in zip(o, means)]
    W = [x+y for x, y in zip(o, means)]
    grad = [y-x for x, y in zip(e, e[1:]+e[:1])]
    Z = sum(over(x*x, w) for x, w in zip(d, W))
    R = sum(over(x*x, w) for x, w in zip(grad, W))
    return d, W, grad, Z, R


def run(s):
    mass = sum(s)
    s = [F(x, mass) for x in s]
    d, W, g, Z, R = rows(s)
    dc, Wc, _, Zc, _ = rows(scatter(s))
    upper = F(0)
    mutations = 0
    for j, (x, w) in enumerate(zip(dc, Wc)):
        idx = [(16*j+t) % len(d) for t in T]

        def dot(a, b):
            return sum(u*b[k] for u, k in zip(a, idx))

        D, P = dot(L, d), dot(v, W)
        check(x == D-dot(minus, g), "signed prefix identity")
        check(w == P-dot(plus, g), "mass prefix identity")
        mutations += (x != D+dot(minus, g))
        if P == 0:
            check(w == x == 0, "empty stencil")
        bound = sum(over((abs(l*d[k])+u*abs(g[k]))**2, a*W[k])
                    for k, l, u, a in zip(idx, L, c, v))
        check(over(x*x, w) <= bound, "local weighted inequality")
        upper += bound
    check(Zc <= upper <= ALPHA*Z+BETA*R, "global contraction")
    return dict(fine_Z=Z, fine_R=R, coarse_Z=Zc,
                wrong_prefix_sign_failures=mutations)


def cases(n):
    m = 32*n
    spike = [0]*m
    spike[15] = 1
    sparse = [0]*m
    for i, x in ((0, 7), (1, 11), (38, 2), (64, 5), (m-2, 3), (m-1, 1)):
        sparse[i] = x
    null = run([1]*m)
    atom = run(spike)
    mixed = run(sparse)
    check(null["fine_Z"] == null["fine_R"] == null["coarse_Z"] == 0,
          "flat null")
    check(atom["fine_Z"] == 1 and atom["fine_R"] == 0 and
          atom["coarse_Z"] == F(109, 124), "odd atom")
    check(mixed["fine_R"] > 0 and mixed["wrong_prefix_sign_failures"] > 0,
          "asymmetric mutation")
    return dict(n=n, uniform=null, odd_point=atom, asymmetric=mixed)


if __name__ == "__main__":
    receipt = dict(coefficients=coefficients(), cases=[cases(n) for n in (16, 17)],
                   checks=checks)
    print(json.dumps(receipt, default=str, sort_keys=True, indent=2))
