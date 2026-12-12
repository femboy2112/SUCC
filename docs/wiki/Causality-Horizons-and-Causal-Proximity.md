# Causality, Horizons, and Causal Proximity

*Status: this page develops a research program. The central construction — operational causal proximity — **SURVIVES** adversarial testing as a disciplined, CONDITIONAL program; its load-bearing identities are CLASSICAL. The strong readings (a unique physical spacetime geometry, causal proximity equals entanglement, general ER=EPR) are **UNVERIFIED / OPEN** and, for the entanglement reading, blocked by no-signaling. No RH, π-normality, gravity, or ER=EPR consequence is established here. See [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).*

This article is the causality half of the Observational SUCC ontology. It takes seriously a single proposal of the author's and refuses to let the metaphor outrun the mathematics.

---

## 1. The idea in plain language

Ordinary physics hands you a space first — a coordinate chart with distances already written on it — and only afterward asks which things influence which. The author's proposal inverts that order. A finite embodied observer does not come equipped with a map of the world; it comes equipped with a set of things it can *do* (interventions) and a set of things it can *read* (observations). So closeness should be an **output** of those interactions, not an input assumed before them.

The slogan is: **"closer" means "relatively more causally relevant to the target observable."** Two states are near when nudging one reliably moves the reading of the other, in the observer's declared units, within its declared horizon.

This is deliberately modest. It is *not* the claim that spatial distance, signal speed, entanglement, and every quantum phenomenon all collapse into one number. It is a claim about what an observer is entitled to call "near" given only the interactions it actually has.

## 2. Why the framework needs it

Observational SUCC is the theory of how a finite observer builds knowledge from causal interactions (see [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) and [The Finite Observer](The-Finite-Observer.md)). If the observer were allowed to *assume* a background geometry, it would be smuggling in exactly the kind of completed, non-constructed object the whole theory is built to avoid. A carrier-relative observer must earn its geometry. Causal proximity is the device that lets it do so: it derives an adjacency structure from the interventions and readouts that are genuinely in hand, and keeps an honest receipt of what that structure can and cannot certify.

## 3. How this differs from the conventional use

Three conflations are explicitly refused.

- **It is not correlation.** Two quantities can be perfectly correlated through a shared hidden cause while intervening on one leaves the other untouched. Correlation-defined proximity and intervention-defined proximity then disagree, and the theory sides with intervention.
- **It is not a symmetric distance.** The relation `$`x \to y`$` can matter while `$`y \to x`$` does not. The resulting structure is a *directed* preorder, generally non-symmetric, and does not force a Euclidean embedding or an absolute scale.
- **It is not an assumed spacetime.** Even where a directed path geometry can be built, multiplying every edge cost by two preserves every shortest path and every ordering while changing every distance — so relevance alone cannot fix an absolute metric scale.

## 4. The rigorous definitions (declared model)

Fix a carrier / source model $`\mathcal{C}`$, an admissible identified intervention written $`\mathrm{do}(u_x = a)`$, a target readout $`O_y`$, a repeatable context $`c`$, and a horizon $`\tau`$. The **response law** is the expected reading under the intervention,

```math
m_{y \leftarrow x}(a; \tau, c) = \mathbb{E}_{\mathcal{C}}\!\left[\, O_y(t+\tau) \mid \mathrm{do}(u_x = a),\, c \,\right].
```

Its **primitive causal contrast** is the difference between two intervention levels,

```math
\Delta_{x \to y}^{\tau, c}(a, b) = m_{y \leftarrow x}(a; \tau, c) - m_{y \leftarrow x}(b; \tau, c).
```

If the response is differentiable at a declared baseline $`a_0`$, the **causal derivative** is $`D_{x\to y}^{\tau,c}(a_0) = \frac{d}{da} m_{y\leftarrow x}(a;\tau,c)\big|_{a=a_0}`$. A load-bearing caution is built into the definition: operational relevance *suggests a derivative to look for* but does not guarantee one exists — $`m(a) = |a|`$ has a well-defined finite contrast and no derivative at $`a=0`$. Where differentiability fails, the finite contrast is retained rather than an infinitesimal invented.

To compare influences on different scales, declare perturbation and output scales `$`s_x, s_y \gt 0`$` and a horizon weight `$`0 \le w(\tau) \le 1`$`, and define the dimensionless **differential relevance**

```math
R_{T,c}(x \to y) = \sup_{0 \le \tau \le T} w(\tau)\, \frac{s_x}{s_y}\, \left| D_{x \to y}^{\tau, c}(a_0) \right|.
```

