#!/usr/bin/env python3
"""
XB track exact probe: BBP zero-seeded chronology and same-forcing seed mutations.

Source:  alpha = pi/16,  U_0 = 0,  U_n = 16 U_(n-1) + r(n),
         r(n) = 4/(8n-7) - 2/(8n-4) - 1/(8n-3) - 1/(8n-2),
         U_n + T_n = 16^n alpha,  same-forcing seed c:  U_n(c) = U_n + 16^n c.

Every ACCEPTANCE test below is exact integer / Fraction arithmetic.  No external
digits of pi are used: hex digits of alpha are certified from the literal
zero-seeded register U_G (floor sums) plus the proved tail bound 0 < T_G < 1.
Floating point appears only in readouts explicitly labelled NUMERICAL/display.

Run:   timeout 1800 nice -n 10 python xb_probe.py
Writes RECEIPT.json and alpha_hex_digits.txt next to this script.
"""
import hashlib
import json
import math
import os
import platform
import sys
import time
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
T0 = time.time()
OUT = {"schema": "XB-receipt-v2", "generated_by": "xb_probe.py"}
CHECKS = []


def check(name, ok, **detail):
    rec = {"name": name, "ok": bool(ok)}
    if detail:
        rec["detail"] = detail
    CHECKS.append(rec)
    print(("PASS " if ok else "FAIL ") + name +
          ((" " + json.dumps(detail, default=str)) if detail else ""), flush=True)
    return bool(ok)


def fs(x):
    """exact rational as string"""
    x = F(x)
    return f"{x.numerator}/{x.denominator}"


def disp(x, sig=10):
    """display only (NOT an acceptance quantity)"""
    return format(float(x), f".{sig}e")


# ----------------------------------------------------------------------------
# A. Source identities (exact)
# ----------------------------------------------------------------------------
def r(n):
    return F(4, 8 * n - 7) - F(2, 8 * n - 4) - F(1, 8 * n - 3) - F(1, 8 * n - 2)


def r_num_den(n):
    m = n - 1
    return (120 * m * m + 151 * m + 47,
            512 * m ** 4 + 1024 * m ** 3 + 712 * m * m + 194 * m + 15)


def section_A():
    print("== A. source identities", flush=True)
    res = {}
    ok = all(r(n) == F(*r_num_den(n)) for n in range(1, 3001))
    check("A1 r(n) closed form (120k^2+151k+47)/(512k^4+...+15), k=n-1, n<=3000", ok)
    # symbolic: closed form for all n; monotone decrease; tail bound polynomial
    import sympy as sp
    n, m = sp.symbols("n m")
    rs = 4 / (8 * n - 7) - 2 / (8 * n - 4) - 1 / (8 * n - 3) - 1 / (8 * n - 2)
    k = n - 1
    rc = (120 * k ** 2 + 151 * k + 47) / (512 * k ** 4 + 1024 * k ** 3 + 712 * k ** 2 + 194 * k + 15)
    check("A2 symbolic identity r(n) == closed form (all n)", sp.simplify(rs - rc) == 0)
    diff = sp.cancel(sp.together(rc - rc.subs(n, n + 1)))
    num, den = sp.fraction(diff)
    num_m = sp.Poly(sp.expand(num.subs(n, m + 1)), m)
    den_m = sp.Poly(sp.expand(den.subs(n, m + 1)), m)
    cn, cd = num_m.all_coeffs(), den_m.all_coeffs()
    # numerator and denominator have coefficients of one sign => fixed sign for m>=0
    sgn_num = all(c > 0 for c in cn) or all(c < 0 for c in cn)
    sgn_den = all(c > 0 for c in cd) or all(c < 0 for c in cd)
    pos = sgn_num and sgn_den and (cn[0] > 0) == (cd[0] > 0)
    check("A3 r(n) > r(n+1) for all n>=1 (coefficient-sign proof in m=n-1>=0)", pos,
          num_coeffs=[int(c) for c in cn], den_degree=den_m.degree())
    tb = sp.Poly(sp.expand(15 * (8 * n + 4) * (8 * n + 5) * (8 * n + 6)
                           - (120 * n ** 2 + 151 * n + 47) * (8 * n + 1)), n)
    check("A4 r(n+1)/15 < (8n+1)^-2 for n>=0 (all coefficients positive)",
          all(c > 0 for c in tb.all_coeffs()), coeffs=[int(c) for c in tb.all_coeffs()])
    # hence 0 < T_n = sum_{j>=1} 16^-j r(n+j) < r(n+1)/15 < (8n+1)^-2 < 1
    # mutation identity U_n(c) = U_n + 16^n c
    seeds = [F(1, 7), F(-3, 16 ** 3), F(5, 17), F(-1, 15), F(2, 3)]
    ok = True
    for c in seeds:
        U0, Uc = F(0), c
        for t in range(1, 301):
            U0 = 16 * U0 + r(t)
            Uc = 16 * Uc + r(t)
            ok &= (Uc == U0 + 16 ** t * c)
    check("A5 same-forcing mutation U_n(c) = U_n(0) + 16^n c exactly (5 seeds, n<=300)", ok)
    res["closed_form_checked_n"] = 3000
    res["monotone_num_coeffs"] = [int(c) for c in cn]
    res["tail_poly_coeffs"] = [int(c) for c in tb.all_coeffs()]
    return res


# ----------------------------------------------------------------------------
# B. Certified hex digits of alpha from the literal zero-seeded register
# ----------------------------------------------------------------------------
def certify_alpha(G):
    """16^G alpha in the open interval (lo, hi): lo = sum_{k<=G} floor(16^(G-k) r(k)),
    hi = lo + G + 1  (G floor losses < 1 each, tail 0 < 16^G * sum_{k>G} 16^-k r(k) < 1)."""
    A = 0
    for kk in range(1, G + 1):
        num, den = r_num_den(kk)
        A += (num << (4 * (G - kk))) // den
    return A, A + G + 1


