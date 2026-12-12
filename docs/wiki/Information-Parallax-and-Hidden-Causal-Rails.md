# Information-Parallax and Hidden Causal Rails

*Status: every construction on this page is a **PROVED-LOCAL** result in a declared finite or classical model, or an explicitly labelled **OPEN** obligation or **CONDITIONAL** repair. There is **no physical Maxwell demon, no energy extracted from information, no production of a physical black hole, and no quantum-gravity backreaction** claimed anywhere here. π base-16 normality and general ER=EPR remain **OPEN**. See [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).*

This article collects the observer-instrument side of Observational SUCC: the devices and thought-experiments the theory uses to probe a source it can never hold whole. Each is presented in four strata — the author's motivating picture, the mathematical realization, the established result with its label, and the open hypothesis the picture still points at. The rule throughout is that a vivid picture is a motivation, never a theorem.

---

## 1. Information-parallax

**Motivating picture.** A single eye sees no depth; two eyes, combined, recover it. The author's proposal is that the arithmetic (SUCC) observer experiences the carrier as geometry, while the Hilbert-dual (FUCC) observer experiences the same carrier as entanglement of causal states. Neither view is complete. Their coupling must retain a **common source object** — the thing that *is* — and combining the two views, like binocular parallax, recovers a distinction that either loses alone. The stated goal is to recover "the missing suffix of the Gamma unfolded observer."

**Mathematical realization.** Encode the actual Gamma-unfolding record suffix as an integer `$`b`$` in `$`[0, R)`$`, with `$`R = A\,B`$`, `$`A = 2^{v}`$` the dyadic part and `$`B`$` odd. The two complementary readouts of the *same* event are

```math
b_2 = b \bmod A, \qquad b_o = b \bmod B .
```

The Chinese remainder theorem recovers `$`b`$` from the pair, and when both factors exceed one **neither readout alone suffices**: adding `$`A`$` changes `$`b`$` while preserving the odd view, and adding `$`B`$` changes it while preserving the dyadic view. This is exact source-record parallax (PX-01). The limitation is sharp (PX-02): a joint law over `$`A \times B`$` is *not* reconstructed from its two marginals — the complement of the additive-marginal projection is `$`(I - P_2)(I - P_o)`$`, of rank `$`(A-1)(B-1)`$`, spanned by four-corner arrays with vanishing row and column sums, so two observational spectra need not separate the joint state. The quantum case is stricter still: `$`(|00\rangle \pm |11\rangle)/\sqrt2`$` share every marginal and every diagonal probability, and only a joint `$`X \otimes X`$` effect distinguishes the sign.

**Established result.** PX-01 (prefix-natural profinite encoding; dyadic / odd CRT parallax) is **PROVED LOCAL**; PX-02 is **PROVED LOCAL and REFUTES marginal-only recovery**; the complete opposite-phase port bank PX-03 and the diagonal-class reconstruction PX-04 (a common marked Gamma state recoverable up to global phase from connected complex edge correlations) are **PROVED LOCAL**; the native curvature-parallax instrument PX-07 is a **PROVED-LOCAL classical covariant model**.

**Open hypothesis.** The derivation of the *physical* common carrier, the local causal dynamics, a renormalized quantum geometry, and the actual selected asymptotic cancellation are all **OPEN** (PX-09). The reconstruction holds only relative to a separating family of probes acting before destructive discard; it does not assert a complete physical universe. The negative-boundary vacuum hierarchy that frames this picture (reality at a negative-infinite address descending through deep, virtual, and carrier apertures) is treated as a declared model in [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md).

## 2. Momentum transduction into hidden causal rails

**Motivating picture.** The observer carries causal momentum. A "talisman" instrument uses otherwise-hidden degrees of freedom — the **hidden causal rails** — to route signed energy out of the carrier, and the ledger must retain the signed source and pay for every recoil and reaction. A phase is not free mass.