This immediately yields a target-relative **closeness preorder** `$`x \succeq_{y,T,c} z \iff R_{T,c}(x\to y) \ge R_{T,c}(z\to y)`$`. One *optional* step turns relevance into an edge length by the explicit choice `$`\ell(x,y) = \log(1 + 1/R(x\to y)) \gt 0`$` (with `$`+\infty`$` when `$`R=0`$`); directed path infima then obey a directed triangle inequality. The edge-to-length transform is a *choice*, not a derived law.

Finally, a **horizon** is a relevance threshold rather than a geometric surface: for an observed subsystem `$`\Omega`$` and threshold `$`\theta \gt 0`$`, the incoming operational boundary is

```math
\partial^{\mathrm{in}}_{\theta,T,c}\Omega = \{\, y \notin \Omega : \sup_{x \in \Omega} R_{T,c}(y \to x) \ge \theta \,\}.
```

It formalizes "a boundary is near" as "outside interventions can no longer be neglected in local predictions," and it may be disconnected or nonlocal relative to any pre-existing embedding.

## 5. A worked example

Take a linear time-invariant carrier `$`z_{n+1} = A z_n + B u_n`$` with readout `$`O_y = C_y z`$`. The causal derivative of the `$`y`$`-reading with respect to a one-tick kick at input `$`x`$`, `$`t-s`$` ticks earlier, is exactly the impulse response

```math
D_{x \to y}(t, s) = C_y\, A^{\,t-s-1}\, B_x .
```

This is not poetry: in an ordinary dynamical model the proposed derivative *is* the standard sensitivity / impulse-response object, and its support and magnitude generate an operational adjacency. The honest residue is that recovering an *intrinsic geometry* from these responses is the new interpretive target, while the responses themselves are classical.

## 6. Established results (with exact labels)

- **Sensitivity transport (CG-01).** For a differentiable discrete system, the causal derivative factors as an ordered product of Jacobians along the trajectory. **Status: CLASSICAL / PROVED PAPER** (the organizing interface is new; academic priority is not claimed).
- **Behavior pseudometric (CG-08).** The supremum over a declared instrument family of pulled-back response metrics is a pseudometric whose zero relation is equality of all declared responses; adding instruments can only refine it. **Status: CLASSICAL / PROVED PAPER.**
- **Latency equals graph distance only for nonnegative weights (CG-09).** For an adjacency matrix `$`A`$`, the response `$`(A^k)_{yx}`$` is the signed sum over length-`$`k`$` walks; the earliest nonzero response time equals the directed shortest-path length **if and only if** all weights are nonnegative. With signed weights, paths cancel: in the four-node graph with legs `$`x\to a\to y`$` and `$`x\to b\to y`$` of opposite sign, every response vanishes although two structural paths exist. **Status: PROVED PAPER with an exhibited signed counterexample.**
- **Finite indistinguishability certificate.** For any finite observation horizon `$`H`$`, the sequences `$`a(n) = 1/(n+1)`$` and `$`b_H(n)`$` (equal to `$`a(n)`$` for `$`n \le H`$`, equal to `$`1`$` after) are identical on every finite readout up to `$`H`$`, yet `$`a(n) \to 0`$` while `$`b_H`$` first breaks the candidate law at the constructible witness `$`n = H+1`$`. No finite readout-only protocol discriminates the family. **Status: CLASSICAL, finite-access scope** — it certifies a no-uniform-discriminator result, not uncomputability.
- **Verdict on the program.** The proposal survives four adversaries (hidden common cause, path cancellation, no-signaling, nonlinearity/thresholds) **as a disciplined operational research program**. **Status: CONDITIONAL / SURVIVES.**

## 7. Limitations, counterexamples, and the honest horizon

The adversaries are not footnotes; they are the content.

- **No-signaling blocks the entanglement reading.** For a bipartite entangled state, local operations on one side cannot change the other's marginal statistics. Entanglement can be relevant to *joint* measurements while the one-way causal derivative of the remote *marginal* vanishes. Joint-observable geometry and marginal-signal geometry must stay distinct, so "causal proximity equals entanglement" is **UNVERIFIED and blocked here**.
- **Hidden histories and the unseen causal set.** Let `$`B^G_R(y)`$` be the observer's probe-accessible region and `$`\mathrm{Anc}_C(y;\tau,c)`$` the actual source-level causal ancestors of the reading. The **unseen causal set** is

