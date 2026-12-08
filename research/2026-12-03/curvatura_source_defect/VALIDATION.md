# Validation and reproducibility

Executed 2026-12-03 on research branch
`research/curvatura-source-defect-2026-12-03`, based directly on PR #697
head `0ba55f26145d92fcfae17cb6d9d9470210a1b11e`. Canonical main was
`81be6b897ae980b801a3b9de9e22ef81e8360bfb`. No imported source, production
module, existing test, frozen archive, dependency or source selector was
changed. Additions are this dossier and two central navigation entries.

## Required repository gates

All four required gates exited zero. The root suite was run with the
repository root explicitly on `PYTHONPATH` so subprocess imports resolve
in this checkout.

| Gate | Observed result | Retained raw output |
|---|---|---|
| `python scripts/verify_provenance.py` | 72 items verified: 17 byte-identical archives, 55 mechanical namespace migrations | [provenance.log](validation/provenance.log) |
| `PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'` | 14663 tests run, OK, 2 skipped; 1738.007 seconds | [root_unittest.log](validation/root_unittest.log) |
| `python scripts/observer_foundations_probe.py` | exit 0, original scoped foundations receipts | [foundations.log](validation/foundations.log) |
| `python scripts/ordinal_succ_report_probe.py` | exit 0, original finite ordinal receipts | [ordinal.log](validation/ordinal.log) |

The unittest log includes existing invalid-escape SyntaxWarnings and an
intentional temporary-fixture `STALE/MISSING mathematics catalog` message;
the final suite result is OK. Nested subprocess suites report 4 and 7 tests
inside that log; these are not added to the 14663 top-level count. The root
suite verifies repository regressions, not mathematical truth of new prose.
It completed before the final navigation-only edits; the new research probes
were executed separately, on their delivered bytes.

## Parent baseline replay

The immediate research parents were replayed before promotion of the new
interfaces. Their claims and numerical counts are inherited, not discoveries.

| Parent instrument | Observed scope | Raw output |
|---|---|---|
| Curvatura II unavoidable-defect probe | 2048 automata, 1024 advice models, 2046 register-period checks, 192 return jets, 8448 source terms, 128 Fraction checks | [parent_ud_probe.log](validation/parent_ud_probe.log) |
| Principia Curvatura oracle | 5832 automata, 52488 ordered-pair checks, 1024 F2 linear models, 1375 integer square loops | [parent_pc_oracle.log](validation/parent_pc_oracle.log) |
| Distributed recursive closure | 46656 exhaustive joint-closure checks; 4096 larger fixed-seed models; 1047 failures of one-shot local closure; commuting control needs 2 rounds | [parent_distributed.log](validation/parent_distributed.log) |

Counts overlap mathematical cases and source provenance. They are not a
number of independent witnesses or a probability of correctness.

## New finite probes

All six scripts below completed successfully. The principal inspected the
derivations and replayed the actual integrated scripts; helper reports were
not substituted for execution.

| Script | Scope and observed output | Receipt |
|---|---|---|
| `observer_probe.py` | 2364 exact assertions; nullspace witnesses, singular/error margins, quantizer cover and volume, nonnormal/nilpotent response and mutations | [OBSERVER_RECEIPT.json](OBSERVER_RECEIPT.json) |
| `adversary_probe.py` | 2700 exact sector-entropy fixtures; 400000 passive Champernowne digit comparisons in bases 2,3,10,16; 4 detected mutations | [ADVERSARY_RECEIPT.json](ADVERSARY_RECEIPT.json) |
| `arithmetic_probe.py` | 29520 signed-frequency checks, 300 rational smoothing models, 112 mixed-tail intervals, 448 common-correction intervals; omitted-degree mutation rejected | [ARITHMETIC_RECEIPT.json](ARITHMETIC_RECEIPT.json) |
| `source_probe.py --mode all` | Original zero-seeded BBP recurrence; 16 fresh collision rows; exact controls and completed digits | [SOURCE_RECEIPT.json](SOURCE_RECEIPT.json) |
| `independent_source_probe.py` | Independent series enclosure certifies 24536 ordered pairs, zero ambiguous pairs, and all 16 completed digit frequencies on the principal shell | [INDEPENDENT_SOURCE_RECEIPT.json](INDEPENDENT_SOURCE_RECEIPT.json) |
| `certificate_probe.py` | All 16 energy normalizations; exact rational exponential inequality; 2159-error transfer; stronger 14249-error support baseline; false bound rejected | [FINITE_CERTIFICATE.json](FINITE_CERTIFICATE.json) |

The observer probe does not prove Borsuk-Ulam, the adaptive external theorem,
or the all-encoder statement by enumeration. Those are paper arguments with
explicit classical/external inputs. No Lean project was built in this round.

## Primary source arithmetic

