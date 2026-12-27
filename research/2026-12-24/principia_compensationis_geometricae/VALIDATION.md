# Validation and provenance

- Parent remote PC #1039: 110be18f701a449f8dbc5882fbd18af38e045ab1,
  tree 0606b2c89fa7e39c8a1b0be85269c7aa98252963. Local parent
  3b43d0a3 (same tree). No imported or historical file edited.
- Read-only DS #1040, README blob 141275770417ce5ca9b61fee75e05bb4eb70c0d7
  (split/inert residue simplification and signed real representative),
  DG/ES via PC, and DLG's boundary-aware finite analytic order lift.
- PC/PA/CS source/cut/interval/origin code used without modification.
  PNT-AP, elementary root-of-unity orthogonality, finite cylinder
  counting, elementary reverse martingale bounds and entropy comparison
  are explicit mathematical dependencies. No empirical extrapolation.
- Baseline PC targeted tests 6/6 passed. New tests 5/5 passed,
  including separate holdout B=157,k=2, exact index mutation tests,
  smaller alias controls, and latent-product/null-source checks.
- Source provenance verifier exit 0, 72 items, 17 byte-identical
  archives. Observer foundations and ordinal SUCC report probes
  exit 0.
- Full test discovery timed out at 120 seconds (exit 124); no
  claim of a full-suite or CI pass. Final targeted tests rerun
  after adding the integer-index carry audit.

## Exact probe

For (B,k)=(128,1),(256,2),(193,3), plus a held-out (157,2),
one independent fine stable polygon interval for A supplies
all chronological real screens. Every cut is decoded from
protected modular input, signed Gamma and the geometric
interval. The real direct sum is evaluated only after the
decode, with all four literal signed lanes saved. Every
p-primary mark is checked against the exact reconstructed
rational. All prefix, analytic and integer winding relations
are exact. All original CS possible/certain contact flags
are retained; independent geometric contacts verify them
including the common-source uncertainty.

For every edge explicitly compute entry/exit primes, raw
I,K,net and the literal signed Gamma. Check I+K=net, including
non-switch edges; no absolute values until forming the net
debt. Verify the integer selected residual-index relation
CG-9a with known source Gamma and modular bases at every
edge. The probe's finite local-window test uses declared
length max(1,floor(log_b B)−1); asymptotic support claims
follow from the proof rather than the finite short windows.
The finite switch fractions are large and do not exhibit
the asymptotic bound by themselves.

Verify terminal and common-all-cut denominator and exact
single/pair frequency distinctness, conservative no-alias
moment orders and unique raw entry index under geometry.
The common-grid tests preserve the SAME historical shift
through every cut. Exact small moment roots-of-unity counts
are implemented by independent integer polynomial convolution;
the small alias mutation is detected, yet the coherent grid
index attains the maximal character sum. The cylinder-grid
count is checked by enumerating a small shifted grid, with
two offsets. These calibrate the combinatorial instruments;
CG-7/8/11 are proved inequalities, not finite normality
measurements. The complete finite grids at the authentic
large conductors are exponentially huge; they are not
enumerated and they are not treated as distributions of the
actual selected observer.

## Factorized receipt and complete replay

The compact gzipped receipt is losslessly reconstructible:
- one shared rational geometry bracket and deeper audit;
- literal four-lane source, exact cut sequence, packet lists,
  residual denominators and selected integer indices;
- raw signed S_J from stored prime lists, B_J from modular
  CRT base + index/E and separately the literal source,
  C_J=B_J−S_J, correction and all windings reconstructed
  from these raw rationals, not truncated;
- all switch events, signed net/Gamma and complete contact
  flags; exact raw impulses and integer-index carries
  reconstructed by CG-1/9a from retained fields, all raw
  anchors and full row/reference/edge digests;
- exact rank products, local windows, all harmonic grid
  certificates, common gcd and shared geometry selector.

Every full expanded record can be regenerated deterministically
from the retained literal fields/maps. Hashes of the complete
expanded rows, reference, edges and whole receipt are verified
by a separate --full replay. No hidden carry is set to zero.
Compact JSON and compressed SHA256 are in RESULTS.json; the
full digest excludes the final newline printed by the script.

Reproduce from root:

```sh
p=research/2026-12-24/principia_compensationis_geometricae
python "$p/probe.py" >/tmp/cg.json
gzip -dc "$p/receipt.json.gz" | cmp /tmp/cg.json -
python "$p/probe.py" --full >/tmp/cg-expanded.json
python -m unittest discover -s tests -p 'test_principia_compensationis_geometricae.py' -v
python -m unittest discover -s tests -p 'test_principia_capacitatis_complementariae.py' -v
```

No formal Lean proof, no full CI certification, no π normality
or physical EHHS identification claimed.
