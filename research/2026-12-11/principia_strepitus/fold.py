"""ST1-4. Rational strip exchange, ranking, and inverse certificates. Python 3."""
from fractions import Fraction as Q
import json
from math import isqrt


def graphs(x):
    return 1 / (1 + (1 - x)**2), (1 - x**3/2 - x**4/4 - x**5/4)/(1 - x**8/16)


def exchange(x, u, mutate=False):
    q, p = graphs(x)
    if (u-q)*(u-p) >= 0:
        return x, u
    t = 2*(1-x)/(2-x)
    c = 2/(2-x)**2
    return t, graphs(t)[0] - (u-q)/(1 if mutate else c)


def height(t, k, hit):
    r = t**8/16
    a = 1 - t**3/2 - t**4/4 - t**5/4
    return r**k * (a if hit else 1-r-a)


def area(t, k, hit):
    def term(j):
        return t**(8*k+j)/(8*k+j)
    a = term(1)-term(4)/2-term(5)/4-term(6)/4
    return (a if hit else term(1)-term(9)/16-a)/16**k


def forward(x, u):
    t, v = exchange(x, u)
    hit = v < graphs(t)[1]
    depth = v if hit else 1-v
    mass = Q(0)
    for k in range(100):  # explicit finite probe budget
        h = height(t, k, hit)
        if depth < h:
            z = mass + area(t, k, hit)
            return (z if hit else 1-z), depth/h, hit, k, t, v
        depth -= h
        mass += area(Q(1), k, hit)
    raise ValueError("boundary or budget")


def decode(z, bits):
    left, right = Q(0), Q(1)
    for k in range(100):
        a, b = (area(Q(1), k, s) for s in (True, False))
        if z < left+a or z > right-b:
            hit = z < left+a
            r = z-left if hit else right-z
            lo, hi = Q(0), Q(1)
            for _ in range(bits):
                mid = (lo+hi)/2
                if area(mid, k, hit) <= r:
                    lo = mid
                else:
                    hi = mid
            return hit, k, lo, hi
        left += a
        right -= b
    raise ValueError("boundary or budget")


def pole(n):
    s = 8*n-7
    return Q(4, s)-Q(2, s+3)-Q(1, s+4)-Q(1, s+5)


def run():
    # Start before folding and check the inverse in rational square coordinates.
    moved = bad_scale = n = 0
    largest = 0
    for i in range(1, 40):
        for j in range(1, 40):
            X, Y = Q(i, 41), Q(j, 43)
            x, u = 1-min(X, Y)/max(X, Y), max(X, Y)**2
            q, p = graphs(x)
            if u in (p, q):
                continue
            z, w, hit, k, t, v = forward(x, u)
            assert hit == (X*X + Y*Y < 1)
            assert (hit != (u < p)) == (t != x)
            s, l, lo, hi = decode(z, 24)
            assert (s, l) == (hit, k) and lo <= t <= hi and hi-lo == Q(1, 2**24)
            depth = sum(height(t, h, hit) for h in range(k)) + height(t, k, hit)*w
            tx, tu = exchange(t, depth if hit else 1-depth)
            assert (tx, tu) == (x, u) and 0 <= w < 1
            M = Q(isqrt(tu.numerator), isqrt(tu.denominator))
            assert (M, M*(1-tx))[::1 if X > Y else -1] == (X, Y)
            e, f = exchange(x, u, True)
            bad_scale += ((f < graphs(e)[1]) != hit or not 0 <= f <= 1)
            moved += t != x
            largest = max(k, largest)
            n += 1
    assert moved and bad_scale
    U, a, b = Q(0), Q(0), Q(1)
    for k in range(48):
        assert b-a == Q(1, 16**k*(8*k+1))
        for sign in (True, False):
            h = area(Q(1), k, sign)
            level = a+h/2 if sign else b-h/2
            assert decode(level, 4)[:2] == (sign, k)
            if sign:
                a += h
            else:
                b -= h
        U = 16*U + pole(k+1)
        assert a/4 == U/16**(k+1)
    return dict(rational_pairs=n, omitted_swap_disagreements=moved,
                omitted_scale_faults=bad_scale, deepest_grid_layer=largest,
                inverse_bits=24, signed_layer_midpoints=96, raw_prefixes=48)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
