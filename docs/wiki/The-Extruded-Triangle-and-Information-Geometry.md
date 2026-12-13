# The Extruded Triangle and Information Geometry

> *Status line: the curvature results on this page are **PROVED** (paper proof plus exact quadrature) as statements about a **statistical manifold**, not about spacetime. The Fisher metric is Riemannian and seed-blind; by a signature obstruction it can **never** equal a Lorentzian metric. Nothing here proves π normality or the Riemann Hypothesis, which remain **OPEN**.*

The **extruded triangle** is Observational SUCC's reading of the author's original "triangle" as a genuine, curved object of *information geometry*. The claim that gives the page its spine is exact and self-contained: the triangle's normalized measure is an authentic **two-parameter exponential family** whose Fisher–Rao curvature is **strictly negative everywhere** (EX-01). This is the sense in which the author's founding metaphor "was not a disposable metaphor" — it carries a measurable, source-sensitive geometry. The page also separates that classical statistical geometry from the richer **quantum-Fisher** geometry of coherent observer states, because conflating the two is one of the framework's named overclaim traps.

## What it means, in plain terms

The author's triangle pairs three readouts — harmonic (Euler–Mascheroni), golden-ratio, and logarithmic — over a single latent source. Observational SUCC asks whether those three vertices are three *independent axioms* or whether they are *coordinates on one smooth statistical surface*. The answer is the latter: the triangle is a surface of probability distributions, parametrised by a clock (a rate) and a grade (an extrusion depth), and geometry on that surface — distances, angles, curvature — measures **how distinguishable neighbouring source-states are**. "Extruded" refers to the extra integer coordinate $`j`$ (the number of successes recorded by the declared auxiliary instrument), which lifts the one-dimensional source family into a worldtube of distributions.

## Why it is necessary in the framework

SUCC needs a geometry that an observer can actually *build from counts*, not one postulated on a manifold. The Fisher–Rao metric is exactly that: it is the second-order cost of telling two source-states apart from data, and it exists the moment the family of distributions is declared. The extruded triangle supplies the smallest honest example — a curved statistical base with a *measurable source jet* — on which SUCC can test whether the author's golden/harmonic/logarithmic marks are forced by the authentic four-pole source or are artefacts of a chosen reference. It is the information-geometry counterpart of the geometric program in [Observational General Relativity](Observational-General-Relativity.md), and its central cautionary result is precisely that a *positive* information metric is categorically unlike a *Lorentzian* one.

## How it differs from the conventional use

In standard information geometry one studies the Fisher metric of a given parametric family and its dual-flat structure. Two features make the SUCC object its own:

1. **The family is source-locked, not generic.** The density is built from the authentic BBP four-pole kernel $`Q(x)=4-2e^{-3x}-e^{-4x}-e^{-5x}`$, with a declared auxiliary Pascal instrument supplying the extrusion. A "fake" source $`Q_{\mathrm{fake}}(x)=15x`$ matched to the same leading jet gives a *different* curvature, and that difference is an exact native-source discriminator (EX-01).
2. **The geometry is diagnostic, firewalled from proof.** SUCC uses the curvature to tell authentic from counterfeit sources, but explicitly forbids promoting the Fisher metric to the Lorentzian scalar curvature of a spacetime, or to anything that would bear on normality. The metric is "seed-blind": it cannot by itself see the coherent same-forcing lock that the π-normality program must defeat.

## Rigorous definition

In the original discrete coordinates $`(n,m,j)`$ the unnormalized one-word measure is

```math
\widetilde M_{n,m,j}(dx)=e^{-A x}\,Q(x)\,\bigl(1-e^{-8x}\bigr)^{j}\,dx,\qquad A=8(n+m-j)-7 .
```

Extend to real $`A\gt0`$ and $`j\gt-2`$, normalize by $`Z(A,j)`$, and set $`r=j+2\gt0`$. This is a **two-parameter exponential family** with independent sufficient statistics $`-x`$ and $`\log(1-e^{-8x})`$; their covariance is positive definite because no nonzero linear combination is constant on $`x\gt0`$. The Fisher metric in natural coordinates is the Hessian $`\mathrm{Hess}\,\log Z`$. The scaled variable $`y=Ax`$ tends to $`\mathrm{Gamma}(r,1)`$, and in the limiting coordinates $`(\tau=\log A,\ r)`$ the Fisher line element is

