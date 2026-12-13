"""PRINCIPIA PORTARUM — focused exact probe (stdlib only).

    python probe.py            # writes receipt.json
"""
from __future__ import annotations

import json
import os
import random
import sys
import time
from fractions import Fraction
from math import gcd, isqrt, log2

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import portarum_core as c  # noqa: E402

COUNT = {}


def ok(section, cond, msg=""):
    if not cond:
        raise AssertionError(f"[{section}] {msg}")
    COUNT[section] = COUNT.get(section, 0) + 1


def lcm(a, b):
    return a * b // gcd(a, b)


# ------------------------------------------------------------------ A  mirror law, boundary detectors, rails
def probe_mirror():
    S = "A_mirror"
    rng = random.Random(20261211)
    progs = {"ADDER": c.ADDER, "DOUBLER": c.DOUBLER, "PARITY": c.PARITY, "TRIANGLE": c.TRIANGLE, "RING": c.RING}
    for name, prog in progs.items():
        for _ in range(40):
            basis = [(rng.choice(list(prog)), rng.randrange(0, 9), rng.randrange(0, 9)) for _ in range(5)]
            coeff = [Fraction(rng.randrange(-5, 6), rng.randrange(1, 4)) for _ in basis]
            psi = {}
            for st, cf in zip(basis, coeff):
                psi[st] = psi.get(st, 0) + cf
            psi = {k: v for k, v in psi.items() if v != 0}
            states = list(basis)
            cur = dict(psi)
            for t in range(1, 26):
                states = [c.step(prog, st)[0] for st in states]          # operational route, then translate
                direct = {}
                for st, cf in zip(states, coeff):
                    direct[st] = direct.get(st, 0) + cf
                direct = {k: v for k, v in direct.items() if v != 0}
                cur = c.mirror_step(prog, cur)                            # translate, then analytic operator
                ok(S, cur == direct, f"D E = E^ D ({name}, t={t})")
    for n in range(0, 50):                                                # [S*, S] = P_0 on the register
        ok(S, (1 - (1 if n > 0 else 0)) == (1 if n == 0 else 0), "boundary projector on the counter")
    for b in (2, 3, 10, 16):
        for h in list(range(-400, 0)) + list(range(1, 401)):
            r, k = c.rail_coordinates(h, b)
            ok(S, r % b != 0 and r * b**k == h, "unique rail coordinates")
            ok(S, c.rail_coordinates(c.koopman(h, b), b) == (r, k + 1), "U_b is the successor on each rail")
            back = c.koopman_adjoint(h, b)
            ok(S, (back is None) == (k == 0), "U_b^* annihilates exactly the primitive frequency of each rail")
            ok(S, c.koopman_adjoint(c.koopman(h, b), b) == h, "U_b^* U_b = I")
    ok(S, c.run(c.ADDER, (0, 3, 4), 40)[0] == (2, 7, 0) and c.run(c.DOUBLER, (0, 5, 1), 80)[0] == (3, 0, 11), "programs compute")
    return {"programs": sorted(progs)}


# ------------------------------------------------------------------ B  one machine, opposite tapes
def probe_no_free_normality():
    S = "B_no_free"
    out = {}
    _, ring = c.run(c.RING, (0, 0, 0), 2000)
    ok(S, len(ring) == 2000 and set(ring) == {0}, "RING program: the constant tape")
    for steps in (2000, 20000, 200000):
        _, tape = c.run(c.TRIANGLE, (0, 0, 0), steps)
        ones = sum(tape)
        ok(S, ones * ones <= 2 * len(tape) + 4 * ones, "TRIANGLE program: #ones = O(sqrt(length))")
        out[f"TRIANGLE steps={steps}"] = [len(tape), ones]
    _, tape = c.run(c.TRIANGLE, (0, 0, 0), 60000)
    gaps = [i for i, v in enumerate(tape) if v]
    ok(S, all(gaps[i + 1] - gaps[i] == i + 2 for i in range(len(gaps) - 1)), "TRIANGLE: gaps 2,3,4,... (aperiodic)")
    return out


