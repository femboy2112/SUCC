# Observational General Relativity

*Continue into Main XXIX · [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md)*

> *Status line: everything on this page is **CLASSICAL** geometry or **PROVED-LOCAL** within stated hypotheses. The matter in every exact solution is **inverse-designed**, not derived from the arithmetic source. The raw gravitational contrast is **numerically UNRESOLVED**. There is **no quantized metric and no quantum gravity** here; see the closing section. π base-16 normality is untouched and remains **OPEN**; no SUCC result proves RH (`RH_PROVED` = NO; external status on [The Riemann Connection](The-Riemann-Connection.md)). The Main XXX EHHS/PONTIS results are in their own section below: every nonzero physical conclusion there is conditional on $`W_Ef(c)>0`$, which holds only if a Collatz counterexample exists.*

Observational General Relativity (OGR) is the strand of Observational SUCC that asks a disciplined question: **when a theory of finite observers reaches for the language of spacetime geometry, exactly how much of general relativity does it actually earn, and at which step must each piece be declared by hand?** The honest headline of the program is a negative one — *agreement between observers is not curvature* — and everything positive is a classical reconstruction lemma stacked on top of explicit extra declarations.

## What it means, in plain terms

An observer in SUCC builds knowledge by interacting with a source along finite causal *paths*. The author's founding picture is geometric: a single observer is a "triangle" (reality, perception, computation), and two observers who agree form "a quadrilateral made of two triangles." It is tempting to read that quadrilateral as a little patch of curved spacetime. OGR takes the temptation seriously and then refuses to cheat: it writes the agreement condition as a commuting diagram and proves, line by line, that the diagram alone supplies **no dimension, no signature, no light cone, no connection, no curvature, and no stress-energy**. A commuting square is not spacetime curvature. What geometry *does* appear, appears only after a cone, a clock, a volume, a connection, and an action are each separately declared and checked.

## Why an observer theory grows a geometry at all

The program is necessary because SUCC's central objects — distinguishability of response laws, causal latency between events, the cost of composing observations — are already *metric-shaped*. Three genuinely different "geometries" live inside the observer picture and must never be conflated (the Principia separates them as CG-01..11):

- an **influence preorder** (who can affect whom);
- an **observational distance pseudometric** — the distance between two source-states is the supremum, over declared experiments, of how distinguishable their response laws are; it is a pseudometric, becoming a metric only on its distinguishability quotient (CG-08);
- a **composable-cost (Lawvere) metric** — the least total cost of a chain of observations.

None of these is intrinsic until the experiments, response metrics, and costs are declared. A sharp calibration result: directed graph distance equals causal latency **only** for nonnegative-weight linear models; signed weights cancel and the identification fails without a no-cancellation hypothesis (CG-09). This is why OGR treats "geometry" as something an observer *imposes with declarations*, not something it reads off for free.

## How it differs from conventional general relativity

In textbook GR, spacetime is a given smooth Lorentzian manifold and Einstein's equation is a law of nature. In OGR, the manifold, the signature, the connection, and the dynamics are all **outputs of declarations**, each with a receipt. Three differences are load-bearing:

1. **Einstein's equation is not derived from observers.** It follows *only* after one additionally postulates the Einstein–Hilbert-plus-matter action. Observer agreement is explicitly insufficient (OGR-09, and DERIVATION.md §0 lists five further declarations needed).
2. **Causal structure under-determines curvature.** Flat Minkowski and a conformal chart of de Sitter share identical light cones yet have scalar curvatures $`R=0`$ and $`R=12H^2`$ respectively (OGR-06). A separately calibrated volume is required to fix the conformal scale.
3. **There is no gravitational energy tensor for free.** A mismatch in observer gluing is bad atlas bookkeeping (a failed Čech cocycle), not Riemann curvature (OGR-04); one must never relabel it "gravitational energy density."

## The rigorous apparatus

