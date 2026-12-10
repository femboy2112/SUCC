# Validation, provenance and review record

## Reproducible environment and scope

The packet is additive to `048920ba0355d5bbef4f283d35471b1eaef06540`
(draft #786) on `research/principia-embedding-three-sectors-2026-12-09`.
Only files below `research/2026-12-09/principia_embedding/` are added.
The original arithmetic source, archived originals, existing tests and
canonical claim ledger are preserved. Sibling #784 and #785 were read-only
donors with the exact pins in the packet README.

Executed environment: Python 3.12.16, SymPy 1.14.0, mpmath 1.3.0.
The required repository suite uses `PYTHONPATH=.` for this checkout; the
four new research probes are separately executed scripts. Passing the
existing suite does not itself validate a new mathematical theorem.

## New research probes

Run these commands from the repository root:

```sh
python research/2026-12-09/principia_embedding/gravity/gravity_probe.py
python research/2026-12-09/principia_embedding/observation/interface_balance_probe.py
python research/2026-12-09/principia_embedding/arithmetic/probe.py
python research/2026-12-09/principia_embedding/symplectic/probe.py
```

Gravity and symplectic scripts write their own adjacent receipts. For the
observation and arithmetic scripts, redirect stdout to their adjacent
`interface_balance_receipt.json` and `receipt.json`, respectively. Every
receipt embeds the final script's SHA-256; root compared that value to the
actual file bytes. All four final probes must have status PASS and exit code
zero before publication. The root replay summary is
[probe_replay.json](validation/probe_replay.json).

| Module | Method and calibration | Full local record |
| --- | --- | --- |
| Gravity | 83 exact symbolic assertions; full 3D metric-to-Ricci computation, three complete field-equation solutions, Ward exchange, missing radius and wrong-sign mutants | [gravity validation](gravity/VALIDATION.md) |
| Observation | Exact finite-field enumeration, adaptive raw trajectories versus branch reconstruction, reversible carrier and reaction memory, wrong-source/forgotten-record/reset controls | [observation validation](observation/VALIDATION.md) |
| Arithmetic | Original zero-seed rational charts, state/input cycles and transients, exact formal phase identities, current split and coherent-lock/saturation controls; floating displays labeled separately | [arithmetic validation](arithmetic/VALIDATION.md) |
| Symplectic | 16 symbolic checks, 972 pointer histories, 648 altered-seed controls, 36 neutral-carry matches and three reaction-rank fixtures | [symplectic validation](symplectic/VALIDATION.md) |

The arithmetic finite replay uses a support-admissible finite H, and does
not claim numerical certification of the asymptotic RV/WC constants or onset.
The exact formal phase identities are identities of rational phase measures;
floating overlap displays are not interval certificates. For the gravity
controls, the potential is a declared comparison theory, not an inferred
physical law for the arithmetic carrier.

## Required repository gates

The actual gate outputs are preserved in `validation/`.

| Command | Observed result |
| --- | --- |
| `python scripts/verify_provenance.py` | PASS: `SOURCE_PROVENANCE_VERIFIED` |
| `python scripts/observer_foundations_probe.py` | PASS: `OBSERVATIONAL_SUCC_FORMAL_FOUNDATIONS` |
| `python scripts/ordinal_succ_report_probe.py` | PASS: `FINITE_ORDINAL_SUCC_SECOND_ORDER_WEIL_PROBE` |
| `PYTHONPATH=. python -m unittest discover -s tests -p 'test_*.py'` | PASS: 15,092 tests in 1226.901 seconds, two skips |

Root also checks new Markdown local links, the final file manifest, each
embedded probe hash, and `git diff --check`. These are artifact integrity
checks rather than extra mathematical evidence. Publication readback compares
the exact Git tree, branch head and PR file list with the reviewed packet.

## Proof review and substantive corrections

The modules were developed by parallel same-model collaborators. Root read
the finalized proofs, independently reconstructed the gravity null/isotropy
identities, read the inherited RV-05/06 and WC current hypotheses, and replayed
the final probes. The arithmetic agent also varied the circle action and
checked the gravity horizon proof and scalar comparison solutions. These
are different decompositions of the calculation, with shared provenance;
they are not independent external referees or a blind model ensemble.

Two compatibility corrections were material:

1. **Complete T versus protected source coordinate.** The first observation
   capacity theorem requires the entire T state fixed. A talisman reaction
   register can retain a distinction missing from O and current R. The final
   OI-05 identity includes `H(Z | O,R,tau)`, and the probe includes a fixed-O
   reversible swap, return-channel mutant and sharp minimal completion. The
   protocol labels this extension as an audit refinement after the first run.
2. **Canonical domain and boundary.** The nonlinear feedback lift requires
   `c-mu nu!=0`. Its singular boundary is now an explicit rejected control.
   The source-seed character averaging statement explicitly requires an
   integer nonzero harmonic, and the open-sector incoming carry remains
   distinct from the neutral incoming-zero construction.

The integration review also made the fixed initial observer/reaction states,
the initial condition `x_0(s)=s`, and the WC support margin explicit. No
arithmetic source boundary was altered to obtain an easier finite outcome.
When source bytes change during development, their receipt is regenerated
and root replays the final bytes; earlier receipts are not relabeled as final.

## Limits of certification and next discriminators

- Universal claims rest on the displayed proofs and their stated hypotheses.
  Finite enumeration and symbolic checks challenge specific identities and
  controls; no claim is kernel-formalized in this packet.
- The finite information model has exact noiseless field-valued states and a
  declared comparison family. It supplies no gravitational area law or
  thermodynamic work normalization.
- The canonical source instrument preserves the arithmetic coordinate but
  does not supply a globally positive physical energy on unrestricted momenta.
- The gravity obstruction concerns stationary neutral radial scalar matter on
  a particular spacelike-circle lift. It leaves explicitly named alternative
  matter and geometry hypotheses outside its conclusion.
- The arithmetic bound concerns a specified autonomous finite-state interface
  on terminal depth, with every external refresh segment paid. The full
  selected complementary current still has no vanishing bound.

The next constructive gravity discriminator is a source-derived dynamical
matter action with retained reaction and full field equations. The next
arithmetic discriminator is an analytic estimate on the selected residual or
an admissible all-shell complement approximation within the observer budget.
Neither is replaced by a physical analogy or a finite fitted example.
