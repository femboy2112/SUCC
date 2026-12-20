# Validation — 2026-12-19

Base verified at 58fc90ef24ef75d0dd070b023979db06a1524b5d. Clean shallow clone of public SUCC main; isolated non-main local research branch. GitHub connector used for isolated remote draft publication. No source/core edits, archived file changes, merge, tag, Wiki write, registry generation, or consolidation worktree change.

Executed with Python 3.12.16 and Python standard library; imported the repository's existing atom and Farey certificate implementations as reference. No external peer review.

## Required baseline probes

On the unmodified baseline ran:
- python scripts/verify_provenance.py — SOURCE_PROVENANCE_VERIFIED, 72 items, 17 byte-identical research archives, 55 namespace migrations, source pin ba075348b7bcc66d938b3e0ca96c26e95bba340a.
- python scripts/observer_foundations_probe.py — OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS, no traceback.
- python scripts/ordinal_succ_report_probe.py — FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE, no traceback.

The required full test discovery was launched with PYTHONPATH=. on the baseline, before the final packet existed. It had not completed when this packet was prepared; no full-suite or hosted-CI pass is claimed. The full suite must be rerun on the exact integrated commit before merge. The three baseline probes do not themselves validate a new theorem.

## Focused final validation

From repository root:

    PYTHONPATH=. python research/2026-12-19/principia_elliptica_spectralis/probe.py
    PYTHONPATH=. python -m unittest tests.test_principia_elliptica_spectralis tests.test_bbp_atomic_substrate tests.test_farey_gauss_defect tests.test_bbp_log_mixture

Final targeted run: 25 tests, 3.698 s, OK. The new test replays the complete exact JSON receipt byte-for-byte. No fitted or random numerical sample; no float enters the probe's certificates.

- 128 Gaussian atom coefficients (both orientation channels) compared with pinned implementation. 128 forcing comparisons with actual source. Conjugation-deletion negative control gives −1/8 instead of 0 at m=2.
- 12 odd finite fields, 18,608 homomorphism-pair comparisons, torsion-fiber checks; both roots of i checked in split fields. Rational target surjectivity is explicitly falsified.
- Exact character image histograms for every residue through depths 1–8, not numerical complex-root approximations.
- 2,040 ripple-carry comparisons and 6,120 phase comparisons across all Gaussian digit words of lengths 1–8 and four signed Gaussian impulses. Conventional binary carry mutation rejected. Single seam at depth 8 has 16 states; two seams generate 256.
- 4,096 length-12 prefix words, 13 censored; all two-run cylinder counts exactly predicted. Rational packet compiler checked at 33 points and four depths. All 80 tested affine valuation pairs matched across m=1,3,5,7,11; neutrality distinguishes m=3 but not convergence.
- 64 actual BBP two-lane source steps; selected identity and exact delayed forcing checks; 256 carry and 1,024 phase checks. First two lane forcing vectors have determinant 489731/561600. This certifies finite algebraic transport, not long-time orbit distribution.

Paper claims are grounded by explicit derivations; tests are finite corroboration, and share some source dependencies with the original reference implementation. No status promotion of open SUCC/RH, pi normality, Collatz or physical conjectures. No formal Lean or computer algebra proof claim. Review the packet independently before incorporation with the ongoing consolidation.

## Round II — SIGNED_SHEAR and canonical-sign erratum

The first draft's sign in the arithmetic source recurrence was wrong. It produced the negative of the genuine orbit and the self-comparison failed to detect that. Corrected display, sign-sensitive arithmetic, carry and phase receipts in a new draft commit, preserving the initial commit in history. The exact fresh regression compares the revised selected projection to **both** original-state implementations (128 comparisons at 64 exact times) and rejects the minus-sign mutation at time one. The scalar atom/cover results were not sign-dependent.

New exact finite replay:

    PYTHONPATH=. python research/2026-12-19/principia_elliptica_spectralis/shear_probe.py

- 512 source times, 130,816 distinct ordered-time strict orientation comparisons (all n<m), rank-one mutation rejected.
- Exact rational dyadic Gram diagnostics on six actual forcing shells, five adjacent-determinant calibrations, no floating point.
- Six endpoint-matched polynomial competitors at M=1,2,4,8,12,16; 390 pointwise rational angular equality checks, 384 source recurrence/boundary identity checks per positive lane pair; exact nonnormal resonance certificates.
- 128 additional original canonical orbit comparisons; 40 exact moment-bound verifications.
- 12 critical-resolution schedules at N=4,8,16,32 and offsets −2,0,2, using exact zero-seed orbit and rational source tail bracket. Observed difference divided by alpha 16^N rho_M close to 1; asymptotics proved in SIGNED_SHEAR.md, not inferred from the measurements.
- Final focused suite replays both receipts and original atom/Farey/mixture tests. See execution summary below.