def section_B(G):
    print("== B. certified digits from U_G (G=%d)" % G, flush=True)
    lo, hi = certify_alpha(G)
    hl, hh = format(lo, "x").zfill(G), format(hi, "x").zfill(G)
    assert len(hl) == G and len(hh) == G
    N = 0
    while N < G and hl[N] == hh[N]:
        N += 1
    digits = hl[:N]
    # consistency of the bracket U_n < 16^n alpha < U_n + r(n+1)/15 with (lo,hi)
    U = F(0)
    ok = True
    for t in range(1, 65):
        U = 16 * U + r(t)
        lower = U * 16 ** (G - t)
        upper = (U + r(t + 1) / 15) * 16 ** (G - t)
        ok &= (lower < hi) and (upper > lo)
    check("B1 bracket U_n < 16^n alpha < U_n + r(n+1)/15 consistent with certified interval (n<=64)", ok)
    check("B2 certified digit count", N >= G - 16, N_cert=N, G=G)
    sha = hashlib.sha256(digits.encode()).hexdigest()
    with open(os.path.join(HERE, "alpha_hex_digits.txt"), "w") as f:
        f.write(digits + "\n")
    return lo, hi, digits, {"G": G, "N_cert": N, "sha256_digits": sha,
                            "first_32": digits[:32], "last_16": digits[-16:]}


# ----------------------------------------------------------------------------
# C. Lock depths (P-periodic stretches) and the XB-03 bound
# ----------------------------------------------------------------------------
def lock_depths(d, P):
    """d: hex string, d[i-1] = digit at position i (1..N).
    returns (k, cens): k[n] = P + run(n+1) = longest P-periodic stretch starting at
    position n+1, for n = 0..N-P-1; cens[n] True if the stretch reaches the data end."""
    N = len(d)
    run = [0] * (N + 2)
    for i in range(N - P, 0, -1):
        run[i] = run[i + 1] + 1 if d[i - 1] == d[i - 1 + P] else 0
    k, cens = [], []
    for nn in range(0, N - P):
        rr = run[nn + 1]
        k.append(P + rr)
        cens.append(nn + 1 + rr > N - P)
    return k, cens


def xb03_bound_ok(nn, P, kk):
    # Mahler-effective XB-03: n>=1: k < 41n + 42P - 41 ; n=0: k <= 42P
    return (kk < 41 * nn + 42 * P - 41) if nn >= 1 else (kk <= 42 * P)


def section_C(digits, Pmax=8):
    print("== C. lock depths / XB-03", flush=True)
    res = {}
    allok = True
    hashes = {}
    for P in range(1, Pmax + 1):
        k, cens = lock_depths(digits, P)
        viol = [(nn, kk) for nn, (kk, c) in enumerate(zip(k, cens)) if not c and not xb03_bound_ok(nn, P, kk)]
        allok &= not viol
        unc = [(kk - P, nn) for nn, (kk, c) in enumerate(zip(k, cens)) if not c]
        mx = max(unc)
        positions = [nn for e, nn in unc if e == mx[0]][:6]
        ratio = max((F(kk, nn), nn) for nn, (kk, c) in enumerate(zip(k, cens)) if nn >= 1 and not c)
        h = hashlib.sha256(",".join(map(str, k)).encode()).hexdigest()
        hashes[P] = h
        res[str(P)] = {"max_excess_k_minus_P": mx[0], "first_positions_n": positions,
                       "max_k_over_n": fs(ratio[0]), "at_n": ratio[1],
                       "n_range": [0, len(k) - 1], "censored": sum(cens), "sha256_k_array": h}
    check("C1 XB-03 effective bound k_n^(P) < 41n+42P-41 (n>=1), k_0 <= 42P on all certified n, P<=%d" % Pmax,
          allok, Pmax=Pmax)
    res["sha256_by_P"] = hashes
    return res


# ----------------------------------------------------------------------------
# D. Green energies: exact sorted formula, AP energies, rational mutations
# ----------------------------------------------------------------------------
ELL = 8
LCELL = 16 ** ELL


def J_points(a, Lw):
    """exact Green energy of the uniform point measure at a_i/Lw (0<=a_i<Lw):
    J = 1/6 + 2(BQ - S^2 - Lw T)/(B^2 Lw^2), sorted a, T = sum (2i-B+1) a_i."""
    a = sorted(a)
    B = len(a)
    S = sum(a)
    Q = sum(x * x for x in a)
    T = sum((2 * i - B + 1) * x for i, x in enumerate(a))
    return F(1, 6) + F(2 * (B * Q - S * S - Lw * T), B * B * Lw * Lw)


def J_naive(a, Lw):
    B = len(a)
    tot = F(0)
    for x in a:
        for y in a:
            t = F((x - y) % Lw, Lw)
            tot += t * t - t + F(1, 6)
    return tot / (B * B)


def cross_J(a, b, Lw):
    """C(X,Y) = mean_{x in X, y in Y} B2({x-y}) via self energies of the union"""
    m, n = len(a), len(b)
    tot = (m + n) ** 2 * J_points(a + b, Lw) - m * m * J_points(a, Lw) - n * n * J_points(b, Lw)
    return tot / (2 * m * n)


def ord16(q):
    v, t = 16 % q, 1
    while v != 1:
        v = v * 16 % q
        t += 1
    return t


def cells(dstr, start, length):
    return [int(dstr[nn:nn + ELL], 16) for nn in range(start, start + length)]


def mutate(cl, start, a, q):
    """rounded points of {16^n (alpha + a/q)} on grid L*q, n = start..: exact translation
    of the rounded literal points by s_n = (16^n a mod q)/q."""
    Lp = LCELL * q
    out = []
    v = pow(16, start, q) * a % q
    for x in cl:
        out.append((x * q + LCELL * v) % Lp)
        v = v * 16 % q
    return out, Lp


def tent_law(pts, Lw, q):
    step = Lw // q
    assert step * q == Lw
    t = [0] * q
    for x in pts:
        kk, rr = divmod(x, step)
        t[kk] += step - rr
        t[(kk + 1) % q] += rr
    return [F(v, len(pts) * step) for v in t]


