# Validation and provenance

Parent `4cde87c2b5e70af23279ca1a1c7fba2fa9785564` (CH, draft #1169).
Non-main stacked research branch; no merge or release. Local
workspace is a partial relevant-source mirror, not a full Git
checkout. Parent docs/ledger/history/memory/overlap/longitudinal/
tensor blob IDs were checked against immutable connector reads.
Parent CH six-artifact SHA256SUMS and 59-test relevant baseline
passed. No old code path or archived test was modified.

## Reproduce

Python 3.12 environment, from repository root:

~~~sh
python -m unittest discover -s tests -q
PYTHONPATH=. python research/2026-12-28/principia_innovationis_observabilis/probe.py > /tmp/io_replay.json
cmp /tmp/io_replay.json research/2026-12-28/principia_innovationis_observabilis/RECEIPT.json
sha256sum -c research/2026-12-28/principia_innovationis_observabilis/SHA256SUMS
~~~

- Updated relevant suite: 64 tests passed (five new tests).
  Exact nested projection, collapse and balance cases; direct
  earlier-only forecast recomputation and future-outcome mutation;
  prime Ward factorization vs direct pair sum; explicit negative
  signed graph p257/order4 artificial targets; raw/CH/MT seam
  conditional permutation and gain transport; positive full-grid
  seam; sewn completed-word chronology and broken overlap guard;
  nonrefinement and invalid transcript mutation rejection;
  persistent-hot-word lower bound and suffix guard.
- Final deterministic receipt replay byte-identical.
- Fresh scales X=1664,2944,4416; N=596,1017,1539.
  Finite conservative bank and integer prime calibration weights,
  NOT the full asymptotic bank or log weights. Prescribed aperture
  M=16 in each case. Probe depth 2 (M=256) includes level 1,
  off-schedule here; no asymptotic conclusion from these points.
  All original starts are kept at both depths. Actual completed
  words certified by MT's single integer endpoint; full unwrapped
  completion carry, CH seam and projection transcripts retained.
  Sampled exact Gamma diagonal signed lanes and winding hashed.
  Forecasts computed using strictly prior revealed outcomes of
  the declared context depth; offline replay of the authentic
  completed stream, not an assertion of live decimal predictions.
- Exact rational projection powers, prime Ward sums, regret,
  prequential forecasts and individual scores hashed. Rounded
  displays and transcript entropy are descriptive. True-stream
  shift compatibility and suffix inequality checked. Shared
  marked data and dependencies are not independent witnesses.
- Authentic and historical lock direct primary seam counts are
  zero here. Positive full-D-grid control activates one seam at
  253,460,682 on the respective windows, not certified at D_a.
  Historical lock is a changed entry, not the original tape.
  Single-row +Q retains the bank but changes two literal
  force equations; completion certifier rejects it.
- Raw mean quadratic in source cases approximately
  0.01337,0.00817,0.00517; historical lock 0.22661,0.22967,0.21883.
  Source measured prequential gains at both test levels are
  negative (finite learning cost); comparison locks positive.
  Do not fit a decay rate to them. Negative graph control
  q=3/16, signed pair=-19/512, exact.

## Claim boundary

IO-03–05 proof pays the bank correction, stable-transcript
quadratic information gain and causal learning expenditure
on the prescribed ladder. IO-02*/IO-05** equivalent to OT-08;
the selected authentic prefix gain upper bound remains OPEN.
The historically admissible wrong-entry family disproves
inferring it from local conservation and small correction or
regret alone. Clock identity/full lifted bank prediction is a
leakage control, not a claim of algorithmic randomness. All
physical language is interpretation, no physical theorem.

Full-repository provenance verifier, observer-foundations and
ordinal-report probes, complete suite and CI are NOT certified:
the full checkout and required scripts are absent from the
local partial mirror. Parent and new remote blob hashes are
checked separately via official connector. No independent
reasoner or independent dataset claimed.

TLICA: finite arithmetic contact, exact projection/regret probes
and explicit source maps available; actual asymptotic selected
discriminator missing. Finite gains, shared provenance, and
commitment to this proof strategy are not truth probabilities.
