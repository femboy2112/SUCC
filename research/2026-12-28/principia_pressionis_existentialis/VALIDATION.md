# Validation and operational boundary

Direct parent CH #1169, commit 4cde87c2b5e70af23279ca1a1c7fba2fa9785564,
tree c6eca9dfd0c8b8f9ac7ac68afa0f0cc8e7f5e02a. Actual GitHub HTTPS
ls-remote failed with certificate verification (self-signed chain);
no TLS bypass. A partial native source mirror was retrieved through
the authorized GitHub connector; 23 parent Git blob IDs verified
against actual local bytes before edits. The full package initializer
would require unrelated production modules, so the local focused
mirror used Python's implicit namespace package, not a modified
published initializer. All native imported functions and tests used
were the pinned original source blobs.

From a repository checkout:
```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_talisman_*.py' -q
PYTHONPATH=. python research/2026-12-28/principia_pressionis_existentialis/probe.py > /tmp/pe_replay.json
cmp /tmp/pe_replay.json research/2026-12-28/principia_pressionis_existentialis/RECEIPT.json
sha256sum -c research/2026-12-28/principia_pressionis_existentialis/SHA256SUMS
# Optional full exact journal (can be large; same digests as compact receipt):
PYTHONPATH=. python research/2026-12-28/principia_pressionis_existentialis/probe.py --full > /tmp/pe_raw.json
```

Actual bounded baseline: 42 relevant inherited tests passed. Final
focused regression: 48 tests (42 inherited + 6 new). All calculations
use Fraction or exact integers; any descriptive rounding below is not
a proof bound. The first compact probe failed during JSON output
because trusted computed integers exceeded Python's default
4300-digit conversion cap. The probe now explicitly removes this
limit only for its fixed-input arithmetic serialization; computation
was not changed. The earlier failing output was discarded. The final
compact receipt was generated and replayed in a second execution byte-identically.

- 160 fresh signed-neutral-vector dense Green/current comparisons
  (five grid sizes), plus 355 exact dipoles on grids 3,4,5,7,16 and
  four additional size-2 dipoles in unit tests; exact dense Gram
  comparison, row capacity, ordered convolution collision, nonzero
  cyclic kernel guard and equal-marginal conditional countermodel.
- Exact positive conditional variance small-grid control (L=19,Q=17,
  C=13, B=0/16): actual digits differ by one, direct primary variance
  15/512. This is a mixed-radix MODEL, not a BBP source observation.
- Three real overlap scales 1472,2176,2816, N=515,797,984. Conservative
  finite banks (not asymptotic bank). Depth 2 is off-prescribed-aperture:
  M_probe=256, M_prescribed=16. Fixed tests do not extrapolate.
  Exact independent rational recurrence compared against integer
  source from zero through each horizon; native history and all carried
  interior pressure reconstructions on genuine and comparison cases.
  27 signed edge/frame packets per case, retained transaction tape
  and original denominators, complete origin/impulse ledger. Nine
  full raw journals hashed in compact receipt; optional --full
  regenerates originals, exact taps, carries, actual and comparison
  tapes, all history marks, all three sampled frames and impulses.
  The raw tapes are not reconstructed from folded pressure.
- Actual depth-2 largest fibers 7,10,9; historical same-force wrong
  entries 191,281,361. Literal sum of the two conditional pressures
  approximately .005483,.003094,.002677 vs same-force comparison
  .084475,.076310,.076946. The wrong-entry local convolutional
  currents all vanish; the initial Gamma impulse is nonzero. No
  assertion of monotonicity or origin-uniform decay.
- Full-grid seam controls activate at clocks 226,340,433 respectively;
  NOT historical entry-admissibility claims. Conditional primary
  variance can still be zero on these sampled fibers because C alone
  predicts E; the distinct small-grid control explicitly activates
  the variance. +Q/+D mutations produce two signed residuals with
  bank/winding aliases; +1 violates the native bank.
- Full root discovery, archive provenance sweep, observer foundations
  and ordinal report were NOT certified; full checkout and required
  unrelated scripts/modules missing in this mirror. No Lean,
  independent referee, or hosted CI outcome claimed.

All proof authority is scoped to PE-01–06. PE-07/OT-08 is OPEN.