**Mathematical realization.** The authenticated phase register lives in $`\mathbb{Z}/M\mathbb{Z}`$ with the reversible step $`A \mapsto 16A + D\,g(n) \bmod M`$ (reversible because $`\gcd(16, M) = 1`$); here $`g(n)`$ is the four-pole forcing and $`D`$ an odd common denominator (TR-01). An excitation is split into a rail pair carrying the source phase $`\theta = 2\pi\, q\text{-port}(A)`$,

```math
|\psi_\theta\rangle = \tfrac{1}{\sqrt2}\bigl(|0\rangle + e^{i\theta}|1\rangle\bigr),
```

and a calibrated receiver at reference `$`\alpha`$` deposits mean energy `$`E\,p_\alpha`$` into a sink with `$`p_\alpha = \tfrac12(1 + \cos(\theta - \alpha))`$`. Four references `$`0, \pi, \tfrac\pi2, \tfrac{3\pi}2`$` recover both signed quadratures from positive fluxes (TR-03):

```math
\frac{Q_0 - Q_\pi}{E} = \cos\theta, \qquad \frac{Q_{\pi/2} - Q_{3\pi/2}}{E} = \sin\theta .
```

A genuinely unconditional **hidden-rail signal** (TR-04) comes from the native parity `$`\chi_{15/2}(\iota(g(n))) = (-1)^n \exp(15\pi i\, g(n))`$` — because `$`g(n) \equiv n \pmod 2`$` — so late even clocks route bright and late odd clocks dark, with a summable error bound, even though the ordinary real kick amplitude vanishes.

**Established result.** TR-01 through TR-04 are **PROVED LOCAL** in the declared finite internal and reference models. The four-corner contrast over a shell equals a Weyl sum,

```math
\frac{\bigl(Q_0(B) - Q_\pi(B)\bigr) + i\bigl(Q_{\pi/2}(B) - Q_{3\pi/2}(B)\bigr)}{E\,B} = B^{-1}\sum_{n=B}^{2B-1} e(h\,R_n),
```

which vanishes at every fixed `$`h \ne 0`$` **if and only if** base-16 normality holds (TR-03). This is an experimental-style equivalent *criterion*, **not** a proof of cancellation.

**Open hypothesis, and the energy firewall.** Local four-momentum must be paid (TR-05): for a photon emission `$`m_f^2 = m_i^2 - 2 m_i \varepsilon`$`, so `$`m_i = m_f`$` forces `$`\varepsilon = 0`$` — a degenerate qubit phase rotation is not a mass defect; the excitation is supplied by a battery and recoil is in the ledger. A finite battery cannot fund infinitely many emissions at fixed energy, and with summable emitted energy an unnormalized mass contrast can vanish trivially, which is **not** a normality certificate. A physical local-QFT realization of the full intertwiner, the receiver/driver field stress, and the calibrated conversion into bulk radiation are **OPEN**. The covariant Einstein–history–rail action with a dynamical ruler (DM-06) is **PROVED LOCAL at finite regularization**, and the localization limit of the regularized rail fields (DM-07) is **PROVED LOCAL** on a fixed native optical annulus — neither derives the native metric from arithmetic.

## 3. The photon routed into a hidden sink

**Motivating picture.** The talisman routes photon-qubit energy into a sink; the sink's increasing mass changes the geometry the observer subsequently measures. The author's caution is built in: *a black-hole mass is not automatically a record of arbitrary photon phases.*

**Mathematical realization.** In spherical symmetry the Misner–Sharp quasi-local mass (background subtracted) is `$`m = \tfrac{r}{2 G_N}[\,1 - (\nabla r)^2 - \Lambda r^2/3\,]`$`, and on a solution its flux is exactly `$`\partial_a m = 4\pi r^2 (T_a{}^b - \delta_a^b T_2)\,\partial_b r`$`. The ingoing Vaidya control carries the sink's response,

