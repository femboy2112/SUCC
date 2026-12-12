"""Exact finite checks for the marked transport. No asymptotic assertion is sampled."""
import json
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from statistics import median

counts = Counter()


def check(tag, value):
    assert value, tag
    counts[tag] += 1


def compositions(total, n):
    if n == 1:
        yield (total,)
        return
    for gap in range(1, total - n + 2):
        for tail in compositions(total - gap, n - 1):
            yield (gap,) + tail


def offset(w):
    p = 0
    for j, e in enumerate(w):
        p = (p << e) + 3**j
    return p


def step(x):
    return (3*x+1 if x & 1 else x)//2


def odd_trace(x, n):
    forward = []
    for _ in range(n):
        odd = 3*x+1
        e = (odd & -odd).bit_length()-1
        x = odd >> e
        forward.append(e)
    return tuple(reversed(forward)), x


def atoms():
    bad_sign = lost_mark = 0
    rows = []
    for n, s, r in ((1, 4, 2), (3, 8, 3), (5, 12, 2), (8, 17, 3)):
        Q = 3**(n+r)
        a = pow(2, -s, Q)
        numerators = {}
        for w in compositions(s, n):
            p = offset(w)
            check("injective", p not in numerators)
            numerators[p] = w
            for c in {0, 1, 3**r - 1, 3**r//2}:
                # Start from a residue, then choose a large positive odd target.
                y = (a*(p+3**n*c)) % Q + Q
                if not y % 2:
                    y += Q
                z, rem = divmod((y << s)-p, 3**n)
                check("marked_lift", rem == 0 and z > 0 and z % 3**r == c)
                check("actual_forward", odd_trace(z, n) == (w, y))
                bad_sign += int((a*(p-3**n*c)-y) % Q != 0)
                other = y + 2*3**n
                wrong = ((other << s)-p)//3**n
                lost_mark += int(wrong % 3**r != c and odd_trace(wrong, n) == (w, other))
        check("stars_bars", len(numerators) == comb(s-1, n-1))
        rows.append([n, s, r, len(numerators)])
    check("mutations", bad_sign > 0 and lost_mark > bad_sign)
    return dict(slices=rows, sign_kills=bad_sign, lost_precision_kills=lost_mark)


def progression():
    # Literal input scan vs independently reconstructed arithmetic progressions.
    rows = []
    for n, r, c, X, Y, cap in [(2, 1, 0, 33, 16000, 9), (4, 2, 8, 700, 70000, 14),
                                (5, 3, 10, 100001, 550001, 17)]:
        direct, predicted = Counter(), Counter()
        for x in range(X | 1, Y, 2):
            if x % 3**r == c:
                w, y = odd_trace(x, n)
                if sum(w) <= cap:
                    direct[sum(w), y] += 1
        Q = 3**(r+n)
        for s in range(n, cap+1):
            for w in compositions(s, n):
                p = offset(w)
                lo = (3**n*X+p+(1 << s)-1) >> s
                hi = (3**n*Y+p+(1 << s)-1) >> s
                res = ((p+3**n*c)*pow(2, -s, Q)) % Q
                start = lo + (res-lo) % Q
                if start % 2 == 0:
                    start += Q
                for y in range(start, hi, 2*Q):
                    predicted[s, y] += 1
        check("entire_joint_table", predicted == direct)
        rows.append([n, r, c, sum(direct.values()), len(direct)])
    return rows


def phase():
    # The 3-adic numerator at fixed pair sums factors into independent choices.
    white_controls = {}
    for q in range(2, 9):
        mod = 3**q
        freq = 2**(q+1)
        marked = set()
        for j in range(1, q//2+1):
            for l in range(3, 24):
                val = (freq*3**(2*j-2)*pow(2, -l, mod)) % mod
                u = (5*val) % mod
                v = (7*val) % mod
                check("pair_phase", (v-u) % mod == (2*val) % mod)
                # Toy threshold 1/8. Only the exact phase comparison is tested.
                if 8*min((v-u) % mod, (u-v) % mod) > mod:
                    marked.add((j, l))
        white_controls[q] = len(marked)
        for word in product((2, 3, 4), repeat=q//2):
            lags = tuple(zip(range(1, len(word)+1), (sum(word[:i]) for i in range(1,len(word)+1))))
            hit = [total == 3 and cell in marked for total, cell in zip(word, lags)]
            full = Fraction(1, 2**sum(hit))
            for t in range(len(hit)+1):
                check("majorant_padding", Fraction(1, 2**sum(hit[:t])) <= full*2**(len(hit)-t))
    # Near-grid obstruction in RT3 using the exact rational phase, no trig.
    for w in product((1, 2, 3), repeat=6):
        p = offset(w)
        s = sum(w)
        check("dyadic_obstruction", (pow(2, s)*p*pow(2, -s, 3**13)-p) % 3**13 == 0)
    return white_controls


def forced():
    output = []
    for m in (2, 5, 9):
        for r in (0, 1, 3):
            for b in range(2**m):
                x = b + (1 << m)*11
                h = c = 0
                state = x
                for i in range(m):
                    if state & 1:
                        h += 1
                        c = 3*c + (1 << i)
                    state = step(state)
                Q = 3**(h+r)
                for z in (state, state+Q, state+13*Q):
                    y, rem = divmod((z << m)-c, 3**h)
                    check("binary_pullback", not rem and (y-x) % (2**m*3**r) == 0)
                    for _ in range(m):
                        y = step(y)
                    check("binary_forward", y == z)
                if b in (0, 2**m-1):
                    check("timing_shift", h == (m if b else 0))
                    output.append([m, r, b, h, Q])
    return output


def clocks():
    # Rational parameter to check the sign and index arithmetic of V3 and DT2.
    theta = Fraction(1585, 1000)
    mu = 2-theta
    mutated = 0
    for gap, d, u, h, v in product((4, 7), (8, 11), (18, 20), range(-3, 4), (56, 62)):
        n = 40
        delta = gap+d*theta-u
        a = round(h*theta-delta)
        left = gap+n*theta-u-v
        right = (n-d+h)*theta-v-a
        check("coupled_clocks", left-right == delta-h*theta+a)
        mutated += int(left-right != delta-h*theta-a)
        height = 100+n*theta-u-v
        check("terminal_clock", 2*(100-height)/mu-theta*(u+v-2*n)/mu == u+v)
    check("mutations", mutated > 0)
    return mutated


def holdout():
    # Exhaust all odd x > 1, including 1 mod 4. Reproduce #884's latest test.
    rows, old, changes = [], [], []
    for x in range(3, 1 << 20, 2):
        y = x
        for t in range(1, 100):
            y = step(y)
            if y < x:
                break
        else:
            path = []
            y = x
            while y > 2:
                path.append(y)
                y = step(y)
                assert len(path) < 10000
            n = (len(path)-1).bit_length()+2
            # The parity window map permutes binary residues.
            p = len({z % 2**n for z in path})
            low = sum(z < 2**n for z in path)
            check("survivor_window", p >= low > 0)
            def richness(first):
                bits = [z % 2 for z in path] + [first, 1-first]*n
                return len({tuple(bits[i:i+n]) for i in range(len(path))})
            check("pin_phase_and_residue", y == 2 and richness(0) == p)
            wrong = richness(1)  # #884 pads by (1,0) on reaching 2.
            if wrong != p:
                changes.append([x, n, p, wrong])
            old.append(Fraction(wrong, low))
            rows.append(Fraction(p, low))
    check("survivor_count", len(rows) == 229)
    check("pin_phase_control", changes and min(old) == Fraction(185, 70))
    return dict(survivors=len(rows), corrected=[str(min(rows)), str(median(rows))],
                old=[str(min(old)), str(median(old))], changed=len(changes), examples=changes[:4])


if __name__ == "__main__":
    result = dict(atoms=atoms(), input_scan=progression(), white_controls=phase(),
                  forced=forced(), clock_sign_kills=clocks(), survivor_holdout=holdout())
    print(json.dumps(dict(results=result, assertions=counts, total=sum(counts.values())),
                     indent=2, sort_keys=True))
