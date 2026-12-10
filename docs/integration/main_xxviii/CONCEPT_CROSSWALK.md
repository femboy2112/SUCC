# Main XXVIII — concept & dependency crosswalk

**Purpose.** A single coherent map of the integrated programs, organised by mathematical
dependency and common object rather than by donor PR. This is the machine-side companion to
the human-readable library at the published wiki
(`github.com/femboy2112/SUCC/wiki`, revision `6a00251`). The repository stays AI-optimised;
the wiki carries the prose exposition. Repository main: `40a20286` (Main XXVIII).

Status labels are inherited verbatim from the corpus: **CLASSICAL / PROVED-LOCAL /
CONDITIONAL / TESTED / OPEN / REFUTED / DEFINITION / MODEL**. No label is strengthened here.
Standing frontier (unchanged by this integration): **base-16 π normality, RH, general
physical ER=EPR, and quantum gravity are OPEN.**

---

## 1. The spine (what everything hangs on)

```
Observational ontology  (reality / carrier / observer / record / model)
        │  supplies the "finite embodied observer" and the authentication discipline
        ▼
Arithmetic of the source  (SUCC additive · FUCC multiplicative · Gamma seed)
        │  realised on the authenticated four-pole zero-seeded BBP recurrence
        ▼
The selected signed sum  (Weyl gate  Σ e(h·x_t) = o(N),  CLASSICAL equivalence)
        │  reduced, on the original seed, to one fixed-width carry inequality
        ▼
TARGET PS  (OPEN)  ── necessary AND sufficient for base-16 π normality (PROOF_SPINE Step 6, CONDITIONAL theorem)
        ▲
   weaker OPEN rungs:  R0 ⇐ R1 ⇐ (CH) ⇐ (CH_k) ⇐ normality
   partial PROVED-LOCAL:  SP3 deficit ≥ 12 − 16 log 2  (sharp, INSUFFICIENT)
```

RH is a **separate** frontier reached from the same arithmetic/carrier layer through the
Weil-form program; **no proof-spine arrow has RH as a hypothesis or a conclusion**.

---

## 2. Program-by-program crosswalk

Each row: the program, its common object, what it depends on, its best established result
(with label), and its boundary. Human exposition in the named wiki pages; machine detail in
the named repo paths.

### 2.1 Observational ontology & epistemology
- **Common object:** a relational carrier `C=(X,A,O,R)` and an operational observer (a declared
  interaction/readout role).
- **Depends on:** nothing downstream; it is the foundation.
- **Established:** the hidden-fiber optimal-recovery / target-descent theorem
  `inf sup ‖Fx − g(Px)‖ = ‖F|ker P‖` (**PROVED-LOCAL/CLASSICAL** antecedents); the
  data-processing (antitone) law (**CLASSICAL**); information conservation as an **AXIOM/MODEL**
  whose universal "every omission spoils the same observer" form is **REFUTED** (corpse kept).
- **Boundary:** the four "zeros" (arithmetic / gauge-neutral / measurement kernel /
  absence-of-accessible-distinctions) are **not** universally identical; ω-limits are **ideal
  colimits**, not completed computation.
- **Wiki:** Reality-Carriers-and-the-Vacuum-Hierarchy · Zero-Is-Not-One-Thing ·
  The-Observer-and-the-Act-of-Observation · Knowledge-Volume-and-Identification ·
  The-Law-of-Inferential-Dichotomies · Causality-Horizons-and-Causal-Proximity.
- **Repo:** `docs/FOUNDATIONS.md` · `docs/AXIOM_OF_INFORMATION_CONSERVATION.md` ·
  `docs/CONTEXTUAL_ZERO_BACKBONE.md` · `docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md` ·
  `docs/principia_observatoris/`.

### 2.2 Arithmetic: SUCC/FUCC, the Gamma seed, authenticated BBP
- **Common object:** the additive successor `S_d`, the prime dilation `V_p` with braid
  `V_p S_d = S_{pd} V_p`, the Gamma seed defect `δ(x)=1/x−log(1+1/x) → log x`, and the
  authenticated four-pole recurrence `U_0=0, U_n=16U_{n−1}+r(n)`.
