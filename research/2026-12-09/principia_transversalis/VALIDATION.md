# Validation record

## Environment and scope

The working checkout began at #818,
`8ff7af641e65c45b4503fa99e7cefb8444503dc2`. Python 3.12.16;
NumPy 2.3.5; mpmath 1.3.0; SymPy 1.14.0; SciPy 1.17.0.
The runtime source, test suite, inherited research packets and CI workflows
are unchanged. Changes are the new research packet, one claim-ledger
navigation entry, and a regenerated discovery catalog. The independent agents used the same model family.

The packet has five executed probe programs. Its theorem-facing decisions
use exact integer/Fraction arithmetic or explicit rigorous error bounds.
The FFT and quadrature diagnostics are separately labeled floating and are
not proof certificates.

## New finite checks

### Authenticated source-current probe

`gluing_probe.py` with maximum shell 512 passed:

* 1027 literal Fraction source steps and 1027 forcing identities;
* 512 each of the independent fraction/integer current formula, exact
  aperture gluing and normalized real recurrence;
* 45158 initial-error transport and 45158 sharp-extinction comparisons;
* 4032 local decoder bounds and 4032 finite telescopes;
* 511 exact finite-current memory identities;
* 420 rational-seed current-tail comparisons, including four dyadic and
  three odd-denominator controls;
* nine local-current Green certificates, four cross-shell Green transport
  certificates, and 1544 exact Bernoulli pair kernels;
* 51 certified completed carry-digit identities with interval seam handling;
* 63 aperiodic biased-current gluing controls and 4096 Thue–Morse
  difference identities.

Wrong current sign, wrong transport multiplier and wrong primary
subtraction were each detected on all 512 tested transitions. Source hash
is embedded in `gluing_receipt.json` and matches the delivered script.

### Registration and frozen predictor probe

`registration_probe.py` used training shells 128,256 and evaluation shells
512,1024,2048, declared in PROBE_PLAN.md before execution. It passed 4097
source steps, 65 independent direct-Fraction source comparisons, 11904
each primary/complement/carry recurrences, 3968 each actual/lock CRT
identities, 22350464 exact integer Bernoulli pair evaluations, 15984
independently sorted-pair queries, 26 census-mean identities, 112 exact
calibration registrations, and ten closed-form lock enclosures. There are
23778 exact digit-prediction counts.

The 210 FFT/direct/Parseval/rotation comparisons are floating diagnostics.
The quantitative Bernoulli intervals and threshold counts instead use
exact integer arithmetic with error at most `2/2^48`. All threshold
comparisons in the reported bank had zero ambiguity. The frozen simple
predictors failed on the evaluation shells; that negative result is retained.

`registration_raw.json.gz` preserves all raw census numerators. Its SHA-256
is `cfe90e047513b60603a27ec3257bf0aab698b9359c60695831f8a9c0aebf4ed5`.
The uncompressed raw-data checksum is recorded separately in the receipt.

### Rigorous completed-orbit near-DC certificate

`dc_certificate.py` passed 2064 literal Fraction source steps; 1984
authenticated phase intervals; 2315 independent fixed-point Machin terms
and 1984 cross-checked completed phases; 705420 exact Bernoulli pair
kernels; 2328 rigorously integrated temporal lags; 162 sine enclosures;
17 localization fixtures; three whole-circle Parseval controls; three
constant-tape leakage controls; and three wrong-off-diagonal-sign mutation
rejections. It also passed four known sine controls and 72 short-period
resonant-tilt controls. Every near-DC integration interval before source
transport has width below `10^-25`.

The authentic completed-source results and all lag numerators are in
`dc_receipt.json`. They cover B=64,128,256,512,1024. No monotone trend or
asymptotic exponent is inferred from this finite bank.

### Separate audit bearings

`audit_probe.py` is a small independent implementation of the current
formulas: 66 direct Fraction steps, 31 independent current evaluations,
31 gluing and 31 memory identities, 643 extinction checks, 127 finite
Thue–Morse current checks and 64 valuation witnesses. Both wrong-sign and
wrong-multiplier mutations were rejected in all 31 tested transitions.

`dc_audit.py` checked 41 rational sine arguments and a 256-bit Machin
interval against 100-decimal mpmath values, and independently formed four
full Bernoulli Gram matrices for numerical spectral quadrature. All four
also reproduced whole-circle mass 1/6. These are **floating checks without
a rigorous quadrature remainder**. DC_AUDIT.md supplies the exact derivation
supporting the main certificate instead of treating numerical agreement as
proof.

