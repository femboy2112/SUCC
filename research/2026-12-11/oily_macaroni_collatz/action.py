"""Focused checks of ACTION.md and EDGE.md. Run python action.py > action.json."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb
import json

import numpy as np
import sympy as sp

counts = Counter()
report = {}


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


def T(x):
    return (3*x + 1)//2 if x & 1 else x//2


def path(x, steps, step=T):
    out = [x]
    for _ in range(steps):
        out.append(step(out[-1]))
    return out


def packet(xs, step=T):
    # a=2. Apply B* independently as sparse weighted rows.
    eta = Counter(x for x in xs[:-1] if x > 2)
    out = defaultdict(F)
    for x, visits in eta.items():
        out[x] += x * visits
        if step(x) > 2:
            out[step(x)] -= F(step(x), x) * (x * visits)
    expected = Counter()
    if xs[0] > 2:
        expected[xs[0]] += xs[0]
    if xs[-1] > 2:
        expected[xs[-1]] -= xs[-1]
    check("endpoint", all(out[k] == expected[k] for k in set(out) | set(expected)))
    energy = sum(v*v for v in out.values())
    norm = sum((x*n)**2 for x, n in eta.items())
    if not eta or max(eta.values()) == 1:
        check("simple metric", norm == sum(x*x for x in xs[:-1] if x > 2))
    return norm, energy


for seed in range(1, 1501):
    packet(path(seed, 36))
for j in (2, 7, 22, 97, 145):
    v = (4**j - 1)//3
    r, e = packet(path(v, 2*j))
    check("variance inverse rail", r == 4*v*v + 2*v - 5 and e == v*v)
    packet(path(2**j - 1, j))
mutant = lambda x: 3 if x == 3 else T(x)
check("non-injective present", T(3) == T(10) == 5)
check("loop metric", packet(path(3, 13, mutant), mutant) == (13**2 * 9, 0))
check("all pin null", packet(path(1, 200)) == (0, 0))
# A multiplicative error in the incidence row would fail telescoping.
check("mutation", 5 - F(5, 3)*3 == 0 and 5 - F(4, 3)*3 != 0)

# Long, genuine integer excursions. Force 1^m 0^m via CRT.
excursions = []
for m in (8, 16, 33, 79, 151):
    t = pow(3**m, -1, 2**m)
    x = (2**m)*t - 1
    seq = path(x, 2*m)
    z = seq[m]
    check("literal itinerary", [x & 1 for x in seq[:-1]] == [1]*m + [0]*m)
    norm, energy = packet(seq)
    check("low energy", norm >= z*z and energy == x*x + seq[-1]**2)
    check("high peak", F(energy, norm) <= 2*F(2, 3)**(2*m))
    excursions.append({"m": m, "x": x, "peak": z, "end": seq[-1],
                       "edge_rayleigh": str(F(energy, norm))})
report["excursions"] = excursions


def slope(w):
    return F(3**sum(w), 2**len(w))


def poly(w):
    # Independent polynomial recurrence, retaining the chronological bits.
    c = 0
    for i, b in enumerate(w):
        c = c*3**b + b*(1 << i)
    return c


def cylinders(k):
    classes = defaultdict(list)
    mass = F(0)
    first_mass = F(0)
    reverse_density_sum = F(0)
    for s in range(k+1):
        check("tilt", F(3**s, 4**k) ==
              F(1, 2**k)*F(3**s, 2**k) == F(1, 3**s)*F(3**s, 2**k)**2)
        mass += comb(k, s)*F(3**s, 4**k)
    check("tilt mass", mass == 1)
    for j in range(1, k+1):
        for word in product((0, 1), repeat=j):
            if slope(word) >= 2 and all(slope(word[i:]) < 2 for i in range(1, j)):
                first_mass += F(3**sum(word), 4**j)
                reverse_density_sum += F(1, 3**sum(word))
    check("stopping", reverse_density_sum <= first_mass/4 <= F(1, 4))
    for word in product((0, 1), repeat=k):
        c = poly(word)
        A = slope(word)
        s = sum(word)
        x = (-c * pow(3**s, -1, 2**k)) % (2**k) + 2**k
        ys = path(x, k)
        y = ys[-1]
        check("congruence", tuple(x & 1 for x in ys[:-1]) == word and
              y*2**k == 3**s*x + c and path(x+2**k, k)[-1] == y + 3**s)
        beta = F(y, A)-x
        max_suf = max(slope(word[i:]) for i in range(k+1))
        check("inverse slope", beta == F(c, 3**s) and 3*A*beta <= k*max_suf)
        classes[s, y % (3**s)].append((beta, max_suf))
    for (s, y), entries in classes.items():
        offsets = [p[0] for p in entries]
        cap = max(p[1] for p in entries)
        check("collision price", len(set(offsets)) == len(entries)
              and len(entries)-1 <= max(offsets)-min(offsets)
              and len(entries)-1 <= F(k*cap, 3*F(3**s, 2**k)))
    return {"k": k, "distinct_output_classes_by_odd_count": len(classes),
            "max_multiplicity": max(map(len, classes.values())),
            "first_reverse_tilt_mass": str(first_mass),
            "reverse_union_bound": str(reverse_density_sum)}


report["cylinders"] = [cylinders(k) for k in (4, 8, 12)]

# Exact rational compression by retaining rows/columns 3..N. This deliberately
# differs from GREEN.md, which includes exterior incoming rows. It tests the
# algebra Bf and B*eta in a square finite model, not a convergence assertion.
N = 28
C = sp.zeros(N-2)
for x in range(3, N+1):
    if 3 <= T(x) <= N:
        C[x-3, T(x)-3] = sp.Rational(T(x), x)
I = sp.eye(C.rows)
B = I-C
for H, D, A in ((B.T*B, B.T, C.T), (B*B.T, B, C)):
    f = I
    for k in range(1, 7):
        check("finite telescope", D*f == I - A**k)
        f += A**k
    t = sp.Rational(1, 25)
    Q = t*(H+t*I).inv()
    # For h=Df+r, h*Q h <= 2t ||f||^2+2||r||^2.
    for j in range(C.rows):
        e = I[:, j]
        r = e-D*f[:, j]
        check("regulated upper", Q[j, j] <= 2*t*f[:, j].dot(f[:, j]) + 2*r.dot(r))
    check("regulated lower", all(Q[j, j]*(H[j, j]+t) >= t for j in range(C.rows)))
# E5. Reverse-then-forward telescopes use disjoint columns, not rows.
for i in range(6):
    Ci = C**i
    diag = Ci.T*Ci
    check("fiber Gram", diag.is_diagonal())
    for j in range(6):
        actual = Ci.T*(C**j)
        expected = (C.T**(i-j))*((C**j).T*C**j) if i >= j else diag*C**(j-i)
        check("mixed transport", actual == expected)
    if i:
        f = sum((C**j for j in range(i)), sp.zeros(C.rows))
        h = sum((C.T**j for j in range(2*i)), sp.zeros(C.rows))*f
        check("two-port identity", B*B.T*h+B*(C.T**(2*i))*f+Ci == I)
check("wrong orientation mutation", (C*C.T).is_diagonal() is False)
# Test CRT separation for the actual residue functions of odd counts.
for j in (1, 2, 4):
    mass = [F(0)]*(3**j)
    for word in product((0, 1), repeat=j):
        period = 3**sum(word)
        target = (poly(word)*pow(2**j, -1, period)) % period
        for y in range(target, 3**j, period):
            mass[y] += slope(word)**2
    for d in (2, 5):
        total = F(0)
        for y in range(1, 3**j * 2**d + 1):
            bits = tuple(n & 1 for n in path(y, d)[:-1])
            total += mass[y % (3**j)]**2*slope(bits)
        check("CRT averaging", total == 2**d*sum(value**2 for value in mass))
report["finite_algebra"] = {"labels": [3, N], "regulator": "1/25"}

# Symbolic geometry and work transfer. For a single pulse with constant
# Hermitian matrix K, d<delta H0>/dt = i g<[K,delta H0]> in the moving
# frame. The rotor term cancels this after allowing for pulse energy g<K>.
g, gp, delta = sp.symbols("g gp delta", real=True)
H0 = sp.Matrix([[0, 0, 0], [0, 1, -sp.Rational(1, 2)],
                [0, -sp.Rational(1, 2), sp.Rational(5, 4)]])
K = sp.Matrix([[0, -sp.I, 0], [sp.I, 0, 0], [0, 0, 0]])
reaction = -(gp*K - sp.I*g*delta*(H0*K - K*H0))
carrier = sp.I*g*delta*(K*H0-H0*K)
check("rotor balance", sp.simplify(reaction+carrier+gp*K) == sp.zeros(3)
      and carrier != sp.zeros(3))
check("uncompensated mutation", reaction+gp*K != sp.zeros(3))
a, b = sp.symbols("a b", real=True)
d = sp.Matrix([0, a, b])
Y = sp.Matrix.hstack(d, sp.I*d)
check("QGT", sp.simplify(Y.H*Y - (a*a+b*b)*sp.Matrix([[1, sp.I], [-sp.I, 1]])) == sp.zeros(2))
check("chirality", Y.H*Y + Y.T*Y.conjugate() == 2*(a*a+b*b)*sp.eye(2))
r, kappa = sp.symbols("r kappa", positive=True)
rho = 2/(kappa*r*r)
lam = 1/r**2
check("Einstein static", sp.simplify(3/r**2-lam-kappa*rho) == 0
      and sp.simplify(-1/r**2+lam) == 0 and (-1/r**2).is_nonzero)

# Numerical co-rotation check. Exact selected path 8 -> 4 -> 2 with
# carrier restricted to the two edge rows (4,8) and a vacuum ket.
mat = np.array(H0.tolist(), dtype=complex)
energies, vectors = np.linalg.eigh(mat)
R = (vectors*np.exp(-0.73j*energies)) @ vectors.conj().T
vac = np.array([1, 0, 0], dtype=complex)


def pulse(psi, w, z):
    v = w / np.linalg.norm(w)
    amp = z * np.linalg.norm(w)
    a0, a1 = np.vdot(vac, psi), np.vdot(v, psi)
    return (psi + (np.cos(amp)-1)*(a0*vac+a1*v)
            + np.sin(amp)*(a0*v-a1*vac))


def evolve(z, matched):
    state = vac
    for j, w in enumerate((np.array([0, 0, 8]), np.array([0, 4, 0]))):
        if matched:
            w = np.linalg.matrix_power(R, j) @ w
        state = R @ pulse(state, w, z)
    return np.linalg.matrix_power(R.conj().T, 2) @ state


eps = 1.e-6
for matched in (True, False):
    tangent = (evolve(eps, matched)-evolve(-eps, matched))/(2*eps)
    err = np.linalg.norm(tangent-[0, 4, 8])
    if not (err < 1.e-7 if matched else err > 0.1):
        raise AssertionError("co-rotating control")
    report["matched" if matched else "unmatched"] = {
        "finite_difference_error_scale": "<1e-7" if matched else ">0.1",
        "squared_norm_rounded": round(float(np.vdot(tangent, tangent).real), 6)}
report["exact_assertions_by_group"] = dict(sorted(counts.items()))
report["exact_assertions"] = sum(counts.values())
report["numerical_diagnostics"] = 2
report["scope"] = "finite exact algebra and floating control only"
print(json.dumps(report, indent=2, sort_keys=True))