```math
U_{R,\tau,c}(y) = \mathrm{Anc}_C(y;\tau,c) \setminus B^G_R(y).
```

A nonempty `$`U`$` says a computationally relevant cause sits outside the accessible neighborhood — "like a quasar beyond the observational horizon: it matters before the observer has evidence that it matters." Crucially, if the typed map from source nodes into the geometric chart is unavailable, `$`U`$` is itself *undefined*, and that missing bridge is the access gap. **Status: definition plus CONDITIONAL discriminator** (the causal derivative of the model defect `$`D^{\mathrm{defect}} = D^C - D^M`$` is an early discriminator only when the source can actually be perturbed and read).

- **Negative causal depth.** The companion [Information Parallax and Hidden Causal Rails](Information-Parallax-and-Hidden-Causal-Rails.md) models an ordered "negative boundary" — reality placed at a causally prior negative-infinite address, with layered apertures descending to the carrier at depth zero. This is a declared MODEL (**PROVED LOCAL in the declared model**). Two cautions are proven, not waved: the depth label $`-k`$ is an index/record address, never physical proper time; and the ordering cannot be a field order on $`\mathbb{Q}_2`$, since $`-7`$ is a square there — so "negative depth" lives on the index completion, not on the 2-adic field. A distinct spectral notion of "negative depth" appears in the RH/Weil program and is RH-equivalent and **UNVERIFIED**; do not merge the two.
- **The infinite place.** The phrase "prime at infinity" is used suggestively, not as a constructed prime: the real absolute value is one more place of $`\mathbb{Q}`$ alongside the $`p`$-adic ones. The authentic four-pole BBP forcing makes this concrete — its backward real rail satisfies $`R_{-M} \to 0`$ at the real place for every negative clock, while the 2-adic limit can be entirely different. Agreement at one place is not agreement everywhere.
- **Causal rails.** On the fixed-grade limiting metric of the Gamma-coupled program, an observer's worldline crossing a one-way boundary is a smooth geodesic continuation in a regular chart; the "rail" is the restriction that future causal vectors have decreasing radial coordinate past the boundary. A fixed-rank arithmetic "horizon" is **not** a literal spacetime horizon of the grade-active ambient metric, and the oriented zero (the retained `$`J \ast 0`$` germ) carries orientation without determining curvature. See [Zero Is Not One Thing](Zero-Is-Not-One-Thing.md).

## 8. Related concepts and PRINCIPIA chapters

Related encyclopedia articles: [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md), [The Finite Observer](The-Finite-Observer.md), [Zero Is Not One Thing](Zero-Is-Not-One-Thing.md), [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md), [Information Parallax and Hidden Causal Rails](Information-Parallax-and-Hidden-Causal-Rails.md), [Observational General Relativity](Observational-General-Relativity.md), [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md), [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md).

PRINCIPIA lineage: the causality program is **Liber Secundus (De Causis et Propinquitate)** in [Bookset Vol I Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md); the negative-boundary and rail constructions belong to the Gamma-coupled strand, [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md). Status is tracked on [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md); symbols are collected in [Glossary and Notation](Glossary-and-Notation.md).

## 9. Primary repository references

- `research/2026-11-13/causal_relevance_proximity/RESEARCH_NOTE.md` — the nine-section proposal: causal contrast and derivative, calibrated relevance, the directed path geometry, the crucible countermodels and the SURVIVES verdict, the finite indistinguishability certificate, and the unseen causal set `$`U`$`.
- `docs/principia_observatoris/02_causality_geometry.md` — Liber Secundus: CG-01 sensitivity transport, CG-08 behavior pseudometric, CG-09 structural locality / no-cancellation (latency equals graph distance only for nonnegative weights).
- `docs/principia_observatoris/04_horizons_completion.md` — finite Moore bounds and horizon/completion results.
- `research/2026-12-10/principia_parallaxeos/BOUNDARY.md` — PX-05 negative-depth vacuum hierarchy (declared model), the impossibility of a field order on $`\mathbb{Q}_2`$, and PX-06 the real negative BBP rail.
- `research/2026-12-09/principia_orientationis/RAILS.md` — OT-01/02 oriented zeros and the causal-rail restriction on the fixed-grade metric.
- `docs/FOUNDATIONS.md` — the successor arrow `$`O_n \to O_{n+1}`$` appends a *realized* event; the `$`\omega`$`-limit `$`O_\omega`$` is an ideal colimit, not infinite elapsed computation.
