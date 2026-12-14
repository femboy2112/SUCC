#!/usr/bin/env python3
"""XC probe -- Collatz minimal-source winding / pressure track (theorem prefix XC-).

Primary instrument.  Exact integer / rational arithmetic and mpmath interval
arithmetic (iv) wherever a field is labelled PROVED-FINITE; numpy float64 and
Monte Carlo only in fields labelled NUMERICAL.  Writes xc_probe_out.json next to
this file.  Usage:  python xc_probe.py [--fast]
"""
import sys, os, json, math, time, itertools, hashlib, random, platform
from fractions import Fraction as Fr
import numpy as np
import mpmath
from mpmath import iv
import scipy
from scipy.special import polygamma

HERE = os.path.dirname(os.path.abspath(__file__))
FAST = '--fast' in sys.argv
iv.dps = 30
mpmath.mp.dps = 30
OUT = {"_meta": {"script": "xc_probe.py", "fast": FAST, "python": platform.python_version(),
                 "numpy": np.__version__, "mpmath": mpmath.__version__, "scipy": scipy.__version__}}
T0 = time.time()


def log(*a):
    print(f"[{time.time() - T0:7.1f}s]", *a, flush=True)


def v2(n):
    return (n & -n).bit_length() - 1


def syr(y, q=3):
    """signed q x + 1 odd-to-odd step; returns (next, gap)."""
    t = q * y + 1
    a = v2(t)
    return t >> a, a


def word_data(w, q=3):
    """gap word -> (K, C_w, r_w, y_w): cylinder residue r_w (least positive) and its endpoint."""
    j = len(w); K = 0; C = 0
    for a in w:
        C = q * C + (1 << K); K += a
    M = 1 << (K + 1)
    r = (((1 << K) - C) * pow(q, -j, M)) % M
    num = q ** j * r + C
    assert num % (1 << K) == 0
    return K, C, r, num >> K


def gaps_of(x, j, q=3):
    w = []
    for _ in range(j):
        x, a = syr(x, q); w.append(a)
    return w, x


def _dec(n, d):
    sg = '-' if n < 0 else ''; n = abs(n)
    return f"{sg}{n // 10 ** d}.{n % 10 ** d:0{d}d}"


def LO(I):  # lower endpoint (mpf) of an interval or degenerate interval
    return mpmath.mpf(I.a._mpi_[0])


def HI(I):
    return mpmath.mpf(I.b._mpi_[1])


def dlo(x, d=11):  # decimal string rounded DOWN (outward) by one extra unit
    return _dec(int(mpmath.floor(x * 10 ** d)) - 1, d)


def dhi(x, d=11):
    return _dec(int(mpmath.ceil(x * 10 ** d)) + 1, d)


def iv_str(I, d=11):
    return [dlo(LO(I), d), dhi(HI(I), d)]


# ----------------------------------------------------------------------------------------
# exact nu_{j,2}: law of z_w = Z mod 3^j under pi_j (iid gaps P(a)=3*4^-a), gaps truncated
# at AMAX; numerators over common denominator 4^(AMAX*j); deficit is exact.
# ----------------------------------------------------------------------------------------
AMAX = 30
J_EXACT = 10 if FAST else 13


def exact_nu(J):
    N = [1]; levels = [N]
    for j in range(J):
        mod = 3 ** (j + 1); new = [0] * mod; inv2 = pow(2, -1, mod); m = 1
        base = [(3 * z + 1) % mod for z in range(3 ** j)]
        nz = [(z, v) for z, v in enumerate(N) if v]
        for a in range(1, AMAX + 1):
            m = (m * inv2) % mod; wa = 3 * 4 ** (AMAX - a)
            for z, v in nz:
                new[(base[z] * m) % mod] += wa * v
        N = new; levels.append(N)
    return levels


log("exact nu up to j =", J_EXACT)
NU = exact_nu(J_EXACT)
DEN = [4 ** (AMAX * j) for j in range(J_EXACT + 1)]
DEF = [Fr(DEN[j] - sum(NU[j]), DEN[j]) for j in range(J_EXACT + 1)]   # exact missing mass
log("exact nu done; deficits", [float(d) for d in DEF[1:4]], "...")

# ----------------------------------------------------------------------------------------
# rigorous enclosure of g(v)=zeta(2,1+v) on a grid (convexity bracket for the tail)
# ----------------------------------------------------------------------------------------
NT = 64
HALF = iv.mpf(1) / 2


def g_iv(v):
    s = iv.mpf(0)
    for n in range(1, NT):
        s += 1 / (n + v) ** 2
    b = NT + v
    lo = 1 / b + 1 / (2 * b * b)          # trapezoid (convex f): sum_{n>=NT} f(n) >= int + f(NT)/2
    hi = 1 / (b - HALF)                    # midpoint  (convex f): f(n) <= int_{n-1/2}^{n+1/2} f
    return s + iv.mpf([lo.a, hi.b])


MB = 4096
log("g on", MB + 1, "grid points (interval)")
GRID = [g_iv(iv.mpf(k) / MB) for k in range(MB + 1)]
ZETA2 = iv.pi ** 2 / 6
CC = 8 / (3 * iv.pi ** 2)                  # c = 8/(3 pi^2)
LIMIT = CC / 4                              # conjectured lim 3^j A_j = 2/(3 pi^2)


def eps_iv(j):
    s = iv.mpf(0)
    for m in range(1, 61):
        s += (m + 1) * iv.mpf(4) ** (-m) * (iv.mpf(3) / (2 ** (m + 2) - 1)) ** j
    return s + iv.mpf([0, mpmath.mpf(2) ** -110])


