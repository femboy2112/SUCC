#!/usr/bin/env python3
"""Build RECEIPT.json for the XC track from the saved outputs of xc_probe.py (Python, exact/interval)
and xc_independent.mjs (Node, independent algorithms), plus runlog.tsv written by run_all.sh.
Performs the cross-instrument checks.  Exit code 0 iff every check passes.
Nothing in RECEIPT.json is typed by hand except the claim/status register, which only points at
evidence keys produced by the two instruments."""
import json, hashlib, os, sys, platform, time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda n: os.path.join(HERE, n)


def sha(name):
    with open(P(name), 'rb') as fh:
        return hashlib.sha256(fh.read()).hexdigest()


py = json.load(open(P('xc_probe_out.json')))
js = json.load(open(P('xc_independent_out.json')))
runs = []
if os.path.exists(P('runlog.tsv')):
    for line in open(P('runlog.tsv')):
        f = line.rstrip('\n').split('\t')
        if len(f) == 4:
            runs.append({"stage": f[0], "command": f[1], "exit_code": int(f[2]), "seconds": int(f[3]), "cwd": HERE})

checks = {}
# 1. both instruments' own verdicts
checks["python_verdicts_all_true"] = all(py["verdicts"].values())
checks["node_verdict_ok"] = bool(js["verdict_ok"])
# 2. A_j: Node seed-side sum vs Python rigorous interval for 3^j A_j
ss = js["seed_side"]; tail = ss["seed_tail_bound"]; rowsA = []
okA = True
for r in py["C1"]["rows"]:
    j = r["j"]; lo, hi = (float(v) for v in r["three_j_A_j_interval"])
    a_seed = ss["rows"][j - 1]["A_seed"] * 3 ** j
    a_up = a_seed + tail * 3 ** j
    ok = (a_seed <= hi * (1 + 1e-12)) and (a_up >= lo * (1 - 1e-12))
    okA &= ok
    # audit 1: the comparison only discriminates when the Node bracket is narrower than the Python interval
    disc = (a_up - a_seed) <= (hi - lo)
    rowsA.append({"j": j, "python_3jAj": [lo, hi], "node_seed_3jAj_range": [a_seed, a_up], "consistent": ok,
                  "discriminating": disc})
checks["Aj_seed_sum_vs_word_interval"] = okA
DISCRIMINATING_AJ = [r["j"] for r in rowsA if r["discriminating"]]
# 3. E_pi: Node append-recursion word enumeration vs Python rigorous interval
okE = True; rowsE = []
for r in js["word_side"]["rows"]:
    j = r["j"]; lo, hi = (float(v) for v in py["C1"]["rows"][j - 1]["E_pi_interval"])
    b0, b1 = r["E_bracket"]
    ok = (b0 <= hi + 1e-9) and (b1 >= lo - 1e-9)
    okE &= ok
    rowsE.append({"j": j, "python_interval": [lo, hi], "node_word_bracket": [b0, b1], "consistent": ok,
                  "node_inside_python": lo - 1e-9 <= b0 and b1 <= hi + 1e-9})
checks["E_pi_word_enum_vs_interval"] = okE


# 4. backward-tree pressure vs exact forward nu (third, minimal implementation here)
def exact_nu_frac(J, AMAX=40):
    N = {0: Fr(1)}; out = [N]
    for j in range(J):
        mod = 3 ** (j + 1); new = {}; inv2 = pow(2, -1, mod); m = 1
        for a in range(1, AMAX + 1):
            m = m * inv2 % mod; w = Fr(3, 4 ** a)
            for z, v in N.items():
                k = (3 * z + 1) * m % mod; new[k] = new.get(k, 0) + w * v
        N = new; out.append(N)
    return out


NUF = exact_nu_frac(6)
okB = True; rowsB = []
for r in js["backward"]["rows"]:
    j, y = r["j"], r["y"]
    nu = NUF[j]; defi = 1 - sum(nu.values())
    lo = 3 ** j * nu.get(y % 3 ** j, Fr(0)); hi = lo + 3 ** j * defi
    a, b = r["P_trunc"], r["P_trunc"] + r["tail_bound"]
    ok = (a <= float(hi) * (1 + 1e-12) + 1e-15) and (b >= float(lo) * (1 - 1e-12) - 1e-15)
    okB &= ok
    rowsB.append({"j": j, "y": y, "forward_exact": [float(lo), float(hi)], "backward_tree": [a, b], "consistent": ok})