## Required inherited gates

The following three required commands completed with exit code zero:

```sh
python scripts/verify_provenance.py
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
```

The provenance gate verified all 72 manifest entries: 17 byte-identical
research archives and 55 mechanical namespace translations, from original
commit `ba075348b7bcc66d938b3e0ca96c26e95bba340a`.

The complete inherited suite was started once using

```sh
python -m unittest discover -s tests -p 'test_*.py'
```

It discovers 15092 tests. During that run an existing subprocess test in
`test_eodcs_meta_choice_descent` could not import `observational_succ`,
because this fresh checkout had not yet been installed. The failure was
reproduced by the actual script, which raised `ModuleNotFoundError`.
The environment was repaired with

```sh
python -m pip install --no-deps --no-build-isolation -e .
```

The focused module then passed all 11 tests in 0.248 seconds. No source
change was made to hide the setup error.

An existing historical-source registry test also failed because the shallow
checkout lacked its pinned commit objects. The original error was
`CapsuleError: Missing pinned Git source object`; it was reproduced in the
six-test registry module. The three actual origin commits were fetched:

```text
610efacf02556e1c5922bc5d4e87d0087f19b446
e42096ec0186228dd0f748767599e470f2ca2e1d
f309d9104ba480c1999c962af1df7c50f19e1bfe
```

The focused registry module then passed all six tests in 0.576 seconds,
including source-identity and stale-evidence mutation controls. No registry
credential, source hash or test was weakened. These focused repairs are
not described as a clean complete-suite pass.

**Completed original run:** 15092 tests in 1899.265 seconds; exit code 1,
with exactly the two setup errors above and two skips. The other 15088 tests
passed. Both affected modules subsequently passed all 17 tests after the
specific environment repairs. The full suite was not launched again.

The raw full-run output is [full_suite.log](full_suite.log). Reproduced
failures and repaired module results are preserved in
[focused_baseline.log](focused_baseline.log),
[focused_repaired.log](focused_repaired.log),
[registry_baseline.log](registry_baseline.log), and
[registry_repaired.log](registry_repaired.log). The `STALE/MISSING` message
for a temporary fixture catalog is intentional negative-control output;
it is not a third full-suite error.

## Corrections retained

The first registration-law writeup unnecessarily amplified an absolute
omitted tail by the registration-density bound. The corrected theorem
amplifies only the census-controlled term; the stronger old condition was
sufficient but not necessary. A rotation expression was parenthesized as
`-(B//3)` to match the declared positive offset; the final script was rerun.
The raw census data did not change. The main DC certificate was extended
with whole-circle/sign-mutation calibration and a separate high-precision
Machin check, then rerun successfully. These were targeted corrections and
calibrations, not repeated full-suite launches.

The old CM-04 prose attributes one finite causal mean loss to the wrong
endpoint. LOCALIZATION.md records the correction; its numerical bound is
unchanged. The frozen original file is preserved.

## Replay commands

From this packet directory, using disposable output paths:

```sh
python gluing_probe.py --max-shell 512 --output /tmp/succ-gluing-receipt.json
python registration_probe.py --out /tmp/succ-registration
python dc_certificate.py --out /tmp/succ-dc
python audit_probe.py > /tmp/succ-audit-receipt.json
python dc_audit.py --target dc_certificate.py --out /tmp/succ-dc-audit
```

The registration replay writes `receipt.json` and `census_raw.json.gz`,
archived here under their `registration_` names. The code files retain
their executed bytes; the artifact manifest records their hashes.

## Generated discovery index

A freshness check found that the inherited catalog omitted 171 source
documents already present at the frozen parent, with no changed existing
source-document hashes. This packet adds 13 further Markdown documents.
The catalog is regenerated from the actual checkout; its entries are
discovery metadata, not theorem-status promotions. The check and counts
are recorded in the final validation receipt.

## CI and mathematical boundary

At the final pre-publication inspection, all four parent #818 workflows
had completed successfully, including the long `Observational SUCC
validation` run 48411831949. The other successful run IDs are 48411831795,
48411831833 and 48411831844. The new head's remote CI cannot be described as passed before
it runs. This work is prepared as one grouped commit and draft PR, with no
workflow edits, skipped gates, merge, tag or release.

No Lean formalization of the new paper proofs or external referee review
was performed. Finite exact checks verify their recorded scope, not
selected asymptotic decay. Pi normality remains an unpaid arithmetic
conclusion of the explicitly stated equivalent criterion.
