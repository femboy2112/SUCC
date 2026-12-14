#!/usr/bin/env python3
"""
XB v2 mutation checks: the new acceptance tests I3 and I5 of xb_probe.py must FAIL on
deliberately wrong statements (tests with teeth).  Imports functions from xb_probe.py
(its main() is not run).  Writes MUTATION_RECEIPT.json next to this script.

Run (after xb_probe.py, which writes alpha_hex_digits.txt):
  timeout 1800 nice -n 10 python xb_mutation.py > mutation_stdout.txt 2>&1
"""
import hashlib
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xb_probe as X  # noqa: E402

out = {"schema": "XB-mutation-v1", "generated_by": "xb_mutation.py"}
with open(os.path.join(HERE, "xb_mutation.py"), "rb") as f:
    out["script_sha256"] = hashlib.sha256(f.read()).hexdigest()
with open(os.path.join(HERE, "xb_probe.py"), "rb") as f:
    out["probe_sha256"] = hashlib.sha256(f.read()).hexdigest()

# M1: lock bound of XB-05(b2) on the log2 control; true bound vs bound-1 vs below n0 = max(4, 2^(P-1))
s = X.log2_control((1 << 16) + 64)
m1 = {}
for P in range(1, 9):
    k, c = X.lock_depths(s, P)
    n0 = max(4, 1 << (P - 1))
    true_v = sum(1 for n in range(n0, len(k)) if not c[n] and k[n] > max(2 * P - 1, (n - 1).bit_length()))
    minus1_v = sum(1 for n in range(n0, len(k)) if not c[n] and k[n] > max(2 * P - 1, (n - 1).bit_length()) - 1)
    below_v = sum(1 for n in range(1, n0) if not c[n] and k[n] > max(2 * P - 1, (n - 1).bit_length()))
    m1[str(P)] = {"true_bound_violations": true_v, "bound_minus_1_violations": minus1_v,
                  "violations_below_n0": below_v}
    print("M1 P=%d true=%d bound-1=%d below_n0=%d" % (P, true_v, minus1_v, below_v), flush=True)
out["M1_lock_bound_n_lt_2^16"] = m1
ok1 = all(v["true_bound_violations"] == 0 and v["bound_minus_1_violations"] > 0 for v in m1.values())

# M2: non-collapse lemma (b1) with a FALSE strengthening ||z_n|| >= 16^-l_n must be falsified
digits = open(os.path.join(HERE, "alpha_hex_digits.txt")).read().strip()
m2 = {}
ok2 = True
for nm in ("literal", "shallit_y", "W1_zsc05"):
    d = digits if nm == "literal" else X.control_digits(nm, len(digits))
    for B in (1024, 4096):
        tl, th = X.tent0_enclosure(d, B)
        ells = []
        for n in range(B, 2 * B):
            d1 = d[n]
            ell = 0
            if d1 in "0f":
                ell = 1
                while d[n + ell] == d1:
                    ell += 1
            ells.append(ell)
        Lm = max(ells) + 1
        num = sum(min(16 ** Lm, 16 * 16 ** (Lm - ell)) for ell in ells)
        mut = 1 - F(num, B * 16 ** Lm)
        fals = tl > mut
        ok2 &= fals
        m2["%s_%d" % (nm, B)] = {"t16_0_lo": X.disp(tl, 10), "false_bound": X.disp(mut, 10), "falsified": fals}
        print("M2 %s B=%d t_lo=%s false_bound=%s falsified=%s" % (nm, B, X.disp(tl, 10), X.disp(mut, 10), fals),
              flush=True)
out["M2_false_lemma_strengthening"] = m2
out["all_mutants_killed"] = bool(ok1 and ok2)
with open(os.path.join(HERE, "MUTATION_RECEIPT.json"), "w") as f:
    json.dump(out, f, indent=1)
print("ALL_MUTANTS_KILLED" if out["all_mutants_killed"] else "SOME_MUTANT_SURVIVED")
sys.exit(0 if out["all_mutants_killed"] else 1)