checks["pressure_backward_tree_vs_forward_nu"] = okB
# 5. controls: cycles found by blind search agree with the Python control rows
neg = sorted(c["length"] for c in js["controls"]["cycles_3x1_negative_seeds"])
negmins = sorted(int(c["min"]) for c in js["controls"]["cycles_3x1_negative_seeds"])
five = sorted(int(c["min"]) for c in js["controls"]["cycles_5x1_positive_seeds"])
checks["negative_3x1_cycles_found_by_search"] = negmins == [-91, -7, -1] and neg == [1, 2, 7]
checks["positive_5x1_cycles_found_by_search"] = five == [1, 13, 17]
pyctl = {c["control"]: c for c in py["D"]["controls"]}
checks["python_controls_anchor_identity"] = all(c["anchor_matches"] for c in py["D"]["controls"])
# 6. census agreement
pc, jc = py["D"]["census"], js["controls"]["census"]
checks["census_agreement"] = (pc["words"] == jc["words"] and pc["positive_anchors"] == jc["positive_anchors"]
                              and pc["negative_anchors"] == jc["negative_anchors"]
                              and pc["negative_integral_values"] == jc["negative_integral_values"]
                              and jc["positive_integral_values"] == ["1"])
# 7. 5x+1 orbit of 7
checks["fivex_orbit_7_agreement"] = (py["D"]["fivex_orbit_7"]["log2_final"] == js["controls"]["fivex_orbit_7"]["bits_final"]
                                     and not py["D"]["fivex_orbit_7"]["repetition_found"]
                                     and not js["controls"]["fivex_orbit_7"]["repetition_found"])
# 8. seed-side identity U3 - V3 = A (per seed, Node) and gate failures
checks["node_gate_identity_M3_M5_M7"] = all(ss["nonminimal_gate_failures"][k] == 0 for k in ("3", "5", "7"))
checks["node_gate_failures_M9_exist"] = ss["nonminimal_gate_failures"]["9"] > 0
# 9. audit response: oscillation (Python exact interval vs Node prepend-recursion direct value and
#    the typical-set lower bound of the XC-14 proof)
pyo = {(r["n"], r["m"]): [float(v) for v in r["Osc_interval"]] for r in py["E"]["osc_exact_radix_four"]["rows"]}
okO = True; rowsO = []
for r in js["oscillation"]["rows"]:
    key = (r["n"], r["m"])
    if key not in pyo:
        continue
    lo, hi = pyo[key]
    ok = (lo - 1e-9 <= r["Osc_direct"] <= hi + 1e-9) and (r["typical_set_lower_bound"] <= hi + 1e-9)
    okO &= ok
    rowsO.append({"n": key[0], "m": key[1], "python_exact": [lo, hi], "node_direct": r["Osc_direct"],
                  "node_typical_set_lower_bound": r["typical_set_lower_bound"], "consistent": ok})
checks["osc_python_exact_vs_node_prepend"] = okO and len(rowsO) >= 8
# 10. audit response: anchor sweep counts agree (Fractions vs fixed-denominator BigInt)
pa, ja = py["E"]["anchor_sweep"]["counts"], js["anchors"]["counts"]
checks["anchor_sweep_agreement"] = all(pa[k] == ja[k] for k in ja) and py["E"]["anchor_sweep"]["j_max"] == js["anchors"]["j_max"]
checks["runs_exit_zero"] = all(r["exit_code"] == 0 for r in runs if r["stage"] != "xc_receipt") and len(runs) >= 2

