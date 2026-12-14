#!/usr/bin/env python3
"""Merge the method-A/C probe receipt (Python) and the method-B receipt (Node.js) into RECEIPT.json.

* re-hashes every script, receipt and saved stdout on disk and compares the script hashes with the
  hashes the scripts recorded about themselves;
* cross-checks method A (Pruefer/DOP853 in s, closed-form tortoise) against method B (linear RK4 in
  z=log(y-h), Simpson tortoise, dwell-identity delay and finite-difference delay) on the shared
  native grid, including the zero-energy intercept s_*;
* records, for each XP claim, the names of the probe checks that support it and whether they passed.
Status of all floating comparisons: NUMERICAL.
"""
import hashlib
import json
import math
import pathlib
import re
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent


def sha(p):
    return hashlib.sha256((HERE / p).read_bytes()).hexdigest()


# Revision 2 (audit-1 receipt finding): raw hashes of files that contain wall-clock timings can never be
# matched by an independent rerun.  The canonical hash drops the timing fields ('seconds',
# 'generated_unix_time', 'platform') from JSON and the '(x.xs)' / 'seconds=...' fragments from stdout,
# so that a rerun with identical numerics reproduces it.  Raw hashes are kept for this run only.
TIMING_KEYS = {'seconds', 'generated_unix_time', 'platform'}


def _strip(o):
    if isinstance(o, dict):
        return {k: _strip(v) for k, v in o.items() if k not in TIMING_KEYS}
    if isinstance(o, list):
        return [_strip(v) for v in o]
    return o


def canon_sha(p):
    raw = (HERE / p).read_bytes()
    if p.endswith('.json'):
        txt = json.dumps(_strip(json.loads(raw)), sort_keys=True, separators=(',', ':'))
    elif p.endswith('.txt'):
        txt = raw.decode()
        txt = re.sub(r'\(\d+(?:\.\d+)?s\)', '(<t>s)', txt)
        txt = re.sub(r'"seconds":\s*[0-9.eE+-]+', '"seconds":<t>', txt)
        txt = re.sub(r'seconds=[0-9.]+', 'seconds=<t>', txt)
    else:
        return hashlib.sha256(raw).hexdigest()
    return hashlib.sha256(txt.encode()).hexdigest()


py = json.loads((HERE / 'receipt_python.json').read_text())
nd = json.loads((HERE / 'receipt_node.json').read_text())
files = ['xp_flywheel_probe.py', 'xp_return_independent.mjs', 'xp_merge_receipts.py',
         'receipt_python.json', 'receipt_node.json', 'probe_stdout.txt', 'node_stdout.txt']
hashes = {f: sha(f) for f in files if (HERE / f).exists()}
canon_hashes = {f: canon_sha(f) for f in files if (HERE / f).exists()}
prov = {
    'python_script_hash_matches_self_record': hashes['xp_flywheel_probe.py'] == py['sha256'],
    'node_script_hash_matches_self_record': hashes['xp_return_independent.mjs'] == nd['sha256'],
}

# ---- cross-check A vs B
A = {(b['d'], float(b['mu']), b['l']): b for b in py['results']['native_A']}
rows = []
worst = {'delta': 0.0, 'tau_dwell': 0.0, 'tau_fd': 0.0, 'sstar': 0.0}
for b in nd['native']:
    key = (b['d'], float(b['mu']), b['l'])
    a = A[key]
    ds = b['sstar'] - a['sstar']
    worst['sstar'] = max(worst['sstar'], abs(ds))
    ka = {float(r['k']): r for r in a['rows']}
    for r in b['rows']:
        ra = ka[float(r['k'])]
        dd = r['delta'] - ra['delta']
        dt = r['tau_dwell'] - ra['tau']
        df = r['tau_fd'] - ra['tau']
        worst['delta'] = max(worst['delta'], abs(dd))
        worst['tau_dwell'] = max(worst['tau_dwell'], abs(dt))
        worst['tau_fd'] = max(worst['tau_fd'], abs(df) / max(1.0, abs(ra['tau'])))
        rows.append({'d': key[0], 'mu': key[1], 'l': key[2], 'k': r['k'], 'delta_A': ra['delta'], 'delta_B': r['delta'],
                     'tau_A': ra['tau'], 'tau_B_dwell': r['tau_dwell'], 'tau_B_fd': r['tau_fd'],
                     'd_delta': dd, 'd_tau_dwell': dt, 'd_tau_fd': df})
