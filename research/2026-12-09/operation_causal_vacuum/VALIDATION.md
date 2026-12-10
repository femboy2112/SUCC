# Validation and reproduction

The shared checkout began at exact SELECTOR commit `49ab8267f9dc0dc9c7e32306d4194f743c80f5a4`. Live main was `a050f794e65363fd52d619068240e853390bd98a`. The frozen Python BBP evaluator has Git blob `34cb7b64f6975e05586ec220a4655961a8e7b636`, last authored in `57a103b7157567fe0fee3c651c5e06794e53703c`. Its module history starts at `2629c3c9`. The separate import manifest records `ba075348b7bcc66d938b3e0ca96c26e95bba340a` from the foundation import. That manifest does not establish the BBP identity or mathematical truth. [Frozen evaluator](../../../observational_succ/duck_bbp.py) · [Integral Lean source](../../../formal/duck_pi/BBPIntegral.lean) · [Import manifest](../../../provenance/IMPORT_MANIFEST.json)

## Repository checks

Run at repository root.

```sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

The provenance verifier reported 72 items, including 17 byte-identical archives and 55 mechanical namespace migrations. Both observer probes exited zero. The root unittest result is recorded in the test summary below.

## Inherited exact probes

From the root of the pinned checkout, run the scripts below. The selector, quanta, sufficientia, causal solenoid, virtualis and reciprocal-clock JSON outputs exactly matched their stored JSON values. The critical-scale script passed its nine exact moment and 24 exact delayed-Green checks. Its displayed heat and scale values are floating diagnostics. Main XXVII's canonical probe replayed all three held-out shell counts, including its engineered core/outer and locked-curve certificates.

```sh
python research/2026-12-08/operatoris_critical_scale/probe.py
python research/2026-12-08/principia_virtualis/probe.py
python research/2026-12-08/virtualis_causal_solenoid/probe.py
python research/2026-12-08/principia_sufficientia/probe.py
python research/2026-12-08/principia_quanta/probe.py
python research/2026-12-08/principia_selector/probe.py
python research/2026-12-08/opposed_green_reflection/reciprocal_clock_probe.py
python research/main_xxvii/selected_pair_probe.py
```

PR #766's temporary archive replay ran `affine_probe.py` and `oily_clock_probe.py`, including exact rational kernel and overlap certificates. PR #769's `unit_count_probe.py` and `pascal_square.py` reproduced their stored JSON. PR #767's `probe.py` was replayed from its exact `82174cf3` snapshot. The snapshot-only first attempt lacked the inherited `principia_virtualis/probe.py` and failed on its fallback import. Providing the exact inherited directory via a scratch symlink resolved that dependency, after which the probe completed. Larger holdouts for the terminal chirp are provided by the new independent script below. [Original PR #766](https://github.com/femboy2112/SUCC/pull/766) · [Original PR #767](https://github.com/femboy2112/SUCC/pull/767) · [Original PR #769](https://github.com/femboy2112/SUCC/pull/769)

## New standalone replays

```sh
d=research/2026-12-09/operation_causal_vacuum
python "$d/selector_probe.py" 32 64 128 256
python "$d/product_probe.py"
python "$d/chronos_probe.py"
python "$d/analytica_probe.py"
python "$d/analytica_probe.py" --limit 513
python "$d/interferentia_probe.py"
python "$d/overlap_probe.py"
python "$d/virtualis_probe.py"
python "$d/crucible_probe.py"
lean "$d/ProductArithmetic.lean"
```

| Probe | Scope and receipt |
|---|---|
| SELECTOR | Both halves through $B=256$, including 45,568 widened-packet clock residues, 289,986 all-large-prime checks, 472 lag decodes and 2,454,272 packet-factor incidences. Exterior numerator prime fixtures are retained. [Receipt](selector_receipt.json) |
| PRODUCT | Both halves of $B=34,66,128,258,512$, including pairwise spline distinctness, common exterior divisors and an independently enumerated second-half frozen packet for cross-lag numerator restrictions. A same-denominator near-lock preserves the original packet. [Receipt](product_receipt.json) |
| CHRONOS | Exact short-history inequalities, singleton prime survival, passive short pairs and local square predictions on odd, even and non-dyadic holdouts. [Receipt](chronos_receipt.json) |
| ANALYTICA | Exact spline and Bernoulli anti-diagonals from an independent raw recurrence, first lane valuations and frozen formulas through coefficient 384, with a larger degree-513 replay. [Receipt](analytica_receipt.json) |
| INTERFERENTIA | Eight shells across all terminal ternary depth and sign regimes. Exact CRT suffixes, complete autocorrelations, incomplete binomial phases, joint label progressions, high-stride controls and same-forcing aliases. [Receipt](interferentia_receipt.txt) |
| OVERLAP | Exact integer intervals for the literal chirp–complement product, the low-clock projected term, the signed residual, and the independent raw mean. Machin arctangent bounds and dyadic Horner polynomials certify each component error below $2^{-36}$. The product mean is the IF-4 pairing and has the stated finite CRT seam to the true carry word. Fixed-bank binomial and uncanceled leading-valuation congruences are also checked. [Receipt](overlap_receipt.json) |
| VIRTUALIS | Exact forced raw proxies, signed anti-diagonal bounds, translated-grid threshold witnesses and preserved prime, binary and high-winding fields. [Receipt](virtualis_receipt.json) |
| CRUCIBLE | Independent replay on both sides of $B=17,37,64,99$, checking all-old-primary rivals, altered primaries, matching endpoint coverage and positive product factors. [Receipt](crucible_receipt.txt) |

The Lean 4.14.0 executable was downloaded in scratch and checked against the repository workflow SHA-256 `320f18e7d58271d95fced740522b5a5ed41b85b2af5bf0e8ab9a8dbc380e450a`. The Lean file compiled and `#print axioms` gave `propext` and `Quot.sound` for all three integer declarations. This run only covers the Bézout cancellation, interval uniqueness and signed comparison sublemmas. It does not rebuild the historical Mathlib proof tree or formalize the paper PNT, Diophantine, Abel or Weyl implications.

