# Validation: MO

Parent local 25a1f789 and remote e74894c9 have the pinned common tree
37674c3001eaf85f32408f30ee2b3432fa7654b9.

Fresh runs in this round:
- python scripts/verify_provenance.py: exit 0, SOURCE_PROVENANCE_VERIFIED.
- python scripts/observer_foundations_probe.py: exit 0.
- python scripts/ordinal_succ_report_probe.py: exit 0.
- python -m unittest discover -s tests -p test_principia_genesis_observatoris.py: 5/5.
- python -m unittest discover -s tests -p test_principia_compensationis_geometricae.py: 5/5.
- python -m unittest discover -s tests -p test_principia_memoriae_originis.py: 5/5.
- timeout 120s python -m unittest discover -s tests -p 'test_*.py':
  timed out, exit 124; NOT certified passing. No failure printed in the
  captured partial progress. No CI or Lean certificate claimed.

Two full deterministic runs (compact and full replay) agreed on the
canonical payload SHA256:
8f42b89673c1d73563234589ae5935da049b813ac938ccf80f5dc289d4e37446.
Full canonical JSON without final newline: 11,315,454 bytes.
Selected compressed witness SHA256:
371c1a5d755f1823b4571c3a58f5d38bbd181fe91eaa3fef907e6e42f0e2076a.
The selected receipt retains all 262 literal rows of the fold probes
and full fold records, raw rational anchor/sample data from each bank,
and exact rate bounds; full unrounded bank values can be regenerated.
No inference relies on the selected receipt being a complete raw bank.

Exact checks: 4 fold/carry controls, 2,055 literal sampled birth labels
across 6 banks, 127 rational-mutant birth labels, 4 Oily box/finite-bound
moment checks. The independent literal-row implementation in tests
never uses the simplified numerator of duck_bbp.forcing; it checks
closed prefix sums and the signed difference recursion, including
degree five holdout. Direct original-row and common-cut tail expressions
agree exactly; CRT lane mutation and omitted-anchor controls caught.

Finite phasor intervals are directed rational Taylor evaluations
(parent GO circle/phasor code); outer tables below are only rounded
displays. They illustrate short age and later scale, not monotone
decay or a universal estimate. The final bank at B=79 deliberately
lies outside an uncomplicated Riemann-sum regime.

| Birth B | Common age t | Q on actual innovation | Approx mean modulus |
|---:|---:|---|---:|
|64|2|1|0.999822|
|113|4|1−E|0.999534|
|257|5|1|0.153398|
|521|8|(1−E)|0.062312|
|1021|11|(1−E)^2|0.055251|
|79|7|2+E^2|0.041717|

Exact maximal inherited deck occupancy for closed arcs of length 1/B
is respectively 4,4,5,8,6,7. The elementary finite block caps in these
windows are conservative/vacuous (B); MO-08's asymptotic proof, not a
finite fitted curve, supplies the density-saving result.

Oily d=3, N=2053: certified outward display from the rational interval
has Ω in [0.04011294,0.04011529]; a(Ω−(λ−γ)) in
[-11.58424,-11.54969]. The limiting coefficient is a paper theorem
with an explicit covariance bound, not fitted to these values.
Root brackets use the native normalized Laplace transform, and the
golden root bracket is independently tested via its quadratic.
Gamma is enclosed via the inherited harmonic/log interval procedure.
The rescaled-leg control changes the Laplace fixed point, unlike the
native normalization.

Countermodel: positive rational T*=1/[64(N+1)^2], null-origin
recurrence, all absolute e(hG*)=1 at N+t>=2. The innovation phases are
still nontrivially distributed; for B=127,t=7,Q=1−E the mean modulus
is about 0.0445. This rejects the would-be quotient-to-absolute
inference, not the true BBP normality conjecture.

No same-model agreement is counted as independent external review.
The mathematical proof and exact finite arithmetic have separate
authority; no promotion based on finite cancellation.