```math
ds_F^2 = r\,d\tau^2 - 2\,d\tau\,dr + T\,dr^2,\qquad T=\psi_1(r),\ P=\psi_2(r),
```

where $`\psi_1=\psi'`$ is the trigamma and $`\psi_2=\psi''`$ the tetragamma function. Its Gaussian curvature is

```math
K_0(r)=\frac{rP+T}{4\,(rT-1)^2}.
```

**Theorem (EX-01, PROVED).** $`K_0(r)\lt0`$ for every $`r\gt0`$. The proof shows $`rT=\int_0^\infty e^{-u}\,\frac{u/r}{1-e^{-u/r}}\,du\gt1`$ with negative derivative, since $`z/(1-e^{-z})`$ is strictly increasing; hence the numerator sign makes $`K_0`$ negative throughout. The pullback of this metric to the three extrusion coordinates is positive semidefinite with an **exact redundant direction** $`(1,-1,0)`$, so it **cannot** be a nondegenerate three-dimensional Lorentz metric — a first, structural signature warning.

## A simple worked example: curvature at the BBP point

The authentic four-pole source sits at the rank-two boundary $`r=2`$ (because $`Q(x)=15x+O(x^2)`$). Evaluate the curvature there. Using $`T=\psi_1(2)=\tfrac{\pi^2}{6}-1\approx0.6449`$ and $`P=\psi_2(2)=-2(\zeta(3)-1)\approx-0.4041`$,

```math
K_0(2)=\frac{2P+T}{4\,(2T-1)^2}=\frac{-0.808+0.645}{4\,(0.290)^2}\approx-0.49\ \lt\ 0 .
```

The surface is genuinely hyperbolic at the author's own point. Now compare the authentic source to the Gamma-matched fake with clock shift $`c=59/30`$: the dossier's exact Hessian/third-jet expansion gives

```math
K_{\mathrm{auth}}(A,j)-K_{\mathrm{fake}}(A+c,j)=\frac{d\,K_1(r)}{A^2}+O(A^{-3}),\qquad d=\tfrac{1379}{1800},
```

and at $`r=2`$ the coefficient $`K_1(2)`$ is **strictly negative** (rigorous tail bounds give an upper bound $`-2228/15625`$). The authentic triangle curves *more* than its counterfeit: an analytic native-source discriminator, though not a classification up to all nonlinear reparametrizations. The Oily–Macaroni vertex at $`j=0`$ is the harmonic–golden contrast $`D(2)=\psi(2)-\lambda^2=(1-\gamma)-\lambda^2=\lambda-\gamma=\Omega`$, with $`\lambda=\varphi^{-1}=(\sqrt5-1)/2`$; see [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md).

## Fisher–Rao versus quantum-Fisher: the split

When the observer state is a coherent superposition over a *marked* orthogonal family $`H_a`$ rather than a bare probability, the relevant metric is the quantum (projective) one, and it is strictly richer. For a smooth normalized ray $`z(x)=\sum_a\sqrt{p_a(x)}\,v_a(x)`$ with normalized $`v_a`$, the projective metric splits **exactly** into three nonnegative parts (EX-06, PROVED-LOCAL):

```math
Q_k=\underbrace{\frac14\sum_a\frac{(d_k p_a)^2}{p_a}}_{\text{Fisher--Rao (classical)}}+\underbrace{\sum_a p_a\,G_a}_{\text{within-family quantum}}+\underbrace{\mathrm{Var}_p(b_a)}_{\text{phase-connection variance}},
```

where $`b_a=\mathrm{Im}\langle v_a,d_k v_a\rangle`$ is the family's Berry connection and $`G_a`$ its quantum metric. The first term is precisely the Fisher–Rao geometry of the extruded triangle; the other two are invisible to any probability-only table. There is also an exact Fisher chain rule $`I_{\mathrm{fine}}=I_{\mathrm{macro}}+\sum_a p_a I_{b\mid a}`$: a coarse observer sees only part of the full motion, and unresolved families add a strictly positive correction.

