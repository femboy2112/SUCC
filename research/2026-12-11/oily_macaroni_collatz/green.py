"""Exact controls. Run 'python green.py > green.json' with SymPy available."""
from collections import defaultdict, deque
from fractions import Fraction as F
from itertools import product
import json
import sympy as sp


def step(n, mutation=False):
    if mutation and n == 3:
        return 3
    return (3 * n + 1) // 2 if n % 2 else n // 2


def check(statement):
    if not statement:
        raise AssertionError("exact green check failed")


def rail(m):
    j = (3 ** m + 1) // 2
    y = (4 ** j - 1) // 3
    k, r = divmod(y + 1, 3 ** m)
    check(r == 0 and k % 3 != 0)
    x = k * 2 ** m - 1
    n, initial = x, 0
    for i in range(m):
        check(n % 2 == 1)
        check(n == 2 ** (m - i) * 3 ** i * k - 1)
        initial += n * n
        n = step(n)
    check(n == y and step(n) == 2 ** (3 ** m))
    # Literal halving path checked on small rails. Large rails use a
    # geometric sum and an independently expanded affine progression.
    after = y * y + (4 ** (3 ** m + 1) - 16) // 3
    if m <= 6:
        actual = 0
        while n > 2:
            actual += n * n
            n = step(n)
        check(actual == after and n == 2)
    a = x + 1
    closed = (a * a * (F(9, 4) ** m - 1) * F(4, 5)
              - 4 * a * (F(3, 2) ** m - 1) + m)
    check(closed == initial)
    check(x > 2 and 2 ** m * y > 3 ** m * x)
    ratio = F(initial + after, x * x) * F(4, 9) ** m
    check(ratio > 1)
    # Mutating the affine source to +3 must fail the advertised peak.
    bad = x
    for _ in range(m):
        bad = (3 * bad + 3) // 2 if bad % 2 else bad // 2
    check(bad != y)
    return {"m": m, "x_bits": x.bit_length(), "y_bits": y.bit_length(),
            "floor_1e6_scaled_green2": int(10 ** 6 * ratio)}


def exact_matrix(R, mutation):
    """Unnormalized coordinate edge form, all exterior incoming edges."""
    K = sp.zeros(R - 2)
    cut = sp.zeros(R - 2)
    for i in range(3, 2 * R + 1):
        y = step(i, mutation)
        row = sp.zeros(R - 2, 1)
        if i <= R:
            row[i - 3] += 1
        if 3 <= y <= R:
            row[y - 3] -= 1
        edge = (row * row.T) / i ** 2
        K += edge
        if i <= R and y <= R:
            cut += edge
    return K, cut


def matrix_check(R):
    K, cut = exact_matrix(R, False)
    M, cut_bad = exact_matrix(R, True)
    W = sp.diag(*[sp.Rational(1, n * n) for n in range(3, R + 1)])
    check((M - K).rank() == 1)
    check(M.det() > 0 and K.det() > 0)
    check(cut_bad.det() == 0)
    # Pin an initial segment as in the proof of the upper trace estimate.
    p = R // 3
    s = sp.Rational(1, 17)
    G = (K + s * W).inv()
    Gp = (K + s * W)[p-2:, p-2:].inv()
    loss = (W * G).trace() - (W[p-2:, p-2:] * Gp).trace()
    check(0 <= loss <= (p - 2) / s)
    for n in range(p + 1, R + 1):
        diag = Gp[n - p - 1, n - p - 1] / n ** 2
        u, up = n, 0
        while u <= R:
            u *= 2
            up += u * u
        check(diag <= min(1 / s, F(up, n * n)))
        y, down, seen = n, 0, set()
        while p < y <= R and y not in seen:
            seen.add(y)
            down += y * y
            y = step(y)
        if y not in seen:
            check(diag <= F(down, n * n))
    return {"R": R, "regularized_pin_trace_loss": str(loss),
            "mutation_leaky_cap3": str(1 / M.inv()[0, 0]),
            "mutation_neumann_nullity": R - 2 - cut_bad.rank(),
            "actual_neumann_nullity": R - 2 - cut.rank()}


def densities(length, Q):
    # Independent counts by literal full periods and symbolic word weights.
    counts = defaultdict(int)
    for x in range(2 ** length, 2 ** (length + 1)):
        y, odd = x, 0
        for i in range(1, length + 1):
            odd += y % 2
            y = step(y)
            if 3 ** odd >= Q * 2 ** i:
                counts[i] += 1
                break
    fair, tilt = F(0), F(0)
    for i in range(1, length + 1):
        num = 0
        for w in product((0, 1), repeat=i):
            k = sum(w)
            if 3 ** k < Q * 2 ** i:
                continue
            if any(3 ** sum(w[:j]) >= Q * 2 ** j for j in range(1, i)):
                continue
            num += 1
            fair += F(1, 2 ** i)
            tilt += F(3 ** k, 4 ** i)
        check(counts[i] == num * 2 ** (length - i))
    check(Q * fair <= tilt < F(3, 2) * Q * fair)
    return {"depth": length, "Q": Q, "fair_hit": str(fair),
            "tilted_hit": str(tilt), "literal_count": sum(counts.values())}


