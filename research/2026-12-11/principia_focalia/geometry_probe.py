"""IG-1..5. Standalone finite identities and controls. No asymptotic certification."""
from cmath import exp
from fractions import Fraction as F
import json
from math import cos, floor, fsum, lcm, pi, sin, sqrt


def exact_controls():
    # Three-point grid. For k not divisible by three, the two nontrivial
    # characters have equal power by conjugation and finite orthogonality.
    rows = []
    for masses in [(1, 0, 0), (1, 1, 1), (1, 3, 5)]:
        p = [F(m, sum(masses)) for m in masses]
        d = sum(x*x for x in p)
        off = d - sum(x*y for i, x in enumerate(p) for y in p[:i])
        bank = [k for k in range(1, 49) if k % 16]
        power = {k: off if k % 3 else F(1) for k in bank}
        assert sum(power.values()) == 45*d
        # Exact normalization control, 1/10 in place of 1/pi^2 here only.
        for t in [F(1), F(1, 2), F(3, 4)]:  # exp(-2s)
            w = {k: t**k/(10*k*k) for k in bank}
            z, m1, m2 = [sum(k**j * w[k]*power[k] for k in bank)
                         for j in range(3)]
            d0, d1, d2 = [sum(k**j * w[k] for k in bank) for j in range(3)]
            beta = m1/z
            centered = sum(w[k]*power[k]*(k-beta)**2 for k in bank)
            assert 0 < z <= d0 < F(1, 6)
            assert centered == m2-m1**2/z > 0
            assert 4*centered/z == -2*((-2*m2)*z + 2*m1*m1)/z**2
            # Fisher metric including both the vacuum and failed clock ports.
            fisher = (2*d1)**2/(1-d0)
            for k in bank:
                for q in (power[k], 1-power[k]):
                    if q:
                        fisher += (-2*k*w[k]*q)**2/(w[k]*q)
            assert fisher/4 == d2 + d1*d1/(1-d0) > centered
            rows.append(dict(masses=masses, collision=str(d), filter=str(t)))
    return rows


def cofactor_shell(b):
    u, h = F(0), 3
    y = []
    for n in range(1, 2*b):
        h = lcm(h, 2*n-1)
        u = 16*u + F(4, 8*n-7) - F(2, 8*n-4) - F(1, 8*n-3) - F(1, 8*n-2)
        if n >= b:
            y.append(F(floor((u % 1)*h), h))
    assert len(y) == b and all(v.denominator % 2 for v in y)
    return y


def inner(p, q):
    return sum(x.conjugate()*y for x, y in zip(p, q, strict=True))


def paired_terms(y, limit):
    # Independent signed DFTs, with matching labels (sigma,k,ell).
    b = len(y)
    for k in range(1, limit+1):
        if k % 16 == 0:
            continue
        for sign in (-1, 1):
            for ell in range(b):
                c = sum(exp(-2j*pi*sign*float((k*v+F(j*ell, b)) % 1))
                        for j, v in enumerate(y)) / b
                yield sign, k, ell, c


def replay(y, limit, s):
    bank = list(paired_terms(y, limit))
    ks = [k for k in range(1, limit+1) if k % 16]

    def ket(s0, x0, theta0):
        z0 = fsum(exp(-2*s0*k).real/(pi*k)**2 for k in ks)
        return [complex(sqrt(1-z0))] + [
            exp(-s0*k + 1j*sign*(theta0+k*x0)*(ell == 0))*c/(sqrt(2)*pi*k)
            for sign, k, ell, c in bank
        ]

    # Moments computed without the clock DFT, using ordered phase differences.
    power = {k: fsum(cos(2*pi*float((k*(a-b)) % 1))
                     for a in y for b in y)/len(y)**2 for k in ks}
    w = {k: exp(-2*s*k).real/(pi*k)**2 for k in ks}
    z, m1, m2 = [fsum(w[k]*power[k]*k**j for k in ks) for j in range(3)]
    d0, d1, d2 = [fsum(w[k]*k**j for k in ks) for j in range(3)]
    W, M = d2 + d1*d1/(1-d0), m2-m1*m1/z
    beta = m1/z
    point = [s, 0.41, -0.29]
    q = ket(*point)
    twist = ket(s, point[1], point[2]+pi)
    errors = [abs(inner(q, q)-1), abs(inner(q, twist)-(1-2*z)),
              max(abs(abs(a)**2-abs(b)**2) for a, b in zip(q, twist, strict=True))]
    ds, dx, dt = vel = [0.17, -0.21, 0.31]
    step = 1e-6

    def diff(direction):
        left, right = [ket(*(a+e*step*b for a, b in zip(point, direction, strict=True)))
                       for e in (-1, 1)]
        return [(r-l)/(2*step) for l, r in zip(left, right, strict=True)]

    gradients = [diff(axis) for axis in [(1, 0, 0), (0, 1, 0), (0, 0, 1)]]
    gram = [[W, 0, 0], [0, m2, m1], [0, m1, z]]
    for i, g in enumerate(gradients):
        errors.append(abs(inner(q, g)))
        for j, f in enumerate(gradients):
            errors.append(abs(inner(g, f).real-gram[i][j]))

    # Action of the commutator on the matched coefficient vector.
    A = [-d1/(1-d0)] + [k for _, k, _, _ in bank]
    C = [0] + [sig*(dt+k*dx)*(ell == 0) for sig, k, ell, _ in bank]
    aq = [a*b for a, b in zip(A, q, strict=True)]
    norm, mean = inner(q, q), inner(q, aq)
    joint = [-1j*ds*(a*norm-b*mean)
             for a, b in zip(aq, q, strict=True)]
    hq = [j-c*b for j, c, b in zip(joint, C, q, strict=True)]
    errors.extend([abs(inner(q, hq)),
                   abs(inner(joint, joint)-W*ds**2),
                   abs(inner(hq, hq)-(W*ds**2+M*dx**2+z*(dt+beta*dx)**2)),
                   max(abs(a-1j*b) for a, b in zip(hq, diff(vel), strict=True))])
    # Estimate Ric_uu via the Jacobi scale on the theta launch. Compare to
    # the differentiated phase orbit and the same-marginal static solution.
    focus = pi/sqrt(2*z)  # kappa = omega = 1
    h = 1e-3
    ric = 8*sin(pi*h/4)**2/(h*focus)**2
    errors.append(abs(ric-inner(gradients[2], gradients[2]).real))
    assert z > 0 and W > M > 0 and max(errors) < 2e-7
    return dict(B=len(y), cutoff=limit, filter=s, Z=z, W=W, M=M,
                focus=focus, max_abs_error=max(errors))


if __name__ == "__main__":
    controls = exact_controls()
    actual = [replay(cofactor_shell(b), limit, s)
              for b, limit, s in [(4, 19, 0.2), (8, 33, 0.1), (16, 65, 0.04)]]
    lock = replay([F(0)]*8, 33, 0.1)
    assert abs(lock["W"]-actual[1]["W"]) < 1e-13
    assert lock["Z"] > actual[1]["Z"]
    print(json.dumps(dict(exact_controls=controls, floating_cofactors=actual,
                          floating_lock=lock), indent=2))