No prior full-suite pass claimed. Earlier baseline full discovery log stayed incomplete (no Ran/OK footer) after the preceding turn; full discovery on final remote integration is still owed. No hosted CI or Lean proof claimed.

Round II final focused suite: **26 tests, 4.807s, OK**. The three required provenance, foundations and ordinal scripts were rerun on this additive working tree, all exit 0. The final full test discovery was launched with an explicit 60-second budget to avoid the previously unfinished ~full-repository run; it is not used as a passing gate. A complete run remains required before integration.

Final bounded full discovery returned exit **124** (60-second timeout); no full-suite result. This is a budget limitation, not an observed assertion failure.

## Round III — RADIAL_ANGULAR

Parent verified directly by GitHub connector: fc7d169b44699622322016c003dfef0fd7e019fe, tree 29c88bc218c9f1f354ad8479416970e72e59422f. PR #976 draft open. Main 58fc90ef, #975 head bd8057da, neither edited. Publication is an additive leased fast-forward to #976 only.

Execution environment: Python 3.12.16. Unlike the earlier round, no complete pinned Git checkout was available in this turn. Reconstructed an isolated validation tree from exact connector-fetched parent research/source/test blobs plus the 72 immutable imported files recovered byte-for-byte against the parent manifest. The manifest check (all 72 hashes) and pinned scripts pass:

- scripts/verify_provenance.py — SOURCE_PROVENANCE_VERIFIED, 72 items, 17 archives, 55 namespace migrations.
- scripts/observer_foundations_probe.py — OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS.
- scripts/ordinal_succ_report_probe.py — FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE.
- Old ES and SS receipts independently replay byte-for-byte on pinned source subset.
- Final targeted regression on reconstructed package, including old/new receipt replay and atomic, Farey and log mixture tests: **27 tests, 22.083s, OK**. The earlier staged copy placed the packet at the wrong directory level, yielding three missing-file errors; corrected layout and reran all 27 successfully. This was a staging issue, not a theorem or test change.
- Full discovery of the reconstructed subset was attempted, not equivalent to full repository discovery; no complete exact-head suite or hosted CI claim. Run the prescribed complete suite on the eventual consolidation commit before accepting into main.

New exact receipt: 256 pointwise cone checks, 11 adjacent-tail rows, six fixed-depth compilers × 65 exact angle-weight monotonicity samples and × 17 certified ratio comparisons, four growing-depth holdout schedules, 513 canonical state comparisons including zero, 512 one-prime markers with exact modular residues, 130,333 p-adically separated pairs, 35 preserved lag identities, seven exact prefix-energy counts and M=1 negative control. At N=512 all fractional states in the sample are distinct, full-period mean-square =1/512, upper certificate 739/131072; do not extrapolate exact collision freedom to all n. M=1 achieves the same sample average and indeed all N by proof while every fixed h resonates.

SHA-256:
- RADIAL_ANGULAR.md: 545cddbd3eecc19b0c31eef388182d7b6345b88b3cfa77f2564f609ef811275b
- radial_probe.py: 8173d1e1bdbd5cf22c9c31e21a455a65709de50c44430266ef7c33a66bc72b66
- RADIAL_RECEIPT.json: dab7de02f5f950119fffbd15d73518750a855d3b529d57baf2a295db6fa42796

All finite interval computations are exact rational enclosures. The fixed-frequency ladder is OPEN; no proof of pi normality, RH, Collatz or native CUCC historical action is claimed.

## Round IV — LAG_LADDER

Live connector head confirmed f1c475bb75786b2eefbdf73b24d7f99cc4504e92, tree d8baeaf90eaf31a6726dd6436c7f71b669c33346, draft #976; main 58fc90ef and Claude's draft #975 bd8057da unchanged. Continued the prior isolated reconstructed validation tree with immutable imported files and exact pinned research/source/test blobs. This is not a complete Git checkout; no full-suite/hosted-CI claim. No core or consolidation edits. Explicit Round III quantifier erratum in its active donor paper (historical hash in preceding validation is the parent, not the corrected file).

Python 3.12.16, standard library Fraction, existing pinned Machin rational pi interval only for trig phase evaluation, no floating-point phase generation. Executed:
- scripts/verify_provenance.py — SOURCE_PROVENANCE_VERIFIED; 72 exact imported hashes, 17 archives, 55 migrations.
- scripts/observer_foundations_probe.py — OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS.
- scripts/ordinal_succ_report_probe.py — FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE.
- Targeted tests of ES, SS, RAD and LL receipt replays, BBP atom, Farey and log mixtures: **28 tests, 53.672 s, OK**. Earlier receipts replay byte-for-byte. Full suite on exact integrated tree remains required before merge.

