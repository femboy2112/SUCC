# Validation record and reproducible controls

This is an additive research packet. The original source, runtime, tests,
workflows and archives are unchanged. Universal claims rest on the written
proofs and explicitly cited imports. Finite probes validate implementations,
source signs, normalizations and countermodels; they do not certify pi normality
or an effective onset for the asymptotic current-chart estimate.

## 1. Four executed exact probes

| Program | Method and representative checks | Archived output |
|---|---|---|
| `spectral_birth_probe.py` | 99 literal Fraction steps; 47 actual gluing identities; 36 direct pushforward histograms; 2,864 exact cyclotomic coefficients; 37,600 unique birth and 37,600 transported-phase checks; 188 orthogonal energy sums | `spectral_birth_receipt.json` |
| `birth_audit.py` | Separate direct signed-measure construction: 8,984 pushed atoms; 6 full Duhamel identities; 152 cyclotomic characters; 12 direct Bernoulli birth norms; 14 orthogonality products; 4 full-screen energies; 3 exact conditional variance decompositions | `birth_audit_receipt.json` |
| `rails_probe.py` | 1,025 literal source steps; 3,840 authenticated carry vertices; 522,240 balanced and 491,520 independent channel images; 710,022 exact Green histogram pairs; 64 rigorously certified completed digits with no ambiguous floors | `rails_receipt.json` |
| `entropy_probe.py` | Exact rational prime-log vectors: 49 each conditional balances, observer corrections, carry decompositions and transcript identities; 24,256 carry equations; 257 literal Fraction steps; 224 CRT proxy checks; 13 closed-form controls | `entropy_receipt.json` |

All four programs completed successfully with assertions enabled. The
integration checked that the archived program bytes equal the executed bytes.
No assertion uses a floating approximation to certify an entropy identity,
Fourier cancellation, digit floor or Green norm. Human-readable decimal energies
and bit values are rounded diagnostics of exact values.

The spectral program rejects wrong birth indices, wrong current signs and the
wrong transport multiplier. The rail program rejects every tested carry-drop
case and 400/480 missing-source-offset equations. It also checks exact
projection/transport cutoffs, reversible history, finite forgetting, and
indistinguishable finite prefixes with normal and nonnormal continuations.
These continuation controls are not alternative authenticated BBP futures.

The independent birth audit constructs and pushes finite measures before
testing the Fourier prediction; it does not construct them from that prediction.
Its variance controls include a known zero lock. The information controls
include both a complete lock and extensive coupling with uniform output.

Plans declared before the corresponding executions are retained in
`ROOT_PROBE_PLAN.md`, `RAIL_PROBE_PLAN.md`, and `INFORMATION_PROBE_PLAN.md`.
Detailed reports are in `FINITE_PROBES.md`, `INFORMATION_VALIDATION.md`, and
`HISTORY_BIRTH_AUDIT.md`. No optional broad test rerun was added for formatting.

### Executed code hashes

| Program | SHA-256 |
|---|---|
| `spectral_birth_probe.py` | `61f01ad767a930835cee520e7a57e239547d9d7714cf2cd630bd7e656a4908ea` |
| `birth_audit.py` | `a62abf7a8ffeb711f2996045805ed82e275552a7a87e869b6424f71ecbf506af` |
| `rails_probe.py` | `28120d0353d0ac4e52ab367d5a42424be56a94db5a0dcf96591491e317fdd67c` |
| `entropy_probe.py` | `2688a8f93a498bdc5922d72449e1cf8956b58b2404b34c9807361abce709452f` |

## 2. Replay without overwriting the archived receipts

From the repository root, with Python 3 and assertions enabled:

```sh
disintegration_packet=research/2026-12-09/principia_disintegrationis
disintegration_out=$(mktemp -d)
python "$disintegration_packet/spectral_birth_probe.py" --out "$disintegration_out/spectral_birth_receipt.json"
python "$disintegration_packet/rails_probe.py" --out "$disintegration_out"
python "$disintegration_packet/birth_audit.py" --out "$disintegration_out" --target "$disintegration_packet/spectral_birth_probe.py"
cp "$disintegration_packet/entropy_probe.py" "$disintegration_out/entropy_probe.py"
python "$disintegration_out/entropy_probe.py"
```

The entropy program deliberately preserves its executed byte sequence and
writes `receipt.json` beside its copy. The archived corresponding output was
renamed `entropy_receipt.json`; its contents are unchanged. All four probes
use only the Python standard library. The direct birth audit's `--target`
records the hash of the spectral implementation under audit.

## 3. Repository gates

The required suite was launched **once**, in parallel with the additive paper
work, using the inherited runtime/test tree. It was not restarted for new
Markdown files. The final catalog and artifact checks apply to the assembled
packet. Gate commands:

```sh
python scripts/verify_provenance.py
python -m unittest discover -s tests -p 'test_*.py'
python scripts/observer_foundations_probe.py
python scripts/ordinal_succ_report_probe.py
python scripts/build_math_memory.py --check
```

The provenance verifier passed: 72 entries, 17 byte-identical research archives,
55 mechanical namespace migrations; frozen source commit
`ba075348b7bcc66d938b3e0ca96c26e95bba340a`. Observer foundations and ordinal
reports also completed successfully. Their mathematical boundaries remain
those printed in the raw reports; exit zero does not promote unresolved
positivity or normality claims.

Final full-suite and catalog outcomes are recorded in `validation_receipt.json`
with their actual output logs. The suite includes expected adversarial fixtures;
an intentionally stale temporary catalog message is not by itself a test
failure. The final unittest summary and process exit determine that gate.

## 4. Review and hosted CI scope

The root read the full chart and transfer derivations and checked the primary
Bourgain–Chang theorem/conditions. A separate information derivation audited
the complete current-chart proof. A finite-measure derivation reviewed the
history and spectral births. The final arithmetic pass verified H5–H7's limit
quantifiers and transport direction. Final synthesis review corrected the
distinction between current-record length and hexadecimal digit-word length.

These are same-model collaborators, not independent external referees. They
did not add duplicate full-suite runs or infer an arithmetic theorem from probe
agreement. No proof-assistant check of the new paper theorems was performed.

Parent #822 at `b176eb20da6843a4adcc360862988fed712c1a60` was observed with all
four pull-request workflows successful before this publication. Those results
belong to the parent, not this new commit. This packet is intended for one
grouped branch commit and a draft PR stacked on #822. Any newly triggered
hosted workflow is reported by its actual state after publication; no future
success is predeclared in this artifact.

## 5. What remains outside the certificate

The finite receipts do not establish the asymptotic chart exponent's numerical
onset, a growing-depth Shannon entropy law, a source-specific upper bound on
the net information cost, chronological signed-current cancellation, pi
normality, or a physical quantum/gravitational interpretation. The new chart
estimate is a paper derivation relative to its declared classical input.
The source-frequency estimate in README section 8 remains the next arithmetic
obligation.