```math
ds^2 = -f(v,r)\,dv^2 + 2\,dv\,dr + r^2\,d\Omega^2, \qquad f = 1 - \frac{2 G_N\, m(v)}{r},
```

with `$`m(v) = m_0 + 4\pi \int_{v_0}^v L(t)\,dt`$`: the independent radiation profile comes first, and `$`m`$` responds. An **observer inverse theorem** lets two distinct radial velocities at one event recover both the geometric mass `$`\mu`$` and its accretion rate without assuming `$`G_N`$`.

**Established result.** TR-06 is **PROVED LOCAL** as a classical spherical null-dust model plus a geometric measurement instrument. TR-07 gives an exact *if-and-only-if* characterization of when a pure-lapse accretion deformation exists with frozen fields, and then **REFUTES** nontrivial frozen accretion on both native families (the second by a meromorphic residue obstruction) — the native scalar and radius *must* react to radiation.

**Open hypothesis, and the physics firewall.** A spherical null-dust flux is **not** the stress tensor of one localized photon; a marginal trapping horizon `$`r = 2 G_N m(v)`$` is a local statement, **not** proof of global event-horizon formation and **not a recipe for producing black holes**. The physical junction, the redshift / energy map, the measurement, the global spacetime, and the local quantum-field implementation all remain separate **OPEN** obligations.

## 4. The Maxwell's-demon-like infinite epistemic loop

**Motivating picture.** The observer uses the talisman to sort the carrier, returns the talisman to its original state, pays any net debit out of its own momentum, and keeps going — an endlessly advancing epistemic loop. The talisman is meant to be energetically neutral. The author's strongest conjecture is that at the infinite place the quotient becomes the null-information carrier, hence maximal scrambling. This is offered as a useful argument to test, not an assumed answer.

**Mathematical realization.** Compare two online add-one predictors of the arriving winding symbol: `$`q_0`$` learns only the marginal, `$`q_1`$` also resolves the forced register. The clock-assisted log-saving is `$`\ell_{n,k} = \log(q_1/q_0)`$`, with signed cumulative advantage `$`B_N`$`. A pathwise regret identity gives, on **every** input,

```math
\frac{B_N}{N} = \sum_{k \le K(N)} \frac{2^{-k}}{k\log 16}\, I_N(F_k; W_k) + O\!\left(N^{-1/8}\log(2N)\right),
```

whence

```math
\pi \text{ normal in base } 16 \iff B_N/N \to 0 .
```

A **conditional** momentum law (L11) `$`P_N = P_0 + R_N^{\mathrm{in}} - \lambda B_N + e_N`$` with `$`\lambda \gt 0`$` and sublinear `$`R^{\mathrm{in}}, e`$` would force `$`\limsup B_N/N \le 0`$`, and with L10's `$`\liminf \ge 0`$` this yields normality.

**Established result.** L10 (the two-predictor online score and its pathwise regret bound, and the normality equivalence) is **PROVED LOCAL**. L11 is **CONDITIONAL on a physical reservoir law**; neutrality alone fails. The closest precise form of the author's loop is the Demonis focusing route (DM-08): on one future-complete caustic-free null ray with positive stress, a uniform cofinal lower bound on dark-detector focusing per unit coherence would force the coherences to vanish — **CONDITIONAL** on cofinal calibration and complete continuation.

**Open hypothesis, and the thermodynamic firewall.** There is **no physical Maxwell demon and no energy from information** here. A log-score saving is not by definition an irreversible debit: an explicit reversible countermodel copies the current symbol into a blank record and uncomputes a scratch register, earning limiting advantage one forever while supplying **no** positive lower bound on dissipated work. The one remaining mathematical question — whether the actual winding lets the clock earn an *extensive additional* predictive advantage — is **OPEN**, and a physical proof would first have to derive the sign, calibration, work source, memory reset, and absence of extensive replenishment independently of the desired conclusion.

