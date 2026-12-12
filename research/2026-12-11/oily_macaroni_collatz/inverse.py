"""Integer certificate and adversarial controls for INVERSE.md (NumPy)."""
from fractions import Fraction
from hashlib import sha256
import json

import numpy as np


K = 10
N = 3 ** K
M = 20
SCALE = 10 ** 6
STEPS = 40


def check(ok):
    if not ok:
        raise AssertionError("inverse certificate failed")


def coefficients():
    # No floating-point construction. Prove each lower coefficient
    # independently by taking sixth powers.
    a = []
    for e in range(1, M+1):
        low, high = 0, 2 * SCALE
        target = 3 ** 5 * SCALE ** 6
        while high > low + 1:
            mid = (low + high) // 2
            if mid ** 6 * 2 ** (5 * e) <= target:
                low = mid
            else:
                high = mid
        check(low ** 6 * 2 ** (5 * e) <= target < (low+1) ** 6 * 2 ** (5 * e))
        a.append(low)
    return a


def construct(a):
    # Three lifts of each ternary unit at depth K. Nonintegral and
    # nonunit children are represented by index zero with weight zero.
    check(3 * N * 2 ** M < 2 ** 63)
    roots = np.arange(3 * N, dtype=np.int64).reshape(3, N)
    idx = []
    for e in range(1, M+1):
        v = (2 ** e * roots - 1) % (3 * N)
        idx.append(np.where((v % 3 == 0) & (v % 9 != 0), v // 3, 0))
    W = np.full(N, 10 ** 8, dtype=np.int64)
    W[::3] = 0
    bound = 0
    for _ in range(STEPS):
        limit = int(W.max()) * sum(a)
        check(limit < 2 ** 63)
        bound = max(bound, limit)
        v = np.zeros((3, N), dtype=np.int64)
        for weight, child in zip(a, idx):
            v += weight * W[child]
        W = v.min(axis=0) // SCALE
        W[::3] = 0
    return [int(t) for t in W], bound


def verify(a, W):
    # Plain Python integer verifier. Check every lift directly on a
    # positive odd representative. No dependence on NumPy indexing here.
    units = [t for i, t in enumerate(W) if i % 3]
    check(len(W) == N and min(units) > 0 and not any(W[::3]))
    least = None
    checked = 0
    unweighted_fail = 0
    for y in range(1, 6 * N, 2):
        if y % 3 == 0:
            continue
        total, unweighted = 0, 0
        for e, b in enumerate(a, start=1):
            z, r = divmod(2 ** e * y - 1, 3)
            if r or z % 3 == 0:
                continue
            check(z > 0 and z % 2 and (3*z + 1) == 2 ** e * y)
            total += b * W[z % N]
            unweighted += b
        den = SCALE * W[y % N]
        check(total * 1000 >= 1001 * den)
        if not least or total * least[1] < least[0] * den:
            least = (total, den, y)
        # Even the upper coefficient bounds fail for the constant witness.
        unweighted_fail += (unweighted + M < SCALE)
        checked += 1
    check(checked == 2 * N and unweighted_fail > 0)
    return {"unit_lifts_checked": checked, "min_W": min(units),
            "max_W": max(units), "least_lift_odd_representative": least[2],
            "least_ratio": str(Fraction(*least[:2])),
            "constant_witness_failures_certified": unweighted_fail,
            "W_csv_sha256": sha256(",".join(map(str, W)).encode("ascii")).hexdigest()}


def edge_controls():
    # Overlaps within one source are deliberate. Edges (identified by
    # source) from distinct accelerated parents cannot coincide.
    parent, repeated, loops = {}, 0, 0
    for y in range(1, 501, 2):
        if y % 3 == 0:
            continue
        for e in range(1, M + 1):
            z, r = divmod(2 ** e * y - 1, 3)
            if r or z % 3 == 0:
                continue
            x = z
            loops += (y == z)
            for _ in range(e):
                if x in parent:
                    check(parent[x] == y)
                    repeated += 1
                parent[x] = y
                x = (3 * x + 1) // 2 if x % 2 else x // 2
            check(x == y)
    check(loops == 1 and repeated > 0)
    return {"unit_odd_parents_through": 500, "distinct_sources": len(parent),
            "shared_within_parent": repeated, "accelerated_self_loops": loops}


if __name__ == "__main__":
    a = coefficients()
    W, bound = construct(a)
    print(json.dumps({"scope": "exact finite subeigenvector, delta=5/6",
                      "max_e": M, "ternary_depth": K, "scale": SCALE,
                      "integer_coefficients": a, "recurrence_steps": STEPS,
                      "max_intermediate_upper_bound": bound,
                      "verification": verify(a, W), "edges": edge_controls()},
                     sort_keys=True, indent=2))
