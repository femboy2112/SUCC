"""FLOAT / OBSERVED diagnostic (numpy): bottom eigenvalue of the Dirichlet
restriction of the pinned form E_a to functions supported in [3, N].

lambda_min(N) >= inf spec(L_D^(a)) for every N and decreases to it as N grows,
so these floats are numerical UPPER estimates of the true bottom.  They are not
certificates; the certified LOWER bounds are OM-T4.  Usage: python spectral_bottom_observed.py
"""
import json, os, sys
import numpy as np

def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2

def bottom(a, N):
    n = N - 2                      # vertices 3..N
    B = np.zeros((n, n))
    extra = np.zeros(n)
    for x in range(3, N + 1):
        i = x - 3
        B[i, i] = 1.0
        t = T(x)
        if 3 <= t <= N:
            B[i, t - 3] = -(t / x) ** (a / 2)          # sqrt(mu(x)/mu(t))
        elif t > N:
            pass                                        # f(Tx) = 0 outside the aperture: row is just f(x)
        for ch in [2 * x] + ([(2 * x - 1) // 3] if (x % 3 == 2 and x >= 5) else []):
            if ch > N:
                extra[i] += (x / ch) ** a               # edge from outside: mu(ch) |f(x)|^2
    M = B.T @ B + np.diag(extra)
    return float(np.linalg.eigvalsh(M)[0])

if __name__ == "__main__":
    rows = {}
    for a in (0.25, 0.5, 0.84, 1.0, 1.5, 2.0):
        rows[str(a)] = {str(N): bottom(a, N) for N in (250, 500, 1000, 2000, 4000)}
        print(a, rows[str(a)], flush=True)
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump({"label": "OBSERVED floats, Dirichlet aperture [3,N]", "lambda_min": rows}, open(os.path.join(here, "receipts", "spectral_bottom_observed.json"), "w"), indent=1)
