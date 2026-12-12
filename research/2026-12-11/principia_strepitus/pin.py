"""Exact finite controls for PIN1–5. Run with Python 3, no dependencies."""

from collections import Counter
from fractions import Fraction as F
import hashlib
import json
from math import prod


B = 16


def require(condition):
    if not condition:
        raise ArithmeticError("PIN calibration failed")


def force(n):
    return (F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2))


def positive(n):
    s = 8*n - 7
    return sum(F(a, s*(s+c)) for a, c in [(6, 3), (4, 4), (5, 5)])


def atan_bounds(d, scale):
    """Outward integer bounds on scale*atan(1/d) by alternating series."""
    lo = hi = k = 0
    power = d
    while True:
        term = scale // ((2*k+1)*power)
        if term == 0:
            return lo - 1, hi + 1
        if k % 2:
            lo -= term+1
            hi -= term
        else:
            lo += term
            hi += term+1
        k += 1
        power *= d*d


def machin(precision):
    scale = B**precision
    a, b = atan_bounds(5, scale)
    c, d = atan_bounds(239, scale)
    return 16*a-4*d, 16*b-4*c


def circle(x):
    return min(x % 1, (-x) % 1)


def score(words):
    n = len(words)
    counts = Counter(words)
    # n H = log2(n**n / product count**count).
    divisor = prod(c**c for c in counts.values())
    k = (n**n // divisor).bit_length()-1
    lower = k*1000 // n
    # Tighten to the exact floor of 1000 H by integer comparisons.
    while (n**n)**1000 >= (divisor**1000 << ((lower+1)*n)):
        lower += 1
    return {"frequencies_of_counts": sorted(Counter(counts.values()).items()),
            "entropy_millibits_floor": lower,
            "ordered_words_sha256": hashlib.sha256(bytes(sum(words, ()))).hexdigest()}


def uniform_rotation_check():
    """Exact interval partition with varying offsets and seam coincidences."""
    k = 3
    checks = []
    for q in [F(0), F(1, 16), F(2, 15), F(549, 997)]:
        edges = {F(0), F(1)}
        for i in range(k):
            edges.update((q % F(1, B) + F(r, B))/B**i for r in range(B**(i+1)))
        edges = sorted(edges)
        masses = Counter()
        for l, r in zip(edges, edges[1:]):
            w = (l+r)/2
            word = tuple(int(B*((q - w*B**i) % 1)) for i in range(k))
            masses[word] += r-l
        require(len(masses) == B**k and set(masses.values()) == {F(1, B**k)})
        checks.append({"offset": str(q), "intervals": len(edges)-1,
                       "words": len(masses), "each_mass": str(F(1, B**k))})
    return checks


def carry_check():
    """Check both signs and the linear family's indexing exactly."""
    results = []
    for dim, u in [(2, 1), (3, -2), (4, 7), (5, -1)]:
        count = 0
        for m in range(0, B**dim-1, B-1):
            h = [m//B**i % B for i in range(dim)]
            k, rem = divmod(sum(h), B-1)
            require(rem == 0 and k < dim)
            h[0] += u*B
            h[1] -= u
            for i in range(k):
                h[i] -= B
                h[i+1] += 1
            require(max(map(abs, h)) <= (abs(u)+1)*B)
            require(sum(h) == u*(B-1))
            require(sum(v*B**i for i, v in enumerate(h)) == m)
            count += 1
        require(count == (B**dim-1)//(B-1))
        results.append({"dimension": dim, "u": u, "verified": count})
    return results


def shell(n, j, q):
    precision = 2*n + 24
    p, p_hi = machin(precision)
    # Independent signed forward recurrence and positive backward remainder.
    u = [F(0)]
    for t in range(1, 2*n):
        u.append(B*u[-1] + force(t))
    tail = {precision: F(0)}
    for t in reversed(range(n-j-2, precision)):
        tail[t] = (tail[t+1]+positive(t+1))/B
    # T_t lies strictly between tail[t] and tail[t] + B**(t-precision).
    for t in range(n-j-2, 2*n):
        scale = B**(precision+1-t)
        require(0 < F(p, scale) - u[t] < F(p_hi, scale)-u[t])
        require(F(p, scale) - u[t] <= tail[t]+F(B, scale))
        require(F(p_hi, scale) - u[t] >= tail[t])
        require((F(p_hi, scale) - u[t] - tail[t]) < F(1, B**16))
    words, locked = [], []
    top = B**q
    counts = Counter()
    maxima = Counter()
    for t in range(n, 2*n):
        v = [(u[t-i]*B**i) % 1 for i in range(j, j+3)]
        words.append(tuple(int(x*B) for x in v))
        # Same forcing with the hostile seed. Both endpoints agree at
        # the required precision, including any wraps.
        error = F(1, B**(precision-t))
        w = [-tail[t-i]*B**i for i in range(j, j+3)]
        for x in w:
            require(x*(top*B)//1 == (x-error)*(top*B)//1)
        locked.append(tuple(int((x % 1)*B) for x in w))
        scale = B**(precision+1-t)
        target = F(15*p, scale)
        target_error = F(15*(p_hi-p), scale)
        drift = B**(j+1)*(tail[t-j-1]-tail[t-j])
        require(drift > (B+1)*error)
        require(drift+(B+1)*error <= F(B**(j+1), n**3))
        require(circle(B*v[0]-v[1]-target-drift) <= target_error+(B+1)*error)
        # Actual pair and three mutations. Count only certified misses
        # outside the entire allowed measurement and Machin uncertainty.
        a = int(v[0]*top*B) % top
        c = int(v[1]*top)
        d = int(((u[t-j]*B**(j+1)) % 1)*top)
        h = int((w[0] % 1)*top*B) % top
        k = int((w[1] % 1)*top)
        bound = drift + (B+1)*error + F(1, top)
        require(bound < F(1, 8))
        for label, num, goal in [
            ("literal", a-c, target), ("locked", h-k, 0),
            ("wrong_sign", a+c, target), ("shift_second_endpoint", a-d, target),
            ("literal_as_locked", a-c, 0),
        ]:
            discrepancy = circle(F(num, top)-goal)
            margin = target_error if goal else 0
            counts[label] += int(discrepancy > bound+margin)
            if label in ("literal", "locked"):
                require(discrepancy+margin <= bound)
                maxima[label] = max(maxima[label], discrepancy+margin)
        maxima["bound"] = max(maxima["bound"], bound)
    require(counts["literal"] == counts["locked"] == 0)
    require(min(counts[x] for x in ("wrong_sign", "shift_second_endpoint",
                                    "literal_as_locked")) > n//2)
    return {"shell_B": n, "ages": [j, j+1, j+2], "shear_digits_q": q,
            "machin_scale_hex_places": precision,
            "states_cross_checked": n+j+2, "literal_word": score(words),
            "locked_word": score(locked), "certified_misses": dict(counts),
            "max_circle_error_upper_millionths":
                {label: -((-value*10**6)//1) for label, value in maxima.items()}}


if __name__ == "__main__":
    print(json.dumps({"rotation": uniform_rotation_check(), "carry": carry_check(),
                      "calibration": shell(256, 5, 2), "holdout": shell(557, 6, 2)},
                     indent=2, sort_keys=True))
