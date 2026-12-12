"""One-way angular readout and a serial history clock. Floating diagnostics."""
import json
from fractions import Fraction
from math import pi, sqrt

import numpy as np


def fourier(d):
    j = np.arange(d)
    return np.exp((2j*pi/d) * np.outer(j, j))/sqrt(d)


def green_example():
    # Authentic B=2, raw zero-seeded clocks 2,3, all marks k=1,2.
    u = Fraction(0)
    ys = []
    for n in range(1, 4):
        u = 16*u + Fraction(4, 8*n-7) - Fraction(2, 8*n-4)
        u -= Fraction(1, 8*n-3) + Fraction(1, 8*n-2)
        if n >= 2:
            ys.append(u % 1)
    a, q = [sqrt(1 - 1.25/pi**2)], [0]
    for k in [1, 2]:
        # All ports occupied since k times the difference is neither 0 nor 1/2.
        assert (2*k*(ys[0]-ys[1])) % 1 != 0
        for sign in [-1, 1]:
            for t in [0, 1]:
                c = sum(np.exp(-2j*pi*sign*float((k*y+j*Fraction(t, 2)) % 1))
                        for j, y in enumerate(ys))/2
                a.append(c/(sqrt(2)*pi*k))
                q.append(sign*k*(t == 0))
    a, q = np.array(a), np.array(q)
    d = len(q)
    assert d == 9 and abs(np.linalg.norm(a)-1) < 1e-13
    fft = fourier(d)
    wrong = []
    for x in [0, .61, -np.pi, 1.32]:
        v = a*np.exp(1j*q*x)
        pair = np.diag(v)
        assert np.allclose(pair @ pair.conj().T, np.diag(abs(a)**2))
        target = np.outer(v, v.conj())
        fixed = np.zeros_like(target)
        mutated = np.zeros_like(target)
        for f in fft:
            outcome = pair @ f
            assert abs(np.linalg.norm(outcome)**2 - 1/d) < 1e-13
            good = outcome*f.conj()*sqrt(d)
            bad = outcome*f*sqrt(d)
            fixed += np.outer(good, good.conj())
            mutated += np.outer(bad, bad.conj())
        assert np.linalg.norm(fixed - target) < 1e-13
        wrong.append(1 - np.vdot(v, mutated @ v).real)
    assert min(wrong) > .05
    # State rank on the orbit is five even though the message alphabet is nine.
    orbits = [a*np.exp(2j*pi*q*j/5) for j in range(5)]
    assert np.linalg.matrix_rank(orbits) == 5
    return dict(records=list(map(str, ys)), occupied=d, orbit_dimension=5,
                wrong_sign_infidelity_min=round(min(wrong), 9))


def quantum_message():
    # Test the isometry on the complete correlated subspace and its inverse.
    rng = np.random.default_rng(17015)
    for D in range(2, 39):
        d = int(np.ceil(np.sqrt(D)))
        assert (d-1)**2 < D <= d*d
        c = rng.normal(size=D) + 1j*rng.normal(size=D)
        c /= np.linalg.norm(c)
        v = []
        for j in range(D):
            p, r = divmod(j, d)
            v.append(np.roll(np.diag(np.exp(2j*pi*r*np.arange(d)/d)), p, axis=0))
        v = np.asarray(v)
        # Register order S, E, R. Columns of v are indexed by E.
        code = v.transpose(0, 2, 1)/sqrt(d)
        mat = code.reshape(D, d*d)
        assert np.linalg.norm(mat @ mat.conj().T - np.eye(D)) < 1e-12
        before = c[:, None, None]*code
        actual = np.einsum("jre,jar->jae", v.conj(), before)
        target = c[:, None, None]*np.eye(d)[None, :, :]/sqrt(d)
        assert np.linalg.norm(actual-target) < 1e-12
        assert np.linalg.norm(before-target) > .01
    return dict(minimum_labels=2, maximum_labels=38, dimensions_checked=37)


def coherence_trials():
    rng = np.random.default_rng(4391)
    trials = exact = 0
    for d in range(2, 10):
        p = np.sort(rng.uniform(.05, 1, d-1))[::-1]
        p /= sum(p)
        for m in range(1, d+1):
            bound = sqrt(sum(p[:m-1]))
            # Directly sum the trace norms of the transmitted cross operators.
            x = np.zeros((d, d), complex)
            x[0, 1:] = np.sqrt(p)*np.exp(1j*np.arange(d-1))
            def transferred(effects):
                assert np.linalg.norm(sum(effects)-np.eye(d)) < 1e-11
                return sum(np.linalg.norm(x * e.T, ord="nuc") for e in effects)
            effects = []
            for f in fourier(m):
                e = np.eye(d, dtype=complex)/m
                e[:m, :m] = np.outer(f.conj(), f)
                effects.append(e)
            assert abs(transferred(effects)-bound) < 1e-11
            exact += 1
            for _ in range(20):
                w = rng.normal(size=(m*d, d)) + 1j*rng.normal(size=(m*d, d))
                u = np.linalg.qr(w)[0].reshape(m, d, d)
                assert transferred([t.conj().T @ t for t in u]) <= bound+1e-11
                trials += 1
    return dict(cutoffs=exact, random_POVMs=trials)


def clock():
    # F,R,S are qubits. Fourier on F, copy F to R, then cancel on S.
    gates = [np.kron(fourier(2), np.eye(4)), np.zeros((8, 8)), np.zeros((8, 8))]
    for j in range(8):
        f, r, s = j >> 2, (j >> 1) % 2, j % 2
        gates[1][4*f+2*(r ^ f)+s, j] = 1
        gates[2][j, j] = (-1)**(r*s)
    n = len(gates)
    h = np.zeros((8*(n+1), 8*(n+1)), complex)
    for i, g in enumerate(gates):
        h[8*(i+1):8*(i+2), 8*i:8*(i+1)] = sqrt((i+1)*(n-i))*g/n
    h = h + h.conj().T
    vals, vec = np.linalg.eigh(h)
    assert abs(max(abs(vals))-1) < 1e-12
    v = np.array([sqrt(.8), 1j*sqrt(.2)])
    init = np.zeros(len(h), complex)
    init[[0, 5]] = v
    def evolve(frac):
        return vec @ (np.exp(-1j*frac*pi*n*vals/2)*(vec.conj().T @ init))
    for frac in [0, .17, .5, 1, 2]:
        z = evolve(frac)
        assert abs(np.linalg.norm(h@z)**2 - abs(np.vdot(z, h@z))**2-1/n) < 1e-12
    read = evolve(1)
    desired = (-1j)**n*np.kron(np.array([1,0,0,1])/sqrt(2), v)
    assert np.linalg.norm(read[:-8]) < 1e-12
    assert np.linalg.norm(read[-8:] - desired) < 1e-12
    assert np.linalg.norm(evolve(2) - (-1)**n*init) < 1e-12
    # An outside record of the middle R destroys the perfect endpoint echo.
    prob = [np.linalg.norm(read.reshape(-1, 2, 2)[:, r, :])**2 for r in [0, 1]]
    assert abs(sum(p**2 for p in prob)-.5) < 1e-12
    return dict(edges=n, midpoint_dephased_echo=.5, coherent_echo=1,
                variance="1/3", squared_length_over_edges="pi^2/4")


if __name__ == "__main__":
    assert __debug__
    print(json.dumps(dict(scope="finite floating checks only", green=green_example(),
                          erasure=coherence_trials(), quantum=quantum_message(), history=clock()), indent=2))