## Independent work and review

Six actual agents handled SELECTOR, CHRONOS, ANALYTICA, INTERFERENTIA, VIRTUALIS and CRUCIBLE. Their source and branches were shared by design. Each wrote a separate proof and executable file. Crucible independently audited QN-06, VT-01/03/04/05, CV-03/04, expanded frozen packets, the signed Weyl argument, the positive Laplace test and the two capacity theorems. It found and corrected a pair-counting constant and the finite odd-shell endpoint orientation. It independently derived the late-half numerator restriction and checked the overlap interval error and clock indexing. Interferentia independently checked the mixed-prime extension, including lifting the exponent, the uncanceled leading denominator, and the signed projection. Analytica and Selector also cross-checked the product proofs. These are paper reviews and exact finite calibrations; they do not establish the still-open selected bounds.

## Test summary

The upstream #772 check snapshot observed 15 successful completed checks and four in progress. This is an observation of the pinned parent, with no authority for the new branch. The focused formalization and new probes are recorded above.

The exact root unittest command completed under Python 3.12.14 with 15,092 cases in 1,201.620 seconds. There was one subprocess import error and two Lean skips. The failing command was `python scripts/meta_choice_descent_probe.py`, which could not locate `observational_succ` in the unpackaged checkout. The inherited test file is identical on main and the pinned SELECTOR commit. Replaying its entire 11-test module with `PYTHONPATH=.` passed. The two skipped tests passed separately after putting the hash-verified Lean 4.14.0 executable on `PATH`. The 22 Duck BBP tests and 10 selected-frontier audit tests also passed on focused replay. The full suite was executed once, with the affected module and skipped Lean tests replayed separately after resolving their dependencies.

```sh
PYTHONPATH=. python -m unittest discover -s tests -p 'test_eodcs_meta_choice_descent.py'
python -m unittest discover -s tests -p 'test_duck_bbp*.py'
python -m unittest discover -s tests -p 'test_pi_frontier_strengthening_audit.py'
PYTHONPATH=tests:. python -m unittest test_observatoris_referee_receipts.LeanEncodingReceipts
```

The last command uses Lean 4.14.0 on `PATH`. All Python files in this dossier compiled, the staged patch passed `git diff --cached --check`, and the delta is confined to the new research directory.
