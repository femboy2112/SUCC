"""Exact finite interfaces for FLUX.md. The large level-18 vector is a separate replay."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json

checks = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def affine(w):
    b, m = F(0), F(1)
    for e in reversed(w):
        b, m = (1+3*b)/2**e, 3*m/2**e
    return b, m


def residue(x, q):
    return x.numerator*pow(x.denominator, -1, 3**q) % (3**q)


def D(q):
    # Infinite geometric tails grouped by exponent modulo the order of 2.
    values, den = [1], 1
    for j in range(1, q+1):
        mod, order = 3**j, 2*3**(j-1)
        new = [0]*mod
        for e in range(1, order+1):
            inv = pow(2, -e, mod)
            for x, val in enumerate(values):
                new[(1+3*x)*inv % mod] += val << (order-e)
        den *= (1 << order)-1
        check("geometric_tail", sum(new) == den)
        check("pushdown", all(sum(new[i::mod//3]) == val*((1 << order)-1)
                               for i, val in enumerate(values)))
        values = new
    return [F(len(values)*v, den) for v in values]


def operators():
    d1 = D(1)
    check("unit_only", d1 == [0, 1, 2])
    D(6)
    result = []
    for d in (1, 2, 3, 4):
        words = list(product(range(1, 5), repeat=d))
        seen, a, rows = set(), [], Counter()
        for w in words:
            b, m = affine(w)
            check("total_decode", (sum(w), b) not in seen)
            seen.add((sum(w), b))
            check("chronology", b == sum(F(3**i, 2**sum(w[:i+1])) for i in range(d)))
            a.append((b, m))
            for x in range(9):
                r = residue(b+m*x, d+2)
                rows[r, x] += m
                check("preimage", residue((r-b)/m, 2) == x)
        bound = (3*d+1)*(max(b for b, m in a)/9+max(m for b, m in a))
        check("uniform_kernel", max(rows.values()) <= bound)
        result.append([d, str(max(rows.values())), str(bound)])
    return result


def overlap():
    penultimate, full, signatures = {}, Counter(), {}
    for w in product(range(1, 6), repeat=4):
        b, m = affine(w)
        y = residue(b, len(w))
        if not y % 2:
            y += 3**len(w)
        x = y
        for slot, e in enumerate(w):
            z, rem = divmod((x << e)-1, 3)
            check("exact_parents", rem == 0 and x % 3 and z > 0 and z % 2)
            for i in range(e):
                u = z if i == 0 else x << i
                key = (slot, u)
                signature = (y, w[:slot + int(i == 0)])
                if key in signatures and i:
                    checks["shared_even"] += 1
                check("prefix_fixed", signatures.setdefault(key, signature) == signature)
            x = z
            if slot == 2:
                check("dropped_terminal_unit", x % 3 != 0)
        check("full_trajectory", b + m*x == y and F(1, x) >= m/y)
        full[y] += m
        penultimate[y, w[:-1]] = affine(w[:-1])[1]
    for y, v in full.items():
        check("last_command_loss", v <= 3*sum(m for (r, _), m in penultimate.items() if r == y))
    check("nonunit_if_not_dropped", (2*5-1)//3 == 3 and checks["shared_even"] > 0)


def convert():
    # b=1/4. Common coefficients are strict rational lower bounds.
    a, c, ell, r = F(8408, 10000), F(1316, 1000), F(101, 100), F(6, 5)
    check("quarter_powers", 2*a**4 < 1 and c**4 < 3 and ell**12 <= r)
    def L(y, f, l):
        return sum(c*(a/l)**e*f((2**e*y-1)//3)
                   for e in range(1, 13) if (2**e*y-1) % 3 == 0)
    def W(y):
        return int(y % 3 != 0)+L(y, lambda z: int(z % 3 != 0), 1)/r
    U = [L(y, W, ell) for y in range(27)]
    margins = []
    for y in range(27):
        check("dominance", U[y] >= W(y) and bool(U[y]) == bool(y % 3))
        rhs = a*U[2*y % 27]
        if y % 3 == 2:
            rhs += c*min(U[(2*y-1)//3 % 9::9])
        check("min_transform", rhs >= ell*U[y])
        if y % 3:
            margins.append(rhs/U[y])
    return str(min(margins))


def large_coefficients():
    meta = json.loads(Path(__file__).with_name("flux_level18.json").read_text())
    D = meta["scale"]
    for k, p, q in [("A", 1, 4), ("B", 3, 4), ("C", 3, 2)]:
        t = meta[k]
        check("tenth_powers", q**9*t**10 <= p**9*D**10 < q**9*(t+1)**10)
    check("large_arithmetic", D == 2**30 and meta["A"]+meta["C"] < 2**32
          and meta["checked_lifts"] == 3**18 and meta["W_min"] > 0
          and meta["slack_above_1001_over_1000"] > 0
          and F(2501, 2500)**2 < F(1001, 1000))
    # Compare compressed construction with direct lift enumeration on small quotients.
    A, B, C = [meta[k] for k in ("A", "B", "C")]
    for k in range(3, 8):
        n = 3**(k-1)
        d = n//3
        w = [31+(i**3+59*i**2+7*i) % 607 for i in range(n)]
        def mn(i):
            return min(w[i % d::d])
        fast = []
        for j in range(d):
            fast += [A*w[(12*j+2) % n]+B*mn(4*j),
                     A*w[(12*j+6) % n], A*w[(12*j+10) % n]+C*mn(2*j+1)]
        for i in range(n):
            vals = []
            for y in (3*i+2, 3*(i+n)+2, 3*(i+2*n)+2):
                h = (2*y-1)//3
                value = A*w[(4*y-2)//3 % n]
                if h % 3:
                    value += (C*w[(h-2)//3 % n] if h % 3 == 2 else B*w[(2*h-2)//3 % n])
                vals.append(value)
            check("three_rows", fast[i] == min(vals))
            if max(vals) != min(vals):
                checks["wrong_lift_rejected"] += 1
    check("lift_control", checks["wrong_lift_rejected"] > 0)


if __name__ == "__main__":
    rows = operators()
    overlap()
    minimum = convert()
    large_coefficients()
    print(json.dumps(dict(checks=dict(checks), arithmetic="exact finite controls only",
                          min_quarter_ratio=minimum, kernel_rows=rows,
                          large_vector="rerun flux_level18.cpp separately"),
                     sort_keys=True, indent=2))
