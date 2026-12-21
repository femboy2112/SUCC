# Validation and limits

## Checkout and provenance

Fresh single-branch checkout of public SUCC `main` at `58fc90ef24ef75d0dd070b023979db06a1524b5d` (Main XXXI, PR #932), separate research branch. `AGENTS.md`, `CONTRIBUTING.md`, `docs/METHOD.md`, canonical CUCC, geometry and EHHS/PONTIS frontiers, and operative Main XXX/XXXI claim boundaries read. Source pins of the direct inputs at that base:

| Path | Git blob |
|---|---|
| `docs/CUCC.md` | `152601bdcdb4c2b75b40e8178c467f138cda2dc8` |
| `docs/EHHS_PONTIS_FRONTIER.md` | `e8db566b85a93f8c2a880965d10282db607ae14d` |
| `research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md` | `0d35ab0bca3c26e6451655be0c94f81efb71279b` |
| `research/2026-12-11/principia_caloris/THEOREMS.md` | `538c21f784bc6542e34b525d661985d462db4e57` |

No imported theorem, archived original or its manifest is changed. Two canonical docs gain additive, labeled links/status summaries only; all previous statuses/editions are unchanged. Publication authorized to a new research branch and draft PR only (no merge or release).

## Actual executed checks

Python 3.12.16; SymPy 1.14.0; NumPy 2.3.5; SciPy 1.17.0; Node v24.24.0.

| Command (repo root unless stated) | Outcome |
|---|---|
| `python scripts/verify_provenance.py` | rc 0 both clean base and modified checkout; 72 items, 17 byte-identical archives, 55 mechanical migrations. |
| `python scripts/observer_foundations_probe.py` | rc 0 before and after. |
| `python scripts/ordinal_succ_report_probe.py` | rc 0 before and after. |
| `python -m unittest discover -s tests -p 'test_*.py'` | Started on clean base before additions. Deliberately interrupted (rc 130) after 1706 visible dot progress markers with unrelated Python invalid-escape SyntaxWarnings and no displayed failure/error marker in the progress run. The large root suite (approximately 14.9k syntactic test methods, not an enumerated total) did **not** finish; not claimed green. Full post-edit suite not run to completion. |
| `python -m unittest discover -s tests -p 'test_native_causal_spectral_phase_space.py' -v` | 7 tests passed in 9.107 seconds in the final focused run, including independent symbolic differentiation and rational receipt replay. |
| `(cd research/2026-12-11/principia_caloris && python probe.py)` compared with `probe_receipt.json` | rc 0; byte-identical deterministic donor receipt, 59 original checks. |
| PONTIS `node bridge_probe.js`, `node quantum_probe.js`, `node source_probe.js` from donor directory | All three executed rc 0; recursive replay comparisons to preserved receipts gave bridge 15 and quantum 13 exact leaves, source 134 exact and 385 numeric leaves (absolute/relative tolerance 1e-10), zero discrepancies. Donor receipts unchanged. |
| `python scripts/native_causal_spectral_probe.py` | rc 0; exact rational values saved in `receipt.json`. |
| `python scripts/native_dilaton_characteristic_probe.py` | rc 0; six paired floating numerical grid rows saved in `dilaton_numerical_receipt.json`, separate from exact proof. |
| `git diff --check` and local relative Markdown paths | No whitespace errors or missing local paths in new packet when checked. |

No hosted CI completion is claimed; no Lean proof or independent human referee. External citations used at abstract/source level where indicated; no claim of full 2026 preprint reproducibility. No long-running local process promised.

### Exact finite scope

The rational program executes 288 stationary component cases, 48 same-flux alias cases, 8 geometry/flat controls, 21 rational interior samples, 16 seam cases, 36 conformal-jet checks, 4 finite retarded response checks and 6 hostile mutations. Counts are grouped cases, not a count of independent proofs. The stationary source is the fixed native metric, not arbitrary generated arithmetic. Grades 17 and 31 are additional unfitted tests. The symbolic tests separately differentiate the lapse, trace/conservation, Schwarzian chain, mass-surface identity, endpoint limits and nonlinear dilaton constraint propagation. Both methods share the model and anomaly law. The PHAS-09 existence argument is the proof; the numerical test below is not its certificate.

### Numerical PHAS-09 scope

The optional program solves the two mixed nonlinear equations for the *same native dilaton potential* by numerical inversion of x(y) and a characteristic cell update. It uses declared smooth input traces with the native corner orientation, same initial dilaton and derivative, and ingoing chiral rates 1 versus `kappa_H^2`. It does not impose the two interior null constraints in the march; they are instead independently measured by centered finite differences. With G_2=0.25, hbar=1 and private model coordinate units, the observed emitter residuals were:

| grade | grid | max abs C_u | max abs C_v | emitter minus equilibrium corner Phi |
|---:|---:|---:|---:|---:|
| 2 | 16 | 2.1763e-5 | 3.0687e-7 | 6.30673e-7 |
| 2 | 32 | 5.8345e-6 | 8.0751e-8 | 6.30672e-7 |
| 2 | 64 | 1.5105e-6 | 2.1107e-8 | 6.30672e-7 |
| 3 | 16 | 3.4544e-5 | 1.8426e-7 | 2.29871e-7 |
| 3 | 32 | 9.2519e-6 | 4.8573e-8 | 2.29871e-7 |
| 3 | 64 | 2.3934e-6 | 1.3279e-8 | 2.29871e-7 |

The nonzero interior corner sigma contrasts also persist under refinement (about -2.405e-8 and -1.493e-8 respectively); this is a numerical indication of a geometry response, not a certified invariant, because gauge is fixed and error is not bounded rigorously. The ray Phi contrast is dictated by the prescribed exact characteristic constraint, so by itself it is not evidence of correct interior evolution. The independently measured interior residuals and converging corner contrasts are the nontrivial implementation checks. Full precision and both preparation states are in the receipt. No physical scale fitted and no continuum error bound inferred from refinement.

## Boundary and next test

Local nonlinear conformal/dilaton existence plus a strict signed ray response are proved for the QS-05 model only. The next independent falsifier is solving the regular future-horizon/outer-end matching problem with a nonstationary chiral preparation while retaining the same potential and causal marks; measure both constraints and state regularity rather than just net luminosity. For four-dimensional EHHS, compute the actual absolute renormalized polarization and calibrated retarded kernel/constraints separately. Global semiclassical evaporation, physical horizon-area/entropy normalization, a 4D causal–spectral phase space, GR/QM equivalence, ER=EPR and quantum gravity remain OPEN. No new result needs the Collatz-counterexample weight `W_E`.
