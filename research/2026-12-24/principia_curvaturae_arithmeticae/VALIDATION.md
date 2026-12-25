# Validation and falsification ledger

Parent remote c2bbe1781bbaa41444a1b13034dbfce7760fb39a,
tree af80b87a648637eec535c80bcddcfa396ea591a1; branch additive.
No third-party review or formal proof-assistant checking claimed.
All algebraic claims have checkable proofs in the manuscript.

## Runs

- Baseline provenance: SOURCE_PROVENANCE_VERIFIED (72 imported
  items, 55 namespace migrations); foundations and ordinal probes
  exited 0. Full unittest discovery used a 150 s bounded run:
  exit 124 (timeout), no failure printed before cutoff.
- Post-change provenance exit 0, same status; foundations and
  ordinal probes each exit 0. Full discovery again bounded 150 s:
  exit 124; no failure printed before cutoff. It was started before
  the last three focused tests were appended; the final focused
  suite was replayed afterward. Full suite status therefore
  **INCOMPLETE**, not passed.
- Final focused AC: 20 tests, all pass. Earlier first 13-test run
  found one incorrect test-window assumption (plateau birth
  expected at K=1,j=495,t=12, whereas receipt's actual plateau
  birth is K=2,j=122,t=17); corrected fixture and reran.
- 96 regression tests passed across HA, RTP, DLG, CV, AP,
  adversarial cartography, unknown geometry, moving forms,
  horizon-horizon and radial-angular suites, run separately.
  These plus 20 final focused tests total 116 passing tests.
- Probe generated 435769 raw bytes, 142170 compressed bytes.
  Deterministic gzip sha256
  d759d3011843edbdb4dcb0f153ac1fb50285222787e9b7bdb87f9018668a340a;
  raw sha256
  e9d0ede1647b34c4d1cce869f0e5c800c2f29d163e4ba2f71935a55d0e11ff7c.
  Replay reproduced exact compressed sha. To inspect:
  gzip -dc receipt.json.gz.
- git diff --check passed.

## Finite observations (exact rational/modular, no π floats)

Factor chart: n=12,210,120 has 3,24,20 distinct prime-word
encodings. Field Q(sqrt(2)) represented as rational coefficient
pair. No numerical irrational ordering used.

Native windows: (K,j,t)=(1,64,13),(2,122,17),(1,495,12),
(3,171,23). Four moments computed independently from the
entire literal force polynomial; two-node decoder uses marks
only, validates against DLG lane positions. Birth counts
10,14,7,17 (48 total). p=1021 has chronological gap 2.
Every birth verifies determinant p-valuation exactly -2.
One-node and aliasing negative controls rejected. Counterfactual
swap primary is checked for each p; no claim it must be nonzero.
A separate later K=3,j=200,t=16 birth holdout passes.

Actual birth partition cells 13,15,11,17 over 14,18,13,24
rows, respectively. Maximum unresolved cell lengths 2,2,2,4.
Each raw state is checked independently against the three-level
profile; CRT addresses tested pairwise against true boundaries.
Empty packet constant negative control passes. Actual D1
denominators and p-primary admission verified. Wrong seed
preserves fresh profile, as independently replayed in final test.

Five exact rational unit angles each on three windows verify
retarded angular slit and corrected raw/deck, including i.
Four-point Gaussian DFT independently inverts a finite word.
Single-output noninjectivity and factor-three collision
mutation tested. No numerical ODE is used to certify analytic
AC-01/02; the proofs are exact and model-scoped.

Old q=97781 (coupled primes 277,353) and q=941 are actual HA
banks; 22+28 consecutive commutator probes all exhibit nonzero
raw curvature with identity old address. Exact same-force
wrong origin lock retains force coefficients, signed moments
and fresh primary profiles but winding zero. The origin differs
and extra denominator support is declared, not silently accepted.

AC-11 uses an exact length-four Gaussian DFT/convolution and
variation check. AC-12 singleton and nontrivial-cell controls
verify that local perfect resolution does not force a selected
mean. Neither test certifies IA's deep subgroup theorem or RT
scattering in a different source chart.

## Verdict

Disclosed within stated domain: finite inverse, topology,
factor encodings, angular response, birth moments/partition,
old fibre obstruction and conditional adapter. Observed
finite counts exactly scoped. Selected chronological normality,
absolute origin and full spectral complement capacity OPEN.
No peer-independent proof review; no flagged normality/RH/
Collatz/physical result promotion. Next discriminator:
same-index actual origin-conditioned signed interaction across
moving old/new boundaries, against the exact wrong-origin lock.
