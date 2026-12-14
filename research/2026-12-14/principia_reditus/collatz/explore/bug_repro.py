"""Reproduces instrument failure F5 (exploratory): applying the periodic-class weight
3*4^-a/(1-4^-P) also for gaps a > P = 2*3^j double counts and inflates the mass of nu_j."""
import numpy as np


def masses(J, A=45, fixed=False):
    nu = np.ones(1); out = []
    for j in range(J):
        N1 = 3 ** (j + 1); base = 3 * np.arange(3 ** j, dtype=np.int64) + 1; new = np.zeros(N1)
        inv2 = pow(2, -1, N1); m = 1; P = 2 * 3 ** j
        for a in range(1, (min(A, P) if fixed else A) + 1):
            m = (m * inv2) % N1; w = 3.0 * 4.0 ** (-a) / (1 - 4.0 ** (-P))
            new += np.bincount((base * m) % N1, weights=w * nu, minlength=N1)
        nu = new; out.append(round(float(nu.sum()), 12))
    return out


print("buggy total mass j=1..10:", masses(10))
print("fixed total mass j=1..10:", masses(10, fixed=True))