**Graph geometry, connection and curvature (CG-09, OGR-04).** On an event manifold with overlapping observer charts $`x_A, x_B`$, metric components transport by $`g_A = J_{BA}^{\mathsf T} g_B J_{BA}`$ with Jacobian $`J_{BA}=\partial x_B/\partial x_A`$, and transition functions obey the exact cocycle law $`f_{CA}=f_{CB}\circ f_{BA}`$. At a point a tetrad $`e^a{}_{\mu}`$ and the Minkowski form $`\eta_{ab}=\mathrm{diag}(-1,1,1,1)`$ give

```math
g_{\mu\nu}=\eta_{ab}\,e^a{}_{\mu}e^b{}_{\nu},
```

and the spin-connection curvature two-form $`F_{\mu\nu}=\partial_\mu\omega_\nu-\partial_\nu\omega_\mu+[\omega_\mu,\omega_\nu]`$ transports a frame around a small loop. This is the *correct* observer-square curvature instrument — but it needs a connection, not merely agreement.

**The corner-curvature identity (PROVED-LOCAL, SymPy-verified).** The author's "corner" picture does admit one exact two-dimensional curvature statement. With a corner potential $`\alpha`$ in source coordinates $`(a,x)`$,

```math
\sqrt{-\det g}\,R = -2\,\partial_a\partial_x\alpha .
```

It is a statement about *shape*, not dynamics: it relates the scalar curvature density to a mixed second derivative of the corner potential, and says nothing yet about matter or evolution.

**The declared Einstein–Hilbert action (CLASSICAL; OGR-09, EX-02).** To obtain dynamics one *specialises* an action. Choosing the Einstein–Hilbert-plus-matter action

```math
S[g,\varphi]=\frac{1}{16\pi G}\int_M d^4x\,\sqrt{-g}\,(R-2\Lambda)+S_m[g,\varphi],
```

and demanding stationarity under inverse-metric variation yields Einstein's field equation

```math
G_{\mu\nu}+\Lambda g_{\mu\nu}=8\pi G\,T_{\mu\nu},\qquad T_{\mu\nu}:=-\frac{2}{\sqrt{-g}}\frac{\delta S_m}{\delta g^{\mu\nu}}.
```

The equation is standard and classical; the content of the SUCC claim is only that it is a *consequence of the postulate*, not of observer gluing. The dossier states plainly that "the native carrier uniquely supplies this action" is **not** a theorem. Alternative actions (higher-curvature, torsionful) share causal data but give different equations, and the split between $`\Lambda`$ and vacuum-energy stress is conventional.

## A worked example: two agreeing observers pin the 1+1 metric (OGR-01)

Work in one tangent plane $`(t,x)`$ with $`c=1`$ and a declared symmetric form $`g=\begin{pmatrix} a & b\\ b & d\end{pmatrix}`$. Suppose a calibrated observer has two oppositely oriented null tangents $`n_\pm=(1,\pm1)`$ and a normalized timelike clock $`e_0=(1,0)`$ with $`g(e_0,e_0)=-1`$. The three conditions read $`a+2b+d=0`$, $`a-2b+d=0`$, $`a=-1`$. Subtracting the first two gives $`b=0`$; adding gives $`d=1`$. Hence

```math
g=\mathrm{diag}(-1,1).
```

The lesson is in the *bookkeeping of what did the work*: drop the clock and every $`\Omega^2 g`$ with $`\Omega\gt0`$ has the same null rays; keep only one null direction and the clock and a one-parameter family survives. Both null directions **and** the clock each carry independent identification work. A rational boost illustrates the same discipline: respecting the two null rays with $`u'=e^{\theta}u`$, $`v'=e^{-\theta}v`$ preserves the interval only when the product is $`1`$, and $`\tanh(\theta/2)=1/2`$ gives the exact rational Lorentz matrix $`\begin{pmatrix}5/3 & -4/3\\ -4/3 & 5/3\end{pmatrix}`$ (OGR-02).

## Main established results (with labels)