# ----------------------------------------------------------------------------------------
# Stage A : XC-01, XC-02 (minimal sector, gate/alias split)
# ----------------------------------------------------------------------------------------
def stage_A():
    log("stage A")
    R = {}
    XA = 1 << (14 if FAST else 17)
    Ms = [3, 5, 7, 9, 11]
    pairs = 0; nonmin = 0; viol = {"min_vs_endpoint": 0, "r_formula": 0, "monotone": 0, "tau_bound": 0,
                                   "endpoint_shift": 0, "next_le_3pow": 0}
    gfail = {M: 0 for M in Ms}; gex = {M: [] for M in Ms}
    PW = {M: [M ** (i + 1) for i in range(64)] for M in Ms}
    QW = {M: [(3 * M + 1) ** i for i in range(64)] for M in Ms}
    P3W = [3 ** i for i in range(64)]
    taumax_ratio = 0
    for x in range(1, XA, 2):
        b = x.bit_length(); J = b + 2
        y = x; K = 0; C = 0; tau = None; prev_min = False
        gate = {M: x >= M for M in Ms}
        for j in range(1, J + 1):
            C = 3 * C + (1 << K)
            y_prev = y
            y, a = syr(y); K += a
            for M in Ms:
                if gate[M] and PW[M][j] * (1 << K) > QW[M][j] * x:
                    gate[M] = False
            Mw = 1 << (K + 1)
            r = (((1 << K) - C) * pow(3, -j, Mw)) % Mw
            minimal = x < Mw
            if minimal != (y < 2 * P3W[j]):
                viol["min_vs_endpoint"] += 1
            if not (r % 2 == 1 and 0 < r < Mw and (x - r) % Mw == 0 and ((r == x) == minimal)):
                viol["r_formula"] += 1
            l = (x - r) // Mw
            yw = (3 ** j * r + C) >> K
            if y != yw + 2 * 3 ** j * l or not (0 < yw < 2 * 3 ** j):
                viol["endpoint_shift"] += 1
            if prev_min and not minimal:
                viol["monotone"] += 1
            if prev_min and y > 3 ** j:
                viol["next_le_3pow"] += 1
            if minimal and tau is None:
                tau = j
            prev_min = minimal
            pairs += 1
            if not minimal:
                nonmin += 1
                for M in Ms:
                    if not gate[M]:
                        gfail[M] += 1
                        if len(gex[M]) < 3:
                            gex[M].append({"x": x, "j": j, "K_j": K})
        if tau is None or tau > max(1, b - 1):
            viol["tau_bound"] += 1
    R["seed_range"] = f"odd x < 2^{XA.bit_length() - 1}"
    R["pairs_checked"] = pairs
    R["nonminimal_pairs"] = nonmin
    R["violations"] = viol
    R["nonminimal_gate_failures"] = {str(M): gfail[M] for M in Ms}
    R["nonminimal_gate_failure_examples"] = {str(M): gex[M] for M in Ms}
    # word-side checks: every word j<=6, K<=j+12
    nw = 0; bad = 0
    for j in range(1, 7):
        for K in range(j, j + 13):
            for comp in itertools.combinations(range(1, K), j - 1):
                w = [bb - aa for aa, bb in zip((0,) + comp, comp + (K,))]
                Kk, C, r, yw = word_data(w)
                wf, yf = gaps_of(r, j)
                neg = r - (1 << (Kk + 1))
                wn, yn = gaps_of(neg, j)
                xi = Fr(C, 1 << Kk); u = Fr(r, 1 << (Kk + 1))
                z = (C * pow(2, -Kk, 3 ** j)) % 3 ** j
                ok = (wf == w and yf == yw and wn == w and yn == yw - 2 * 3 ** j and yn < 0
                      and 0 < yw < 2 * 3 ** j and yw % 2 == 1 and yw % 3 ** j == z
                      and u == Fr(yw, 2 * 3 ** j) - xi / (2 * 3 ** j) and 0 < xi <= Fr(3, 2) ** j - 1)
                nw += 1; bad += (not ok)
    R["words_checked"] = nw
    R["word_violations"] = bad
    return R


# ----------------------------------------------------------------------------------------
# Stage C1 : rigorous enclosures of E_pi[zeta(2,1+u)] and 3^j A_j (XC-05, XC-06)
# ----------------------------------------------------------------------------------------
def stage_C1():
    log("stage C1 (rigorous enclosures)")
    rows = []
    for j in range(1, J_EXACT + 1):
        N = NU[j]; D = DEN[j]; P3 = 3 ** j
        binlo = [0] * MB; binhi = [0] * MB
        y3 = 0; yodd_z = 0
        for z in range(P3):
            v = N[z]
            if not v:
                continue
            yt = z if z % 2 == 1 else z + P3
            k = (MB * yt) // (2 * P3)
            binlo[k] += v
            num = yt * 2 ** j - P3
            kp = 0 if num <= 0 else (MB * num) // (2 ** (j + 1) * P3)
            binhi[kp] += v
            if yt % 4 == 3:
                y3 += v
            if z % 2 == 1:
                yodd_z += v
        Div = iv.mpf(D)
        lo = iv.mpf(0); hi = iv.mpf(0)
        for k in range(MB):
            if binlo[k]:
                lo += (iv.mpf(binlo[k]) / Div) * GRID[k + 1]
            if binhi[k]:
                hi += (iv.mpf(binhi[k]) / Div) * GRID[k]
        dfc = iv.mpf(DEF[j].numerator) / iv.mpf(DEF[j].denominator)
        E_lo = LO(lo)
        E_hi = HI(hi + dfc * ZETA2)
        A_lo = LO(LIMIT * iv.mpf(E_lo))
        A_hi = HI(LIMIT * (iv.mpf(E_hi) + ZETA2 * eps_iv(j)))
        nested = bool(E_lo >= LO(ZETA2 - 1) and E_hi <= HI(ZETA2) + mpmath.mpf('1e-6'))
        rows.append({"j": j, "nested_in_trivial": nested, "E_pi_interval": [dlo(E_lo), dhi(E_hi)],
                     "E_pi_width": float(E_hi - E_lo),
                     "three_j_A_j_interval": [dlo(A_lo), dhi(A_hi)],
                     "mass_deficit": float(DEF[j]),
                     "P_y_equiv_3_mod_4": float(Fr(y3, D)), "P_z_odd": float(Fr(yodd_z, D))})
        log(" j", j, rows[-1]["E_pi_interval"], rows[-1]["three_j_A_j_interval"])
    lim = LIMIT
    return {"status": "PROVED-FINITE (exact integer nu, interval g, monotone binning)",
            "bins": MB, "AMAX": AMAX, "NT": NT, "limit_2_over_3pi2": iv_str(lim, 12),
            "RO20_trivial_bounds_3jAj": [dlo(LO(CC / 4 * (ZETA2 - 1))), dhi(HI(CC / 4 * ZETA2))],
            "rows": rows}