The primary implementation constructs a common odd denominator and exact
integer residues from all four original signed poles, with literal U_0=0.
Its maximum source index is 32786. The denominator has 283867 bits and SHA256

`6ba5009c8ce1418c1c83b2a27e96d60d72e8757847c6c7c230ac9252912ff50f`.

Controls cover 1116 aligned-cell fold supports, 576 lag gcd cases, 384
adjacent-return identities, 492 circular pair-counter models, 128 independently
certified completed words, 128 Fraction recurrence terms and 16 fresh source
subset comparisons with a separate bisect counter. The count includes ordered
pairs, ties, wraps and every diagonal. Source sign, seed and locked-orbit
controls are retained in the script. No pi-digit file is an input.

The new shells B=8192 and 16384, primary d=16,p=4,a=0, secondary d=p=1,a=0,
and L=1,2,3,4 were declared before inspecting their results. They are fresh
relative to this construction and the parent table, not independent random
samples or a claim that the repository has never computed those positions.
All sixteen pair counts survive replacing the old independent-tail guard
with the tighter shared signed-tail guard. The d=16 finite entropy lift is
vacuous and is reported that way. The corrected H-family is only calibrated
on small exact models; it was not run on these large source shells.

The displayed decimal delta values in SOURCE_RECEIPT are descriptive. The
promoted finite predictor certificate is justified separately by exact
rational predicates in certificate_probe.py, with no reliance on rounding
of a logarithm or square root.

### Performance failure retained

The first large source attempt was explicitly interrupted before producing
a result. Constructing a fresh reduced Fraction from very large residue
integers at every completed-digit test incurred unnecessary repeated gcds.
The correction uses exact cross-multiplied integer comparisons for the same
inequalities. The final script then completed and produced SOURCE_RECEIPT.
The aborted attempt produced no final JSON; its retained
[source_run_interrupted.log](validation/source_run_interrupted.log) is empty.
No scientific conclusion or pass is credited to that interrupted run. The
manifest hashes the final delivered source, not the discarded intermediate
bytes. The completed raw output is identical to SOURCE_RECEIPT and is not
duplicated as another independent result.

## Method-separated source oracle

The independent script sums the defining four signed BBP series directly
to 32808 hexadecimal places. It then extracts completed phases on a
32-hexadecimal-place grid and separately sums 32 future-tail terms at each
time. It does not import the primary script, construct its common denominator,
or use its forward state recurrence. Both methods necessarily share the BBP
identity and the signed-tail mathematics; that shared provenance is explicit.

The exact uniform pair-distance error is `524/16^32`. A bisect-window
counter, calibrated against brute force in 72 fixtures, returns 24536 at
both enclosing radii. Consequently the count is exact, with no ambiguous
pairs. It gives normalized energy `3067/512` and independently certifies
the full completed digit vector

    [1073,1026,1040,994,1019,1028,980,1062,
     1027,1035,1046,1036,966,1028,994,1030].

The principal replayed this second implementation and compared the full
vector, count and energy to the primary receipt. A same-model colleague
authored it without importing the primary implementation; this is method
separation, not an independent institution or an externally blind referee.

## Baseline comparison and final scope

A two-state deterministic time-homogeneous forecast uses at most two output
symbols. The two largest certified frequencies are 1073 and 1062, so the
simple support argument gives at least 14249 errors. The new collision
transfer gives 2159 and is strictly weaker on this finite example. The
result validates quantitative composition, not an improved finite arithmetic
bound. Both are statements about one shell and a precisely bounded observer.

The final paper audit also narrowed the admitted ball, report continuity,
finite-transcript capacity, non-eventual-periodicity, rational-seed control
and signed completion hypotheses. The hash manifest and local-link check
refer to the final delivered files. R0, base-16 pi normality, completed Weil
positivity and RH remain OPEN. There is no all-large-shell certificate,
physical boundary-motion claim, global manifold theorem or new proof-kernel
authority.

## Reproduction commands

Run the required root gates above, then from the repository root:

```sh
python research/2026-12-03/curvatura_source_defect/observer_probe.py
python research/2026-12-03/curvatura_source_defect/adversary_probe.py
python research/2026-12-03/curvatura_source_defect/arithmetic_probe.py
python research/2026-12-03/curvatura_source_defect/source_probe.py --mode all --output research/2026-12-03/curvatura_source_defect/SOURCE_RECEIPT.json
python research/2026-12-03/curvatura_source_defect/independent_source_probe.py
python research/2026-12-03/curvatura_source_defect/certificate_probe.py
```

The exact source run has large-integer memory costs. Use `--mode controls`
for its small controls only. The independent oracle's elapsed-time field
is display metadata and varies on replay; its exact counts and mathematical
bounds are deterministic. MANIFEST.json excludes itself to avoid a
self-referential hash and records final artifact hashes, not an assertion
of truth.
