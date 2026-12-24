# Validation — PRINCIPIA BERNOULLI–EULER

Exact parent draft #998 head 81027d134e95e328308cff72cce801a7dd6b8324,
tree d4912857e2ce96573328a29a8dec13da2880c53b. Durable continued
maintainer-authorized research, new additive draft. No main merge,
release, tag, prior branch changes or live system operation.

## Actual executions

Copied previous hash-verified runnable reconstruction to new scratch
directory without caches. Revalidated 212 previous inherited blob
IDs and seven exact parent commit readback additions: 219 total.
Checked parent draft head unchanged; inspected pinned authentic
Euler/UMBRA source and PT/CO/CL/RL geometry. Unchanged source and
certified endpoint routines imported via previous Euler probe, not
an independent implementation of that source. Local runnable subset,
not entire checkout, hosted CI, or independent referee report.
Python 3.12.16.

Baseline:
- python scripts/verify_provenance.py: exit 0; 72 verified imports
  (17 byte-identical archives, 55 mechanical namespace migrations).
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- python -m unittest discover -s tests -p 'test_*.py':
  473 tests, OK in 128.122 s.

Initial dedicated execution found one ordinary test API error:
math.prod start parameter must be passed by keyword. Fixed the
test call (no source algorithm change) and reran final validation.
- All three prerequisite probes rerun, outputs byte-identical to baseline.
- python -m unittest discover -s tests -p test_principia_bernoulli_euler.py:
  16 tests, OK in 0.105 s.
- python -m unittest discover -s tests -p 'test_*.py':
  489 tests, OK in 120.079 s.
- python research/2026-12-23/principia_bernoulli_euler/probe.py:
  produced full raw JSON, 425929 bytes. A second direct run compared
  byte-identically by cmp. Packed these bytes using gzip.compress
  (compresslevel=9, mtime=0), split exact gzip into 40000-byte
  transport shards (last shorter). Concatenated and decompressed
  bytes equal exact replay. SHA256 manifest includes all shards.
- Rechecked all 219 inherited Git blob IDs unchanged.

Replay from repo root:
    python research/2026-12-23/principia_bernoulli_euler/probe.py > /tmp/bernoulli-raw.json
    cat research/2026-12-23/principia_bernoulli_euler/FULL_RECEIPT.json.gz.part-* | gzip -dc | cmp - /tmp/bernoulli-raw.json

RESULTS.json is a derived summary of the raw JSON with outward
brackets as integer multiples of 10^-12. For each phase/pair copy
m, pure_ceiling, exceeds_pure_ceiling and floor(lower*10^12),
ceil(upper*10^12) for green,folded,transverse,signed_trace,
folded_trace. Preserve pair i,j,pure_coset_size,pure_green,
axis costs outward, source chart metadata, exact control energies
and Euler-factor examples. Scalar upper bounds are ceiled at
same scale. Summary contains raw SHA256, ordered part hashes,
gzip SHA256 and per-chart raw endpoint array hashes (canonical
json.dumps(rows,separators=(',',':'))). Full fractions remain
in the compressed receipt. No decimal interval treated as an
analytic proof of asymptotic behavior.

## Controls and scope

Exact Bernoulli sorted prefix-moment energy versus independent
direct pairwise sums (including repeats, negative/out-of-range
centers); zero/invalid input control; uniform grids; constant,
independent product, reinforcement and coherent residuals;
exact transverse decomposition; signed trace inequality;
interval Lipschitz enlargement; conditional-cost null; Jordan
divisor and multiplicative identities; exact weighted fold
mean versus Euler product ceiling; upward square root.
Native 3 cohorts on two authentic previous mixed-prime
charts and a disjoint-start chart, plus separate heldout native
test; 22 complete paired lag distributions; all raw endpoints,
floor errors, CRT labels and source bank retained. Coset
histogram exact in every lag, direct signed Gram identity
evaluated independently on same approximate centers. All-mode
Green computed through B2 kernel, not sampled harmonics.
Certified positive transverse energy for all m>1 lag pairs;
pure L^-2 ceiling violated by all three full-phase cohorts.
Finite window bounds and native intervals justified by exact
arithmetic and inherited errors; no fitted asymptotic rate,
independent-source claim, cofinal source coverage or actual
transverse decay proof. Unknown infinite source complement
retained via literal generator, real signed UMBRA lift and
tail constraints. No claim that modular floor observation
recovers integer lifts. No physical/network experiment or
normality proof.