def tent_summary(pts, Lw, qs=(4, 8, 16)):
    out = {}
    for q in qs:
        t = tent_law(pts, Lw, q)
        assert sum(t) == 1
        l1 = sum(abs(v - F(1, q)) for v in t)
        out[str(q)] = {"t0": disp(t[0], 8), "L1_to_uniform": disp(l1, 8), "L1_exact": fs(l1)}
    return out


def self_tests():
    print("== D0. self tests", flush=True)
    seed = 12345
    ok = True
    for trial in range(6):
        pts = []
        for _ in range(37 + trial):
            seed = (1103515245 * seed + 12345) % (1 << 31)
            pts.append(seed % 997)
        ok &= J_points(pts, 997) == J_naive(pts, 997)
    check("D0a sorted Green formula == naive O(B^2) pair sum (6 random clouds)", ok)
    check("D0b two antipodal atoms J = 1/24", J_points([0, 500], 1000) == F(1, 24))
    check("D0c single atom J = 1/6", J_points([3], 7) == F(1, 6))
    a = [1, 5, 9, 200, 333]
    b = [17, 400, 401]
    naive = sum(F((x - y) % 997, 997) ** 2 - F((x - y) % 997, 997) + F(1, 6) for x in a for y in b) / 15
    check("D0d cross energy via union == naive", cross_J(a, b, 997) == naive)
    m1 = [3, 0, 7, 1, 2, 9, 4, 4, 0, 5, 6, 1, 8, 2, 3, 7]
    m2 = [1, 2, 0, 5, 3, 3, 8, 1, 6, 0, 2, 9, 4, 7, 1, 2]
    Mm = len(m1)
    naive_r = [sum(m1[x] * m2[(x - dl) % Mm] for x in range(Mm)) for dl in range(Mm)]
    check("D0e Kronecker cross-correlation == naive", xcorr(m1, m2) == naive_r)
    K16 = cell_kernel(16)
    w = F(1, 16)
    check("D0f cell kernel: uniform-on-one-cell energy = 1/6 + w^2/6 - w/3; Haar energy 0",
          K16[0] == F(1, 6) + w * w / 6 - w / 3 and sum(K16) == 0)


def section_D(digits, shells, qlist):
    print("== D. shell energies / AP energies / rational mutations", flush=True)
    res = {}
    allinv = alltrans = allsect = True
    for B in shells:
        cl = cells(digits, B, B)
        J0 = J_points(cl, LCELL)
        rec = {"J_literal": fs(J0), "J_literal_display": disp(J0), "enclosure_halfwidth": fs(F(2, LCELL)),
               "AP": {}, "mutations": {}, "sectors": {}}
        # AP energies by P
        Ps = sorted(set(ord16(q) for q in qlist) | {1, 2, 4})
        sub = {}
        for P in Ps:
            groups = [[x for i, x in enumerate(cl) if (B + i) % P == j] for j in range(P)]
            Js = [J_points(g, LCELL) for g in groups]
            E = sum(F(len(g), B) * Jg for g, Jg in zip(groups, Js))
            sub[P] = (groups, Js, E)
            rec["AP"][str(P)] = {"E_P": fs(E), "E_P_display": disp(E), "J_sub_display": [disp(x, 6) for x in Js]}
            alltrans &= (J0 <= E)
        # mutations
        for q in qlist:
            P = ord16(q)
            groups, Js, E = sub[P]
            mp, Lp = mutate(cl, B, 1, q)
            Jm = J_points(mp, Lp)
            mg = [[x for i, x in enumerate(mp) if (B + i) % P == j] for j in range(P)]
            Jmg = [J_points(g, Lp) for g in mg]
            Em = sum(F(len(g), B) * Jg for g, Jg in zip(mg, Jmg))
            inv = (Em == E) and all(x == y for x, y in zip(Jmg, Js))
            allinv &= inv
            alltrans &= (Jm <= E)
            rec["mutations"][str(q)] = {"P": P, "J_mut": fs(Jm), "J_mut_display": disp(Jm),
                                        "ratio_Jmut_over_Jlit_display": disp(Jm / J0, 6),
                                        "E_P_invariant": inv, "Jmut_le_EP": Jm <= E}
        # sector energies P=2,4 (rational cosines), literal and mutated
        for P, qs in ((2, [q for q in qlist if ord16(q) == 2]), (4, [q for q in qlist if ord16(q) == 4])):
            if B % P:
                continue
            groups, Js, E = sub[P]
            Lw = LCELL

            def sectors(gr, Lw):
                C = [[None] * P for _ in range(P)]
                for i in range(P):
                    for j in range(P):
                        if i == j:
                            C[i][j] = J_points(gr[i], Lw)
                        elif j > i:
                            C[i][j] = cross_J(gr[i], gr[j], Lw)
                        else:
                            C[i][j] = C[j][i]
                cosv = {0: 1, 1: 0, 2: -1, 3: 0} if P == 4 else {0: 1, 1: -1}
                sec = []
                for l in range(P):
                    s = F(0)
                    for i in range(P):
                        for j in range(P):
                            s += cosv[(l * (i - j)) % P if P == 4 else (l * (i - j)) % 2] * C[i][j]
                    sec.append(s / (P * P))
                return sec
            secL = sectors(groups, Lw)
            pooled = J_points([x for g in groups for x in g], Lw)
            okL = (sum(secL) == E) and (secL[0] == pooled)
            entry = {"literal": [disp(x, 6) for x in secL], "literal_exact_sum_equals_EP": sum(secL) == E,
                     "A0_equals_J_pooled": secL[0] == pooled}
            for q in qs:
                mp, Lp = mutate(cl, B, 1, q)
                mg = [[x for i, x in enumerate(mp) if (B + i) % P == j] for j in range(P)]
                secM = sectors(mg, Lp)
                okM = (sum(secM) == E) and (secM[0] == J_points(mp, Lp))
                okL &= okM
                entry["mut_q%d" % q] = [disp(x, 6) for x in secM]
            allsect &= okL
            rec["sectors"][str(P)] = entry
        res[str(B)] = rec
        print("   shell B=%d J=%s" % (B, disp(J0)), flush=True)
    check("D1 AP energy E_P exactly invariant under every rational mutation c=1/q, ord_q(16)|P", allinv)
    check("D2 J(pooled literal) <= E_P and J(pooled mutated) <= E_P (convexity)", alltrans)
    check("D3 sector identity sum_l ||A_l||^2 = E_P, ||A_0||^2 = J(pooled) (P=2,4; literal & mutated)", allsect)
    return res


