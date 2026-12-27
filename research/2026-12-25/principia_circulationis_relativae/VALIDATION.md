# Validation — 2026-12-25

Research-only stack on PR #1073, PRINCIPIA INNOVATIONIS CAUSALIS.
Source parent: 96f519d98cd846e3894a8919c7e0130c88eeaa87;
parent tree: 86554180903c818c168f7b3ed4026dbbd61a6940.
The local imported parent has the same tree (different commit identity).
No inherited source, frozen provenance, or theorem registry was changed.

## Executed checks

- Parent IC focused suite: 27 tests passed.
- CR focused suite: 25 tests passed.
- Combined focused research regression suite (including CR): 381 tests passed in 66.402 s.
- python scripts/verify_provenance.py: exit 0.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- Full unittest discovery: terminated on configured timeout (exit 124); progress only, **not a full-suite pass**. No failure appeared in the captured partial output.
- Probe reproduced deterministically on a second run, byte-identical receipt and results.
- Gzip receipt: 1,144,950 bytes, 24 parts, SHA-256
  d756c9e5f522a830693da374cf80d4087230adf1b87cd530928d986c904b66aa.
  Uncompressed SHA-256: 29ea2e70f45d8ef92d80edfafe0dd280de6c56f0c15c4bfbe9099d629f9e95fa.
  Manifest SHA-256: 403e559bcf763a095c94d0e9f23d3232b550ab9369f71e2968df4058d9ad30db.
  Results SHA-256: c027d606a924edf9ee3455c7369da6c613c92d6985508fb0906d1579ca8746c2.

## Scope

Exact rational/directed arithmetic: 721 polygon depths, 280 BBP
prefixes, 10 paired intervals, 6 rational area meshes, 192 authenticated
IC/LC clocks, 14 selected joint horizon certificates (all singleton,
all containing actual selected cofactor), 6 AP windows / 58 states
with 3 zero kicks, 13 selected first-exit depths, 51 rational-bank
starting clocks, 50 feedback states across frozen and refined reference
schedules. The focused tests additionally check first exit for every
m=0,...,49 and synthetic endpoint, wrap, carry, rational and sparse
irrational controls. No kappa=1 event occurred among the 14 selected
LC clocks; the boundary case has a synthetic control, not a claimed
observed event. Raw source rows retain the relevant ledgers; redundant
shadow arrays are in the IC source receipt, not duplicated here.

The geometry construction is independent of the BBP computation as an
algorithm, not probabilistically independent of the common completed
constant. The horizon theorem selects a particular rounded lower
polygon reference; the communication bound is a worst-case unknown
seed interval model, not an unconditional lower bound for computing
pi. Cofactor ambiguity is for the comparison carrier, not alternate
authentic source histories. No physical superluminal communication,
normality or unconditional chronological mixing is claimed.