claims = [
    {"id": "XC-01", "status": "PROVED", "evidence": ["A.violations", "A.word_violations", "node seed_side.xc01_violations"],
     "short": "minimal at depth j <=> x < 2^(K_j+1) <=> A^j(x) < 2*3^j; monotone; tau(x) <= max(1, bitlength-1)"},
    {"id": "XC-02", "status": "PROVED", "evidence": ["A.nonminimal_gate_failures", "node seed_side.nonminimal_gate_failures"],
     "short": "U_j(M) = V_j(M) + A_j exactly for M in {3,5,7}; fails for M=9 (witnesses x=7, x=9 at j=1)"},
    {"id": "XC-03", "status": "PROVED (BOUNDARY)", "evidence": ["node seed_side.rows (U3,V3)"],
     "short": "V_j(3) -> 0 <=> W_bad = 0 <=> Collatz; the alias-free lamp is the full conjecture"},
    {"id": "XC-04", "status": "PROVED (criterion, not progress)", "evidence": ["B.seeds", "B.negative_cycle_controls", "B.aperture_counterexample"],
     "short": "positive x: Omega_s(x)<inf (s>0) <=> sum_j P_{j,s}(A^j x)<inf (s>1) <=> x eventually periodic; cycle-blind; fails for negative sources"},
    {"id": "XC-05", "status": "PROVED", "evidence": ["C1.rows"],
     "short": "(c/4)E_pi[zeta(2,1+u)] <= 3^j A_j <= (c/4)(E_pi[zeta(2,1+u)] + zeta(2) eps_j), eps_j <= (7/9)(3/7)^j"},
    {"id": "XC-06", "status": "PROVED", "evidence": ["A.word_violations", "C1.rows", "C2.calibration_max_abs_diff_vs_exact"],
     "short": "no-wrap: u_w=(y_w-xi_w)/(2 3^j), y_w odd rep of z_w in (0,2 3^j); E_nu[g(V)] <= E_pi[g(u)] <= E_nu[g(V)]+zeta(3)2^-j; P_{j,2}(y)=3^j nu_{j,2}(y)"},
    {"id": "XC-07", "status": "PROVED (criterion)", "evidence": ["C2.rows.weyl_identity_err"],
     "short": "E_nu e(hV) = (-1)^h nuhat_j(h 2^-1); equidistribution <=> nuhat_n(h 2^-1 mod 3^n) -> 0 for fixed h"},
    {"id": "XC-08", "status": "CONDITIONAL on FSM_4", "evidence": [],
     "short": "if sup_units |nuhat_n| -> 0 then 3^j A_j -> 2/(3 pi^2), with Erdos-Turan-Koksma rate"},
    {"id": "XC-09", "status": "PROVED (criterion)", "evidence": ["C5"],
     "short": "uniform odd low bits are invariant under bit consumption; KEY (low-bit uniformity of y_w) => equidistribution"},
    {"id": "XC-10", "status": "PROVED-FINITE (j<=13) / NUMERICAL (j<=15 float, MC j<=80)", "evidence": ["C1.rows", "C2.rows", "C3.rows", "word_side"],
     "short": "rigorous 3^j A_j enclosures j=1..13; all data consistent with E_pi -> 1"},
    {"id": "XC-11", "status": "PROVED (BOUNDARY; elementary Markov-type remark)", "evidence": ["D.aperture_vacuity"],
     "short": "for s>1 and any set S of depth-j cylinders with |S| < (2^s/(2^s-1))^j: sum_S 2^-K W^(s-1) < F(s)^j = E[W_j^(s-1)]"},
    {"id": "XC-12", "status": "PROVED (BOUNDARY)", "evidence": ["D.controls"],
     "short": "(A) a closed word set containing every positive-integer word contains every word (incl. 1^inf, negative cycles); (E) fixing a height bound H turns closed constraints into verification of seeds <= H"},
    {"id": "XC-12(B-D) old form", "status": "WITHDRAWN as a theorem (audit 1, audit 2 K2); content moved to XC-13",
     "short": "meta-claims about unformalised ingredient classes; false universal over positive rational anchors"},
    {"id": "XC-13", "status": "PROVED-FINITE (verified control facts); methodological reading BOUNDARY (not a theorem)",
     "evidence": ["D.controls", "D.census", "D.quadratic_ledger", "D.F_q", "E.anchor_sweep", "node anchors", "node controls"],
     "short": "listed controls: negative cycles (sign), 19/5 (integrality/stabilisation), 5x+1 cycles (drift) satisfy the listed checked properties; Dr-necessity for divergence exclusion CONJECTURAL"},
    {"id": "XC-14", "status": "PROVED (route REFUTED: radix-four analogue of Tao Prop. 1.14 is false)",
     "evidence": ["E.entropy", "E.osc_exact_radix_four", "E.osc_float", "node oscillation"],
     "short": "gap entropy (4/3)log4-log3 < log3 => Osc_{m,n}(nu_n) -> 2 uniformly for m <= theta n, theta < 2-(8/3)log_3 2; the 3-adic law of Z is singular to Haar"},
    {"id": "XC-C1", "status": "CONJECTURE (numerically supported)", "evidence": ["C1.rows", "C2.rows", "C3.rows"],
     "short": "lim 3^j A_j = 2/(3 pi^2) = 0.0675474557..., i.e. E_pi[zeta(2,1+u_w)] -> 1"},
    {"id": "FSM_4", "status": "OPEN (named hypothesis)", "evidence": ["C2.rows.max_abs_nuhat_units"],
     "short": "sup over units xi mod 3^n of |E e(xi Z/3^n)| -> 0 for iid gaps P(a)=3*4^-a (radix-four analogue of Tao 2022 Prop 1.17, NOT of Prop 1.14; no rate claimed; Fourier decay of a singular measure, XC-14)"},
    {"id": "XC-C2", "status": "CONJECTURE (NUMERICAL support only)", "evidence": ["E.unit_fourier_max", "E.mc_power_of_two_family"],
     "short": "sup over units |nuhat_n| decays no faster than about n^(-1/2) (maximiser xi = +-2^k)"},
    {"id": "Collatz", "status": "OPEN", "evidence": [], "short": "unchanged"},
]

