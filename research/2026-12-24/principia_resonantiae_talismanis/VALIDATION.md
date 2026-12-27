# RT validation
Parent #1050 local 01cb5c8bfc78b386c3fd7a3d61d7bba692eaefa1,
remote 751d9c7f4edb4da75146e6ac6d6ffba8e7393c44,
identical parent tree c1e0f0822666440ea3a001c756110a458f5e5b63.

Fresh tests:
- python scripts/verify_provenance.py: exit 0.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- Original Talisman history_probe.js: exit 0; independent_three.py: exit 0,
  4096 exact reduced common-conductor checks, 455 three-loss clocks.
- Principia test suites: FIBRAE 6/6, MEMORIAE 5/5, GENESIS 5/5,
  COMPENSATIONIS GEOMETRICAE 5/5, RESONANTIAE 7/7 (28/28 combined).
- Full discovery: timeout 120s python -m unittest discover -s tests -p "test_*.py": exit 124 (timed out; NOT certified passing).
- No Lean or CI certification.

Raw replay size: 3,235,005 bytes, SHA256 (canonical JSON without newline):
99b5920fa7b660113e70b4f53a03e3a96bf84d39941ff7b5f07fe4252ba9e634.
Compressed exact receipt 133,291 bytes, SHA256:
5f1c52813518424e67b99116691ffbf1760a7ebff40e58367d0cbded076038ae.
Full raw replay and compact digest agree; --receipt regeneration is
byte-identical for both committed outputs. Deterministic source replays
preserve all raw cumulative history, not merely marginals.

Exact rational conductor replay to 240, every signed unreduced lane with
primary decomposition and winding (including the final half Q tap).
Eight maximal mixed jet witnesses plus exact elimination holdouts L=9,11.
Independent polynomial expansion in x uses literal 2P,2Q (no J division).
Four critical shadows preserve prefixes M=0,7,19,101; each has 100 changed
or potentially unchanged chronological rows. Four extra holdouts
M=3,8,26,113 (70 rows each). Their positive forcing, reduced support
divisibility, exact finite null and completed rational lock verified.
No claim of testing every prefix; RT-06 is a separate induction proof.

## Whole Q-field correction
Directed intervals based on signed rational geometric/Laplace series
and directed log bounds. Displayed decimals approximate those intervals:
| N | scaled Oily defect a(Ω−(λ−γ)) |
|---:|---:|
|1|−1.30327453|
|17|−1.61429061|
|257|−1.65519936|
|1024|−1.65755926|

The asymptotic value 2(λ³/(1+λ²)−1) is established by the analytic
expansion rather than fit to these values. Additional holdouts 67,531.

## Phase calibration
Three finite banks with two ages per P and Q each, 167 endpoint labels,
668 age/endpoint samples; exact common cutoff and directed rational Taylor.
| B | P starting age | Q starting age | absolute mean modulus (approx) | cofactor mean modulus (approx) | max cross/within offdiag Gram modulus (approx) |
|---:|---:|---:|---:|---:|---:|
|23|3|2|0.339864|0.339860|0.884419|
|47|4|2|0.057199|0.057198|0.919210|
|97|4|2|0.179443|0.179443|0.999890|

These explicit small finite diagnostic ages do not necessarily reach
the asymptotic regime; no claim of numerical Gram improvement or absolute
decay. High off-diagonal Gram means that the near-orthonormal-frame
approximation is not yet useful at these ages. Every diagonal equality
checked by exact shared-endpoint identities. All entries and anchors
available; independent Q-series enclosures overlap aligned P+null
enclosures. Wrong endpoint control breaks overlap. Exact four-coordinate
Walsh controls separate pure diagonal, pure off-diagonal scattering,
and pure complement leakage. The trace identity itself is algebraic,
not inferred from these finite phasors. No independent empirical
evidence of quantum effects or normality.
