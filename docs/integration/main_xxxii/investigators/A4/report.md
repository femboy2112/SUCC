# A4 report: foundations and genealogy of Observational SUCC (main 58fc90ef)

Outputs in this directory:
- `claims.jsonl`: 75 claims (33 read_full, 40 read_statement, 2 machine_only)
- `edges.jsonl`: 43 edges
- `genealogy.md`, `dictionary.md`, `coverage.json`, `checkpoint.md`
- `receipts/`: exact recheck scripts and their outputs

Audited status counts:

| Status | Claims |
|---|---|
| CLASSICAL | 40 |
| ORIGINAL_PROVED | 13 |
| REFUTED | 6 |
| PHYSICAL_INTERPRETATION | 4 |
| UNCHECKED | 4 |
| EXACT_FINITE_CERTIFICATE | 3 |
| REDISCOVERY | 3 |
| CONJECTURE | 1 |
| CONDITIONAL | 1 |

22 rows disagree with the repo label.

## 1. Principal results

1. **The foundational core is one elementary theorem, kernel-checked early and restated often.** The theorem is "a report or action descends through a quotient iff the kernel pair is respected, and the image of two reports is their coarsest common refinement". Its appearances:
   - O44/O50–O52 (Oct 10, `research/2026-10-10/MODEL_DEPENDENT_OBSERVER_TRAPS.md:89–197`, PR #6).
   - O210–O222 (Oct 11, PR #22).
   - `formal/EODCS_CausalDescent.lean:56,88,153` and `EODCS_NerodePlateau.lean:84` (Oct 13, PR #46).
   - `InstituteCausal.lean:36` (#178) and `FutureSafeForgetting.lean:46` (#179) (Oct 18).
   - `RealityPin.lean:128` (Oct 22, #244).
   - PO-Q1 (Nov 13, #619; this one cites FSF.lean).
   - CNJ-01 (#887), CP-03 (#905), DAEMONIS (#911) and UC-01 (#926) (Dec 11–14).

   The Dec CUCC layer (`docs/CUCC.md`, CONIUNCTIONIS, COMPLETIONIS, DAEMONIS, UNITATIS) cites none of the Lean files, O210–O222 or Principia Observatoris (grep count 0). The mathematics is sound and essentially classical: Moore/Nerode minimization, image factorization and behavioural equivalence. Its *formal* authority in this repository predates the CUCC name by two months.
2. **The foundations are honestly scoped.** Every physical premise (O01, the AIC authorial axiom, objective observer = complete CUCC) is labelled as a premise or author direction. The positivity firewall (O12/O24; METHOD.md) holds in every era I sampled.
3. **Formal tree (static scan, `receipts/lean_audit.json`).**
   - 88 `.lean` files, 793 theorem/lemma declarations.
   - **0 `sorry`, 0 `admit`, 0 user `axiom`/`opaque`.**
   - 27 files import Mathlib.
   - Toolchain pin is `leanprover/lean4:v4.14.0` at the root and in every sub-project except `formal/obstruction_synthesis`, which uses v4.19.0.
   - Every file except `formal/scott_omega/*` is referenced by a workflow.
   - Kernel acceptance is a hosted-CI fact. It was not replayable here because no Lean toolchain is available.
   - Formal *authority* in the Level A/B/C/D sense rests on a single approved digest (`observational_succ/_formal_catalogue.py:13–15`), which covers the mathlib bridge, Cloud Schur and slope projects. The foundational EODCS/Institute/FSF/RealityPin/PrincipiaAncestral/ObservatorisQuantale theorems are CI-kernel-checked but not admitted.
4. **Exact rechecks passed** (`receipts/`):
   - GA-38 affine parity formula: 6,135,954 cases, 0 failures. FUCC reverse consistency and one-step norm √2 also checked.
   - O12 det −192; b(pq); the E₁/digamma identities; the UC-02 chain rule; the defect-operator identity I−(ST)*ST=D_T²+T*D_S²T.
   - CP-05 backward coverage lemma (n ≤ 2·10⁵).
   - FD-01 CRT unique-correction iff (2610 cases).
   - SO-02 alternating projections c^{2k−1} (exact).
   - Galilean wave defect 2v(v−2) = −42/25.
   - HZ-05/HZ-11/HC-05 by argument.
   - The uncountable-cofinality stabilization step of the ordinal observer theorem.

## 2. Status disagreements (selected; full list in claims.jsonl)

| Claim | Repo label | Audit | Reason |
|---|---|---|---|
| CNJ-01 (`research/2026-12-11/principia_coniunctionis/CORE.md:3`) | PROVED LOCAL | REDISCOVERY | Same as EODCS `observation_pair_universal` and kernel-pair descent (Oct 13 Lean); its \|R\|−1 bound is weaker than O582's n−b |
| CP-03 (`research/2026-12-12/principia_completionis/README.md:17`) | DISCLOSED | CLASSICAL | The same math is labelled PROVED LOCAL in CNJ-01: inconsistent labels for one fact |
| UC-01 (`research/2026-12-14/principia_unitatis_cucc/CUCC_FOUNDATIONS.md:9`) | DISCLOSED | REDISCOVERY | Dual of O212 (Oct 11) plus the descent theorems above; sound |
| DAEMONIS safe forgetting (`docs/CUCC.md:346`) | DISCLOSED | REDISCOVERY (CLASSICAL) | Paper restatement of `FutureSafeForgetting.lean:46` / PO-Q1 |
| CP-05 coverage lemma (`principia_completionis/README.md:37`) | inside an OPEN row | CLASSICAL, proved | A complete correct proof is buried in an OPEN row |
| O03, O07, O38, O43, O52, GA-38, GA-45, HC-05, SO-02, FD-01, `RealityPin` decoder theorem | PROVED LOCAL | CLASSICAL | Textbook content (Kraus, Dirichlet log, radius of convergence, Terras/Lagarias, Kayalar–Weinert, CRT decoding); correct, not novel |
| O15, O35 | REFUTED as inference | PHYSICAL_INTERPRETATION / policy | No counterexample receipt is possible; these are governance rules, not refutations under METHOD.md |
| `formal/scott_omega/*` (`5c32bc9f`) | "Lean kernel check" | UNCHECKED | 11 `native_decide` (adds `Lean.ofReduceBool`) and no workflow or checker references them |
| GA-46 (`docs/CUCC.md`) | PROVED LOCAL decomposition | CONDITIONAL / criterion | Equivalence to Collatz rechecked by reasoning; the W* identification is not re-proved here |

## 3. Gaps and unpaid assumptions

- **Objective observer = complete CUCC** is an AUTHOR-DIRECTED designation (CP ledger), not a theorem. Its universal completeness on any native carrier is OPEN (CP-03 row).
- **AIC authorial axiom** (`docs/AXIOM_OF_INFORMATION_CONSERVATION.md`) has no proof by design. Its universal "omissions must later spoil predictions" corollary is correctly REFUTED (persistent hidden register).
- **External RH claim.** `docs/integration/main_xxx/CLAIM_AUDIT.md:117–130` and FOUNDATIONS §10 rely on an *external* Lean RH proof dated 2026-11-20 to reinterpret older "RH open" lines. It is unverified here (UNCHECKED). No SUCC claim depends on it, but the reinterpretation of historical text does.
- **FUCC compression to positive integers.** FUCC_w implicitly needs the compression to N_{>0} to kill (Ay−c)/B ≤ 0. This is implicit in E_B^* acting on H, but CUCC.md's prose ("when B divides Ay−c") omits it.
- **No physical realization.** No physical realization of any observer construction is claimed. Every row is consistent with this.

## 4. Circularities

None found in the foundational layer. Status labels never cite their own consequences. The only near-circularity is documentary: the Dec CUCC packets cite each other (CNJ → CP → UC) as their foundation while the earlier independent proofs go uncited. Mathematically this is a non-issue, since the proofs are self-contained.

## 5. Duplicates and collisions

- Bare claim prefixes collide across packets (GA, NS, FW, RE, UZ, PA, CH, MM, PV, FP, …). The repo already mandates path-qualified IDs (`docs/CLAIM_LEDGER.md` Main XXX/XXXI headers).
- PH- prefix collision (Profinite Hilbert vs Prime Form Heat; Main II message).
- "Atlas" overload and duplicate type names: `FiniteDynamics`, `DescentError`, two Beck–Chevalley classes (`docs/CATEGORICAL_OBSERVER_ATLAS.md` collision section).
- "Hilbert" has four senses (dictionary.md).
- **Content duplicates** (the descent theorem family, ≥9 restatements) are listed in genealogy.md under "Buried results".

## 6. Bridges found

- EODCS/Institute/FSF Lean ⇄ CUCC contract: equivalent_to edges. They let the CUCC "common refinement / descent / safe forgetting" rows cite kernel-checked authority today.
- O212 restricted-Yoneda faithfulness ⇄ UC-01 arrow faithfulness, as dual criteria.
- `cover_descent_iff_holonomy_fixed` (Lean, Oct 13) ⇄ the DAEMONIS anchor-control / UA-02 edge-memory holonomy.
- O37 TV data processing → UC-02 retrievable/lost split → AIC virtual-loss identity: one chain-rule lineage.
- O43 factorial jet (Oct 10) → CP-03 eventually-zero/all-ones countermodel: the same "compatible ω-data with no realization" phenomenon.

## 7. Frontier statement (foundations)

What is proved or classical: finite observational descent, coarsest common refinement, terminal quotient relative to a declared test family, finite information ledgers (chain rule, Bayesian reverse, defect ledger), and the ordinal stabilization theorem.

What is open:
- universal completeness of the objective observer on any native infinite carrier (CP-03);
- the physical implementation of any joint probe;
- a source-derived positive Weil form (O33, unchanged since Oct 10);
- the Collatz-equivalent criteria GA-44/46/47 and XC-03.

The foundational theory is complete as finite mathematics. Its open content lies entirely in the applications.

## 8. Recommended canonical destinations

- Add a "Formal predecessors" paragraph to `docs/CUCC.md` §"One event and three reports" and §"Safe forgetting". It should cite:
  - `formal/EODCS_CausalDescent.lean:56,88,153`
  - `formal/EODCS_NerodePlateau.lean:84`
  - `formal/InstituteCausal.lean:36`
  - `formal/FutureSafeForgetting.lean:46`
  - `docs/principia_observatoris/01_source_observer.md` PO-Q1
  - ledger O44/O50–O52, O210–O222, O580–O583
- Replace the |R|−1 bound with O582's n−b.
- Cite `formal/RealityPin.lean:128` and O50 in the AIC "Mathematical contract".
- Split the CP-05 coverage lemma out as its own proved row in `docs/COLLATZ_FRONTIER.md`.
- Gate `formal/scott_omega` in CI or relabel it as compiler-evaluated (`native_decide`).
- Harmonize CNJ-01 and CP-03 labels.

## 9. Open questions

1. Does any Dec packet *strengthen* the Lean descent theorems, for example the stochastic descent condition in UC-01 or the compactness surjectivity? If so, those increments should be isolated as the genuinely new rows.
2. Is the GA-46 identification W*(P,Q₀)=∏B(ℓ²Γ) correct on every component, including possible divergent-orbit components? A proof audit is still needed.
3. Should Level-A formal admission be extended to the foundational EODCS/FSF/Institute files? That would make the foundations formally authoritative rather than only CI-checked.
4. The external RH status claim needs independent verification by whoever relies on FOUNDATIONS §10.