def cells(X, R, Q, horizon):
    """Test the disjoint-cell bound directly on smaller boxes, a=2."""
    groups = defaultdict(list)
    for x in range(X, 5 * X // 4 + 1):
        y = x
        for i in range(1, horizon + 1):
            y = step(y)
            if y >= Q * X:
                check(y <= R)
                groups[y].append((x, i))
                break
    # Forward classification independently checked by reverse BFS.
    label = {z: z for z in groups}
    todo = deque(label)
    while todo:
        y = todo.popleft()
        for x in [2 * y] + ([(2 * y - 1) // 3] if y % 3 == 2 else []):
            if 3 <= x <= R and x not in label:
                label[x] = label[y]
                todo.append(x)
    for x in range(3, R + 1):
        y, seen = x, set()
        while 3 <= y <= R and y not in groups and y not in seen:
            seen.add(y)
            y = step(y)
        check(label.get(x) == (y if y in groups else None))
    energy, mass, external = defaultdict(F), defaultdict(F), F(0)
    for x, z in label.items():
        mass[z] += F(1, x * x)
    for x in range(3, 2 * R + 1):
        y = step(x)
        b, c = label.get(x), label.get(y)
        if b == c:
            continue
        if x <= R and y <= R:
            check(x in groups)
        else:
            external += F(1, x * x)
        for z in (b, c):
            if z is not None:
                energy[z] += F(1, x * x)
    check(0 < external <= F(1, R // 2))
    check(sum(energy.values()) <= 2 * (len(groups) * F(1, (Q*X)**2) + external))
    for z, items in groups.items():
        check(all(label[x] == z for x, _ in items))
        check(mass[z] >= len(items) * F(16, 25 * X ** 2))
    witness = max(groups, key=lambda z: len(groups[z]))
    check(len(groups[witness]) >= 2)
    bounds = {str(t): sum(2 * energy[z] <= t * mass[z] for z in groups)
              for t in [F(1, 100), F(1, 20), F(1, 10), F(1, 2)]}
    check(bounds["1/2"] > 0)
    return {"R": R, "X": X, "Q": Q, "horizon": horizon,
            "hits": sum(map(len, groups.values())), "cells": len(groups),
            "collision_target": witness, "starts_times": groups[witness],
            "minmax_rank_lower_bounds": bounds,
            "floor_1e10_exterior_energy": int(10 ** 10 * external)}


def sieve(k, H=2, J=2):
    # Classify a complete ternary period by both inverse recursion and
    # congruence cylinders, including the final endpoint of the interval.
    Y, R = 3 ** k, J * 3 ** k
    by_class, by_tree = [set(), set()], [set(), set()]
    budget = F(0)
    for j in range(1, k + 1):
        for w in product((0, 1), repeat=j):
            first = 3 ** sum(w) > H * 2 ** j and all(
                3 ** sum(w[-t:]) <= H * 2 ** t for t in range(1, j))
            final = j == k and 2 * J * 3 ** sum(w) >= 2 ** j
            if not first and not final:
                continue
            offset = sum(b * 2 ** i * 3 ** sum(w[i+1:])
                         for i, b in enumerate(w))
            modulus = 3 ** sum(w)
            residue = offset * pow(2 ** j, -1, modulus) % modulus
            labels = range(Y + residue, 2 * Y + 1, modulus)
            if first:
                by_class[0].update(labels)
                budget += F(modulus, 4 ** j)
            if final:
                by_class[1].update(labels)
    check(budget <= 1 and len(by_class[0]) <= F(2 * Y, H * H))
    entries, survivors, max_in = 0, 0, 0
    for y in range(Y, 2 * Y + 1):
        frontier = [(y, 0, True)]
        incoming = []
        for j in range(1, k + 1):
            out = []
            for z, odds, stayed in frontier:
                prev = [(2 * z, odds)]
                if z % 3 == 2:
                    prev.append(((2 * z - 1) // 3, odds + 1))
                for n, u in prev:
                    check(step(n) == z)
                    if 3 ** u > H * 2 ** j:
                        by_tree[0].add(y)
                    if j == k and 2 * J * 3 ** u >= 2 ** j:
                        by_tree[1].add(y)
                    if n > R and stayed:
                        incoming.append((j, u, n))
                    out.append((n, u, stayed and n <= R))
            frontier = out
        if y in by_class[0] or y in by_class[1]:
            continue
        survivors += 1
        check(all(not stayed for _, _, stayed in frontier))
        check(len(incoming) <= 6 * k * k * H * J)
        entries += len(incoming)
        max_in = max(max_in, len(incoming))
        for j, u, n in incoming:
            A = F(3 ** u, 2 ** j)
            check(F(1, 4 * J) <= A <= F(2, J))
            check(0 <= y - A * n <= F(k * H, 2))
    check(by_class == by_tree and survivors > 0 and entries > 0)
    return {"depth": k, "Y": Y, "H": H, "J": J,
            "removed_high": len(by_tree[0]), "removed_terminal": len(by_tree[1]),
            "prefix_budget": str(budget), "remaining": survivors,
            "incoming": entries, "max_incoming": max_in}


def main():
    report = {
        "scope": "finite exact controls, a=2, no asymptotic lift",
        "rails": [rail(m) for m in list(range(1, 8)) + [9, 11]],
        "sieve": [sieve(k) for k in (6, 7, 8)],
        "matrices": [matrix_check(R) for R in (12, 24, 35)],
        "tilt": [densities(12, q) for q in (2, 5, 13)],
        "cells": [cells(256, 4096, 2, 20), cells(2048, 16384, 2, 20)],
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
