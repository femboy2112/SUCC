"""Exact probes for PARALLAX.md. No numerical onset test for the Subspace Theorem."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
from math import prod


def require(ok):
    if not ok:
        raise ArithmeticError("failed parity invariant")


def step(x):
    return x // 2 if x % 2 == 0 else (3*x + 1) // 2


def cv(bits):
    # Backwards scan, independent of literal forward division.
    c, g = 0, 1
    for b in reversed(bits):
        c = 2*c + b*g
        if b:
            g *= 3
    return c, g


def v2(x):
    require(x != 0)
    return (x & -x).bit_length() - 1


def run(seed, p, length, counts):
    a = 1 << p
    xs = [seed]
    for _ in range(length+p):
        xs.append(step(xs[-1]))
    b = [x % 2 for x in xs]
    r, z, d = [], [], []
    for i in range(length+1):
        c, g = cv(b[i:i+p])
        d.append(a-g)
        r.append(Q(c, a-g))
        z.append(Q(xs[i]-xs[i+p], a-g))
        require(z[-1] == (xs[i]-r[-1])/a)
    errors = []
    for i in range(length):
        c, g = cv(b[i+1:i+p])
        u = Q((b[i]-b[i+p])*(4*c+a-g), d[i]*d[i+1])
        lhs = 2*z[i+1]-3**b[i]*z[i]
        require(u == lhs)
        if u:
            errors.append(i)
            require(u.numerator % 2 == 1 and u.denominator % 2 == 1)
            require(-u != lhs)
            counts["sign_mutations_killed"] += 1
            if c:
                require(Q((b[i]-b[i+p])*(4*c+a+g), d[i]*d[i+1]) != lhs)
                counts["slope_mutations_killed"] += 1
        else:
            require(b[i] == b[i+p])
        counts["steps"] += 1
    if not z[-1]:
        counts["mergers"] += 1
        return None
    counts["nonmergers"] += 1
    for width in sorted({1, 3, length}):
        windows = [(t, min(t+width, length)) for t in range(0, length, width)
                   if any(t <= j < t+width for j in errors)]
        D = abs(d[0] * prod(d[t]*d[e] for t, e in windows))
        X = 3**sum(b[:length]) * D * z[0]
        Z = (1 << length) * D * z[-1]
        require(X.denominator == Z.denominator == 1)
        require(v2(int(Z)) >= length)
        us = []
        for t, e in windows:
            c, g = cv(b[t:e])
            B = (1 << (e-t))*z[e] - g*z[t]
            require(a*B == g*r[t] + c - (1 << (e-t))*r[e])
            require(a*abs(B) <= 3*3**p * (1 << (e-t-sum(b[t:e]))) * g)
            u = (1 << t) * 3**sum(b[e:length]) * D * B
            require(u.denominator == 1)
            require(v2(int(u)) == min(j for j in errors if j >= t))
            us.append(int(u))
            if sum(b[t:e]) != sum(b[t+p:e+p]):
                counts["unequal_weight_intervals"] += 1
        require(X + sum(us) == Z)
        if len(us) <= 8:
            sums = {0}
            for u in us + [-int(Z)]:
                new = {v+u for v in sums}
                require(0 not in new)
                sums |= new
            counts["nondegenerate_tuples_enumerated"] += 1
        counts["covers"] += 1
    return len(errors)


def main():
    counts, digest = Counter(), sha256()
    def check(seed, p, length):
        value = run(seed, p, length, counts)
        digest.update(f"{seed} {p} {length} {value}\n".encode())
        return value
    # Every (L+p)-bit journal once for each split. Include zero and mergers.
    for n in range(2, 11):
        for p in range(1, n):
            for x in range(1 << n):
                check(x, p, n-p)
    for x in range(-150, 0):
        for p in (1, 2, 3, 5, 7):
            check(x, p, 15)
    require(check(-1, 1, 7) is None and check(-5, 3, 7) is None)
    require(check(1, 2, 15) is None)
    require(Q(cv([1,0,0])[0], 8-3) == Q(1, 5))
    require(step(3) == step(10) and step(3) != (3*3+5)//2)
    # All-odd prefixes have no separation at lag one despite nonmerger.
    for m in [17, 127, 1024]:
        require(check(2**m-1, 1, m-1) == 0)
        require(check(1 + 4**m, 2, 2*m-2) == 0)
        # The same alternating journal need not imply the same real input.
        require(step(step(1+4**m)) == 1+3*4**(m-1))
    holdout = []
    for p, length in [(23, 83), (57, 257), (133, 502)]:
        x = 2**(length+p+9) + int(sha256(str(p).encode()).hexdigest(), 16)
        holdout.append([p, length, check(x, p, length)])
    require(counts["unequal_weight_intervals"] > 0)
    print(json.dumps({"scope": "finite arithmetic only, no asymptotic certification",
                      "counts": dict(counts), "holdout_p_L_disagreements": holdout,
                      "case_digest": digest.hexdigest()}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
