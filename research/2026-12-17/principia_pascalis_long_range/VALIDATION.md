# Validation and limits

2026-12-17. Parent #947 exact head
e6bb70a34468538bd6ebaaa4ace7622b3c03fb39. Research-only stack.

## Exact tests

From this directory run `python -m unittest -v test_pascalis_long_range`.
Seven tests passed, testing all 256 pairs of 16-grid shifts against
the parent step-function Gram formula, prefix action against the
parent exact historical calculation, every eligible prime at each
shell clock for B=32, genuine nonzero-primary two-prime projection
at B=16 by direct enumeration, all subset orders of synthetic
3/5/7-prime banks against exact projections, direct shifted and raw
two-clock drift including the actual rounding term, rational-bank
refractory positive and null controls, and a wrong-seed macro
action with all eligible pole-prime jets retained. The refractory
asymptotic is a paper proof, not an extrapolation from the synthetic
test. All calculations use integers and Fraction.

The independent raw source uses the three positive products whereas
PA uses the direct four signed poles. The receipt asserts exact
agreement of all shifted phases with PA. Tests compare the
inclusion-exclusion formula to enumerated unit labels, retaining the
literal mark. The different implementations share the source.

`python probe.py` emits the exact rational certificate (encoded
with conservative decimal floors or ceilings and powers-of-ten
upper bounds). Shells B=16,32,64,128,256; the normalized
macroscopic lag mask is |n-m|>=B/4. Matrix entries and selected
and changed-seed action values are signed floors at 10^9 scale.
The raw projected and low-order bounds are ceilings at that scale,
plus exact base-ten upper-bound exponents. The low-order bound uses
d=floor(m/2) per pair. Action normalization B^-3 is identical
to PA4. Prime conditional bounds apply to raw phases, while
selected and wrong-seed values are for the rounded folded current.
The raw/cofactor signed difference is bounded separately.

At B=32 and B=64, the exact selected raw macroscopic sum exceeds
the entire low-half-order upper bound. Thus its high-order
contribution is strictly positive at those finite shells; a rule
claiming nonpositive high-order action at every B is refuted.
This does not refute asymptotic cancellation. The wrong-seed
family instead has nonzero limiting macroscopic action by the
paper argument. No result is established about the selected
high-order limit.

## Parent and repository checks

Six IP tests and nine PA tests passed. Required provenance verifier
and both foundation/ordinal probes passed. The full repository
unittest discovery was launched, with completion unverified here.
No root-suite or CI pass claimed. All files are additive under this
research packet; no core/archival source or prior packets changed.

During full-suite progress an existing meta-choice probe test emitted
an error. Isolated replay of
`test_eodcs_meta_choice_descent.TestMetaChoiceDescent.test_exact_probe_receipt_and_independent_count`
confirmed the subprocess exited with ModuleNotFoundError for the
repository package when invoked by filename without the root on
PYTHONPATH. The same test passed with `PYTHONPATH=.:tests`. No change
was made to the existing scripts. Full suite remains uncertified;
we do not imply that this explains every possible root-suite error.