- **Conditional 1+1 reconstruction, boost, and spinor bridge** — CLASSICAL / PAPER-PROVED. Two null rays plus a clock fix $`g=\mathrm{diag}(-1,1)`$ (OGR-01); the exact Lorentz boost (OGR-02); on $`\mathrm{Herm}_2(\mathbb{C})`$ the determinant equals the Minkowski norm, $`\det X=t^2-x^2-y^2-z^2`$, with $`X\mapsto AXA^\dagger`$ for $`A\in SL_2(\mathbb C)`$ the spin double cover (OGR-03; also PR #604).
- **Two-dimensional Einstein no-go** — CLASSICAL / PAPER-PROVED. In 1+1 dimensions $`G_{\mu\nu}\equiv0`$ identically, even when $`R=2a''/a\neq0`$; one square of two triangles cannot carry physical 3+1 Einstein dynamics (OGR-05).
- **Conformal causal ambiguity** — CLASSICAL / PAPER-PROVED. Identical cones, different curvature (OGR-06); a scale probe is essential.
- **Ten-reading stress tomography** — CLASSICAL / PAPER-PROVED. A polarization identity recovers a symmetric $`T_{\mu\nu}`$ from exactly ten timelike energy-density readouts; fewer cannot (OGR-07). Matter stress itself is obtained by metric variation of a declared scalar action (OGR-08).
- **Exact Einstein–matter solutions (matter inverse-designed)** — PROVED-LOCAL / CLASSICAL. Given the declared action one can solve it: a native static exterior

  ```math
  g=-F\,dt^2+\frac{dx^2}{F}+\rho^2\,d\Omega^2,\qquad F(x)=2\bigl(y(x)-h\bigr),\quad \rho^2=\beta y,
  ```

  solves the Einstein–scalar–Maxwell equations exactly, the residual tensor verified to be the zero matrix by independent symbolic algebra. The matter coefficients are **chosen to make the equations hold** (inherited from the CJ-02 multiplet of #829); this is a legitimate *existence* construction, **not** a derivation of matter from the BBP source and **not** a uniqueness or stability claim (PO-07).
- **Native Einstein–Rosen bridge** — PROVED-LOCAL / CLASSICAL. Reflecting the proper-length coordinate yields a complete two-ended time-symmetric geometry

  ```math
  d\ell^2+\rho(\ell)^2\,d\Omega^2,\qquad \rho'(0)=0,\ \rho''(0)\gt0,
  ```

  with a single minimal sphere of area $`A_H=4\pi\beta h`$. In Kruskal-type coordinates on a precisely specified domain $`M_\delta=\{-UV\gt-\delta\}\times S^2`$ the extension is a full classical solution, is **nontraversable** (no causal curve crosses between the two static wedges), and is **globally hyperbolic** with $`T=0`$ a Cauchy slice (PO-07). This is a theorem of classical geometry on its declared domain — not an assumed maximal black-hole spacetime, and no traversable throat arises from positive emitter stress.

## Limitations and counterexamples

- The **map from the arithmetic source to a calibrated stress-energy is not supplied**. Every stress here is a separately declared classical field; the countable factorial unfolding has not produced a calibrated spacetime density or cone (EX-09, EX-11 OPEN).
- The **raw gravitational contrast is numerically UNRESOLVED**: the sought signal sits near $`10^{-13}`$ beneath a finite-stencil floor of about $`2\times10^{-6}`$, so finite precision here is a diagnostic, not a certificate (IC-07; per project discipline, numerical closeness is never a proof).
- The exterior stationary spherical **vacuum lift is obstructed**: the simplest affine vacuum extrusion cannot satisfy $`\mathrm{Ric}=\Lambda g`$ on the unbounded exterior and would violate the null energy condition (EX-03). A genuine field/source is required.
- The **null-focusing / detector route to normality is CONDITIONAL**, not evidence. Exact Raychaudhuri focusing holds on declared solutions (EX-07), and the Demonis theorem (DM-08) reads "*if* uniform cofinal detector coverage and no-caustic continuation hold, *then* π is normal" — but that coverage/charge hypothesis is unproven, and the same premises fail to separate the coherent same-forcing nonnormal counterseed. It is explicitly **not** a normality proof; see [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md).
- The **differential/virtual observer gravitates on flat space only**: it is a classical-field / finite-quantum-amplitude effective model with real reciprocal stress (DF-08), explicitly not a covariant matter action, not a local QFT vertex, and not a solution of Einstein's equations; "an abstract derivative does not itself gravitate."

## No quantum gravity

Everything above lives on a **fixed classical background**. There is no quantized metric, no self-consistent backreaction, and no renormalized quantum stress fed into Einstein's equations. The free quantum field state built on the native bridge (the Hartle–Hawking–Israel state of PO-08) is a field on a *frozen* solution, and even there a sign-twist Hadamard-gluing obstruction shows that identical thermal marginals do not imply admissible smooth quantum gluing through the throat. Native quantum backreaction, and the general physical ER=EPR identification of the finite fidelity-graph Laplacian with the native metric, are **OPEN** (PO-09, EX-11). For the quantum side proper, built entirely on this fixed background, see [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md) and [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md).

## Main XXX: the EHHS/PONTIS returning carrier (2026-12-14)

**In plain terms.** Main XXX assembled a long chain of constructions, from a marked arithmetic history to a small change in geometry. Each link is a separate model under stated hypotheses; none of them says that arithmetic *is* gravity. The chain carries one number from the arithmetic to the physics, $`W_E`$. That number is positive only if some positive Collatz history never repeats. So if the Collatz conjecture is true, every physical effect that the arithmetic contributes to the chain vanishes. Main XXX also tested a "gravitational flywheel" idea: can the delayed return of the field cancel noise? It cannot. The return keeps the full ledger and delays and spreads the signal, but it cannot cancel excess noise or raise the signal-to-noise ratio on the same channel.

The canonical account is the [EHHS/PONTIS frontier](../../docs/EHHS_PONTIS_FRONTIER.md). Donor results are read through the [Main XXX claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md). The packets are QUADRATURAE #915 (PH, EP, RP, PC, HM, BR), PONTIS DYNAMICA/VOLANI #925 (PD, PV), UNITATIS #926 (NS, UR, FW, UL, UT, QI, RE) and the new REDITUS track XP. NS, FW and RE are reused prefixes; here they always mean `principia_unitatis_cucc`. All audits are same-model consistency checks, not independent human review.

### The preserved chain

Each arrow is a construction under stated hypotheses, not an identification of a classical metric with a quantum state or of arithmetic with a physical choice of units.

1. **Original marked arithmetic history.** NEXUUM weights $`w_n=8/(\pi^2(2n-1)^2)`$ on accelerated odd Collatz edges.
2. **Haar residual.** A contiguous nested residue chart with cofinal limit $`W_EF(c)`$ (PH-05, HM-05; the aperture factor is written $`f(c)`$ in the claim audit). The spatial hierarchy is a declared model choice.
3. **Local covariant matter.** An $`H^1`$ field transporting the Haar energy, with explicit Einstein–scalar equations (HM-02/03, PH-02). Arithmetic does not choose the chart, couplings or matter content.
4. **HHI quantum preparation.** Coherent displacements of the fixed-background Hartle–Hawking–Israel state (PH-03, PH-06), a finite quantum phase code (PC-01–03) and wedge modular energy (EP-06).
5. **Mean stress.** Regulated local excess stress (PH-04/05), horizon trace and half flux (EP-03/04), all-time return of the Killing energy (RP-02/03).
6. **Nonlinear Einstein evolution.** A classical initial-constraint response (PH-07/08) and a dynamical double-null Einstein–scalar–Maxwell system with a cofinal $`C^1`$ limit (PD-01–04). No global event horizon.
7. **Quantum noise.** The quantum/classical variance split (PC-07/08), fixed-probe divergence (PD-05/06, PV-01–03) and a metric detector (QI-01–06).
8. **Constrained geometric response.** Linear constrained response of the bridge (UR-01–17), the flywheel criterion (PV-04), characteristic replay (FW-01–07), cut entropy and inverse geometry (UL, UT). First variations only, with no nonlinear remainder control.

PH-09's "Einstein–Hilbert–Heisenberg–Schrödinger model" reads as a fixed-background QFT model with a separate classical Einstein initial-constraint response. It is not a semiclassical solution.

### The $`W_E`$ vacuity rule

$`W_E=\sum_{n\in E}w_n`$, where $`E`$ is the set of positive seeds whose accelerated odd Collatz history never repeats. Every weight is positive, and a nonrepeating positive-integer history is unbounded. Hence **$`W_E>0`$ holds exactly when a Collatz counterexample exists**, and under the Collatz conjecture $`W_E=0`$. No witness for $`W_E>0`$ exists.

- Every nonzero PD, PV or RP physical conclusion is conditional on $`W_Ef(c)>0`$ and vacuous under Collatz. This covers PD-03's null dust, PD-04's trapping, PD-06's divergence, PV-03's fixed-probe divergence, RP-04's delayed separation and RP-07's divergence, plus UNITATIS NS-04/05's limiting packets, the "REFUTED" readings of UR-08 and UR-16, FW-07's cofinal trial and QI-02/06.
- The headings "actual" (PD-06) and "authentic" (PV-03) read as "conditional on $`W_Ef(c)>0`$".
- What does not depend on $`W_E`$: the scattering calculations, response operators, smooth pulse experiments, finite phase codes and hostile models (for example RP-01–03, XP-01–08, XP-11–14, NS-01–03, UR-01–05, PC-01–08).
- There is no physics instrument for Collatz here. RP-07's remark that bounded variance "would force $`W_E=0`$" is an equivalent conditional reformulation, not an independent test.

Source: [EHHS/PONTIS frontier §2](../../docs/EHHS_PONTIS_FRONTIER.md).

### The flywheel verdict (REDITUS XP)

Hypothesis: a lawful coupled flywheel can stabilize the observable geometric sector while retaining the total information, stress and fluctuation ledger. Scope: the fixed native exterior, one massive species, the HHI/KMS reference and linear time-invariant passive couplings ([XP manuscript](../../research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md)).

| Reading | Verdict |
|---|---|
| Ledger retention | **PROVED** for the lossless return |
| Cancellation of excess noise | **REFUTED** within scope. A lossless return conserves the excess; lossy coupling only moves it to the bath (XP-12) |
| Same-channel SNR gain | **REFUTED** |
| Single-observable variance reduction | **SURVIVES only at a stated cost**: natively at interference nodes (XP-13), with spatial redistribution and blindness at DC, since $`R(0)=-1`$; non-natively by lossy export to a bath (XP-12), with no SNR gain |
| Delay and dispersion | **SURVIVE**. The return lags by at least $`2\log(\omega/\lambda)-1-o(1)`$ (XP-05) |

In short, the native delayed reservoir is a lossless delay line with logarithmic dispersion.

### UNITATIS results, as corrected

- **NS-03, Wigner delay** $`\delta'(k)=2\log(2k/B)+o(1)`$: proved in UNITATIS NS-03; disclosed proof, one same-model audit: sound with caveats. This is REDITUS XP-C1, which stays labelled CONJECTURE in REDITUS ([reconciliation](../../research/2026-12-14/principia_reditus/RECONCILIATION.md)).
- **UR-13–17, "half then full charge"**: a first-variation statement with no nonlinear remainder control over Killing time of order $`2\log N_i`$. It is nontrivial only if $`W_Ef(c)>0`$ ([TWO_WINDOW_RESPONSE.md](../../research/2026-12-14/principia_unitatis_cucc/TWO_WINDOW_RESPONSE.md)).
- **UL-05 has a gap.** The RP-02 transfer for each angular mode is asserted, not written, so UL-05 is CONDITIONAL on it ([GENERALIZED_ENTROPY_LEDGER.md](../../research/2026-12-14/principia_unitatis_cucc/GENERALIZED_ENTROPY_LEDGER.md)).
- **RE is matter-mode state tomography, not ER=EPR.** It reconstructs a one-quantum-per-wing state from $`\kappa^2`$-rescaled stress covariances in fixed-background linear response. It witnesses matter-mode entanglement, not gravitational entanglement, and gives no geometric connection, traversability or topology ([RELATIONAL_ER_EPR.md](../../research/2026-12-14/principia_unitatis_cucc/RELATIONAL_ER_EPR.md)).
- **RP-04** closes the whole-wedge coherent-displacement energy and relative-entropy ledger, not "the full Hawking modular ledger". The cut-algebra modular flow stays OPEN (RP-05, EP-08).

### Open obligations and non-claims

The open obligations, in dependency order, are: the second variation with the permanent mass shift absorbed into a new reference; identification of the Killing generator over the delay $`2\log N`$; a time-uniform nonlinear remainder bound; the UL-05 transfer; and a witness for $`W_E>0`$, which is equivalent to producing a Collatz counterexample and is not a physics task ([EHHS/PONTIS frontier §7](../../docs/EHHS_PONTIS_FRONTIER.md)).

**Not claimed anywhere in the family:** a self-consistent semiclassical solution, a gravitational mass calibration, physical ER=EPR, traversability, quantum gravity, a global event horizon, or any arithmetic result. Universal Collatz and π base-16 normality remain OPEN.

## Related concepts and Principia chapters

Related articles: [The Extruded Triangle and Information Geometry](The-Extruded-Triangle-and-Information-Geometry.md) · [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md) · [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md) · [The Finite Observer](The-Finite-Observer.md) · [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md).

Principia chapters: [Bookset Supplement Physics Metaphor Bodies](Bookset-Supplement-Physics-Metaphor-Bodies.md) (the OGR, pontis, incarnationis and differentialis dossiers as labelled MODEL supplements) · [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md).

Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

## Exact repository references

- Conditional reconstruction, no-go lemmas, tomography, Einstein-from-action: `research/2026-11-14/observational_gr/DERIVATION.md` (OGR-01..10, §0 roadmap) and `research/2026-11-14/observational_gr/operational_gr_probe.py`.
- Observational distance / graph geometry / three metrics: `docs/principia_observatoris/02_causality_geometry.md` (CG-08, CG-09).
- Corner-curvature identity: `research/2026-12-09/triangle_action_current/geometry/TRIANGLE_CORNER_ACTION.md` (TC-DENSITY) and `research/2026-12-09/triangle_action_current/uplift/EINSTEIN_HILBERT_EXTRUSION.md`.
- Einstein–Hilbert dimensional reduction and vacuum-lift obstruction: `research/2026-12-09/principia_extrusionis_native_curvature/GEOMETRY.md` (EX-02, EX-03).
- Native exterior, Einstein–Rosen extension, HHI state, open duality: `research/2026-12-09/principia_pontis/NATIVE_BRIDGE.md` (PO-07, PO-08, PO-09) and `research/2026-12-09/principia_pontis/README.md`.
- Reciprocal stress, Ward identity, open backreaction: `research/2026-12-09/principia_differentialis/GRAVITY.md` (DF-08).
- Covariant focusing, Fisher-signature obstruction, open emergence: `research/2026-12-10/principia_expansionis/OBSERVATIONAL_GR.md` (EX-07, EX-09) and `research/2026-12-10/principia_expansionis/README.md` (EX-11 OPEN).
- Observation-pinned p-adic geometry (source-map nonuniqueness controls): `docs/CLAIM_SUPPLEMENT_OBSERVATION_PINNED_GEOMETRY.md` (OPIG-01..N5).
- Main XXX EHHS/PONTIS chain, $`W_E`$ vacuity rule, flywheel verdict and proof obligations: `docs/EHHS_PONTIS_FRONTIER.md`; REDITUS XP: `research/2026-12-14/principia_reditus/pontis/MANUSCRIPT.md`; operative corrections: `docs/integration/main_xxx/CLAIM_AUDIT.md`.