**Worked contrast.** The ray $`(|0\rangle+e^{it}|1\rangle)/\sqrt2`$ has **constant** probabilities (Fisher–Rao speed zero) yet projective speed-squared $`1/4`$ — all of its motion lives in the phase sector. Conversely $`e^{it}z_0`$ is a fixed ray (zero projective metric) whose realized complex field still carries a nonzero phase current. The moral is the framework's standing firewall: **probability-only data do not determine the full physical stress or geometry**, and a positive information metric is not a quantum amplitude.

## Main established results (with labels)

- Two-parameter exponential family with exact negative Fisher curvature $`K_0(r)\lt0`$, redundant pullback direction $`(1,-1,0)`$ — **PROVED** (paper + exact quadrature), EX-01.
- Native-source curvature discriminator vs the Gamma-matched fake, strictly negative at $`r=2`$ — **PROVED-LOCAL**, EX-01.
- Quantum/Fisher three-way split and hierarchical probability/phase ledger — **PROVED-LOCAL** (finite marked family), EX-06.
- Gamma-shape emergence $`y=Ax\Rightarrow\mathrm{Gamma}(r,1)`$ and the harmonic–golden posterior readout $`D(r)=\psi(r)-\lambda^{r}`$ — **CLASSICAL** under stated regularity, ET-05/06.
- Exact spherical Einstein–Hilbert reduction of the regular Oily chart — **CLASSICAL / PAPER-PROVED** (declared lift, not an identification with spacetime), EX-02.

## Limitations and counterexamples

- **Signature obstruction (EX-09):** a positive semidefinite real Fisher or fidelity metric can never equal the Lorentzian spacetime metric $`g`$, even up to a positive scalar — evaluate a timelike vector. No metric is obtained "by redefining Ricci to equal a probability Hessian."
- **Seed-blindness:** the Fisher curvature cannot distinguish the same-forcing lock that the normality program must break, so it is a source *diagnostic*, never a step toward π normality.
- **Not a full classification:** a positive-source mutant $`Q_\varepsilon=Q+\varepsilon(1-e^{-x})^3`$ matches the first jet, so the discriminator identifies the authentic source only at the declared matching, not up to all reparametrizations.
- **The golden fixed point is a choice:** the golden reference $`\lambda`$ realizing $`\Omega=\lambda-\gamma`$ is a declared auxiliary iteration; the authentic *source rank* is forced to be $`2`$, but the observer clock that recovers a golden root must stay distinguished from that rank (TG-11 golden-locus theorem).

## Related concepts and Principia chapters

Related articles: [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md) · [Observational General Relativity](Observational-General-Relativity.md) · [Observer Relative Quantum Mechanics](Observer-Relative-Quantum-Mechanics.md) · [The Gamma Operator and ER EPR](The-Gamma-Operator-and-ER-EPR.md) · [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [The Finite Observer](The-Finite-Observer.md).

Principia chapters: [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (the operational triangle and Triangle Genesis) · [Bookset Vol III The Gamma Coupled Program](Bookset-Vol-III-The-Gamma-Coupled-Program.md) (the native-curvature extrusion).

Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) · [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

## Exact repository references

- Statistical curvature, native-source discriminator: `research/2026-12-09/principia_extrusionis_native_curvature/GEOMETRY.md` (EX-01), with the Einstein–Hilbert reduction and vacuum-lift obstruction (EX-02, EX-03).
- The exact source-locked worldtube and the Gamma/harmonic/golden readout: `research/2026-10-30/time_extrusion/TIME_EXTRUDED_TRIANGLE.md` (ET-01, ET-05..07).
- Quantum/Fisher split, Fisher chain rule, signature obstruction: `research/2026-12-10/principia_expansionis/OBSERVATIONAL_GR.md` (EX-06, EX-09).
- The operational triangle, sufficiency, golden locus, and the firewall: `docs/OPERATIONAL_TRIANGLE.md` (TG-01..13); naming provenance in `research/2026-10-28/AUTHOR_ANALOGY_PROVENANCE_LEDGER.md`.
- Classical background: P. Facchi et al., *Classical and quantum Fisher information in the geometrical formulation of quantum mechanics*, Phys. Lett. A 374 (2010) 4801–4803; NIST DLMF §5.5 (digamma/polygamma).