# ----------------------------------------------------------------------------------------
# Stage C2 : float nu to larger depth (NUMERICAL) + instrument calibration vs exact
# ----------------------------------------------------------------------------------------
def float_nu(J, A=45):
    out = [np.ones(1)]; nu = np.ones(1)
    for j in range(J):
        N1 = 3 ** (j + 1); base = 3 * np.arange(3 ** j, dtype=np.int64) + 1; new = np.zeros(N1)
        inv2 = pow(2, -1, N1); m = 1; P = 2 * 3 ** j
        for a in range(1, min(A, P) + 1):
            m = (m * inv2) % N1; w = 3.0 * 4.0 ** (-a) / (1 - 4.0 ** (-P))
            new += np.bincount((base * m) % N1, weights=w * nu, minlength=N1)
        nu = new; out.append(nu)
    return out


def stage_C2():
    JF = 12 if FAST else 15
    log("stage C2 (float nu to", JF, ")")
    FN = float_nu(JF)
    calib = []
    for j in range(1, J_EXACT + 1):
        ex = np.array([v / DEN[j] for v in NU[j]], dtype=float)
        calib.append(float(np.max(np.abs(ex - FN[j]))))
    rows = []
    for j in range(1, JF + 1):
        nu = FN[j]; P3 = 3 ** j; z = np.arange(P3)
        yt = np.where(z % 2 == 1, z, z + P3).astype(float)
        V = yt / (2.0 * P3); Vp = np.maximum(V - 2.0 ** (-j - 1), 0.0)
        Elo = float(np.dot(nu, polygamma(1, 1 + V))); Ehi = float(np.dot(nu, polygamma(1, 1 + Vp)))
        inv2 = pow(2, -1, P3)
        f_half = complex(np.dot(nu, np.exp(2j * np.pi * ((inv2 * z) % P3) / P3)))
        f_one = complex(np.dot(nu, np.exp(2j * np.pi * z / P3)))
        eV = complex(np.dot(nu, np.exp(2j * np.pi * V)))
        row = {"j": j, "E_lo": Elo, "E_hi": Ehi, "three_j_A_j_approx": float(2 / (3 * math.pi ** 2)) * Elo,
               "abs_nuhat_inv2": abs(f_half), "abs_nuhat_1": abs(f_one), "abs_E_e_V": abs(eV),
               "weyl_identity_err": abs(eV - (-1) * f_half),
               "collision": float(np.dot(nu, nu)), "max_atom": float(nu.max()),
               "P_y_equiv_3_mod_4": float(nu[(yt.astype(np.int64) % 4) == 3].sum())}
        if j <= 12:
            F = np.fft.fft(nu); units = (z % 3 != 0)
            row["max_abs_nuhat_units"] = float(np.abs(F[units]).max())
        rows.append(row)
        log(" j", j, f"E in [{Elo:.10f},{Ehi:.10f}]", f"|nuhat(1/2)|={abs(f_half):.5f}")
    return {"status": "NUMERICAL (float64; truncation a<=45 with periodic-class weights)",
            "calibration_max_abs_diff_vs_exact": calib, "rows": rows}, FN


# ----------------------------------------------------------------------------------------
# Stage C3 : Monte Carlo at large depth (NUMERICAL)
# ----------------------------------------------------------------------------------------
def stage_C3():
    depths = [10, 14, 20, 30, 50, 80] if not FAST else [10, 20]
    n = 4000 if FAST else 40000
    rng = random.Random(20261214)
    rows = []
    log("stage C3 (Monte Carlo)", depths, n)
    for j in depths:
        us = np.empty(n); y3 = 0; P3 = 3 ** j
        for s in range(n):
            K = 0; C = 0
            for _ in range(j):
                a = 1
                while rng.random() < 0.25:
                    a += 1
                C = 3 * C + (1 << K); K += a
            M = 1 << (K + 1)
            r = (((1 << K) - C) * pow(3, -j, M)) % M
            y = (P3 * r + C) >> K
            us[s] = r / M; y3 += (y & 3) == 3
        g = polygamma(1, 1 + us)
        rows.append({"j": j, "n": n, "mean_g": float(g.mean()), "stderr": float(g.std(ddof=1) / math.sqrt(n)),
                     "P_y_equiv_3_mod_4": y3 / n, "abs_E_e_u": float(abs(np.exp(2j * np.pi * us).mean()))})
        log(" j", j, rows[-1])
    return {"status": "NUMERICAL (Monte Carlo, seed 20261214, gap law P(a)=3*4^-a)", "rows": rows}


