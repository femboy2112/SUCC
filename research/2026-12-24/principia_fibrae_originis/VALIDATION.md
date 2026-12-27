# FO validation

Source parent local 0ac83be9, remote 2f248819ad02e533922803c68c246ba426a3837d,
common tree d99da200b99a7336b7875eec281bdab0af247001.

Fresh runs:
- python scripts/verify_provenance.py: exit 0 (SOURCE_PROVENANCE_VERIFIED).
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- python -m unittest discover -s tests -p test_principia_memoriae_originis.py: 5/5.
- python -m unittest discover -s tests -p test_principia_genesis_observatoris.py: 5/5.
- python -m unittest discover -s tests -p test_principia_compensationis_geometricae.py: 5/5.
- python -m unittest discover -s tests -p test_principia_fibrae_originis.py: 6/6
  (initial 5/5, then deterministic-selector test added and rerun).
- timeout 120s python -m unittest discover -s tests -p 'test_*.py': exit 124,
  timed out. NOT certified passing. No CI or Lean-kernel claim.

Full compact/replay runs agree on SHA256 of the canonical raw JSON
(without final newline):
e49c55c6f5e9a797ff6942cec73b4dc7cc89d496acf368a67d19ce41284903fb.
Full raw payload 84,518,010 bytes. The selected compressed receipt
(117,123 bytes) SHA256:
62e273d97ec074b2fd5376b0e3c75cb1bf65bd2d2a447cc31fcf0d48573888e8.
The final selector helper is not called by the replay and does not
change its serialized data. The committed receipt retains all 1,043
literal row event marks in the largest bank, all labelled packet switches,
raw P,K,Z anchors at first endpoint at every age, reference packet labels,
and full per-age raw row/packet/Gram digests. All full phase intervals
are reproducible using --full; avoiding duplication of large raw fractions
is a storage choice, not a mathematical quotient of the retained state.

1,073 endpoint labels across five finite banks, with 2,955 age-endpoint
samples; no inference from repeated endpoints as independent data.
The row count is the largest literal event list, not a sum of overlapping
source prefixes. The tables report exact interval calculations displayed
at rounded decimal precision, not fitted asymptotic rates.

| B | t0 | M | #switch edges | #exception endpoints | max Gram upper (rounded) | frozen energy (rounded) |
|---:|---:|---:|---:|---:|---:|---:|
|67|2|3|55|66|0.999818|0.00481774|
|131|4|3|104|124|0.454770|0.00356174|
|257|6|4|192|254|0.071442|0.00343564|
|521|5|2|384|384|0.485234|0.00046412|
|97|5|3|78|94|1.000000|0.03219977|

The last bank is the exact resonant control: h=k=mark_h=1,Q=0,
parity test disabled; actual phases exactly equal G_n at every age
within their common-cut intervals. All three actual mean moduli are
about 0.179443, not three independent measurements. Its age-Gram
phase is 0 identically, with certified |Gram| near 1. The other banks
are explicit finite diagnostic ages, including a short-age control;
they need not fall into a favorable asymptotic error regime.
In particular the prime-switch exceptional fractions are large in
these small windows; the finite packet-freeze RHS may be vacuous.
FO-8/10 use a proved asymptotic sparse-prime count and uniform
derivative estimates, not numerical fitting of the switch fractions.
No monotonic behavior or asymptotic normality is inferred.

Independent finite checks: literal row scan for unique protected
primary contributions at each holdout (N=19,67,149,311), p-integrality
of the actual prefix complement, corrected primary residue mutation
rejected; per switch signed entrance/exit equals raw packet difference
and opposite compensation in complement; same absolute endpoint
identity with exact common tail cutoff; all age/endpoint values
reconstruct from literal zero-origin input. Age-dependent compensating
weight invalidates the generalization to unrelated weights per age.
Rational zero-origin mutant remains absolutely locked.
Deterministic selector tests exact equality at threshold, mutated
upper bound selecting later age, and empty-pass fallback.

Directed phase bounds use GO's certified rational circle/Taylor
instrument; the asymptotic constructive selector can increase
circle/Taylor precision with B. Exact rational finite witnesses
and the analytic proof have distinct authority; no external
independent peer-review or CI claim.
