"""PRINCIPIA ANULI — focused exact probe (stdlib only).

    python probe.py            # writes receipt.json

Exact integer / Fraction arithmetic throughout.  The universal statements are
proved in the manuscripts; this replays finite instances and hostile controls.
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
import anuli_core as c  # noqa: E402

COUNT = {}
A_EXACT = [1, 2, 2, 6, 6, 14, 18, 34, 34, 30, 14, 38, 42, 114, 178, 282, 362, 354, 570, 790, 1042, 2482, 4206, 4254]


def ok(section, cond, msg=""):
    if not cond:
        raise AssertionError(f"[{section}] {msg}")
    COUNT[section] = COUNT.get(section, 0) + 1


def v2(n):
    return (n & -n).bit_length() - 1


# ------------------------------------------------------------------ A  tree-automorphism coherence
def probe_tree(Y):
    S = "A_tree"
    out = {}
    A = [c.bias_sum(y) for y in Y]

    def check(alpha, n, eps_num):
        """alpha: permutation list of Z/2^n; eps_num[j] = 2^j * eps_j."""
        N = 1 << n
        for i in range(n):
            for j in range(n):
                n11 = sum(1 for x in range(N) if (x >> i) & 1 and (alpha[x] >> j) & 1)
                if i != j:
                    ok(S, 4 * n11 == N, "off-diagonal bit covariance vanishes")
                else:
                    ok(S, (4 * n11 - N) << j == N * eps_num[j], "diagonal covariance = eps_j / 4")
        for sgn in (1, -1):
            vals = [x + sgn * alpha[x] for x in range(N)]
            var = Fraction(sum(v * v for v in vals), N) - Fraction(sum(vals), N) ** 2
            ok(S, var == sum(Fraction(4**j + sgn * (1 << j) * eps_num[j], 2) for j in range(n)), "V_+- formula")
        return True

    for n in range(1, 11):
        alpha = [c.journal(x, n) for x in range(1 << n)]
        ok(S, sorted(alpha) == list(range(1 << n)), "journal map is a bijection")
        for x in range(1 << n):
            ok(S, (x - alpha[x]) % 4 == 0 or n < 2, "two lowest bits are locked: x = Q(x) mod 4")
            if n >= 2:
                ok(S, alpha[x] % (1 << (n - 1)) == c.journal(x % (1 << (n - 1)), n - 1), "compatible with reduction")
        check(alpha, n, A)
    # control 1: the odometer x -> x+1 is a tree automorphism with eps_j = 1 - 2^(1-j)
    n = 8
    odo = [(x + 1) % (1 << n) for x in range(1 << n)]
    check(odo, n, [(1 << j) - 2 for j in range(n)])
    # control 2: bit reversal is NOT a tree automorphism and the diagonal law fails
    rev = [int(format(x, "08b")[::-1], 2) for x in range(1 << n)]
    n11 = sum(1 for x in range(1 << n) if x & 1 and (rev[x] >> 7) & 1)
    ok(S, 4 * n11 != 1 << n, "hostile control: off-diagonal covariance for bit reversal")
    # Walsh triangularity
    n = 8
    alpha = [c.journal(x, n) for x in range(1 << n)]
    par = [bin(m).count("1") & 1 for m in range(1 << n)]
    wmax = {}
    for j in range(n):
        for mask in range(1 << n):
            tot = sum(1 - 2 * (((alpha[x] >> j) & 1) ^ par[mask & x]) for x in range(1 << n))
            if mask.bit_length() - 1 != j:
                ok(S, tot == 0, "Walsh support is triangular")
            else:
                wmax[j] = max(wmax.get(j, 0), abs(tot))
    out["max |Walsh| * 2^-8 per journal bit (n=8)"] = {str(j): wmax[j] / 256 for j in wmax}
    # sign rule: positive integers read the portrait on the zero ray, negative on the one ray, complemented
    J = len(Y) - 1
    for y in range(1, 400):
        for j in range(y.bit_length(), J + 1):
            xj = y
            for _ in range(j):
                xj = c.T(xj)
            ok(S, xj & 1 == Y[j][y] & 1, "b_j(y) = g_j(y) on the zero ray")
            nj = -y
            for _ in range(j):
                nj = c.T(nj)
            ok(S, nj & 1 == 1 ^ (Y[j][(-y) % (1 << j)] & 1), "b_j(-y) = 1 + g_j(-y mod 2^j) on the one ray")
    return out


# ------------------------------------------------------------------ B  coherence spectrum and ternary recursion
def probe_spectrum(Y):
    S = "B_spectrum"
    J = len(Y) - 1
    A = [c.bias_sum(y) for y in Y]
    for j in range(J + 1):
        ok(S, A[j] == A_EXACT[j], "exact bias sums A_j")
    for j in range(J):
        e = (2 - (1 << j)) % 3
        ok(S, A[j + 1] == 2 * (A[j] - c.class_sums(Y[j], 3)[e]), "A_{j+1} = 2 (A_j - A_j(e_j mod 3))")
    for j in range(min(J, 11)):
        for i in range(4):
            lhs = c.class_sums(Y[j + 1], 3**i)
            rhs = c.ternary_recursion_rhs(c.class_sums(Y[j], 3**i), c.class_sums(Y[j], 3 ** (i + 1)), j, i)
            ok(S, lhs == rhs, "class-resolved ternary recursion")
    cls3 = [c.class_sums(Y[j], 3) for j in range(J + 1)]
    noise = [[j, A[j] / 2 ** (j / 2), [round((v - A[j] / 3) / 2 ** (j / 2), 3) for v in cls3[j]]] for j in range(8, J + 1)]
    n = len(A_EXACT)
    rho = Fraction(3 * sum((1 << j) * A_EXACT[j] for j in range(n)), 4**n - 1)
    return {"A_j": A_EXACT, "eps_j": [A_EXACT[j] / 2**j for j in range(n)],
            "A_j(c;3) for j <= J": cls3,
            "OBSERVED (j, A_j/2^(j/2), centered class sums /2^(j/2))": noise,
            "A_j source": f"j <= {J} recomputed here in pure Python; j <= 23 from the numpy replay recorded in VALIDATION.md",
            "rho_24 = Corr(x, Q_24(x))": [rho.numerator, rho.denominator, float(rho)],
            "V_minus / (V_plus + V_minus) at n = 24": float((1 - rho) / 2)}


# ------------------------------------------------------------------ C  EPR algebra, Smeagol/Gollum dichotomy
def probe_epr():
    S = "C_epr"
    out = {}
    for d in (2, 3, 4, 5, 6, 8, 9, 16, 27):
        common = c.common_weyl_elements(d)
        ok(S, len(common) == (1 if d % 2 else 4), "intersection of the matched and mirror Weyl groups")
        hist = {}
        for a in range(d):
            for b in range(d):
                tot = Fraction(0)
                for cc in range(d):
                    for e in range(d):
                        terms = c.bell_overlap_terms(a, b, cc, e, d)
                        if d % 2:
                            ok(S, len(terms) == 1, "odd d: one term, |overlap| = 1/d")
                            m2 = 1
                        else:
                            ok(S, len(terms) in (0, 2), "even d: zero or two terms")
                            m2 = 0
                            if terms:
                                diff = (terms[0] - terms[1]) % d
                                ok(S, diff in (0, d // 2), "two terms differ by +-1")
                                m2 = 4 if diff == 0 else 0
                        hist[m2] = hist.get(m2, 0) + 1
                        tot += Fraction(m2, d * d)
                ok(S, tot == 1, "completeness of the mirror Bell basis")
        out[str(d)] = {"|overlap|^2 d^2 histogram": {str(k): v for k, v in sorted(hist.items())},
                       "shared Weyl elements": len(common)}
        # transpose lemma on monomial vectors, and the two commuting generators
        for a in range(d):
            for b in range(d):
                left = {}
                right = {}
                for x in range(d):
                    xs, ph = c.weyl_on_basis(a, b, x, d)
                    left[(xs, x)] = ph
                    y = x                                   # (1 (x) Z^b X^-a) |y>|y> = w^{b (y-a)} |y>|y-a>
                    right[(y, (y - a) % d)] = (b * (y - a)) % d
                ok(S, left == right, "(W (x) 1)|Phi> = (1 (x) W^T)|Phi>")
        comm = lambda u, v: (u[1] * v[0] - v[1] * u[0]) % d  # noqa: E731  phase exponent of W_u W_v W_u^-1 W_v^-1
        zs, xs_ = (0, 1), (1, 0)
        ok(S, (comm(zs, xs_) + comm((0, -1), xs_)) % d == 0, "[Z(x)Z^-1, X(x)X] = 0")
        ok(S, (comm(zs, xs_) + comm(zs, (-1, 0))) % d == 0, "[Z(x)Z, X(x)X^-1] = 0")
        ok(S, comm(zs, xs_) % d != 0, "but Z and X do not commute on one register")
    return out


# ------------------------------------------------------------------ D  synchronization horizon
def probe_horizon():
    S = "D_horizon"
    out = {}
    for x in (27, 703, 837799, 2**61 - 1, 3**40 + 2):
        orb = [x]
        for _ in range(160):
            orb.append(c.T(orb[-1]))
        for j in range(1, 161):
            for i in range(0, j, 7):
                if orb[i] != orb[j]:
                    lam = v2(orb[i] - orb[j])
                    ok(S, (1 << lam) * (1 << j) <= 3**j * (x + 1), "Collatz: 2^LCE(i,j) <= (3/2)^j (x+1)")
    for n in range(1, 30):
        x = 8**n - 5
        ok(S, c.journal(x, 3 * n) == c.journal(-5, 3 * n) and c.journal(x, 3 * n + 3) != c.journal(-5, 3 * n + 3),
           "the (-5) ring is shadowed for exactly 3n steps by 8^n - 5")
    rings = {"3x+1, x>0": [[1, 2]], "3x+1, x<0": [[-1], [-5, -7, -10], [-17, -25, -37, -55, -82, -41, -61, -91, -136, -68, -34]]}
    for cyc in rings["3x+1, x>0"] + rings["3x+1, x<0"]:
        for i, v in enumerate(cyc):
            ok(S, c.T(v) == cyc[(i + 1) % len(cyc)], "ring")
    T5 = lambda v: (5 * v + 1) // 2 if v & 1 else v // 2  # noqa: E731
    for cyc in ([1, 3, 8, 4, 2], [13, 33, 83, 208, 104, 52, 26], [17, 43, 108, 54, 27, 68, 34]):
        for i, v in enumerate(cyc):
            ok(S, T5(v) == cyc[(i + 1) % len(cyc)], "5x+1 ring")
    # pi: exact digits, longest early repeat (OBSERVED), consistency with the horizon bound
    mu = Fraction(7104, 1000)
    for base, N in ((10, 20000), (16, 12000)):
        digs = c.pi_digits(N, base)
        if base == 10:
            ok(S, "".join(map(str, digs[:30])) == "141592653589793238462643383279", "pi decimal digits")
        else:
            ok(S, "".join("%x" % v for v in digs[:16]) == "243f6a8885a308d3", "pi hex digits")
        m, i, j = c.longest_early_repeat(digs)
        ok(S, m <= (mu - 1) * (j + 1), "consistent with LCE <= (mu - 1) j (not a test of it)")
        out[f"pi base {base}: N, longest repeated window m, starts (i, j)"] = [N, m, i, j]
    # Liouville control: LCE / j is unbounded
    liou = [0] * 721
    f = 1
    for k in range(1, 7):
        f *= k
        liou[f] = 1
    liou = liou[1:]                                    # digit positions 1..720
    ratios = []
    f = 1
    for k in range(1, 6):
        f *= k
        j = f                                          # 0-based start of the zero run after the 1 at position k!
        run = 0
        while j + 1 + run < len(liou) and liou[j + run] == liou[j + 1 + run]:
            run += 1
        ratios.append([k, j + 1, run])
        if k >= 3:
            ok(S, run >= (k - 1) * (j + 1), "Liouville: LCE(j, j+1) >= (k-1) j")
    out["Liouville (k, start j, LCE(j,j+1))"] = ratios
    return out


# ------------------------------------------------------------------ E  normality as fixed-depth independence
def probe_normality():
    S = "E_normality"
    out = {}
    for b, L in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 2)):
        seq = c.de_bruijn(b, 2 * L)
        bad, tot = c.block_product_defect(seq, L)
        ok(S, bad == 0 and tot == b ** (2 * L), "de Bruijn cycle: past and future L-blocks exactly independent")
        ok(S, all(seq.count(a) * b == len(seq) for a in range(b)), "and digits exactly unbiased")
    bad, _ = c.block_product_defect([0, 1] * 16, 1)
    ok(S, bad > 0, "a ring (periodic tape) fails at depth 1")
    for b in (2, 3, 4):
        tape = []
        for a in range(b):
            for d_ in range(b):
                tape += [a, d_, (-a - d_) % b]
        n = len(tape)
        for lag in (1, 2):                              # pairs inside the triple are exactly uniform (SO-08)
            cnt = {}
            for t in range(0, n, 3):
                for p in range(3 - lag):
                    key = (p, tape[t + p], tape[t + p + lag])
                    cnt[key] = cnt.get(key, 0) + 1
            ok(S, len(set(cnt.values())) == 1 and len(cnt) == (3 - lag) * b * b, "pairwise uniform inside triples")
        bad2, _ = c.block_product_defect(tape, 2)
        ok(S, bad2 > 0, "but the depth-2 past/future test detects the false friend")
        out[f"false friend b={b}: depth-2 defect cells"] = bad2
    return out


def main():
    t0 = time.time()
    Y = c.portrait_tables(21)
    receipt = {"packet": "PRINCIPIA ANULI", "base": "main 129234acb83f00ba3f25647b67b89bcedcc143a2",
               "python": sys.version.split()[0], "sections": {}}
    for name, fn in (("A_tree", lambda: probe_tree(Y[:13])), ("B_spectrum", lambda: probe_spectrum(Y)),
                     ("C_epr", probe_epr), ("D_horizon", probe_horizon), ("E_normality", probe_normality)):
        t = time.time()
        receipt["sections"][name] = fn()
        receipt["sections"][name]["seconds"] = round(time.time() - t, 1)
    receipt["assertions"] = dict(COUNT)
    receipt["assertions_total"] = sum(COUNT.values())
    receipt["seconds"] = round(time.time() - t0, 1)
    with open(os.path.join(HERE, "receipt.json"), "w") as fh:
        json.dump(receipt, fh, indent=1)
        fh.write("\n")
    print(json.dumps({"assertions": COUNT, "total": receipt["assertions_total"], "seconds": receipt["seconds"]}, indent=1))
    print(json.dumps({k: v for k, v in receipt["sections"]["D_horizon"].items()}, indent=0)[:600])
    print(receipt["sections"]["B_spectrum"]["rho_24 = Corr(x, Q_24(x))"][2])


if __name__ == "__main__":
    main()