cal_B = nd['calibration_exponential_wall']
cal_A = py['results']['calibration_A']
xcheck = {
    'n_points': len(rows),
    'max_abs_delta_A_minus_B': worst['delta'],
    'max_abs_tau_A_minus_B_dwell': worst['tau_dwell'],
    'max_rel_tau_A_minus_B_finite_difference': worst['tau_fd'],
    'max_abs_sstar_A_minus_B': worst['sstar'],
    'calibration_A_max_tau_err': max(abs(c['tau_err']) for c in cal_A),
    'calibration_B_max_tau_err': max(abs(c['tau_err']) for c in cal_B),
    'calibration_A_winding': [c['winding'] for c in cal_A],
    'calibration_B_winding': [c['winding_2pi'] for c in cal_B],
}
xcheck['pass'] = (worst['delta'] < 1e-6 and worst['tau_dwell'] < 1e-6 and worst['tau_fd'] < 1e-4 and worst['sstar'] < 1e-8
                  and all(abs(w - 1) < 1e-8 for w in xcheck['calibration_A_winding'] + xcheck['calibration_B_winding']))

# ---- claim -> supporting checks
checks = {c['name']: c['pass'] for c in py['checks']}


def sup(prefixes):
    names = [n for n in checks if any(n.startswith(p) for p in prefixes)]
    return {'checks': names, 'all_pass': bool(names) and all(checks[n] for n in names)}


claims = {
    'XP-01 radial reduction, V_l, monotonicity, asymptotics': sup(['S1a', 'S1b', 'S1c', 'S1d', 'S1e']),
    'XP-02 unimodular reflection, flux': sup(['S6 flux']),
    'XP-03a low-frequency law': sup(['S3 low-frequency']),
    'XP-03b threshold reciprocity (massless control)': sup(['S6 XP-03b']),
    'XP-04 packet return-delay and dispersion law': sup(['S7']),
    'XP-05a turning-point bounds and band average': sup(['S4 XP-05a', 'S4 band', 'S4 asymptotic band']),
    'XP-05b pointwise lower bound': sup(['S4 XP-05b', 'S4 proof ingredients']),
    'XP-C1 conjecture tau - 2log(2k/lam) -> 0': sup(['S5']),
    'XP-06 reservoir m-function delay formula': sup(['S1g']),
    'XP-07 all-pass invariance (echo control)': sup(['S9-C1']),
    'XP-08 FDR floor and oscillator flywheel': sup(['S8']),
    'XP-09 excess thermal floor (single-mode control)': sup(['S9-C6']),
    'XP-10 DC SNR invariance and averaging floor': sup(['S9-C2', 'S9-C3']),
    'XP-08(iii) asymptotic sharpness with explicit M^(-2/3) rate': sup(['S13']),
    'XP-12 lossy two-port at reference temperature: excess export, SNR monotonicity': sup(['S12']),
    'XP-13 incident-return interference (audit-2 countermodel), SNR invariance, spatial mean': sup(['S11']),
    'XP-11 controls: beat, rectification, whitening': sup(['S9-C4', 'S9-C5', 'S9-C7']),
    'XP-14 spectral separation survives (LTI low-pass), all-pass cannot separate': sup(['S14']),
    'F2 preserved failed attempt reproduced (start-point artifact)': sup(['S10']),
    'method calibration and A/B/C agreement': {'checks': ['S2', 'cross-check A vs B'],
                                               'all_pass': checks.get('S2 method A exp-wall: delta = exact + 2pi (branch delta(0+)=pi), |tau err| small', False) and xcheck['pass']},
}
# ---- derived (heuristic, not a check): shelf correction to the conjectured law XP-C1.
# Heuristic WKB estimate: tau - 2log(2k/lam) ~ c_inf*log(k/lam)/k^2 for large k (shelf of height c_inf
# crossed over a tortoise length ~ log(k/lam)). Recorded ratio = resid*k^2/(c_inf*log(k/lam)).
shelf = []
for x in py['results']['high_frequency']:
    if x['d'] == 2 and x['k'] < 320:
        continue
    g = A[(x['d'], float(x['mu']), x['l'])]
    shelf.append({'d': x['d'], 'mu': x['mu'], 'l': x['l'], 'k': x['k'], 'resid_log': x['resid_log'], 'cinf': g['cinf'], 'lam': g['lam'],
                  'resid*k^2/(cinf*log(k/lam))': x['resid_log'] * x['k']**2 / (g['cinf'] * math.log(x['k'] / g['lam']))})

