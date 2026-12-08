"""Rational check of the finite selected-source predictor certificate.

This consumes SOURCE_RECEIPT.json; source generation/counting are separately
verified. No floating log, square root, or probabilistic inference is used.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import ceil, factorial
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
raw = (HERE/'SOURCE_RECEIPT.json').read_bytes()
source = json.loads(raw)
assert source['source_code_sha256'] == sha256((HERE/'source_probe.py').read_bytes()).hexdigest()
rows = source['fresh_source']['rows']
collision_rows = [r for r in rows if 'ordered_pairs' in r]
for r in collision_rows:
    N, C, L = r['N'], r['ordered_pairs'], r['L']
    assert N <= C <= N*N
    assert F(r['energy']) == F(16**L*C, N*N)
    assert F(r['diagonal_energy']) == F(16**L, N)

r = next(r for r in collision_rows
         if (r['B'], r['d'], r['p'], r['a'], r['L']) == (16384, 1, 1, 0, 4))
assert r['ordered_pairs'] == 24536
N, E = r['N'], F(r['energy'])
assert N == 16384 and E == F(3067, 512)
tv_upper = F(805737, 1000000)
endpoint = F(3, N)
threshold = 8*(tv_upper-endpoint)**2
target = E*15*2
exp_lower = sum((threshold**j/factorial(j) for j in range(65)), F(0))
assert exp_lower >= target
# exp(threshold) >= its positive Taylor partial sum >= E*15*2, so
# log(E*15*2) <= threshold and CD-02's square root is <= tv_upper.
error_fraction = F(15, 16)-tv_upper
error_count = ceil(N*error_fraction)
assert error_count == 2159

# A two-state deterministic time-homogeneous forecast uses at most two
# distinct output symbols. This simpler support bound dominates the
# collision-transfer certificate on the particular shell tested here.
digit_row = next(r for r in rows if r['B'] == 16384 and r.get('diagnostic') == 'constant_predictor')
counts = digit_row['counts']
assert sum(counts) == N
top_two = sorted(counts, reverse=True)[:2]
assert top_two == [1073, 1062]
support_error = N-sum(top_two)
assert support_error == 14249 and support_error > error_count

# A deliberately impossible TV bound must not pass the same certificate.
bad_tv = F(1, 2)
bad_threshold = 8*(bad_tv-endpoint)**2
bad_partial = sum((bad_threshold**j/factorial(j) for j in range(65)), F(0))
assert bad_partial < target

# Scope calibration: a periodic nonnormal source passes the weaker pulse target.
norm_numerators = (15, 240, 255)
assert sum(v*17 >= 4095 for v in norm_numerators) == 1
assert 16**3 % 4095 == 1 and (16**16-1) % 4095 == 15

result = {
    'status': 'VERIFIED_FINITE',
    'source_receipt_sha256': sha256(raw).hexdigest(),
    'certificate_code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    'shell': [16384, 32768],
    'source': 'original BBP four signed poles; literal U_0=0',
    'predictor_class': 'at most two complete states; deterministic time-homogeneous forecast/update; no external clock/advice',
    'normalized_collision_energy': str(E),
    'ordered_pairs_including_diagonal': r['ordered_pairs'],
    'TV_upper_exact_rational': str(tv_upper),
    'log_upper_certificate': {
        'method': 'positive exponential Taylor partial sum through degree 64',
        'threshold_exact': str(threshold),
        'exp_threshold_lower_exceeds_target': True,
        'target_exact': str(target),
    },
    'next_digit_error_fraction_lower': str(error_fraction),
    'next_digit_error_count_lower': error_count,
    'stronger_two_symbol_support_error_count_lower': support_error,
    'two_most_frequent_digit_counts': top_two,
    'dominance_verdict': 'The support baseline is stronger on this shell; the collision bound validates composition, not a finite-bound improvement.',
    'false_half_TV_mutation_rejected': True,
    'pulse_target_nonnormal_periodic_control_density': '1/3',
    'all_collision_rows_checked': len(collision_rows),
    'unchanged_pair_counts_after_tighter_guard': sum(r['ordered_pairs']==r['original_guard_pairs'] for r in collision_rows),
    'pi_normality': 'OPEN',
    'scope': 'one specified finite shell; no all-large-shell conclusion',
}
print(json.dumps(result, indent=2, sort_keys=True))