files = ["MANUSCRIPT.md", "xc_probe.py", "xc_independent.mjs", "xc_receipt.py", "run_all.sh", "xc_probe_out.json",
         "xc_independent_out.json", "xc_probe.log", "xc_independent.log",
         "explore/check_proof.py", "explore_check_proof.log", "explore/bug_repro.py", "explore_bug_repro.log",
         "explore/nu_explore.py", "explore/mc_explore.py"]
REC = {
    "track": "Collatz minimal-source winding/pressure (XC-)",
    "built_by": "xc_receipt.py", "built_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "environment": {"python": platform.python_version(), "node": js["_meta"]["node"],
                    "numpy": py["_meta"]["numpy"], "mpmath": py["_meta"]["mpmath"], "scipy": py["_meta"]["scipy"]},
    "runs": runs,
    "runs_note": ("runlog.tsv is NOT pinned: run_all.sh appends the xc_receipt row after this file is written "
                  "(audit 1). The rows of the stages that ran before the receipt are embedded above verbatim."),
    "sha256": {f: sha(f) for f in files if os.path.exists(P(f))},
    "cross_checks": checks,
    "cross_check_tables": {"A_j": rowsA, "A_j_discriminating_depths": DISCRIMINATING_AJ,
                           "A_j_note": "rows with discriminating=false are consistent only vacuously (Node float tail bracket wider than the Python interval); audit 1",
                           "E_pi": rowsE, "pressure": rowsB, "oscillation": rowsO},
    "python_verdicts": py["verdicts"],
    "key_results": {
        "C1_rigorous": py["C1"]["rows"], "limit_2_over_3pi2": py["C1"]["limit_2_over_3pi2"],
        "C2_float": [{k: r[k] for k in ("j", "E_lo", "E_hi", "abs_nuhat_inv2", "abs_nuhat_1", "P_y_equiv_3_mod_4")}
                     | ({"max_abs_nuhat_units": r["max_abs_nuhat_units"]} if "max_abs_nuhat_units" in r else {})
                     for r in py["C2"]["rows"]],
        "C3_mc": py["C3"]["rows"], "A_seed_checks": py["A"], "pressure_seeds": [
            {k: s[k] for k in ("x", "Omega_2", "Omega_2_exact", "Pi_holds_at_j")} for s in py["B"]["seeds"]],
        "aperture_counterexample": py["B"]["aperture_counterexample"],
        "negative_cycle_controls": py["B"]["negative_cycle_controls"],
        "controls": py["D"]["controls"], "census": py["D"]["census"], "F_q": py["D"]["F_q"],
        "quadratic_ledger": py["D"]["quadratic_ledger"], "fivex_orbit_7": py["D"]["fivex_orbit_7"],
        "node_lamps": [{k: r[k] for k in ("j", "three_j_A_seed", "U3", "V3")} for r in js["seed_side"]["rows"]],
        "node_cycle_search": js["controls"],
        "lamp_transients": py["D"].get("lamp_transients"),
        "audit_response_E": py["E"], "node_oscillation": js["oscillation"], "node_anchors": js["anchors"],
    },
    "claims": claims,
    "all_checks_pass": all(checks.values()),
}
with open(P("RECEIPT.json"), "w") as fh:
    json.dump(REC, fh, indent=1, sort_keys=False)
print(json.dumps(checks, indent=1))
print("all_checks_pass =", REC["all_checks_pass"])
sys.exit(0 if REC["all_checks_pass"] else 3)
