"""Large-level inverse-tree certificate (numpy; optional heavy probe).

    python inverse_tree_bigk.py K P Q [S B]

Proposes a subsolution u on Z/3^K at exponent a = P/Q by float power iteration,
quantizes it to integers U (u = U / 2^S) and then VERIFIES in exact int64
arithmetic (no overflow: S + B + 1 <= 62 is asserted) that

    U[rho] * 2^B <= W2 * U[2 rho] + [rho = 2 mod 3] * W3 * min_j U[n0(rho) + j 3^(K-1)]

for every class rho, with W2/2^B <= 2^-a and W3/2^B <= (3/2)^a verified by exact
big-integer powering (om_core.dyadic_lower_power).  The float iteration is only a
search heuristic; the theorem uses the integer inequalities alone.

The full vector is too large to commit for K >= 12; the receipt stores its
SHA-256 (little-endian int64 bytes) and the run is deterministic.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from om_core import dyadic_lower_power  # noqa: E402


def run(k: int, p: int, q: int, S: int = 36, B: int = 25, iters: int = 600, tol: float = 1e-10):
    assert S + B + 1 <= 62, "int64 overflow guard"
    t0 = time.time()
    M = 3**k
    M1 = M // 3
    assert M < 2**31
    r = np.arange(M, dtype=np.int64)
    idx2 = ((2 * r) % M).astype(np.int32)
    has = r % 3 == 2
    hidx = np.nonzero(has)[0].astype(np.int32)
    n0 = (((2 * r[has] - 1) // 3) % M1).astype(np.int32)
    live = r % 3 != 0
    del r, has
    a = p / q
    w2 = 2.0 ** (-a)
    w3 = 1.5**a

    def F(u):
        v = w2 * u[idx2]
        m = np.minimum(np.minimum(u[n0], u[n0 + M1]), u[n0 + 2 * M1])
        v[hidx] += w3 * m
        return v

    u = live.astype(np.float64)
    lo = hi = 0.0
    it = 0
    for it in range(iters):
        v = F(u)
        ratio = v[live] / u[live]
        lo, hi = float(ratio.min()), float(ratio.max())
        del ratio
        if hi - lo < tol * hi:
            break
        np.sqrt(u * v, out=u)
        u /= u.max()
        del v
    u /= u.max()
    U = np.floor(u * float(1 << S)).astype(np.int64)
    U[~live] = 0
    del u

    # ---------------- exact verification (integers only) ----------------
    W2 = dyadic_lower_power(1, 2, p, q, B)
    W3 = dyadic_lower_power(3, 2, p, q, B)
    assert int(U.max()) <= (1 << S) and int(U.min()) >= 0
    min_live = int(U[live].min())
    assert min_live >= 1, "certificate not positive on live classes"
    rhs = np.int64(W2) * U[idx2]
    m = np.minimum(np.minimum(U[n0], U[n0 + M1]), U[n0 + 2 * M1])
    rhs[hidx] += np.int64(W3) * m
    del m
    diff = rhs - (U << np.int64(B))
    del rhs
    ok = bool((diff[live] >= 0).all())
    min_slack = int(diff[live].min())
    del diff
    sha = hashlib.sha256(U.astype("<i8").tobytes()).hexdigest()
    facts = {
        "k": k, "z": 3, "a": [p, q], "a_float": a, "S": S, "B": B, "W2": W2, "W3": W3,
        "classes": M, "live_classes": int(live.sum()),
        "verified_exact_int64": ok,
        "min_live_U": min_live,
        "min_slack_units_2^-(S+B)": min_slack,
        "U_class_1": int(U[1 % M]), "U_class_4": int(U[4 % M]), "U_class_2": int(U[2 % M]),
        "float_ratio_bounds": [lo, hi], "power_iterations": it + 1,
        "sha256_U": sha, "seconds": round(time.time() - t0, 1),
    }
    if not ok:
        raise AssertionError(json.dumps(facts))
    return U, facts


if __name__ == "__main__":
    k, p, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    S = int(sys.argv[4]) if len(sys.argv) > 4 else 36
    B = int(sys.argv[5]) if len(sys.argv) > 5 else 25
    U, facts = run(k, p, q, S, B)
    print(json.dumps(facts, indent=1))
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "receipts", f"inverse_tree_k{k}_a{p}_{q}.json")
    with open(out, "w") as fh:
        json.dump(facts, fh, indent=1)
        fh.write("\n")
    if k <= 9:
        np.save(os.path.join(here, "receipts", f"inverse_tree_k{k}_a{p}_{q}_U.npy"), U)
