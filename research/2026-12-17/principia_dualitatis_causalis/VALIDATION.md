# Validation — DU

Parent HR head 4e0a3d0553a725521ca3ab331bd72e6bb65fd425.
This packet is additive; nothing in archived, core, or old test
paths is changed.

## Reproduce

From this directory:

    python -m unittest -v test_dualitatis_causalis
    python probe.py > /tmp/du-replay.json
    cmp receipt.json /tmp/du-replay.json

All twelve new tests passed. Full receipt replay matched
byte-for-byte. Exact rational arithmetic throughout; no
floating fit, floating quadrature, or statistical assumption.
The positive row is constructed by integrating the beta
polynomial directly against the four source poles, using
the adjacent ratio for beta moments; the independent
moment/difference implementation verifies this at small
orders. The geometric resolvent tail bound and row rounding
validate the transmitted input, then the decoder uses only
that input and the known denominator schema, not expected
numerators. Separate four-pole and positive-star splitting
oracles check every force. Parent WC checks winding and
canonical cofactor; independent direct rational pair sums
and chronological updates check the complete tensor
against HR's integer matrix and prefix sums. The exact
cyclotomic group-algebra representation of the dark gate
is additionally checked on small shells, zero phase and
K=1 controls. It is not a floating approximation to the gate.

Tests include signed Pascal basis change in both directions,
factorial vs ordinary moment mutation, finite resolvent
sewing including its exact omitted-tail term, adversarial row
errors inside the certified budget, rejection at a lattice
midpoint or invalid budget, a changed force numerator,
single-pulse signed row cost, metric boundary aliases and
Gamma control, phase conjugation and negative cross stress,
and literal/seed/mark controls.

## Finite receipt

B=8,16,32,64,128 (terminal N=16,32,64,128,256).
All forces, unwrapped states, cofactor/anchor histories and
every tensor cut are recovered. For the largest case:
J=13 resolvent terms, quantization denominator
578712552117108736, and certified l1 bound
1/1125899906842624; the largest pre-rounding error in local
lattice units is <=70881 ppb, far below half a unit.
The transcript contains 257 rounded real bins, plus schema
and terminal clock; no source numerator is inserted into
the decoder.

At B=128 the literal historical action floor is 4,892,638 ppb
and central cross stress floor -2,897,560 ppb. 95 of 129 cuts
have negative cross stress. The same positive reservoir with
the nonliteral moving initial seed has action floor 1,348,998,428
ppb. With zero seed but the inherited AR common-null mark
stream it has action floor 329,962,256 ppb. The marked shadow's
anchors are identical to the literal ones. These are deliberate
countermodels, not alternate admissible literal pi sources.
The measured finite stress is not an asymptotic result.

## Broader regression

The 83 focused parent and registry tests (WC 10, DO 11, HI 10,
AR 10, VA 10, PL 7, PA 9, HR 10, registry 6) passed; with the
12 new tests this is 95 focused tests. Provenance verification
and observer/ordinal foundation probes completed. Full root
unittest discovery was started before this packet was written,
but is not certified as passing: it encountered an inherited
subprocess import-path error in
test_eodcs_meta_choice_descent.TestMetaChoiceDescent.
test_exact_probe_receipt_and_independent_count.
Independent reproduction identified ModuleNotFoundError for
observational_succ in scripts/meta_choice_descent_probe.py;
the isolated failing test passes with PYTHONPATH set to the
repository root. No unrelated source fix is included. No
full-suite pass or remote CI pass is claimed.

## Boundary

DU-METRIC is analytic, conditional on the whole exact affine
clock coefficient, calibrated support and mass. The finite
receipt tests the alternate virtual-row input, not inversion
of a noisy measured metric. Exact metric recovery still needs
the seed and explicit edit marks to determine signed history.
No source-selected asymptotic stress bound or physical
Einstein equation, ER=EPR or pi-normality proof claimed.