- **Depends on:** §2.1 (authentication discipline; the source must be the genuine BBP source,
  not a reference ensemble).
- **Established:** SUCC/FUCC duality and the factorial/Gamma reconstruction (**PROVED-LOCAL**);
  primary/complementary winding CRT split (**PROVED-LOCAL**); the Weyl reduction (**CLASSICAL**).
- **Boundary:** the log moat `|S_N(h)| ≤ N − O(log N)` (coeff 1/14) **normalizes to 1, not 0**
  — it is not `o(N)`. The actual source-selected winding **cannot** be replaced by its
  reference/CRT ensemble.
- **Wiki:** SUCC-FUCC-Duality-and-the-Gamma-Seed · Authenticated-BBP-and-Selected-Winding ·
  The-Pi-Normality-Program.
- **Repo:** `docs/PI_NORMALITY_FRONTIER.md` · `docs/PI_FRONTIER_CONTRACT.md` ·
  `docs/CLAIM_SUPPLEMENT_FACTORIAL_GAMMA_FUCC.md` · `docs/CLAIM_SUPPLEMENT_NATURAL_BBP_CARRIER.md`.

### 2.3 The π proof spine (the primary objective)
- **Common object:** the fixed-width (1/16) signed close-pair count on integer shells.
- **Depends on:** §2.2 (the selected signed sum) and §2.1 (finite-observer probe grammar from
  the Talisman quintet).
- **Established:** TARGET PS ⇔ base-16 normality (**CONDITIONAL** paper theorem, PROOF_SPINE
  Step 6); SP3 sharp deficit `≥ 12 − 16 log 2 ≈ 0.909` (**PROVED-LOCAL**, INSUFFICIENT).
- **Boundary:** **TARGET PS itself is OPEN**; R0/R1 are weaker and OPEN; a finite sweep certifies
  only an individual shell. Alternate typed routes (e.g. a sub-polynomial far sum at growing
  resolution) carry their own **UNRESOLVED** premises and do **not** replace TARGET PS.
- **Wiki:** The-Frontier-Ladder-R0-R1-and-TARGET-PS · The-Talisman-and-the-Epistemic-Loop ·
  The-Strategy-Yoneda-Bricks · The-Brick-Graph.
- **Repo:** `docs/principia/PROOF_SPINE.md` · `docs/principia/SELECTED_PAIR_ESTIMATE.md`.

### 2.4 The Gamma operator algebra & scoped ER=EPR
- **Common object:** `S, V_p, G=diag(n!)`, Gamma mirror `M_G(A)=(GAG^{-1})^{\mathsf T}`.
- **Depends on:** §2.2 (the same successor/dilation operators).
- **Established:** the mirror identity (**PROVED-LOCAL**, exact on its declared finite
  state/operator domain); the Type-I arithmetic thermofield, modular (Tomita) flow = Heisenberg
  automorphism, entanglement NPT witness (**PROVED-LOCAL / CLASSICAL** on a fixed background).
- **Boundary:** the ER=EPR correspondence is **model-level only**; the general physical theorem is
  **OPEN**; the multipartite pairwise-graph version is **REFUTED**; the mirror-state geometry is
  **not** the bridge Laplacian. Every "quantum" construction sits on a **fixed classical
  background** — no quantized metric, no quantum gravity.
- **Wiki:** The-Gamma-Operator-and-ER-EPR · Observer-Relative-Quantum-Mechanics.
- **Repo:** `docs/CLAIM_SUPPLEMENT_ARITHMETIC_ER_EPR.md` · `docs/MAIN_XXII_GAMMA_OBSERVABLES.md`.

### 2.5 Native Observational geometry / general relativity
- **Common object:** observational distance pseudometric → graph geometry → connection/curvature
  → a declared Einstein–Hilbert action.
- **Depends on:** §2.1 (observers and the reality/perception/computation triangle) and §2.4
  (the information/Fisher metric).
- **Established:** the extruded triangle as an exponential family with exact **negative Fisher
  curvature** (**PROVED**); the corner-curvature identity and exact Einstein–matter solutions
  (**PROVED-LOCAL**, classical); a native Einstein–Rosen bridge, nontraversable and globally
  hyperbolic on its declared domain (**PROVED-LOCAL**, classical).
