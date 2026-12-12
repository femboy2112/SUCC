"""R1–R6. Exact bounds and finite controls on one orbit's record highs."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from math import comb, gcd, isqrt
import json


checks = Counter()


def check(kind, truth):
    if not truth:
        raise ArithmeticError(kind)
    checks[kind] += 1


def T(x):
    return (3*x+1)//2 if x % 2 else x//2


def label_bounds(n):
    R = [1, 2, 4, 8, 16]
    for i in range(5, n+1):
        # The high tail starts at the first u with 3^u > 2^(i-2).
        u = 0
        power = 1
        while power <= 1 << (i-2):
            u += 1
            power *= 3
        term = comb(i, u)
        tail = term
        while u < i:
            term = term*(i-u)//(u+1)
            tail += term
            u += 1
        R.append(min(1 << i, R[-1]+i+tail))
    return R


def log_box(r, bits):
    """Bounds for log((r+1)/(r-1)) by the atanh series, r >= 2."""
    scale = 1 << bits
    n = bits//2+2
    low = 0
    t = r
    for j in range(n):
        low += (2*scale)//((2*j+1)*t)
        t *= r*r
    check("tail_under_one_unit", 3*scale < t)
    return Q(low, scale), Q(low+n+1, scale)


l2, u2 = log_box(3, 1536)
l3, u3 = log_box(2, 1536)
a0, a1 = l2/u3, u2/l3


def fractions():
    # Candidates only. Each is checked by the enclosures.
    a = (a0+a1)/2
    x, y = a.numerator, a.denominator
    r, s, p, q = 0, 1, 1, 0
    while y:
        d, z = divmod(x, y)
        r, p = p, d*p+r
        s, q = q, d*q+s
        if q.bit_length() > 600:
            return
        check("primitive", gcd(p, q) == 1)
        e = max(abs(q*a0-p), abs(q*a1-p))
        if e*q <= 1:
            yield p, q, e
        x, y = y, z


approximants = tuple(fractions())


def aperture(k, R):
    # Partial summation of F1, capped at the D4 total.
    H = min(Q(605), 1+sum(Q(R[j+1]-R[j], 1 << j) for j in range(k)))
    C = (k*u2+H/3)/l3
    best = None
    for p, q, e in approximants:
        f = 1+q*C+e*R[k]+Q(R[k], q)
        if best is None or f < best[0]:
            best = (f, p, q)
    f, p, q = best
    count = f.numerator//f.denominator
    return dict(k=k, length_cap=str(R[k]), record_cap=str(count),
                cap_bit_length=count.bit_length(), p=str(p), q=str(q))


def literal(z, limit):
    """First visits until an exit or a repeat, with squared slopes."""
    u, t, s, w = z, 0, 0, 0
    seen = set()
    records = []
    while u <= limit and u not in seen:
        seen.add(u)
        if u > w:
            w = u
            records.append((w, t, s, Q(3**s, w << t)**2))
        s += u % 2
        t += 1
        u = T(u)
    return records


def census(k, R):
    N = 1 << k
    cap = int(aperture(k, R)["record_cap"])
    columns = defaultdict(dict)
    longest = 0
    weighted = defaultdict(Q)
    negative = None
    for z in range(1, N+1):
        rows = literal(z, N)
        longest = max(longest, len(rows))
        check("count_cap", len(rows) <= cap)
        check("clock_cap", rows[-1][1] <= R[k])
        absolute = Q(0)
        gaps = []
        for w, t, s, m in rows:
            columns[w][z] = m
            check("weight_bound", m <= Q(1, z*z))
            if z % 3 == 2:
                for d in range(3):
                    if (z << (d+1)) < w:
                        weighted[d] += Q(3, 4 << (2*d))**2*m*m
        for i in range(len(rows)-1):
            x, t, s, _ = rows[i]
            y, u, h, _ = rows[i+1]
            L, S = u-t, h-s
            gaps.append((L, S))
            # Reconstruct the affine constant from the gap, in reverse.
            b = []
            v = x
            while len(b) < L:
                b.append(v % 2)
                v = T(v)
            g, c = 1, 0
            for j in reversed(range(L)):
                if b[j]:
                    c += g << j
                    g *= 3
            check("affine_reconstruction", g == 3**S and (y << L) == g*x+c)
            check("wrong_offset", (y << L) != g*x+c+1)
            if g < 1 << L and negative is None:
                negative = [x, y, L, S]
            absolute += max(abs(S-a0*L), abs(S-a1*L))
        check("log_budget", absolute <= (k*l2+Q(605, 3))/u3)
        det = sum(abs(L*U-J*S) for i, (L, S) in enumerate(gaps)
                  for J, U in gaps[i+1:])
        check("det_budget", det <= absolute*rows[-1][1])
        Q0 = max(1, isqrt(R[k]))
        p, q, e = max((a for a in approximants if a[1] <= Q0), key=lambda a:a[1])
        changes = sum(L*U != J*S for (L, S), (J, U) in zip(gaps, gaps[1:]))
        mismatches = sum(q*S != p*L for L, S in gaps)
        check("profile_turns", changes <= 2*mismatches)
        check("profile_budget", mismatches <= q*absolute+e*rows[-1][1])
    check("contracting_gap_control", negative == [386, 395, 27, 17])
    check("repeated_labels", T(T(1)) == 1)
    for d in range(3):
        direct = Q(0)
        for w, col in columns.items():
            b = sum(col.get(y << (d+1), 0)*col.get(((2*y-1)//3) << d, 0)
                    for y in range(2, (w-1)//(2 << d)+1, 3))
            check("pair_diagonal", 2*b <= sum(m*m for m in col.values()))
            direct += b
        check("pair_equality", 0 < direct == weighted[d] <= longest)
    return dict(k=k, max_record_count=longest, contracting_gap=negative,
                B_floor_times_1e12=[int(weighted[d]*10**12) for d in range(3)])


def stress(p, q):
    check("upper_approximant", 0 < p-q*a1 and p-q*a0 < Q(1, q))
    mech = [((j+1)*p)//q-(j*p)//q for j in range(q)]
    delayed = [0]*(q-p)+[1]*p
    check("two_words", mech != delayed)
    k = q//4
    word = sum((mech if i % 2 else delayed for i in range(k)), [])
    n = len(word)
    g, c = 1, 0
    for j, b in enumerate(word):
        g *= 3**b
        c = c*3**b + (b << j)
    x = (1 << (2*n+10)) + (-c*pow(g, -1, 1 << n)) % (1 << n)
    w, u = x, x
    for j, b in enumerate(word, start=1):
        check("selected_bit", u % 2 == b)
        u = T(u)
        check("record_exact_dates", (u > w) == (j % q == 0))
        w = max(w, u)
    check("one_dyadic_ratio", w < 2*x)
    return dict(p=p, q=q, gaps=k, steps=n, input_bits=x.bit_length())


if __name__ == "__main__":
    R = label_bounds(1024)
    caps = [aperture(k, R) for k in (16, 32, 64, 128, 256, 512, 768, 1024)]
    census_row = census(10, R)
    stress_rows = [stress(p, q) for p, q in [(12, 19), (53, 84)]]
    print(json.dumps(dict(scope="finite caps, literal prefixes and record pairs only",
                          checks=dict(checks), caps=caps, census=census_row,
                          holdout_lifts=stress_rows), sort_keys=True, indent=2))
