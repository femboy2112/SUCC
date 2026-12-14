#!/usr/bin/env python3
"""Exact finite receipts for UC-01–05 and UA-01–06. Python with SymPy."""
from collections import Counter, defaultdict
from itertools import combinations, product
import json
from math import gcd, lcm

from sympy import Matrix, Rational as Q, diag, eye, kronecker_product, ones, zeros


def observation():
    events = [(x, b, x ^ b) for x, b in product(range(2), repeat=2)]
    assert Counter((a, x) for x, b, a in events) == Counter(product(range(2), repeat=2))
    assert all(x == a ^ b for x, b, a in events)
    # Initial output aliases 0 and 1. A legal later action separates them.
    advance = [0, 2, 2]
    read = [0, 0, 1]
    assert len(set(read)) == 2
    assert len({(read[x], read[advance[x]]) for x in range(3)}) == 3
    # Stochastic lift and posterior.
    p = ones(2, 1) / 2
    H = diag(*p) - p * p.T
    C = Matrix([[3, 1], [1, 3]]) / 4
    q = C * p
    posterior = diag(*p) * C.T * diag(*q).inv()
    HC = C * H * C.T
    noise = sum((p[i] * (diag(*C[:, i]) - C[:, i] * C[:, i].T)
                 for i in range(2)), zeros(2))
    assert HC + noise == diag(*q) - q * q.T
    d = Matrix([1, -1])
    assert posterior * d == d / 2 and H * C.T * HC.pinv() * d == 2 * d
    # Nonuniform deterministic prior with three labels compressed to two.
    p = Matrix([1, 2, 3]) / 6
    C = Matrix([[1, 1, 0], [0, 0, 1]])
    H = diag(*p) - p * p.T
    assert H * C.T * (C * H * C.T).pinv() * d == diag(*p) * C.T * diag(*(C * p)).inv() * d
    # A path metric requires signed internal rearrangement.
    B = Matrix([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1]])
    H = B.T * B
    C = Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1]])
    D = Matrix([[1, 1, 0], [0, 0, 1]])
    HC = C * H * C.T
    HD = D * HC * D.T
    L = H * C.T * HC.pinv()
    assert L * Matrix([1, 0, -1]) == Matrix([1, -1, 1, -1])
    assert L * HC * D.T * HD.pinv() == H * C.T * D.T * HD.pinv()
    P = H.pinv()
    R = HC.pinv()
    count = 0
    for x in product(range(-2, 3), repeat=3):
        z = Matrix([*x, -sum(x)])
        h = z - L * C * z
        assert C * h == zeros(3, 1)
        assert z.dot(P*z) == (C*z).dot(R*C*z) + h.dot(P*h)
        count += 1
    # The same metric transport test for elliptic, parabolic and hyperbolic maps.
    W = Matrix([[3, 1], [1, 2]])
    moves = [Matrix([[0, -1], [1, 0]]), Matrix([[1, 1], [0, 1]]), diag(Q(3, 2), Q(2, 3))]
    for i, move in enumerate(moves):
        assert move.det() == 1
        assert (move.T * move == eye(2)) == (i == 0)
        assert (move*d).dot((move*W*move.T).inv()*move*d) == d.dot(W.inv()*d)
    return {"path_contrasts": count, "contact_trials": len(events),
            "posterior_multiplier": "1/2", "inverse_multiplier": "2",
            "signed_lift": [1, -1, 1, -1], "metric_transports": len(moves)}


def orientations():
    banks = residues = 0
    counts = Counter()
    for size in (1, 2, 3):
        for mods in combinations(range(2, 10), size):
            banks += 1
            M = lcm(*mods)
            # Independent enumeration of fibers without a factorization or CRT.
            groups = defaultdict(list)
            for n in range(M):
                groups[tuple(min(n % m, (-n) % m) for m in mods)].append(n)
            for signature, bucket in groups.items():
                remaining = {i for i, m in enumerate(mods) if 2 * signature[i] % m}
                representatives = []
                while remaining:
                    start = min(remaining)
                    remaining.remove(start)
                    representatives.append(start)
                    queue = [start]
                    while queue:
                        i = queue.pop()
                        neighbors = {j for j in remaining if 2 * signature[i] % gcd(mods[i], mods[j])}
                        remaining -= neighbors
                        queue.extend(neighbors)
                assert len(bucket) == 2**len(representatives)
                assert len({tuple(n % mods[i] for i in representatives) for n in bucket}) == len(bucket)
                counts[len(bucket)] += 1
                residues += len(bucket)
    return {"banks": banks, "residues": residues, "fibers_by_size": dict(counts)}


def commutant_dimension(generators):
    # Column vectorization of AB-BA.
    n = generators[0].rows
    equations = Matrix.vstack(*(kronecker_product(eye(n), A) -
                               kronecker_product(A.T, eye(n)) for A in generators))
    return n * n - equations.rank()