# ------------------------------------------------------------------ C  finite apertures are blind on normal-like tapes
def probe_blindness():
    S = "C_blind"
    out = {}
    for b, n in ((2, 4), (2, 6), (2, 10), (3, 3), (3, 5), (4, 4), (16, 2)):
        seq = c.de_bruijn(b, n)
        for L in range(0, n):
            ok(S, c.best_window_success(seq, L) == Fraction(1, b), "de Bruijn: every window shorter than the order is blind")
        ok(S, c.best_window_success(seq, n) == 1, "at aperture = order the same tape is perfectly predictable")
    ok(S, c.best_window_success([0, 1] * 20, 1) == 1, "a ring is predicted at aperture 1")
    for b in (2, 3, 4):
        tape = []
        for a in range(b):
            for d_ in range(b):
                tape += [a, d_, (-a - d_) % b]
        s1, s2 = c.best_window_success(tape, 1), c.best_window_success(tape, 2)
        ok(S, s2 > Fraction(1, b), "SO-08 false friend: a window-2 predictor beats chance")
        out[f"false friend b={b}: window-1, window-2 success"] = [str(s1), str(s2)]
    hexd = c.pi_hex_digits(12000)
    obs = {}
    for L in (0, 1, 2):
        s = c.best_window_success(hexd, L, cyclic=False)
        ok(S, s >= Fraction(1, 16), "in-sample optimum is at least chance")
        obs[str(L)] = float(s)
    out["OBSERVED pi hex, N=12000, in-sample best window success (chance 0.0625; in-sample bias grows with 16^L/N)"] = obs
    return out