- **Boundary:** Einstein's equation follows **only** from additionally postulating the EH+matter
  action; the matter is **inverse-designed**, not derived from the BBP source; the native matter
  system is **classical**; the raw gravitational contrast is **UNRESOLVED** numerically
  (~1e-13 under a stencil floor ~2e-6). Entanglement-derived geometry is exact in **specified
  families only**, not a universal Einstein identification.
- **Wiki:** Observational-General-Relativity · The-Extruded-Triangle-and-Information-Geometry.
- **Repo:** `docs/OPERATIONAL_TRIANGLE.md` · `docs/CLAIM_SUPPLEMENT_OBSERVATION_PINNED_GEOMETRY.md`.

### 2.6 Observer instruments & the epistemic loop
- **Common object:** the talisman (AR-glasses + compass + hidden gyroscope), information-parallax,
  hidden causal rails, the rigorous false friend (hostile control).
- **Depends on:** §2.1 (observer) and §2.3 (the winding registers it probes).
- **Established:** forced/winding register entropy limits and the shared-information-rate
  **normality EQUIVALENCE** (**PROVED-LOCAL**); the false-friend adversarial control
  (**enforced methodology**).
- **Boundary:** the normality link is an **equivalence / target**, not a proof; the detector-charge
  focusing bound (Demonis DM-08) is **CONDITIONAL** on H1–H4 (future-complete caustic-free ray,
  uniform c_h>0, cofinal detector coverage, positive dark detector); **no physical Maxwell demon,
  no energy-from-information**; selected sublinear entropy transport is **OPEN**.
- **Wiki:** The-Talisman-and-the-Epistemic-Loop · Information-Parallax-and-Hidden-Causal-Rails ·
  The-Oily-Macaroni-Principle · Source-Authentication-and-Adversarial-Controls.
- **Repo:** `research/2026-12-07/principia_talisman/` · `research/2026-12-10/principia_demonis/`.

### 2.7 Categorical & diagrammatic methods
- **Common object:** Yoneda-as-language for the Weyl criterion; three kept-apart diagram calculi.
- **Depends on:** §2.3 (relocates the hard `o(N)` cancellation into gluing / H¹ holonomy).
- **Established:** restricted/finite-horizon Yoneda agreement (**PROVED-LOCAL**); the cup/cap
  non-invertibility (compact-dagger-isotopy) obstruction (**PROVED-LOCAL**); the Gaussian-only
  "Feynman" answer (**PROVED-LOCAL**).
- **Boundary:** Yoneda is a **tautology** — it recognises a natural iso, it cannot manufacture one;
  the full equivalence **is** π-normality and is **OPEN**. The general SuccGraph compiler and
  "Gedanken" are **PROPOSED/OPEN** names.
- **Wiki:** The-Strategy-Yoneda-Bricks · The-Brick-Graph · Diagrammatic-Mathematics-and-Gedanken.
- **Repo:** `docs/PROOF_MECHANISMS.md` · `research/2026-12-10/principia_diagrammatica/`.

---

## 3. RH corner (fenced off)
RH is reached from §2.1/§2.2 through a source-derived **completed prime–Archimedean Weil form**
(genuine prime powers, Gamma/pole terms, valid test domain, mandatory fake-composite and
matched non-Euler controls, no nontrivial zero positions as inputs). Universal completed Weil
positivity and RH are **OPEN**; positive physical/semantic/Gram covariance is **cheap and is
reproduced by deliberately fake sources** — it is never the completed Weil positivity, and
Weil-positivity shortcuts are **REFUTED** with negative certificates.
- **Wiki:** The-Riemann-Connection · The-RH-Mountain-I · The-RH-Mountain-II.
- **Repo:** `docs/RH_HANDOFF.md` · `docs/PI_FRONTIER_CONTRACT.md`.

---

## 4. Authoritative scoreboard
The per-claim status table and the honest "has / has not proved" summary live at the wiki
keystone **What-SUCC-Has-and-Has-Not-Proved** and **Theorem-Status-and-Open-Problems**, and in
`docs/CLAIM_LEDGER.md` / `docs/CLAIM_INDEX.md`. This crosswalk defers to those for any label.