# ----------------------------------------------------------------------------
# E. Controls: tent laws on shells; anti-locking readouts
# ----------------------------------------------------------------------------
def control_digits(name, N, alpha_digits=None, B=None):
    if name == "shallit_y":  # y = K/16, K = sum_{k>=0} 16^-(2^k): digit 1 at positions 2^k + 1
        s = ["0"] * N
        p = 1
        while p + 1 <= N:
            s[p] = "1"  # position p+1 -> index p
            p *= 2
        return "".join(s)
    if name == "shallit_xN":  # alpha's first 1000 digits, then K's digits (1 at powers of 2)
        s = list(alpha_digits[:N])
        for i in range(1000, N):
            s[i] = "0"
        p = 1
        while p <= N:
            if p > 1000:
                s[p - 1] = "1"
            p *= 2
        return "".join(s)
    if name == "thue_morse_12":
        return "".join("2" if bin(i).count("1") % 2 else "1" for i in range(1, N + 1))
    if name == "W1_zsc05":
        s = ["0"] * N
        a = 16
        while a <= N:
            s[a - 1] = "1"
            a = a + (math.isqrt(a - 1) + 1) + 1
        return "".join(s)
    if name == "dyadic_shell_lock":
        s = list(alpha_digits[:N])
        for i in range(B + 1, 2 * B):  # zero positions B+1..2B-1
            s[i - 1] = "0"
        return "".join(s)
    raise ValueError(name)