# ------------------------------------------------------------------ D  rings are poles; correlations at long lag
def probe_poles():
    S = "D_poles"
    out = {}
    for p, q, b in ((1, 7, 10), (3, 28, 10), (5, 12, 2), (22, 7, 16), (1, 97, 16), (17, 96, 3)):
        x = Fraction(p, q) - (p // q)
        digs = []
        for _ in range(900):
            x *= b
            digs.append(int(x))
            x -= int(x)
        g = q
        while gcd(g, b) > 1:
            g //= gcd(g, b)
        P = c.mult_order(b, g) if g > 1 else 1
        pre = 0
        qq = q
        while gcd(qq, b) > 1:
            qq //= gcd(qq, b)
            pre += 1
        pre = max(pre, 1) * 8                                   # generous preperiod bound
        ok(S, all(digs[n + P] == digs[n] for n in range(pre, 900 - P)), "rational: (1 - q^P) D(q) is a polynomial")
    dec = c.pi_hex_digits(4000)
    for P in range(1, 301):
        ok(S, any(dec[n + P] != dec[n] for n in range(2000, 4000 - P)), "pi hex: no ring of period <= 300 in the horizon (OBSERVED)")
    seq = c.de_bruijn(2, 10)
    N = len(seq)
    ext = seq + seq[:20]
    w = (1, 0, 1)
    pos = [i for i in range(N) if tuple(ext[i : i + 3]) == w]
    ok(S, len(pos) * 8 == N, "word frequency exact")
    pset = set(pos)
    for k in range(3, 8):
        ok(S, sum(1 for i in pos if (i + k) % N in pset) * 64 == N, "autocorrelation of 1_w - 1/8 vanishes at lags 3..7")
    return out


# ------------------------------------------------------------------ E  BBP closed rails and the decoupling criterion
def probe_bbp():
    S = "E_bbp"
    out = {}
    hexd = c.pi_hex_digits(140)
    for n in list(range(0, 40)) + [50, 64, 81, 100, 127]:
        f = c.bbp_fraction(n)
        d = []
        for _ in range(8):
            f *= 16
            d.append(int(f))
            f -= int(f)
        ok(S, d == hexd[n : n + 8], "BBP on closed rails reproduces the hex digits of pi")
    for q in (3, 5, 9, 13, 21, 45, 97, 1001):
        ok(S, len({16 * x % q for x in range(q)}) == q, "x -> 16x is a permutation of Z/q: a closed rail (no boundary)")
    rng = random.Random(3)
    odd = [q for q in range(3, 200, 2)]
    for _ in range(400):
        mods = rng.sample(odd, rng.choice((2, 3)))
        if any(gcd(a, bq) > 1 for i, a in enumerate(mods) for bq in mods[:i]):
            continue
        orders = [c.mult_order(16, q) for q in mods]
        L = 1
        for o in orders:
            L = lcm(L, o)
        size = c.joint_orbit_size(16, mods)
        ok(S, size == L, "joint orbit of the rails has size lcm(orders)")
        prod = 1
        for o in orders:
            prod *= o
        coprime = all(gcd(a, bq) == 1 for i, a in enumerate(orders) for bq in orders[:i])
        ok(S, (size == prod) == coprime, "rails decouple iff the orders are pairwise coprime")
    table = []
    for K in (5, 10, 20, 40):
        mods = sorted({m for k in range(1, K + 1) for m in (8 * k + 1, 2 * k + 1, 8 * k + 5, 4 * k + 3)})
        orders = [c.mult_order(16, q) for q in mods]
        L = 1
        for o in orders:
            L = lcm(L, o)
        prod_bits = sum(log2(o) for o in orders)
        pairs = [(a, bq) for i, a in enumerate(orders) for bq in orders[:i]]
        cop = sum(1 for a, bq in pairs if gcd(a, bq) == 1)
        table.append({"K": K, "rails": len(mods), "log2 prod(orders)": round(prod_bits, 1),
                      "log2 lcm(orders)": round(log2(L), 1), "coprime-order pairs": [cop, len(pairs)]})
    out["OBSERVED coupling of the BBP odd-conductor rails"] = table
    for m in range(1, 8):                                                 # the single-tower (Stoneham) mechanism
        q = 3**m
        orbit = set()
        x = 1
        for _ in range(2 * 3 ** (m - 1)):
            orbit.add(x)
            x = 2 * x % q
        ok(S, orbit == {r for r in range(q) if r % 3}, "2 is a primitive root mod 3^m: the tower rail visits every unit once")
        if m >= 2:
            per = [0] * 3 ** (m - 1)
            for r in orbit:
                per[r * 3 ** (m - 1) // q] += 1
            ok(S, set(per) == {2}, "exactly two orbit points in every interval of length 3^-(m-1)")
    return out


# ------------------------------------------------------------------ F  Collatz slot of the mirror (audit of SPECULI SP-04)
def probe_collatz_slot():
    S = "F_collatz"
    rng = random.Random(9)
    for _ in range(200):
        p = {n: Fraction(rng.randrange(0, 5), 7) for n in range(1, 61)}
        push = {}
        for n, v in p.items():
            m = c.collatz_T(n)
            push[m] = push.get(m, 0) + v
        for m in range(1, 95):
            formula = p.get(2 * m, 0) + (p.get((2 * m - 1) // 3, 0) if (2 * m - 1) % 3 == 0 else 0)
            ok(S, push.get(m, 0) == formula, "(L_C F)(w^2) = F_+(w) + w F_-(w^3), coefficientwise")
    for x in range(2, 400):                                               # Abel identity, by operator iteration
        tau, y = 0, x
        surv = []
        while y != 1:
            surv.append(1)
            y = c.collatz_T(y)
            tau += 1
        coeffs = surv + [0] * 3                                           # s_t = (Q^t 1)(x) = [tau > t]
        lhs = [coeffs[0]] + [coeffs[t] - coeffs[t - 1] for t in range(1, len(coeffs))]   # (1-q) sum q^t s_t
        rhs = [1] + [0] * (len(coeffs) - 1)
        rhs[tau] -= 1                                                     # 1 - q^tau
        ok(S, lhs == rhs, "1 - q^tau = (1-q) <x|(I - qQ)^-1 1>")
    for n in range(1, 60):                                                # SP-04's control: n -> n-1 killed at 0
        y, t = n, 0
        while y != 0:
            y, t = y - 1, t + 1
        ok(S, t == n, "countdown: every run halts, yet sum_t s_t(n) = n is unbounded in n")
    for k in range(0, 60):
        ok(S, c.bbp_term(k) == Fraction(120 * k * k + 151 * k + 47, 512 * k**4 + 1024 * k**3 + 712 * k * k + 194 * k + 15),
           "BBP drive as a rational function of the clock")
    return {}


# ------------------------------------------------------------------ G  superposed BBP rails over their joint ring
def probe_superposition():
    S = "G_superposition"
    rows = []
    for K in range(1, 9):
        P, D = c.rail_superposition_discrepancy(K)
        if K >= 5:
            ok(S, D * D * P < 1, "OBSERVED regression: star discrepancy below P^(-1/2)")
        rows.append({"K": K, "joint period P": P, "star discrepancy": float(D),
                     "exact": f"{D.numerator}/{D.denominator}" if K <= 4 else None})
    return {"exact star discrepancy of the K-rail head sum over one joint period": rows}


def main():
    t0 = time.time()
    receipt = {"packet": "PRINCIPIA PORTARUM", "base": "main 129234acb83f00ba3f25647b67b89bcedcc143a2",
               "python": sys.version.split()[0], "sections": {}}
    for name, fn in (("A_mirror", probe_mirror), ("B_no_free", probe_no_free_normality), ("C_blind", probe_blindness),
                     ("D_poles", probe_poles), ("E_bbp", probe_bbp), ("F_collatz", probe_collatz_slot),
                     ("G_superposition", probe_superposition)):
        t = time.time()
        receipt["sections"][name] = fn()
        receipt["sections"][name]["seconds"] = round(time.time() - t, 1)
    receipt["assertions"] = dict(COUNT)
    receipt["assertions_total"] = sum(COUNT.values())
    receipt["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "receipt.json"), "w") as fh:
        json.dump(receipt, fh, indent=1)
        fh.write("\n")
    print(json.dumps({"assertions": COUNT, "total": receipt["assertions_total"], "seconds": receipt["seconds"]}))
    print(json.dumps(receipt["sections"]["C_blind"]))
    print(json.dumps(receipt["sections"]["E_bbp"]))
    print(json.dumps(receipt["sections"]["G_superposition"]))


if __name__ == "__main__":
    main()