# ---- revision 2: interference (XP-13) method A (Gauss-Legendre) vs method B (Simpson, Node)
iA, iB = py['results']['interference'], nd['interference']
interf_x = {'Var_with_R_A': iA['Var_with_R'], 'Var_with_R_B': iB['Var_with_R'],
            'Var_with_minus_R_A': iA['Var_with_minus_R'], 'Var_with_minus_R_B': iB['Var_with_minus_R'],
            'Var_mirror_A': iA['Var_mirror_closed_form'], 'Var_mirror_B': iB['Var_mirror_closed_form'],
            'abs_diff_Var_with_R': abs(iA['Var_with_R'] - iB['Var_with_R'])}
interf_x['pass'] = interf_x['abs_diff_Var_with_R'] < 1e-6 and abs(iA['Var_mirror_closed_form'] - iB['Var_mirror_closed_form']) < 1e-8
claims['XP-13 incident-return interference (audit-2 countermodel), SNR invariance, spatial mean']['all_pass'] &= interf_x['pass']

out = {
    'track': 'EHHS / PONTIS gravitational flywheel (XP)',
    'generated_by': 'xp_merge_receipts.py',
    'generated_unix_time': time.time(),
    'file_sha256': hashes,
    'file_sha256_canonical_timing_stripped': canon_hashes,
    'canonical_hash_note': 'raw hashes of time-stamped files change on every rerun; the canonical hashes drop timing fields and are the reproducible pins',
    'provenance': prov,
    'python_probe': {'n_checks': py['n_checks'], 'n_pass': py['n_pass'], 'seconds': py['seconds'],
                     'versions': {k: py[k] for k in ['python', 'numpy', 'scipy', 'mpmath', 'sympy']},
                     'failed': [c['name'] for c in py['checks'] if not c['pass']]},
    'node_check': {'node': nd['node'], 'seconds': nd['seconds'], 'method': nd['method']},
    'cross_check_A_vs_B': xcheck,
    'cross_check_rows': rows,
    'claims_numerical_support': claims,
    'derived_heuristic_shelf_correction_XP_C1': shelf,
    'interference_cross_check_A_vs_B': interf_x,
    'status_note': 'Floating-point results are NUMERICAL (no interval bounds). PROVED/CONDITIONAL statuses are given by the proofs in MANUSCRIPT.md; checks here only test consistency.',
}
out['overall_pass'] = (py['n_pass'] == py['n_checks'] and xcheck['pass'] and interf_x['pass'] and all(prov.values())
                       and all(v['all_pass'] for v in claims.values()))
(HERE / 'RECEIPT.json').write_text(json.dumps(out, indent=1))
print(json.dumps({'overall_pass': out['overall_pass'], 'provenance': prov, 'interference_A_vs_B': interf_x,
                  'canonical_sha256': canon_hashes, 'shelf_ratios': [{k: v for k, v in r.items() if k in ('d', 'mu', 'l', 'k')} | {'ratio': round(r['resid*k^2/(cinf*log(k/lam))'], 4)} for r in shelf],
                  'cross_check': {k: v for k, v in xcheck.items() if not isinstance(v, list)},
                  'python_checks': f"{py['n_pass']}/{py['n_checks']}"}, indent=1))
sys.exit(0 if out['overall_pass'] else 1)