def holonomy():
    I = eye(2)
    X = Matrix([[0, 1], [1, 0]])
    Z = diag(1, -1)
    v1 = diag(1, 0)
    v2 = I - v1
    e = Matrix([[0, 0], [1, 0]])
    table = {}
    for name, U, test, expected in [
        ("flat", I, False, (4, 1, 4)),
        ("scalar_minus", -I, False, (4, 1, 4)),
        ("split", Z, False, (2, 2, 2)),
        ("repaired", Z, True, (1, 1, 1)),
    ]:
        # One aggregate transport and the even vertex projection.
        P = kronecker_product(e, I) + kronecker_product(e.T, U)
        generators = [P, P.T, kronecker_product(v2, I)]
        if test:
            generators.append(kronecker_product(v1, X))
        d = commutant_dimension(generators)
        # Compute the generated matrix algebra independently by word closure.
        basis = [eye(4)]
        for B in basis:
            for A in generators:
                word = A*B
                if Matrix.hstack(*(b.reshape(16, 1) for b in [*basis, word])).rank() > len(basis):
                    basis.append(word)
        center = len(basis) - Matrix.hstack(*[
            Matrix.vstack(*[(B*A-A*B).reshape(16, 1) for A in generators])
            for B in basis]).rank()
        # Sum-of-squares energy with separate vertex variables.
        J = eye(4)
        rows = [(J.row_join(-J)), (-J).row_join(kronecker_product(U, U))]
        if test:
            rows.append((kronecker_product(X, X) - J).row_join(zeros(4)))
        gradient = Matrix.vstack(*rows)
        nullity = 8 - (gradient.T * gradient).rank()
        assert (d, center, nullity) == expected
        table[name] = {"algebra": len(basis), "commutant": d,
                       "center": center, "energy_nullity": nullity}
    assert commutant_dimension([Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])]) == 3
    edges = [(0, 0, 1), (1, 1, 1), (2, 0, Q(1, 2)), (2, 1, Q(1, 2))]
    kraus = [eye(3)[:, y] * eye(3)[x, :] * w**Q(1, 2) for x, y, w in edges]
    harmonic = diag(0, 1, Q(1, 2))
    assert sum((K.T * harmonic * K for K in kraus), zeros(3)) == harmonic
    assert any(K * harmonic != harmonic * K for K in kraus)
    return table


def step(a, x):
    return (a*x+1)//2 if x % 2 else x//2


def finite_matrix(a, M, K):
    H = zeros(M)
    outgoing = defaultdict(set)
    for n in range(1, 2*M*K+1):
        u, v = (n-1) % M, (step(a, n)-1) % M
        outgoing[u].add(v)
        c = Q(1, n*(n+1))
        H[u, u] += c
        H[v, v] += c
        H[u, v] -= c
        H[v, u] -= c
    assert H * ones(M, 1) == zeros(M, 1)
    for s in range(M):
        reachable = {s}
        for _ in range(M.bit_length()-1):
            reachable = set().union(*(outgoing[i] for i in reachable))
        assert len(reachable) == M
    return H


def graph_probe():
    records = []
    certificates = comparisons = 0
    for a in [3, 5]:
        for M in (2, 4, 8, 16, 32):
            h = (2*M-1)//a
            H = finite_matrix(a, M, 1)
            L = finite_matrix(a, M, 4)
            # A middle bank providing a second monotonicity check.
            W = finite_matrix(a, M, 2)
            inverses = [Z[1:, 1:].inv(method="DM") for Z in (H, L, W)]
            if M >= 4:
                C = eye(M//2).row_join(eye(M//2))
                assert C * H * C.T == finite_matrix(a, M//2, 2)
                coarse = (C * H * C.T)[1:, 1:].inv(method="DM")
            root = {1}
            for _ in range(M):
                for n in range(1, M+1):
                    y = step(a, n)
                    if y <= M and (n in root or y in root):
                        root.update((n, y))
            for x in range(2, M+1):
                r1, r4, r2 = [P[x-2, x-2] for P in inverses]
                eta = (1+Q(1, 2*M)) * (Q(1, 4)+Q(1, 2))
                assert r1 >= r2 >= r4 >= r2/(1+eta)
                assert 1/r4 - 1/r2 <= Q(1, 4*M+1)
                assert x in root or r4 >= h+1
                if r4 < h+1:
                    assert x in root
                    certificates += 1
                if x <= M//2:
                    assert r1 >= coarse[x-2, x-2]
                comparisons += 1
                if (a, M, x) in [(3, 4, 2), (3, 8, 3), (3, 32, 4),
                                   (3, 32, 27), (5, 16, 13), (5, 32, 13)]:
                    records.append({"multiplier": a, "M": M, "x": x,
                                    "R_K4_upper": str(r4), "threshold": h+1,
                                    "subthreshold": bool(r4 < h+1),
                                    "induced_connection": x in root})
    for cyc in [[1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26]]:
        assert [step(5, x) for x in cyc] == cyc[1:]+cyc[:1]
    for m in range(1, 33):
        M = 2**m
        x = M-1
        assert (M+1) % M == 1 % M
        for _ in range(m):
            assert x % 2 and step(3, -1) == -1
            x = step(3, x)
        assert x == 3**m-1
    return {"comparisons": comparisons, "strict_K4_certificates": certificates,
            "samples": records, "negative_shadow_depth": 32}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required for this probe")
    print(json.dumps({"UC": observation(), "orientation": orientations(),
                      "memory": holonomy(), "arithmetic": graph_probe()}, sort_keys=True, indent=2))