## 5. The rigorous false friend as a hostile epistemic control

**Motivating picture.** A "false friend" is a comparison stream engineered to pass every test a proposed proof leans on, while **not** being the authentic source. It is a disciplined decoy: a proof that cannot tell the source from its false friend has not used the source.

**Mathematical realization.** Two canonical false friends recur. The **compatible lock** `$`W_k = F_k`$` makes every fixed label uniformly distributed in the limit, so both predictors run forever and the normalized advantage tends to `$`\sum_k 2^{-k} = 1`$`, *not* zero — maximal-entropy marginals that still fail normality's shared-information test. The **primary-preserving deleted-winding** false friend (DM-01) has uniformly distributed finite digit prefixes across its conjugate reference ensemble, yet **all zero digits at its selected embedding**. The same-forcing changed-seed lock `$`s^\ast = -\pi/16`$` drives the fixed-`$`h`$` phase toward one, so the instrument of §2 reports nonzero contrast on a stream that superficially mimics the source.

**Established result.** The exact false friend is **DISCLOSED / PROVED LOCAL** (IC-06C; DM-01). Both false friends are *compulsory controls*: the stated discipline is that if a purported infinite-loop proof applies equally to the source and to its false friends, its premises fail to distinguish the actual signed source and the proof is void.

**Open hypothesis.** The sublinear selected relative-entropy transport cost that would defeat the false friends and force cancellation is **OPEN** (DM-02); no arithmetic law supplies a universal energy per bit, so the false friend and the changed-seed lock remain legal tests of every proposed such law.

## 6. Related concepts and PRINCIPIA chapters

Related encyclopedia articles: [The Talisman and the Epistemic Loop](The-Talisman-and-the-Epistemic-Loop.md), [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md), [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md), [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md), [Observational General Relativity](Observational-General-Relativity.md), [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md), [Information Conservation](Information-Conservation.md), [The Pi Normality Program](The-Pi-Normality-Program.md), [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

PRINCIPIA lineage: these instruments are the Talisman and transduction strand of the Gamma-coupled program, [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md), with the physical-metaphor dossiers (Vaidya accretion, optics, the demon reservoir) catalogued in [Bookset Supplement Physics Metaphor Bodies](Bookset-Supplement-Physics-Metaphor-Bodies.md), each a MODEL or analogy, not a physics result. Status is tracked on [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

## 7. Primary repository references

- `research/2026-12-10/principia_parallaxeos/README.md`, `PARALLAX.md`, `BOUNDARY.md` — PX-01–07: information-parallax, dyadic/odd CRT reconstruction, the marginal-only refutation, the phase-port bank, and the EPR common-state reconstruction; PX-09 OPEN.
- `research/2026-12-09/principia_transductionis/README.md`, `TALISMAN.md`, `ACCRETION.md` — TR-01–07: the finite authenticated gate, excitation-routing quadratures, the native hidden-rail parity signal, the four-momentum ledger, the Misner–Sharp / Vaidya mass balance and observer inverse theorem, and the frozen-accretion no-go.
- `research/2026-12-10/principia_luminis/README.md`, `DEMON.md`, `QUOTIENT.md` — L10/L11: the two-predictor online score, the `$`B_N/N \to 0 \iff`$` normality equivalence, the conditional reservoir law, and the reversible countermodel; the rigorous false friend `$`W_k = F_k`$`.
- `research/2026-12-10/principia_demonis/README.md`, `FOCUSING.md`, `COVARIANT_RAILS.md` — DM-01 the primary-preserving deleted-winding false friend, DM-02 the OPEN selected-entropy transport cost, DM-06/07 the covariant rail action, DM-08 the CONDITIONAL focusing budget.
- `research/2026-12-09/principia_orientationis/RAILS.md` — OT-01/02 oriented zeros and the causal-rail restriction on the fixed-grade metric.