def ga_lock_points(lo, G, B, cl_start, length, digits):
    """3-power-denominator seed s_B = -a/d approximating -alpha (GA-24 style).
    Returns rounded points (grid LCELL, error <= 2/LCELL), the zero-run lower bound at n=0,
    and log2 d."""
    target = 16 ** (2 * B) * B * B
    mexp = max(0, int(target.bit_length() / math.log2(3)) - 3)
    d = 3 ** mexp
    while d < target:  # least power of 3 that is >= target
        d *= 3
        mexp += 1
    assert d // 3 < target <= d
    S = 16 ** G
    a = (2 * d * lo + S) // (2 * S)  # round(d * lo/16^G)
    # e = alpha - a/d in (lo/S - a/d, (lo+G+1)/S - a/d); |e| * S * d < E
    E = max(abs(lo * d - a * S), abs((lo + G + 1) * d - a * S))
    Sd = S * d
    M = max(0, (Sd.bit_length() - E.bit_length()) // 4 + 2)
    while M > 0 and (E << (4 * M)) >= Sd:  # largest M with 16^M E < S d
        M -= 1
    assert (E << (4 * M)) < Sd or M == 0
    # |e| < 16^-M  ==> hex digits 1..M of alpha + s_B are all 0 (e>0) or all F (e<0)
    cl = cells(digits, cl_start, length)
    pts = []
    v = pow(16, cl_start, d) * a % d
    for x in cl:
        sh = (d - v) % d  # {-16^n a/d} * d
        pts.append((x + (LCELL * sh) // d) % LCELL)
        v = v * 16 % d
    return pts, M, mexp


def section_E(digits, lo, G, shells):
    print("== E. controls: tent laws and anti-locking readouts", flush=True)
    N = len(digits)
    res = {}
    names = ["literal", "rational_1/7", "rational_1/17", "rational_1/257", "coherent_-alpha",
             "dyadic_3/16^5", "shallit_y", "shallit_xN", "thue_morse_12", "W1_zsc05",
             "dyadic_shell_lock", "ga24_3power_lock"]
    collapse_ok = True
    for B in shells:
        rec = {}
        lit = cells(digits, B, B)
        for nm in names:
            info = {}
            if nm == "literal":
                pts, Lw = lit, LCELL
                dstr = digits
            elif nm.startswith("rational_"):
                q = int(nm.split("/")[1])
                pts, Lw = mutate(lit, B, 1, q)
                dstr = None
                info["P"] = ord16(q)
            elif nm == "coherent_-alpha":
                pts, Lw = [0] * B, LCELL
                dstr = "0" * N
            elif nm == "dyadic_3/16^5":
                # 16^n * 3/16^5 is an integer for n >= 5: orbit identical on every shell B >= 5
                pts, Lw = lit, LCELL
                dstr = None
                info["identical_to_literal_for_n_ge"] = 5
            elif nm == "ga24_3power_lock":
                pts, M0, mexp = ga_lock_points(lo, G, B, B, B, digits)
                Lw = LCELL
                dstr = None
                info.update({"d": "3^%d" % mexp, "zero_run_at_n0_at_least": M0,
                             "violates_XB03_at_n0": M0 > 42, "rounding_error_le": "2/16^8"})
                if B == shells[0]:
                    check("E0 GA-24-type 3-power lock shadows 0 from time 0: k_0 >= %d > 42 (violates XB-03)" % M0,
                          M0 > 42, B=B, d="3^%d" % mexp)
            else:
                dstr = control_digits(nm, N, alpha_digits=digits, B=B)
                pts, Lw = cells(dstr, B, B), LCELL
            Jv = J_points(pts, Lw)
            info["J"] = disp(Jv)
            info["tent"] = tent_summary(pts, Lw)
            if dstr is not None:
                lk = {}
                for P in (1, 2, 3, 4):
                    k, cens = lock_depths(dstr[:2 * B + 64], P)
                    window = [(kk - P, nn) for nn, (kk, c) in enumerate(zip(k, cens))
                              if B <= nn < 2 * B and not c]
                    lk[str(P)] = max(window)[0] if window else "censored"
                info["max_lock_excess_in_shell_by_P"] = lk
            rec[nm] = info
            if nm in ("coherent_-alpha", "shallit_y", "shallit_xN", "W1_zsc05", "dyadic_shell_lock",
                      "ga24_3power_lock"):
                t16 = tent_law(pts, Lw, 16)
                # collapse readout: t_{B,16}(0) >= 1 - 2*16*sqrt-free bound; we only assert > 1/2 here
                collapse_ok &= t16[0] > F(1, 2)
        res[str(B)] = rec
        print("   shell B=%d done" % B, flush=True)
    check("E1 collapse controls (coherent, Shallit y, x_N, W1, dyadic shell lock, GA lock) have t_{B,16}(0) > 1/2 "
          "on every shell", collapse_ok)
    # dyadic coincidence (exact): {16^n (x + 3/16^5)} = {16^n x} for n >= 5
    c = F(3, 16 ** 5)
    check("E2 dyadic seed 3/16^5: 16^n c integer for all n>=5 (orbit coincides)",
          all((16 ** t * c).denominator == 1 for t in range(5, 60)) and (16 ** 4 * c).denominator != 1)
    # rational targets: lock depth infinite -> violates XB-03 everywhere
    viol = {}
    for num_, q in ((1, 7), (1, 15), (5, 17), (1, 257)):
        P = ord16(q)
        dd = "".join(format(((num_ * 16 ** i) % q) * 16 // q, "x") for i in range(0, 600))
        k, cens = lock_depths(dd, P)
        viol["%d/%d" % (num_, q)] = {"P": P, "k0_censored_at_least": k[0], "exceeds_42P": k[0] > 42 * P}
    check("E3 fixed rational targets xi=a/q have P-periodic digits: k_0 >= 600-P > 42P (violate XB-03)",
          all(v["exceeds_42P"] for v in viol.values()), **viol)
    # E4: the prefix-preserving dyadic shell lock alpha + c_B obeys the XB-03 inequality at EVERY n:
    # exact finite check for stretches starting before 2B (must be uncensored), theorem XB-03 for
    # stretches starting at n >= 2B (those digits are alpha's own digits).
    ok4, det4 = True, {}
    for B in shells:
        dstr = control_digits("dyadic_shell_lock", N, alpha_digits=digits, B=B)
        bad = cens_before = 0
        kB = None
        for P in range(1, 9):
            k, cens = lock_depths(dstr, P)
            if P == 1:
                kB = k[B]
            for nn, (kk, c) in enumerate(zip(k, cens)):
                if c:
                    cens_before += (nn < 2 * B)
                    continue
                bad += not xb03_bound_ok(nn, P, kk)
        det4[str(B)] = {"violations": bad, "censored_before_2B": cens_before, "k_B_P1": kB}
        ok4 &= (bad == 0 and cens_before == 0)
    check("E4 dyadic shell lock alpha+c_B satisfies XB-03 at every n (finite for n<2B, theorem beyond)", ok4, **det4)
    ydig = control_digits("shallit_y", N)
    tm = control_digits("thue_morse_12", N)
    ok5 = okTM = True
    for P in range(1, 9):
        k, cens = lock_depths(ydig, P)
        ok5 &= all(xb03_bound_ok(nn, P, kk) for nn, (kk, c) in enumerate(zip(k, cens)) if not c)
        k2, c2 = lock_depths(tm, P)
        okTM &= all(kk <= 2 * P for kk, c in zip(k2, c2) if not c)
    check("E5 Shallit control y=K/16 obeys the XB-03 inequality on all uncensored n (P<=8)", ok5)
    check("E6 Thue-Morse control: every uncensored P-periodic stretch has length <= 2P (P<=8)", okTM)
    return res


# ----------------------------------------------------------------------------
# F. Shallit (1979) Theorem 8 consistency on B(16, v)
# ----------------------------------------------------------------------------
def cf(x):
    out = []
    p, q = x.numerator, x.denominator
    while q:
        a, rem = divmod(p, q)
        out.append(a)
        p, q = q, rem
    return out


def section_F():
    print("== F. Shallit B(16,v) continued fractions", flush=True)
    u = 16
    ok = True
    table = {}
    for v in range(1, 11):
        x = sum(F(1, u ** (2 ** kk)) for kk in range(0, v + 1))
        c = cf(x)
        cnt = {}
        for a in c:
            cnt[a] = cnt.get(a, 0) + 1
        if v == 1:
            want = [0, u - 1, u + 1]
            good = (c == want)
        else:
            want = {0: 1, u - 2: 2 ** (v - 2) - 1, u - 1: 2, u: 2 ** (v - 1) - 1, u + 2: 2 ** (v - 2)}
            want = {k_: w for k_, w in want.items() if w}
            good = (cnt == want)
        ok &= good
        table[str(v)] = {"length": len(c), "counts": {str(k_): w for k_, w in sorted(cnt.items())},
                         "matches_thm8": good, "max_pq": max(c)}
    check("F1 Shallit Thm 8 partial-quotient distribution reproduced for B(16,v), v=1..10 "
          "(finite consistency only)", ok)
    # |K - p/q| > 1/(20 q^2) on convergents of B(16,10) with q < 16^256 (finite illustration)
    x = sum(F(1, 16 ** (2 ** kk)) for kk in range(0, 11))
    c = cf(x)
    p0, q0, p1, q1 = 1, 0, c[0], 1
    worst = None
    for a in c[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        if q1.bit_length() > 4 * 256:
            break
        # K differs from B(16,10) by < 2*16^-2048, negligible against 1/(20 q^2) for q < 16^256
        gap = abs(x - F(p1, q1)) * 20 * q1 * q1
        worst = gap if worst is None or gap < worst else worst
    check("F2 Legendre/Shallit bound |K-p/q| > 1/(20q^2) on all convergents with q < 16^256 (finite)",
          worst is not None and worst > 1, min_20q2_gap=disp(worst, 6))
    return table


# ----------------------------------------------------------------------------
# G. Base-16 BF-06 analogue: masking of AP energy by pooling (exact truncated models)
# ----------------------------------------------------------------------------
def B4(t):
    return t ** 4 - 2 * t ** 3 + t ** 2 - F(1, 30)


def frac(x):
    return x - (x.numerator // x.denominator)


def cell_kernel(M, s=F(0)):
    vals = [B4(frac(F(dl, M) - s)) for dl in range(M)]
    c = F(M * M, 12)
    return [c * (vals[(dl + 1) % M] - 2 * vals[dl] + vals[(dl - 1) % M]) for dl in range(M)]


def xcorr(m1, m2):
    """R[delta] = sum_a m1[a] m2[(a-delta) mod M], exact (Kronecker substitution)."""
    M = len(m1)
    W = (((max(m1) * max(m2) * M).bit_length() + 2 + 7) // 8) * 8  # byte-aligned slot width
    A = int.from_bytes(b"".join(v.to_bytes(W // 8, "little") for v in m1), "little")  # sum m1[a] 2^(W a)
    Bv = int.from_bytes(b"".join(v.to_bytes(W // 8, "little") for v in reversed(m2)), "little")
    C = A * Bv  # coefficient at slot a + (M-1-b)
    nb = W // 8
    raw = C.to_bytes((2 * M) * nb, "little")
    R = [0] * M
    for idx in range(2 * M - 1):
        R[(idx - (M - 1)) % M] += int.from_bytes(raw[idx * nb:(idx + 1) * nb], "little")
    return R


def product_masses(D, j, sign):
    """masses (integers, denominator (16*2^j)^D) of the depth-D truncation of the product
    measure with digit laws p_s = u + s*eps*(delta_0 - delta_1), eps = 2^-j, alternating
    s = sign, -sign, sign, ... by digit position; uniform below depth D."""
    base = 2 ** j

    def w(s, dgt):
        return base + (16 * s if dgt == 0 else (-16 * s if dgt == 1 else 0))
    M = 16 ** D
    out = []
    for a in range(M):
        dig = [(a // 16 ** (D - 1 - kk)) % 16 for kk in range(D)]
        val = 1
        for kk, dgt in enumerate(dig):
            s = sign if kk % 2 == 0 else -sign
            val *= w(s, dgt)
        out.append(val)
    return out


def section_G():
    print("== G. base-16 BF-06 analogue (exact truncated models)", flush=True)
    res = {}
    ok_scal = True
    for D in (2, 3):
        M = 16 ** D
        K0 = cell_kernel(M)
        Ks = cell_kernel(M, F(16, 17) - F(1, 17))  # relative shift s1 - s0 for c = 1/17 (s0=1/17, s1=16/17)
        for j in (4, 5, 6, 7, 8, 10):
            eps = F(1, 2 ** j)
            mp = product_masses(D, j, +1)
            mm = product_masses(D, j, -1)
            Q = (16 * 2 ** j) ** D
            assert sum(mp) == Q and sum(mm) == Q
            Rpp, Rmm, Rpm = xcorr(mp, mp), xcorr(mm, mm), xcorr(mp, mm)
            Jp = sum(k_ * r_ for k_, r_ in zip(K0, Rpp)) / Q ** 2
            Jm = sum(k_ * r_ for k_, r_ in zip(K0, Rmm)) / Q ** 2
            Cpm = sum(k_ * r_ for k_, r_ in zip(K0, Rpm)) / Q ** 2
            Cpm_s = sum(k_ * r_ for k_, r_ in zip(Ks, Rpm)) / Q ** 2
            Jnu = (Jp + Jm + 2 * Cpm) / 4
            Jnu_mut = (Jp + Jm + 2 * Cpm_s) / 4
            E2 = (Jp + Jm) / 2
            res["D%d_j%d" % (D, j)] = {
                "eps": fs(eps), "J_mu_plus": disp(Jp), "J_mu_minus": disp(Jm), "E2": disp(E2),
                "J_pooled": disp(Jnu), "J_pooled_mut_c=1/17": disp(Jnu_mut),
                "J_pooled_over_eps4": disp(Jnu / eps ** 4, 8), "E2_over_eps2": disp(E2 / eps ** 2, 8),
                "Jmut_over_eps2": disp(Jnu_mut / eps ** 2, 8), "E2_over_Jpooled": disp(E2 / Jnu, 6),
                "Jmut_over_Jpooled": disp(Jnu_mut / Jnu, 6),
                "J_pooled_exact": fs(Jnu)}
            ok_scal &= (Jnu <= E2) and (Jnu_mut <= E2) and Jnu > 0
        print("   D=%d done" % D, flush=True)
    # exact eps-scaling at D=2: nu = u x u - eps^2 v x v  ==>  J(nu)/eps^4 independent of eps
    r2 = [F(res["D2_j%d" % j]["J_pooled_exact"]) / F(1, 2 ** (4 * j)) for j in (4, 5, 6, 7, 8, 10)]
    check("G1 D=2 model: J(pooled) = eps^4 * const EXACTLY (pooled = Haar - eps^2 v(x)v)", len(set(r2)) == 1,
          const=fs(r2[0]))
    check("G2 J(pooled) <= E2 and J(mutated pooled) <= E2 in all models (convexity)", ok_scal)
    # v2 (audit 2 remark): the constant 1/96 belongs to the CELL-SMEARED depth-2 model; the same signed
    # depth-2 perturbation placed as POINT masses at the cell left endpoints a/256 gives 1/64.
    cl4 = [(0, 1), (1, -1), (16, -1), (17, 1)]
    pm = sum(sa * sb * (lambda t: t * t - t + F(1, 6))(F((a_ - b_) % 256, 256)) for a_, sa in cl4 for b_, sb in cl4)
    check("G3 D=2 discretization dependence: point-mass constant = 1/64 (cell-smeared constant = 1/96)",
          pm == F(1, 64) and r2[0] == F(1, 96), point_mass=fs(pm), cell_smeared=fs(r2[0]))
    res["D2_constant_point_mass"] = fs(pm)
    return res


# ----------------------------------------------------------------------------
# H. BF-05 nonlinear inverse at the computed shells (NUMERICAL readout only)
# ----------------------------------------------------------------------------
def section_H(Dres, shells):
    out = {}
    for B in shells:
        J = float(F(Dres[str(B)]["J_literal"]))
        for P in (2, 4):
            b = 16 ** P
            best = None
            for K in range(1, 12):
                LK = (2 / (math.sqrt(3) * K * K)) * sum(b ** jj - b ** ii for ii in range(K) for jj in range(ii + 1, K))
                bound = (1 / math.sqrt(6)) * (K - 1) / (B / P) + math.sqrt(P / (6 * K) + P * LK * math.sqrt(J / 2))
                val = bound ** 2
                if best is None or val < best[0]:
                    best = (val, K)
            out["B%d_P%d" % (B, P)] = {"best_bound_on_J_sub_NUMERICAL": best[0], "K": best[1],
                                       "trivial_bound": 1 / 6, "vacuous": best[0] >= 1 / 6}
    return out


# ----------------------------------------------------------------------------
# I. Audit-response receipts (v2): K1 seed-covariance witness, K2 height witness,
#    K3 log2 lock-depth collapsing control, XB-05(b') non-collapse lemma instances
# ----------------------------------------------------------------------------
WIN = 12
W12 = 16 ** WIN


def tent0_enclosure(dstr, B, q=16):
    """exact enclosure [lo, hi] of t_{B,q}(x)(0) = B^-1 sum_{n in [B,2B)} (1 - q||z_n||)_+
    from the WIN hex digits n+1..n+WIN of z_n (z_n in [v/W12, (v+1)/W12]); f is q-Lipschitz."""
    slo = shi = 0
    for nn in range(B, 2 * B):
        v = int(dstr[nn:nn + WIN], 16)
        # W12*||z_n|| lies in [min(v, W12-v-1), min(v, W12-v) + 1]
        shi += max(0, W12 - q * min(v, W12 - v - 1))
        slo += max(0, W12 - q * (min(v, W12 - v) + 1))
    return F(slo, B * W12), F(shi, B * W12)


def noncollapse_rhs(dstr, B, q=16):
    """XB-05(b') right-hand side 1 - B^-1 sum_n min(1, q 16^-(l_n+1)),
    l_n = length of the constant run d_{n+1}=...=d_{n+l} if d_{n+1} in {0,F}, else 0.
    Returns (rhs, change_count, censored) ; change_count = #{n in shell : d_{n+1} != d_{n+2}}."""
    ells = []
    changes = 0
    cens = False
    Nd = len(dstr)
    for nn in range(B, 2 * B):
        d1 = dstr[nn]
        if dstr[nn + 1] != d1:
            changes += 1
        if d1 in "0f":
            ell = 1
            while nn + ell < Nd and dstr[nn + ell] == d1:
                ell += 1
            if nn + ell >= Nd:
                cens = True
        else:
            ell = 0
        ells.append(ell)
    # exact sum of min(1, q 16^-(l+1)) over a common power-of-16 denominator
    Lm = max(ells) + 1
    num = sum(min(16 ** Lm, q * 16 ** (Lm - ell - 1)) for ell in ells)
    return 1 - F(num, B * 16 ** Lm), changes, cens


def log2_control(N):
    """K3 control: hex digits in {0,1}; ones at a_0 = 4, a_{j+1} = a_j + ceil(log2 a_j) + 1."""
    s = bytearray(b"0" * N)
    a = 4
    while a <= N:
        s[a - 1] = ord("1")
        a += (a - 1).bit_length() + 1  # ceil(log2 a) = (a-1).bit_length() for a >= 1
    return s.decode()


def section_I(digits, lo, G, shells):
    print("== I. audit-response receipts", flush=True)
    res = {}
    S = 16 ** G
    # K1: the inequality U_1 > 0 holds at c=0 but fails at c=-alpha (not seed-covariant).
    r1 = r(1)
    pi_gt = 16 * lo * r1.denominator > r1.numerator * S  # pi = 16 alpha > 16 lo / 16^G > r(1)
    check("I1 K1 witness: U_1(0) = r(1) = 47/15 > 0 but U_1(-alpha) = r(1) - pi < 0 (certified pi > 47/15)",
          r1 == F(47, 15) and pi_gt)
    res["K1"] = {"U1_literal": fs(r1), "U1_coherent_sign": "negative (pi > 47/15 certified from U_G)"}
    # K2: literal orbit has a full delta-lock of aspect 43 to a purely periodic target of period P = 43B+2.
    B = 100
    P = 43 * B + 2
    A = int(digits[:P], 16)
    Q = 16 ** P - 1
    e_lo, e_hi = lo * Q - A * S, (lo + G + 1) * Q - A * S  # (alpha - xi) * S * Q in (e_lo, e_hi)
    emax = max(abs(e_lo), abs(e_hi))
    # for m in [B, 43B): |16^m (alpha - xi)| <= 16^(43B-1) |alpha - xi| < 1/256 < 1/17
    full_lock = emax * 16 ** (43 * B - 1) * 256 < S * Q
    # XB-03(b) height bound L < 41n + 42 log16 d - 40 + log16 delta, d = 16^P - 1 > 16^(P-1), delta = 1/256
    L = 42 * B
    bound_lower = 41 * B + 42 * (P - 1) - 40 - 2
    check("I2 K2 witness: literal orbit fully 1/256-locked on [100,4300) (aspect 43) to xi = A/(16^4302-1); "
          "XB-03(b) height bound not violated", full_lock and L < bound_lower,
          window=[B, 43 * B], P=P, L=L, xb03b_bound_gt=bound_lower)
    res["K2"] = {"B": B, "P": P, "aspect": 43, "delta": "1/256", "L": L, "xb03b_bound_lower_estimate": bound_lower}
    # K3: log2 control (collapsing, lock depth <= max(2P-1, ceil log2 n))
    NL = (1 << 20) + 64
    s = log2_control(NL)
    lockrec = {}
    okL = True
    for P in range(1, 9):
        k, cens = lock_depths(s, P)
        n0 = max(4, 1 << (P - 1))
        viol = 0
        worst = None
        for nn in range(n0, len(k)):
            if cens[nn]:
                continue
            bnd = max(2 * P - 1, (nn - 1).bit_length())
            if k[nn] > bnd:
                viol += 1
            ex = k[nn] - (nn - 1).bit_length()
            if worst is None or ex > worst[0]:
                worst = (ex, nn)
        okL &= viol == 0
        lockrec[str(P)] = {"n_from": n0, "violations": viol, "max_k_minus_ceil_log2_n": worst[0], "at_n": worst[1],
                           "censored": sum(cens), "sha256_k": hashlib.sha256(",".join(map(str, k)).encode()).hexdigest()}
    check("I3 K3 log2 control: k_n^(P) <= max(2P-1, ceil(log2 n)) for all uncensored n >= max(4,2^(P-1)), P<=8, "
          "n < 2^20", okL)
    trec = {}
    okT = True
    for e in (10, 13, 16, 19):
        Bs = 1 << e
        tl, th = tent0_enclosure(s, Bs)
        gam = (Bs - 1).bit_length() + 1  # every gap after position B is >= ceil(log2 B) + 1
        best = None
        for R in range(1, 12):
            bad = R * ((Bs + R - 1) // gam + 1)
            bnd = (1 - F(bad, Bs)) * (1 - F(16, 15 * 16 ** R))
            if best is None or bnd > best[0]:
                best = (bnd, R)
        okT &= tl >= best[0]
        trec[str(Bs)] = {"t16_0_lo": disp(tl, 8), "t16_0_hi": disp(th, 8), "t16_0_lo_exact": fs(tl), "proved_lower_bound": disp(best[0], 8),
                         "R": best[1], "gap_floor": gam}
    check("I4 K3 log2 control: certified t_{B,16}(0) enclosure >= proved bound (1-bad/B)(1-16^(1-R)/15) "
          "at B=2^10,2^13,2^16,2^19", okT, **{b: v["t16_0_lo"] for b, v in trec.items()})
    res["K3_log2_control"] = {"locks": lockrec, "tent": trec, "digits_sha256": hashlib.sha256(s.encode()).hexdigest()}
    # XB-05(b') non-collapse lemma: t_{B,q}(x)(0) <= 1 - B^-1 sum min(1, q 16^-(l_n+1))  (all x)
    nc = {}
    okN = True
    Nd = len(digits)
    strings = [("literal", digits), ("shallit_y", control_digits("shallit_y", Nd)),
               ("W1_zsc05", control_digits("W1_zsc05", Nd)), ("thue_morse_12", control_digits("thue_morse_12", Nd))]
    for nm, dstr in strings:
        rec = {}
        for B in shells:
            tl, th = tent0_enclosure(dstr, B)
            rhs, ch, cens = noncollapse_rhs(dstr, B)
            ch_bound = 1 - F(16, 256) * F(ch, B)  # (CH)-form corollary, C = 1
            # falsification test: the certified LOWER enclosure of t(0) must not exceed the lemma bound;
            # the instance is CERTIFIED only where also the UPPER enclosure is below it.
            good = (not cens) and tl <= rhs and rhs <= ch_bound
            okN &= good
            rec[str(B)] = {"t16_0_lo": disp(tl, 10), "t16_0_hi": disp(th, 10), "lemma_rhs": disp(rhs, 10),
                           "instance_certified_by_enclosure": th <= rhs,
                           "rhs_minus_t_lo": disp(rhs - tl, 4), "change_density": disp(F(ch, B), 6),
                           "CH_form_bound": disp(ch_bound, 8), "rhs_exact_sha256":
                           hashlib.sha256(("%x/%x" % (rhs.numerator, rhs.denominator)).encode()).hexdigest()}
        nc[nm] = rec
    cert = {nm: [B for B in nc[nm] if nc[nm][B]["instance_certified_by_enclosure"]] for nm in nc}
    check("I5 XB-05(b') non-collapse lemma, falsification test: certified lower enclosure of t_{B,16}(0) <= "
          "1 - B^-1 sum min(1,16^-l_n) <= 1 - (16/256) change-density (literal, y, W1, TM; 3 shells)", okN,
          instances_certified_by_upper_enclosure=cert)
    res["noncollapse_lemma"] = nc
    return res


def main():
    OUT["python"] = sys.version.split()[0]
    OUT["platform"] = platform.platform()
    with open(os.path.abspath(__file__), "rb") as f:
        OUT["script_sha256"] = hashlib.sha256(f.read()).hexdigest()
    import sympy
    OUT["sympy"] = sympy.__version__
    OUT["A_source"] = section_A()
    G = 33100
    lo, hi, digits, binfo = section_B(G)
    OUT["B_digits"] = binfo
    OUT["C_locks"] = section_C(digits, Pmax=8)
    self_tests()
    shells = [1024, 4096, 16384]
    qlist = [3, 5, 15, 17, 51, 85, 255, 7, 13, 9, 257, 65537]
    OUT["D_energies"] = section_D(digits, shells, qlist)
    OUT["E_controls"] = section_E(digits, lo, G, shells)
    OUT["F_shallit"] = section_F()
    OUT["G_masking"] = section_G()
    OUT["H_bf05_numerical"] = section_H(OUT["D_energies"], shells)
    OUT["I_audit_response"] = section_I(digits, lo, G, shells)
    OUT["checks"] = CHECKS
    OUT["all_pass"] = all(c["ok"] for c in CHECKS)
    OUT["n_checks"] = len(CHECKS)
    # v2: RECEIPT.json is deterministic (no wall-clock fields, no carry-over of an earlier node_check);
    # elapsed time is printed to stdout only.  xb_check.mjs re-merges its own node_check section.
    path = os.path.join(HERE, "RECEIPT.json")
    with open(path, "w") as f:
        json.dump(OUT, f, indent=1, default=str)
    print("ALL_PASS" if OUT["all_pass"] else "SOME_FAIL", OUT["n_checks"], "checks",
          round(time.time() - T0, 1), "s (elapsed; not in RECEIPT)")
    return 0 if OUT["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
