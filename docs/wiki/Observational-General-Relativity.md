# Observational General Relativity

*Continue into Main XXIX · [Geometry and observers](Bookset-Vol-V-Geometry-and-Observers.md)*

> *Status line: everything on this page is **CLASSICAL** geometry or **PROVED-LOCAL** within stated hypotheses. The matter in every exact solution is **inverse-designed**, not derived from the arithmetic source. The raw gravitational contrast is **numerically UNRESOLVED**. There is **no quantized metric and no quantum gravity** here; see the closing section. π base-16 normality and the Riemann Hypothesis are untouched and remain **OPEN**.*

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