Round IV certificate: 86,800 exact shell-pair comparisons (two channels), 60 exact collision-injection repeat exclusions, 18 positive-definite short-to-long block checks, 48 certified coordinatewise lag transport comparisons and 8 independent finite selected-ladder shell/h records. Actual near-pair count zero for the tested small ε_d thresholds (do not infer emptiness universally). Four monotone dyadic controls matched the prescribed L=1,2,4,8 jets and strict radial likelihood sign at 65 grid points each. Two exact prefix controls match T=1 and T=3 original sum and contrast states; at T=3 the rational uniform kernel-error certificate is ≤13×10^−8. The proof extends to any finite L and T; these are finite corroborations.

At N=256 the analytic-kernel finite upper certificate for H=16N² selected mean-square is ≤0.00781265; for H=16N contrast ≤0.00858791. These are conservative upper bounds, not estimates at a fixed h and not an asymptotic fit. The rigorous finite trig ladder data at h=1,3 are not monotone in N; no power law inferred. Negative controls are dyadic boundary seeds with all fixed h resonant by proof despite finite matching (LL-04/05), and M=1 already refutes using polynomial dephasing to claim fixed h.

SHA-256:
- LAG_LADDER.md: 6383b8376927cc9737a62fa270b883b7f71ad6d32b0a2bcb7fe228bebbffdfbf
- lag_probe.py: 532c87daac378b284b6f8688f808e412b3f4ae7aa46d7f307a25d2a48b053ead
- LAG_RECEIPT.json: 859ab203095e8b6bf8093c6192ab0a5d37471d0226fb6597c92727d320878430

Universal identities and bounds derive from the paper proofs, not the finite computations. The missing signed temporal zero-atom bound is OPEN. No pi normality, RH, Collatz or canonical historical action promotion.

## Round V — TEMPORAL_ZERO_MODE

Parent c9d49e636ef37ee2ec2306eb97faa4b2a19fb0b7, tree 543807c2c4c96eb4e786ad04dd52412ff5e02347, live draft #976 as verified before the research. Main 58fc90ef and Claude #975 bd8057da were observed unchanged at the beginning of this round. Additive leased fast-forward of #976 only, no core/main/Claude writes. Reused a copy of the pinned reconstructed validation tree; no complete clone or full-suite/hosted-CI claim.

- All three prescribed baseline probes completed exit 0 on this tree: 72 verified source provenance items, 17 immutable byte-identical archives, 55 migrations; formal foundations and ordinal probes completed.
- Targeted old/new receipt plus atom/Farey/log-mixture regression: **29 tests in 54.748s, OK**. New exact receipt reproduced byte-for-byte. Run complete repository suite after consolidation, before merge.
- 528 clock transitions in four channels, 2,112 digit/boundary checks, 1,056 cross-lane seam checks, 528 source times plus tail enclosure forcing. All floor enclosures resolved at J=4. Source-generated full selected/contrast/C/D digit strings, winding carries, signed boundary corrections and both cross-lane seam tracks retained. Exact rational source history hash and forcing replay preserve the unwrapped lifts, not merely phases.
- Twelve actual signed drift cases (N=64,128,256; L=2,4,8; k=2; h=1,8), three calibrated finite-law controls and six nested future-resolution probes, two joint root-law controls. All orthogonality residuals vanish identically in the corresponding cyclotomic field (no float), display-only trigonometric and entropy values are interval-enclosed. The initial alternating control mistakenly omitted its final conditioning digit and therefore failed the anticipated signed-drift assertion; corrected the control by explicitly recording one extra suffix digit, distinct from character evaluation resolution. This exposes the intended distinction rather than changing the theorem. All final tests passed.
- At N=256, selected h=1, L=8,k=2: A/L in [0.83013786,0.83013787], signed P_L in [0.09321319,0.09321320], truncated E_L in [0.10643283,0.10643284]. At selected future depth five, all 256 sample classes distinct and action exactly 1; the joint conditioning reaches this ceiling at depth three. These are empirical aperture effects, not universal bounds or estimates of the limiting zero atom.
- No inference of pi normality from these finite probes. TZ-03 is a rigorously derived conditional entropy-rate bound; authenticity-to-subextensive-entropy or vanishing signed drift (TZ-X) remains open.

SHA-256:
- TEMPORAL_ZERO_MODE.md: f7b57dc77610f48dc191c25fadea865d3d8e88613fee4518acb28abfdba277eb
- zero_mode_probe.py: f16f8b247f294b33e2b7819410234f7b033470f745dd3193c3a899336aebbabd
- ZERO_MODE_RECEIPT.json: 987ac22a2c9b111bf3ba4ab90e42a551b3fa6840a328f20cd41528e26e3f78fb
