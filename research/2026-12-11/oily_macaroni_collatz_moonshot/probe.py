"""OPERATION OILY-MACARONI — focused exact probe (stdlib only).

    python probe.py            # writes receipts/receipt.json

Every assertion is exact integer / Fraction arithmetic unless the section is
explicitly labelled FLOAT/OBSERVED.  A passing run proves nothing universal by
itself: the universal statements are proved in the manuscripts; this replays
their finite instances, their hostile controls, and the exact certificates the
computer-assisted theorems (OM-T*) depend on.
"""
from __future__ import annotations

import json
import os
import random
import sys
import time
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import om_core as c  # noqa: E402

COUNT = {}


def ok(section: str, cond: bool, msg: str = "") -> None:
    if not cond:
        raise AssertionError(f"[{section}] {msg}")
    COUNT[section] = COUNT.get(section, 0) + 1


# ------------------------------------------------------------------ A
def probe_criticality():
    S = "A_criticality"
    out = {}
    for z in (1, 3, 5):
        for m in range(0, 11):
            tot = 0
            for r in range(1 << m):
                w = c.parity_word(r, m, z)
                s = sum(w)
                y = r
                for _ in range(m):
                    y = c.T(y, z)
                ok(S, (1 << m) * y == z**s * r + c.P_word(w, z), "affine identity")
                ok(S, c.P_word(w, 1) == sum(b << j for j, b in enumerate(w)), "P_w(1) pure binary")
                tot += z**s
            ok(S, tot == (1 + z) ** m, "partition function (1+z)^m")
    for k in range(-200, 201):
        ok(S, c.T(2 * k - 1) + c.T(2 * k) == (2 * k - 1) + 2 * k, "pair-sum conservation z=3")
        d5 = c.T(2 * k - 1, 5) + c.T(2 * k, 5) - (4 * k - 1)
        ok(S, d5 == 2 * k - 1, "z=5 pair defect (z-3)(2k-1)/2")
        x = k
        ok(S, c.T(x) == -((-x) // 2) + x * (x & 1), "T = ceil(x/2) + x[x odd]")
    block = {}
    for m in range(1, 11):
        Mm = sum(c.orbit(r, m)[-1] for r in range(1 << m))
        for t in range(0, 6):
            tot = sum(c.orbit(r + (t << m), m)[-1] for r in range(1 << m))
            ok(S, tot == Mm + 4**m * t, "block-sum rule")
        block[m] = [Mm, str(Fraction(Mm, 4**m))]
    out["block_M_m"] = block
    out["lambda_z(a)=(1+z^a)/2^(1+a)"] = {
        f"z={z}": {str(a): (1 + z**a) / 2 ** (1 + a) for a in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0)} for z in (1, 3, 5)
    }
    return out


# ------------------------------------------------------------------ B
def probe_window_separation():
    S = "B_window"
    rng = random.Random(20261211)
    out = {}
    for z in (3, 5):
        for _ in range(4000):
            x = rng.randrange(-(10**9), 10**9)
            y = x + (rng.randrange(1, 10**6) << rng.randrange(0, 40)) * rng.choice((1, -1))
            L = c.lce(x, y, 200, z)
            ok(S, L == c.v2(x - y), "LCE = v2(x-y)")
            ox, oy = c.orbit(x, L, z), c.orbit(y, L, z)
            s = 0
            for u in range(L + 1):
                ok(S, (ox[u] - oy[u]) * (1 << u) == z**s * (x - y), "difference transport")
                if u < L:
                    s += ox[u] & 1
            ok(S, (ox[L] - oy[L]) % 2 == 1, "parities split after the common window")
    seeds3 = [27, 703, 6171, 837799, 2**61 - 1, 3**40 + 2, 2**100 + 1234567, rng.randrange(2**180, 2**181) | 1]
    table = []
    for x in seeds3:
        tau = len(c.path_to_root(x))
        for n in (8, 16, 32, 64, 128, 256):
            cnt, good = c.early_distinct_windows(x, n, tau + 2)
            ok(S, good, "early distinct windows (z=3)")
            table.append([str(x)[:24], n, cnt])
    out["z3_counts_below_2^n (seed, n, count)"] = table[:18]
    # 5x+1 (presumably divergent) and negative-integer controls: the separation
    # principle holds verbatim; only the *rate* it yields is z-dependent.
    ctrl = []
    for z, x, steps in ((5, 7, 3000), (5, 9, 3000), (3, -(2**70) - 11, 2000)):
        orb = c.orbit(x, steps + 400, z)
        bits = [v & 1 for v in orb]
        for n in (32, 64, 128, 256):
            vals = [abs(v) for v in orb[: steps + 1]]
            idx = [j for j, v in enumerate(vals) if 0 < v < (1 << n)]
            distinct_vals = {orb[j] for j in idx}
            wins = {tuple(bits[j : j + n]) for j in idx}
            ok(S, len(wins) == len(distinct_vals), "window separation, control")
            ok(S, c.factor_complexity(bits, n) >= len(distinct_vals), "p(n) >= N(2^n)")
            ctrl.append([z, str(x)[:14], n, len(distinct_vals)])
    out["controls (z, seed, n, distinct values below 2^n)"] = ctrl
    # Sturmian illustration (OBSERVED): the 2-adic realizer of a Sturmian parity word never stabilizes.
    from math import floor
    d, phi = 2 ** 0.5 / 2, 0.1                     # slope 0.7071..., above log_3(2)
    word = [floor((j + 1) * d + phi) - floor(j * d + phi) for j in range(3000)]
    ok(S, all(c.factor_complexity(word, n) == n + 1 for n in range(1, 40)), "test word is Sturmian on the sampled range")
    stab = []
    for m in (50, 100, 200, 400):
        w = word[:m]
        s = sum(w)
        r = (-c.P_word(w, 3) * pow(3**s, -1, 1 << m)) % (1 << m)
        ok(S, c.parity_word(r, m) == tuple(w), "2-adic realizer")
        stab.append([m, r.bit_length()])
    out["sturmian_realizer (m, bitlength of least residue)"] = stab
    return out


# ------------------------------------------------------------------ C
def probe_capture():
    S = "C_capture"
    out = {}
    hits = 0
    from itertools import product
    X = 3000
    words = {}
    for x in range(1, X + 1):
        words[x] = c.parity_word(x, 24)
    for l in range(1, 7):
        for w in product((0, 1), repeat=l):
            s = sum(w)
            a_, g_ = 1 << l, 3**s
            cw = c.P_word(w, 3)
            for r in (2, 3, 4):
                if l * r > 24:
                    continue
                wr = w * r
                for x in range(1, X + 1):
                    if words[x][: l * r] == wr:
                        e = (a_ - g_) * x - cw
                        ok(S, e % (1 << (l * r)) == 0, "periodic cylinder congruence")
                        ok(S, e == 0 or abs(e) >= 1 << (l * r), "shadowing bound")
                        if e == 0:
                            ok(S, c.orbit(x, l)[-1] == x, "exact periodic point")
                        hits += 1
    out["periodic_prefix_hits"] = hits
    rng = random.Random(7)
    for _ in range(3000):
        z0 = rng.randrange(-(10**6), 10**6)
        m = rng.randrange(0, 60)
        t = rng.randrange(-(10**6), 10**6)
        o = c.orbit(z0, m)
        s = sum(v & 1 for v in o[:m])
        ok(S, c.orbit(z0 + (t << m), m)[-1] == o[-1] + 3**s * t, "universal cylinder transport")
    # the prompt's alternating capture, the Mersenne rail and the (-5) shadow as three instances
    for n in range(1, 40):
        for t in range(0, 4):
            ok(S, c.orbit(1 + 4**n * t, 2 * n)[-1] == 1 + 3**n * t, "alternating cylinder")
        ok(S, c.orbit(2**n - 1, n)[-1] == 3**n - 1, "Mersenne rail")
        x = 8**n - 5
        ok(S, c.parity_word(x, 3 * n) == (1, 1, 0) * n, "(-5)-cycle shadow of length 3n by x = 8^n - 5")
        ok(S, c.parity_word(x, 3 * n + 3) != (1, 1, 0) * (n + 1), "shadow ends: sharp")
    return out


# ------------------------------------------------------------------ D
def probe_no_go():
    S = "D_no_go"
    for z in (3, 5):
        mods = (1, 2, 3, 6, 7, 12, 30, 96, 1001, 2**10 * 3**5 * 5 * 7) if z == 3 else (1, 2, 7, 20, 1001, 2**10 * 5 * 7)
        for M in mods:
            e = c.v2(M)
            Modd = M >> e
            for K in (5, 40):
                m = K + e
                if z == 3:                      # rail through the fixed point -1 of x -> (3x+1)/2
                    x = (1 << m) * Modd * 3 - 1
                    target = (-1) % M
                else:                           # z = 5: fixed point -1/3 of x -> (5x+1)/2, M coprime to 3
                    u = Modd * pow((1 << m) * Modd, -1, 3)
                    x = ((1 << m) * u - 1) // 3
                    target = (-pow(3, -1, M)) % M if M > 1 else 0
                orb = c.orbit(x, K, z)
                for j in range(0, K + 1):
                    ok(S, orb[j] % M == target, "rising rail stays in one residue class mod M")
                    ok(S, j == 0 or orb[j] > orb[j - 1], "and strictly increases")
                x = (1 << m) * Modd
                orb = c.orbit(x, K, z)
                for j in range(1, K + 1):
                    ok(S, orb[j] % M == 0 and orb[j] < orb[j - 1], "falling rail in the class 0 mod M")
    return {"note": "for every modulus M and horizon K both monotone rails exist inside one residue class"}


# ------------------------------------------------------------------ E
def probe_green():
    S = "E_green"
    out = {}
    for n in range(2, 41):
        V = (4**n - 1) // 3
        ok(S, c.green(V, 2) == 4 + Fraction(2, V) - Fraction(5, V * V), "RCX-05 variance rail replay")
    worst = {}
    for a in (1, 2, 3):
        for x in range(3, 20001):
            s = c.odd_step_count(x)
            g = c.green(x, a)
            if s == 0:
                ok(S, g < Fraction(2**a, 2**a - 1), "level 0 bound")
                continue
            prod = Fraction(1)
            for v in c.path_to_root(x):
                if v & 1:
                    prod *= Fraction(3 * v + 1, 3 * v) ** a
            cap = Fraction(1)
            for j in range(1, s + 1):
                cap *= Fraction(6 * j + 4, 6 * j + 3) ** a
            G = c.gamma_level(s, a)
            ok(S, g <= prod * G, "stratified Green bound, orbit product form")
            ok(S, prod <= cap, "orbit product <= universal product")
            q = g / G
            if a == 2 and (s not in worst or q > worst[s][0]):
                worst[s] = (q, x)
    out["a=2: max G/Gamma_s over 3<=x<=20000 (s: ratio, x)"] = {str(s): [float(q), x] for s, (q, x) in sorted(worst.items())[:12]}
    ok(S, c.gamma_level(1, 2) == 4 and c.gamma_level(2, 2) == 10, "Gamma_1=4, Gamma_2=10")
    for s in range(1, 9):
        ok(S, c.gamma_level(s, 2) == Fraction(24, 5) * Fraction(9, 4) ** (s - 1) - Fraction(4, 5), "closed form a=2")
    fam = []
    for s in range(1, 6):
        for mult in (9, 41):
            j = 3 ** (s - 1) * mult                 # odd, 3^s | 2^j + 1
            u, rem = divmod(2**j + 1, 3**s)
            ok(S, rem == 0, "LTE divisibility")
            x = (1 << s) * u - 1
            ok(S, c.odd_step_count(x) == s, "family lies on level s")
            q = c.green(x, 2) / c.gamma_level(s, 2)
            ok(S, 0 < q - 1 < Fraction(2, x), "family attains Gamma_s: G = Gamma_s (1 + O(1/x))")
            fam.append([s, j, float((q - 1) * x)])
    out["limsup family (s, j, x*(G/Gamma_s - 1))"] = fam
    # ultrametric Green kernel on a forward-closed aperture (exact linear algebra identity A K = I)
    a = 2
    Sset = set()
    for x in range(3, 25):
        Sset.update(c.path_to_root(x))
    V = sorted(Sset)
    pos = {v: i for i, v in enumerate(V)}
    n = len(V)
    A = [[Fraction(0)] * n for _ in range(n)]
    for zv in V:
        w = Fraction(1, zv**a)
        i = pos[zv]
        t = c.T(zv)
        A[i][i] += w
        if t in pos:
            jx = pos[t]
            A[jx][jx] += w
            A[i][jx] -= w
            A[jx][i] -= w
    paths = {v: c.path_to_root(v) for v in V}
    K = [[Fraction(sum(zv**a for zv in set(paths[x]) & set(paths[y]))) for y in V] for x in V]
    for i in range(n):
        for jx in range(n):
            val = sum(A[i][l] * K[l][jx] for l in range(n) if A[i][l] != 0)
            ok(S, val == (1 if i == jx else 0), "A K = I (ultrametric kernel)")
    for x in V:
        for y in V:
            for w in V[:: max(1, n // 7)]:
                ok(S, K[pos[x]][pos[y]] >= min(K[pos[x]][pos[w]], K[pos[w]][pos[y]]), "ultrametric inequality")
    out["ultrametric_aperture_size"] = n
    return out


# ------------------------------------------------------------------ F
def probe_inverse_tree(heavy: bool):
    S = "F_tree"
    out = {}
    certs = []
    table = [(2, 43, 100), (3, 3, 5), (4, 17, 25), (5, 73, 100), (6, 3, 4), (7, 39, 50)]
    if heavy:
        table.append((8, 4, 5))
    keep = {}
    for k, p, q in table:
        U, f = c.make_tree_certificate(k, p, q)
        ok(S, f["min_live_U"] >= 1, "positive certificate")
        if k <= 3:
            f["U"] = U
        certs.append(f)
        keep[k] = (p, q, U)
    out["certificates"] = certs
    # infeasibility is NOT certified here; the float thresholds are OBSERVED only.
    # direct replay of OM-T1 on actual integers: flux through the top dyadic layer
    k, (p, q, U) = 7, keep[7]
    Sbits = 36
    checks = []
    for y in [4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26, 28, 29, 31, 32, 85, 341, 1000, 9232]:
        for X in (y, 2 * y + 1, 17 * y, 300 * y, 2000 * y):
            tree = {y}
            frontier = [y]
            while frontier:
                nxt = []
                for v in frontier:
                    ch = [2 * v]
                    if v % 3 == 2 and v >= 5:
                        ch.append((2 * v - 1) // 3)
                    for ch_ in ch:
                        if 3 <= ch_ <= X and ch_ not in tree:
                            tree.add(ch_)
                            nxt.append(ch_)
                frontier = nxt
            cnt = sum(1 for v in tree if 2 * v > X)
            # claim: cnt > u(y) (X/y)^a, i.e. cnt^q 2^(S q) y^p > U^q X^p
            ok(S, cnt**q * (1 << (Sbits * q)) * y**p > U[y % 3**k] ** q * X**p, "OM-T1 top-layer count")
            checks.append([y, X, cnt])
    out["OM-T1 replay sample (y, X, count in (X/2, X])"] = checks[:10]
    # Hardy / Cheeger constants (exact rationals)
    hardy = []
    for k, p, q in ((3, 1, 4), (4, 1, 2), (7, 3, 4)):
        U, f = c.make_tree_certificate(k, p, q)
        h, kap, Dl, lam = c.hardy_constants(k, p, q, U, 36, 25)
        ok(S, h > 0 and kap <= 1 and lam > 0, "positive Hardy constants")
        hardy.append({"k": k, "a": [p, q], "h": [h.numerator, h.denominator], "h_float": float(h),
                      "lambda_float": float(lam), "Delta_float": float(Dl), "sha256_U": f["sha256_U"]})
    out["hardy_constants"] = hardy
    # FLOAT / OBSERVED: direct isoperimetric ratios of adversarial finite sets at a = 1/2
    a = 0.5
    h_cert = hardy[1]["h_float"]
    rng = random.Random(5)
    best = None

    def ratio(Sset):
        Sset = set(Sset)
        bd = 0.0
        for x in Sset:
            if c.T(x) not in Sset:
                bd += x ** (-a)
            ch = [2 * x] + ([(2 * x - 1) // 3] if (x % 3 == 2 and x >= 5) else [])
            bd += sum(cc ** (-a) for cc in ch if cc not in Sset)
        return bd / sum(x ** (-a) for x in Sset)

    cands = []
    for y in (3, 9, 27, 81, 6561):
        cands.append([y << j for j in range(60)])                    # dead-end rays
    for m in (6, 10, 14):
        b = 3**m - 1
        anc = {b}
        fr = [b]
        while fr:                                                    # ancestors of 3^m - 1 below 3^m
            nx = []
            for v in fr:
                for ch_ in [2 * v] + ([(2 * v - 1) // 3] if (v % 3 == 2 and v >= 5) else []):
                    if 3 <= ch_ <= b and ch_ not in anc:
                        anc.add(ch_)
                        nx.append(ch_)
            fr = nx
        cands.append(anc)
    for _ in range(300):                                             # random finite subtrees
        root = rng.randrange(3, 5000)
        tree = {root}
        fr = [root]
        for _ in range(rng.randrange(1, 30)):
            v = rng.choice(fr)
            ch = [2 * v] + ([(2 * v - 1) // 3] if (v % 3 == 2 and v >= 5) else [])
            ch_ = rng.choice(ch)
            if ch_ >= 3:
                tree.add(ch_)
                fr.append(ch_)
        cands.append(tree)
    for Sset in cands:
        r_ = ratio(Sset)
        ok(S, r_ >= h_cert, "FLOAT: sampled isoperimetric ratio >= certified h")
        best = r_ if best is None else min(best, r_)
    out["OBSERVED_min_sampled_isoperimetric_ratio_a=1/2"] = best
    out["certified_h_a=1/2"] = h_cert
    return out


# ------------------------------------------------------------------ G
def probe_controls():
    S = "G_controls"
    out = {}
    cyc5 = [[1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]]
    for cy in cyc5:
        for i, v in enumerate(cy):
            ok(S, c.T(v, 5) == cy[(i + 1) % len(cy)], "5x+1 positive cycle")
    neg = [[-1], [-5, -7, -10], [-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34]]
    for cy in neg:
        for i, v in enumerate(cy):
            ok(S, c.T(v, 3) == cy[(i + 1) % len(cy)], "3x+1 negative cycle")
    # the inverse-tree / Hardy structure is z-blind: it certifies for 5x+1 as well
    z5 = []
    for k, p, q in ((2, 1, 4), (3, 29, 100), (4, 33, 100)):
        U, f = c.make_tree_certificate(k, p, q, z=5)
        ok(S, f["min_live_U"] >= 1, "z=5 inverse-tree certificate")
        z5.append({kk: f[kk] for kk in ("k", "a", "min_live_U", "sha256_U", "float_ratio_bounds")})
    out["z5_inverse_tree_certificates"] = z5
    return out


def main():
    heavy = "--heavy" in sys.argv
    t0 = time.time()
    receipt = {
        "packet": "OPERATION OILY-MACARONI: COLLATZ MOONSHOT",
        "base": "main 129234acb83f00ba3f25647b67b89bcedcc143a2",
        "python": sys.version.split()[0],
        "sections": {},
    }
    for name, fn in (
        ("A_criticality", probe_criticality),
        ("B_window", probe_window_separation),
        ("C_capture", probe_capture),
        ("D_no_go", probe_no_go),
        ("E_green", probe_green),
        ("F_tree", lambda: probe_inverse_tree(heavy)),
        ("G_controls", probe_controls),
    ):
        t = time.time()
        receipt["sections"][name] = fn()
        receipt["sections"][name]["seconds"] = round(time.time() - t, 1)
    receipt["assertions"] = dict(COUNT)
    receipt["assertions_total"] = sum(COUNT.values())
    receipt["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "receipts", "receipt.json"), "w") as fh:
        json.dump(receipt, fh, indent=1)
        fh.write("\n")
    print(json.dumps({"assertions": COUNT, "total": receipt["assertions_total"], "seconds": receipt["seconds"]}, indent=1))


if __name__ == "__main__":
    main()