# ----------------------------------------------------------------------------------------
# Stage C5 : low-bit invariance lemma (XC-09), exhaustive finite check
# ----------------------------------------------------------------------------------------
def stage_C5():
    log("stage C5 (low-bit lemma)")
    cases = 0; bad = 0
    for m in range(0, 5):
        for a in range(1, 7):
            for B in range(1, 7):
                Nb = B + a + 1; mod = 1 << Nb; seen = {}
                inv = pow(3, -(m + 1), 1 << a)
                for y in range(1, mod, 2):
                    t = (inv * ((1 << (a - 1)) - (3 * y + 1) // 2)) % (1 << a)
                    Y = y + 2 * 3 ** m * t
                    if v2(3 * Y + 1) != a:
                        bad += 1; continue
                    yp = ((3 * Y + 1) >> a) % (1 << (B + 1))
                    seen[(t, yp)] = seen.get((t, yp), 0) + 1
                target = (1 << a) * (1 << B)
                if len(seen) != target or len(set(seen.values())) != 1:
                    bad += 1
                cases += 1
    return {"status": "PROVED-FINITE check of an exact lemma", "cases": cases, "failures": bad}


# ----------------------------------------------------------------------------------------
# Stage B : pressure self-certification (XC-04)
# ----------------------------------------------------------------------------------------
E13 = iv.exp(iv.mpf(1) / 3)


def stage_B(FN):
    log("stage B")
    R = {"seeds": []}
    for x in [1, 3, 7, 9, 11, 27, 97, 871]:
        ys = [x]; Ks = [0]; y = x; K = 0; j = 0
        while True:
            y, a = syr(y); K += a; j += 1; ys.append(y); Ks.append(K)
            if y == 1 and j >= 2:
                break
        t = j
        Om = sum(Fr(3 ** i, 2 ** Ks[i]) ** 2 for i in range(1, t + 1))
        Wt2 = Fr(3 ** t, 2 ** Ks[t]) ** 2
        Om += Wt2 * Fr(9, 16) / (1 - Fr(9, 16))          # exact tail: on 1 every gap is 2
        Jmax = 15 if not FAST else 12
        while len(ys) <= Jmax:
            y, a = syr(y); K += a; ys.append(y); Ks.append(K)
        rows = []; Pi_js = []; Psum_lo = iv.mpf(0)
        for jj in range(1, Jmax + 1):
            yj = ys[jj]
            th = (iv.mpf(yj) / (x * E13 * iv.mpf(2 * jj - 1) ** (iv.mpf(1) / 6))) ** 2
            own = Fr(3 ** jj, 2 ** Ks[jj]) ** 2
            rep = len(set(ys[:jj])) < jj
            if jj <= J_EXACT:
                idx = yj % 3 ** jj
                Plo = iv.mpf(3 ** jj * NU[jj][idx]) / iv.mpf(DEN[jj])
                Phi = Plo + iv.mpf(3 ** jj) * iv.mpf(DEF[jj].numerator) / iv.mpf(DEF[jj].denominator)
                P = [dlo(LO(Plo)), dhi(HI(Phi))]
                Pi = bool(HI(Phi) < LO(th)); kind = "PROVED-FINITE"
                Psum_lo += Plo
            else:
                pv = 3 ** jj * FN[jj][yj % 3 ** jj]
                P = [float(pv), float(pv)]; Pi = bool(pv < float(LO(th))); kind = "NUMERICAL"
            if Pi:
                Pi_js.append(jj)
                if not rep:
                    R.setdefault("Pi_without_repetition", []).append([x, jj])
            rows.append({"j": jj, "y_j": yj, "own_term": float(own), "P_j2": P, "threshold": float(LO(th)),
                         "Pi": Pi, "repetition_by_j": rep, "kind": kind})
        R["seeds"].append({"x": x, "t_used": t, "Omega_2_exact": f"{Om.numerator}/{Om.denominator}"
                           if Om.denominator < 10 ** 30 else None, "Omega_2_den_bits": Om.denominator.bit_length(), "Omega_2": float(Om),
                           "Pi_holds_at_j": Pi_js, "sum_P_j2_lower_j_le_Jexact": dlo(LO(Psum_lo)),
                           "rows": rows})
        log(" seed", x, "Omega_2 =", float(Om), "Pi at", Pi_js)
    # aperture-uniform counterexample H=3, j=4
    own1 = Fr(81, 256) ** 2
    th3 = (iv.mpf(1) / (3 * E13 * iv.mpf(7) ** (iv.mpf(1) / 6))) ** 2
    P41 = iv.mpf(81 * NU[4][1 % 81]) / iv.mpf(DEN[4])
    R["aperture_counterexample"] = {"P_4_2_of_1_lower": dlo(LO(P41)), "own_term_x1": float(own1),
                                    "threshold_x3_j4_upper": dhi(HI(th3)),
                                    "Pi_3_4_fails": bool(LO(P41) > HI(th3)),
                                    "orbit_3": gaps_of(3, 4)[0], "states_3": [3, 5, 1, 1, 1]}
    # negative-source control: periodic but Omega_s diverges
    neg = []
    for x0 in [-1, -5, -17]:
        y = x0; K = 0; s = Fr(0); per = None; ys = [x0]
        for j in range(1, 61):
            y, a = syr(y); K += a; s += Fr(3 ** j, 2 ** K) ** 2; ys.append(y)
            if per is None and y == x0:
                per = (j, K)
        neg.append({"x": x0, "period_j_K": per, "theta": (3 ** per[0] / 2 ** per[1]) ** (1 / per[0]),
                    "partial_Omega_2_j60": float(s)})
    R["negative_cycle_controls"] = neg
    return R


# ----------------------------------------------------------------------------------------
# Stage D : controls and ingredient separation (XC-11, XC-12)
# ----------------------------------------------------------------------------------------
def F_q(q, s):
    return q ** (s - 1) / (2 ** s - 1)


def stage_D():
    log("stage D")
    R = {}
    # periodic-word census
    JW = 8 if FAST else 10
    cen = {"positive_anchors": 0, "negative_anchors": 0, "positive_integral": [], "negative_integral": set(),
           "positive_ge1_nonintegral_examples": []}
    nwords = 0
    for j in range(1, JW + 1):
        Kmax = math.ceil(j * math.log2(3)) + 6
        for K in range(j, Kmax + 1):
            D = 2 ** K - 3 ** j
            for comp in itertools.combinations(range(1, K), j - 1):
                w = [bb - aa for aa, bb in zip((0,) + comp, comp + (K,))]
                C = 0; KK = 0
                for a in w:
                    C = 3 * C + (1 << KK); KK += a
                nwords += 1
                if D > 0:
                    cen["positive_anchors"] += 1
                    if C % D == 0:
                        cen["positive_integral"].append((tuple(w), C // D))
                    elif C > D and len(cen["positive_ge1_nonintegral_examples"]) < 6 and D < 40:
                        cen["positive_ge1_nonintegral_examples"].append({"w": w, "x": f"{C}/{D}"})
                else:
                    cen["negative_anchors"] += 1
                    if C % D == 0:
                        cen["negative_integral"].add(C // D)
    posint = cen["positive_integral"]
    R["census"] = {"words": nwords, "j_max": JW, "K_max_rule": "ceil(j log2 3)+6",
                   "positive_anchors": cen["positive_anchors"], "negative_anchors": cen["negative_anchors"],
                   "positive_integral_all_trivial": all(set(w) == {2} and x == 1 for w, x in posint),
                   "positive_integral_count": len(posint),
                   "negative_integral_values": sorted(cen["negative_integral"]),
                   "positive_nonintegral_examples": cen["positive_ge1_nonintegral_examples"]}
    # explicit controls
    ctr = []

    def cycle_row(name, x0, q, kind):
        y = x0; K = 0; w = []
        for j in range(1, 200):
            y, a = syr(y, q); K += a; w.append(a)
            if y == x0:
                break
        assert y == x0, name
        jj = len(w); D = 2 ** K - q ** jj
        C = 0; KK = 0
        for a in w:
            C = q * C + (1 << KK); KK += a
        anchor = Fr(C, D)
        # minimal residues r_{w_j} along 6 periods: stabilise iff positive integer source
        rs = []; y = x0; K2 = 0; C2 = 0
        for j in range(1, 6 * jj + 1):
            C2 = q * C2 + (1 << K2); y, a = syr(y, q); K2 += a
            Mw = 1 << (K2 + 1)
            rs.append(((1 << K2) - C2) * pow(q, -j, Mw) % Mw)
        return {"control": name, "q": q, "kind": kind, "word": w, "j": jj, "K": K, "2^K-q^j": D, "C_w": C,
                "anchor": str(anchor), "anchor_matches": anchor == x0, "theta_winding": (q ** jj / 2 ** K) ** (1 / jj),
                "sustained_pressure": q ** jj > 2 ** K, "sign_positive": x0 > 0, "integral": True,
                "drift_subcritical": q < 4, "r_min_stabilises": len(set(rs[-jj:])) == 1 and rs[-1] == x0,
                "r_min_bits_last": rs[-1].bit_length()}
    ctr.append(cycle_row("3x+1 trivial cycle {1}", 1, 3, "positive integral cycle"))
    ctr.append(cycle_row("3x+1 negative cycle {-1}", -1, 3, "negative integral cycle"))
    ctr.append(cycle_row("3x+1 negative cycle {-5,-7}", -5, 3, "negative integral cycle"))
    ctr.append(cycle_row("3x+1 negative cycle {-17,...}", -17, 3, "negative integral cycle"))
    ctr.append(cycle_row("5x+1 cycle {1,3}", 1, 5, "positive integral cycle (other multiplier)"))
    ctr.append(cycle_row("5x+1 cycle {13,33,83}", 13, 5, "positive integral cycle (other multiplier)"))
    ctr.append(cycle_row("5x+1 cycle {17,43,27}", 17, 5, "positive integral cycle (other multiplier)"))
    # fractional anchor 19/5 (3x+5 cycle {19,31,49}) as rational 3x+1 source
    w = [1, 1, 3]; K, C, _, _ = word_data(w)
    a = Fr(C, 2 ** K - 27); st = [a]; ok = True
    for aa in w:
        t = 3 * st[-1] + 1
        g = v2(t.numerator)
        ok &= (g == aa and t.denominator % 2 == 1)
        st.append(t / 2 ** g)
    ctr.append({"control": "fractional anchor 19/5 (word 113)", "q": 3, "kind": "positive non-integral cycle",
                "word": w, "j": 3, "K": K, "2^K-q^j": 2 ** K - 27, "C_w": C, "anchor": str(a),
                "states": [str(s_) for s_ in st], "anchor_matches": st[-1] == a and ok,
                "theta_winding": (27 / 32) ** (1 / 3), "sustained_pressure": False, "sign_positive": True,
                "integral": False, "drift_subcritical": True, "r_min_stabilises": False})
    # 2^k - 1 family
    fam = []; famok = True
    for k in range(2, 65):
        x = 2 ** k - 1; w, y = gaps_of(x, k - 1)
        K = sum(w)
        tau = next(j for j in range(1, 200) if x < 2 ** (sum(gaps_of(x, j)[0]) + 1))
        famok &= (w == [1] * (k - 1) and tau == k - 1 and y == 2 * 3 ** (k - 1) - 1 and v2(x + 1) == k)
        if k in (5, 10, 20, 40, 64):
            fam.append({"k": k, "tau": tau, "winding_at_tau": f"(3/2)^{k - 1}", "y_tau": "2*3^(k-1)-1",
                        "shadow_gate_equality_x_plus_1_eq_2^k": v2(x + 1) == k})
    R["all_odd_prefix_family_ok"] = famok; R["all_odd_prefix_examples"] = fam
    # 5x+1 orbit of 7 (finite evidence only)
    y = 7; seen = {7}; K = 0; rep = False; NS = 2000 if FAST else 20000; mx = 7
    for j in range(1, NS + 1):
        y, a = syr(y, 5); K += a
        if y in seen:
            rep = True; break
        seen.add(y); mx = max(mx, y)
    R["fivex_orbit_7"] = {"odd_steps": j, "repetition_found": rep, "log2_final": y.bit_length(),
                          "log2_max": mx.bit_length(), "mean_gap": K / j, "log2_5": math.log2(5),
                          "status": "finite evidence only; divergence NOT proved"}
    # quadratic ledger D_m=r^2(y-1)(y-2) on T-map orbits (GA-51..53)
    led = []
    for name, x0, steps in [("-1", Fr(-1), 40), ("-5", Fr(-5), 120), ("-17", Fr(-17), 400), ("19/5", Fr(19, 5), 120),
                            ("27", Fr(27), 70), ("2^10-1", Fr(1023), 40)]:
        y = x0; r = Fr(1); first_gap_fail = None; pos = True; ident = True
        for m in range(steps):
            D0 = r * r * (y - 1) * (y - 2)
            odd = (y.denominator % 2 == 1) and (y.numerator % 2 != 0)
            if odd:
                y2 = (3 * y + 1) / 2; r2 = 2 * r / 3; b = 1
            else:
                y2 = y / 2; r2 = 2 * r; b = 0
            D1 = r2 * r2 * (y2 - 1) * (y2 - 2)
            ident &= (D1 - D0 == r * r * (Fr(5, 3) * b * (y - 1) - 3 * (1 - b) * (y - 2)))
            if y in (1, 2):
                break
            pos &= D0 > 0
            if first_gap_fail is None and D0 < Fr(2, 9) * x0 * x0:
                first_gap_fail = m
            y, r = y2, r2
        led.append({"source": name, "work_identity_exact": ident, "D_m_positive": pos,
                    "first_m_with_D_m_lt_2x2_over_9": first_gap_fail})
    R["quadratic_ledger"] = led
    # good long transients that keep the RO-24 gate B_j(3) open (XC-03 illustration)
    tr = []
    for x0 in (27, 31, 41, 47, 703):
        y = x0; K = 0; fail = None; hit = None
        for j in range(1, 400):
            y, a = syr(y); K += a
            if fail is None and 3 ** (j + 1) * 2 ** K > 10 ** j * x0:
                fail = j
            if hit is None and y == 1:
                hit = j
            if fail is not None and hit is not None:
                break
        tr.append({"x": x0, "first_gate_failure_i": fail, "odd_step_reaching_1": hit})
    R["lamp_transients"] = tr
    # F_q subcritical intervals and aperture vacuity
    fq = {}
    for q in (3, 5, 7):
        mpmath.mp.dps = 30
        f = lambda s: mpmath.mpf(q) ** (s - 1) / (2 ** s - 1) - 1
        if q == 3:
            other = mpmath.mpf(2)
        else:
            other = mpmath.findroot(f, (mpmath.mpf('0.05'), mpmath.mpf('0.95')), solver='bisect')
        smin = mpmath.findroot(lambda s: mpmath.log(q) - mpmath.log(2) * 2 ** s / (2 ** s - 1),
                               (min(other, 1) + mpmath.mpf('1e-6'), max(other, 1) - mpmath.mpf('1e-6')), solver='bisect')
        fq[str(q)] = {"roots": [mpmath.nstr(min(other, 1), 12), mpmath.nstr(max(other, 1), 12)],
                      "argmin": mpmath.nstr(smin, 10), "min_value": mpmath.nstr(f(smin) + 1, 10),
                      "dlogF_at_1": mpmath.nstr(mpmath.log(q) - 2 * mpmath.log(2), 10)}
    R["F_q"] = fq
    av = []
    for s in (1.2, 1.4382, 2.0, 3.0, 6.0):
        ratio = (2 ** s - 1) / 2 ** s
        av.append({"s": s, "F3_s": F_q(3, s), "single_cylinder_ratio": ratio,
                   "min_set_size_j20": (1 / ratio) ** 20, "min_set_size_j60": (1 / ratio) ** 60})
    R["aperture_vacuity"] = av
    R["controls"] = ctr
    return R


# ----------------------------------------------------------------------------------------
# Stage E : audit-response instruments (XC-14 oscillation / singularity; FSM_4 data; XC-13
#           anchor sweep that replaces the withdrawn universal in old XC-12(C))
# ----------------------------------------------------------------------------------------
def float_nu_law(J, pw, A):
    """float law of Z mod 3^n for iid gaps with P(a) = pw(a) where pw(a) = c * rho^a (geometric
    family); periodic-class weights sum the classes a mod P = 2*3^j exactly."""
    rho = pw(2) / pw(1)
    out = [np.ones(1)]; nu = np.ones(1)
    for j in range(J):
        N1 = 3 ** (j + 1); base = 3 * np.arange(3 ** j, dtype=np.int64) + 1; new = np.zeros(N1)
        inv2 = pow(2, -1, N1); m = 1; P = 2 * 3 ** j
        for a in range(1, min(A, P) + 1):
            m = (m * inv2) % N1; w = pw(a) / (1 - rho ** P)
            new += np.bincount((base * m) % N1, weights=w * nu, minlength=N1)
        nu = new; out.append(nu)
    return out


def osc_float(nu, n, m):
    cls = nu.reshape(-1, 3 ** m).sum(axis=0)          # index z = q*3^m + c, so column c = class mod 3^m
    smooth = np.tile(cls * 3.0 ** (m - n), 3 ** (n - m))
    return float(np.abs(nu - smooth).sum())


def _osc_monotone_m1(rows):
    r1 = [r for r in rows if r["m"] == 1]
    return float(r1[-1]["Osc_interval"][0]) > float(r1[0]["Osc_interval"][1])


def stage_E(FN):
    log("stage E (audit response: oscillation, unit Fourier maxima, anchors)")
    R = {}
    mpmath.mp.dps = 30
    Hrad = mpmath.mpf(4) / 3 * mpmath.log(4) - mpmath.log(3)        # entropy (nats) of P(a)=3*4^-a
    R["entropy"] = {"radix_four_nats": mpmath.nstr(Hrad, 15), "geom2_nats": mpmath.nstr(mpmath.log(4), 15),
                    "log3": mpmath.nstr(mpmath.log(3), 15),
                    "theta_star_1_minus_H_over_log3": mpmath.nstr(1 - Hrad / mpmath.log(3), 15),
                    "mean_gap_radix_four": "4/3", "log2_3": mpmath.nstr(mpmath.log(3, 2), 15)}
    # E1: exact Osc_{m,n}(nu_n) for the truncated exact sub-measure; true value within 2*deficit
    rows = []
    for n in [n for n in (6, 9, 12, 13) if n <= J_EXACT]:
        N = NU[n]; D = DEN[n]
        for m in (1, 2, 3, 4):
            Pm = 3 ** m; f = 3 ** (n - m)
            S = [0] * Pm
            for z, v in enumerate(N):
                S[z % Pm] += v
            tot = 0
            for z, v in enumerate(N):
                d = f * v - S[z % Pm]
                tot += d if d >= 0 else -d
            osc = Fr(tot, f * D); dl = 2 * DEF[n]
            lo = mpmath.mpf(osc.numerator) / osc.denominator - mpmath.mpf(dl.numerator) / dl.denominator
            hi = min(mpmath.mpf(2), mpmath.mpf(osc.numerator) / osc.denominator + mpmath.mpf(dl.numerator) / dl.denominator)
            rows.append({"n": n, "m": m, "Osc_interval": [dlo(lo, 9), dhi(hi, 9)]})
        log(" Osc exact n", n, [r["Osc_interval"] for r in rows if r["n"] == n])
    R["osc_exact_radix_four"] = {"status": "PROVED-FINITE (exact integer nu, deficit charged as 2*delta)", "rows": rows}
    # E2: normalised entropy of nu_n and Geom(2) control (float)
    hrow = []
    for n in (6, 9, 12, 15):
        if n < len(FN):
            nz = FN[n][FN[n] > 0]
            hrow.append({"n": n, "H_nu_over_n_log3": float(-(nz * np.log(nz)).sum() / (n * math.log(3)))})
    R["entropy_ratio_radix_four"] = hrow
    JG = 9 if FAST else 12
    G = float_nu_law(JG, lambda a: 2.0 ** (-a), 62)
    grow = []
    for n in (6, 9, 12):
        if n <= JG:
            nz = G[n][G[n] > 0]
            grow.append({"n": n, "Osc_m1_to_4": [osc_float(G[n], n, m) for m in (1, 2, 3, 4)],
                         "H_nu_over_n_log3": float(-(nz * np.log(nz)).sum() / (n * math.log(3))),
                         "mass": float(G[n].sum())})
    rrow = []
    for n in (6, 9, 12, 15):
        if n < len(FN):
            rrow.append({"n": n, "Osc_m1_to_4": [osc_float(FN[n], n, m) for m in (1, 2, 3, 4)]})
    R["osc_float"] = {"status": "NUMERICAL (float64)", "radix_four": rrow, "geom2_tao_law_control": grow}
    del G
    # E3: max over units of |nuhat_n| for n = 13..15 (float FFT) and its argmax
    fm = []
    for n in range(4, len(FN)):
        P3 = 3 ** n
        F = np.abs(np.fft.fft(FN[n]))
        F[::3] = -1.0                                       # exclude non-units
        k = int(np.argmax(F)); val = float(F[k]); del F
        pw2 = None; t = 1
        for e in range(0, 6 * n):                           # search small exponents only
            if t == k or t == (P3 - k) % P3:
                pw2 = e; break
            t = (2 * t) % P3
        fm.append({"n": n, "max_unit_abs_nuhat": val, "argmax_xi": k, "argmax_is_pm_power_of_2_exponent": pw2})
    R["unit_fourier_max"] = {"status": "NUMERICAL (float64 FFT)", "rows": fm}
    log(" unit max", [(r["n"], round(r["max_unit_abs_nuhat"], 4), r["argmax_is_pm_power_of_2_exponent"]) for r in fm])
    # E4: Monte Carlo of |nuhat_n(2^k)| along the maximising family, larger n (Horner form of Z)
    rng = np.random.default_rng(20261214)
    mc = []
    for n, NS in ((20, 40000), (30, 40000), (50, 40000), (100, 40000)) if not FAST else ((20, 4000),):
        P3 = 3 ** n; inv2 = pow(2, -1, P3); ip = [pow(inv2, b, P3) for b in range(0, 80)]
        gaps = rng.geometric(0.75, size=(NS, n))
        Zs = []
        for s in range(NS):
            Z = 0
            for i in range(n - 1, -1, -1):                # Z = 2^-b1 (1 + 3 * 2^-b2 (1 + 3 * ...)) mod 3^n
                Z = (ip[int(gaps[s, i])] * (1 + 3 * Z)) % P3
            Zs.append(Z)
        step = 1 if n <= 50 else 2
        best = (0.0, None)
        prof = {}
        for k in range(n, 2 * n + 1, step):
            t = pow(2, k, P3)
            ph = np.fromiter((((t * Z) % P3) / P3 for Z in Zs), dtype=float, count=NS)
            v = float(abs(np.exp(2j * np.pi * ph).mean())); prof[k] = v
            if v > best[0]:
                best = (v, k)
        mc.append({"n": n, "samples": NS, "noise_scale": 1 / math.sqrt(NS), "max_k_abs_nuhat_2k": best[0],
                   "argmax_k": best[1], "k_over_n": best[1] / n, "sqrt_n_times_max": best[0] * math.sqrt(n)})
        log(" MC 2^k family n", n, round(best[0], 4), best[1])
    R["mc_power_of_two_family"] = {"status": "NUMERICAL (Monte Carlo, numpy seed 20261214)", "rows": mc}
    # E5: positive rational anchors x_w = C_w/(2^K-3^j), j <= 6, K <= ceil(j log2 3)+6 (census rule):
    #     states over one period, and the GA-51..53 defect gap D_m >= (2/9) x^2 over one period of T-steps
    JA = 5 if FAST else 6
    cnt = {"positive_anchors": 0, "integral": 0, "some_odd_state_lt_3": 0, "some_T_state_lt_3": 0,
           "all_odd_states_ge_3_nonintegral": 0, "defect_gap_fails_within_period": 0,
           "defect_gap_holds_and_all_T_states_ge_3_nonintegral": 0}
    ex = {"defect_gap_failures": [], "odd_state_lt_3": [], "both_hold": []}
    for j in range(1, JA + 1):
        Kmax = math.ceil(j * math.log2(3)) + 6
        for K in range(j, Kmax + 1):
            D = 2 ** K - 3 ** j
            if D <= 0:
                continue
            for comp in itertools.combinations(range(1, K), j - 1):
                w = [bb - aa for aa, bb in zip((0,) + comp, comp + (K,))]
                C = 0; KK = 0
                for a in w:
                    C = 3 * C + (1 << KK); KK += a
                x = Fr(C, D); cnt["positive_anchors"] += 1
                if x.denominator == 1:
                    cnt["integral"] += 1
                y = x; r = Fr(1); minodd = None; minT = x; gapfail = None
                for mstep in range(K):
                    if gapfail is None and r * r * (y - 1) * (y - 2) < Fr(2, 9) * x * x:
                        gapfail = mstep
                    if y.numerator % 2:
                        minodd = y if minodd is None else min(minodd, y)
                        y = (3 * y + 1) / 2; r = r * Fr(2, 3)
                    else:
                        y = y / 2; r = r * 2
                    minT = min(minT, y)
                assert y == x
                if minodd < 3:
                    cnt["some_odd_state_lt_3"] += 1
                    if len(ex["odd_state_lt_3"]) < 4 and x.denominator > 1:
                        ex["odd_state_lt_3"].append({"w": w, "x": str(x), "min_odd_state": str(minodd)})
                elif x.denominator > 1:
                    cnt["all_odd_states_ge_3_nonintegral"] += 1
                if minT < 3:
                    cnt["some_T_state_lt_3"] += 1
                if gapfail is not None:
                    cnt["defect_gap_fails_within_period"] += 1
                    if len(ex["defect_gap_failures"]) < 4 and x.denominator > 1:
                        ex["defect_gap_failures"].append({"w": w, "x": str(x), "first_m": gapfail})
                elif minT >= 3 and x.denominator > 1:
                    cnt["defect_gap_holds_and_all_T_states_ge_3_nonintegral"] += 1
                    if len(ex["both_hold"]) < 4:
                        ex["both_hold"].append({"w": w, "x": str(x)})
    # the two audit witnesses, exactly
    wit = {}
    for w in ([1, 3], [3, 1], [3], [1, 1, 3]):
        K = sum(w); C = 0; KK = 0
        for a in w:
            C = 3 * C + (1 << KK); KK += a
        x = Fr(C, 2 ** K - 3 ** len(w)); y = x; r = Fr(1); first = None; Dfirst = None
        for mstep in range(K):
            Dm = r * r * (y - 1) * (y - 2)
            if first is None and Dm < Fr(2, 9) * x * x:
                first, Dfirst = mstep, Dm
            if y.numerator % 2:
                y = (3 * y + 1) / 2; r = r * Fr(2, 3)
            else:
                y = y / 2; r = r * 2
        wit["".join(map(str, w))] = {"x": str(x), "defect_gap_first_failure_m": first,
                                     "D_at_failure": None if Dfirst is None else float(Dfirst),
                                     "two_ninths_x2": float(Fr(2, 9) * x * x)}
    R["anchor_sweep"] = {"status": "PROVED-FINITE (exact rationals)", "j_max": JA,
                         "K_max_rule": "ceil(j log2 3)+6", "counts": cnt, "examples": ex, "witnesses": wit}
    log(" anchors", cnt)
    return R


def main():
    OUT["A"] = stage_A()
    OUT["C1"] = stage_C1()
    OUT["C2"], FN = stage_C2()
    OUT["C5"] = stage_C5()
    OUT["B"] = stage_B(FN)
    OUT["C3"] = stage_C3()
    OUT["D"] = stage_D()
    OUT["E"] = stage_E(FN)
    OUT["_meta"]["seconds"] = round(time.time() - T0, 1)
    # verdicts the receipt checks
    A = OUT["A"]
    OUT["verdicts"] = {
        "XC01_finite": sum(A["violations"].values()) == 0 and A["word_violations"] == 0,
        "XC02_M3_M5_no_failures": A["nonminimal_gate_failures"]["3"] == 0 and A["nonminimal_gate_failures"]["5"] == 0,
        "XC02_M7_no_failures": A["nonminimal_gate_failures"]["7"] == 0,
        "XC02_M9_has_failures": A["nonminimal_gate_failures"]["9"] > 0,
        "XC09_lemma": OUT["C5"]["failures"] == 0,
        "C1_intervals_nested_in_trivial": all(r["nested_in_trivial"] for r in OUT["C1"]["rows"]),
        "XC04_Pi_implies_repetition": "Pi_without_repetition" not in OUT["B"],
        "census_positive_integral_trivial_only": OUT["D"]["census"]["positive_integral_all_trivial"],
        "all_odd_prefix_family": OUT["D"]["all_odd_prefix_family_ok"],
        "XC14_osc_increasing_in_n_m1": _osc_monotone_m1(OUT["E"]["osc_exact_radix_four"]["rows"]),
        "XC13_witness_5_7_fails_defect_gap": OUT["E"]["anchor_sweep"]["witnesses"]["13"]["defect_gap_first_failure_m"] == 1,
        "XC13_witness_19_5_holds_defect_gap_one_period": OUT["E"]["anchor_sweep"]["witnesses"]["113"]["defect_gap_first_failure_m"] is None,
    }
    path = os.path.join(HERE, "xc_probe_out.json")
    with open(path, "w") as fh:
        json.dump(OUT, fh, indent=1, sort_keys=True, default=str)
    log("wrote", path)
    if not all(OUT["verdicts"].values()):
        print("VERDICT FAILURE", OUT["verdicts"]); sys.exit(2)


if __name__ == "__main__":
    main()
