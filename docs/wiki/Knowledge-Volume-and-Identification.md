# Knowledge Volume and Identification

*Status: this page states Observational SUCC's theory of what a finite observer can know about a target. The identification theorem is CLASSICAL; the hidden-fiber error bound is PROVED-LOCAL on a stated finite-dimensional domain; "knowledge volume" is an exact CLASSICAL linear-algebra quantity. Nothing here advances π base-16 normality (OPEN), RH (OPEN), or any physical-access claim. The authoritative scoreboard is [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).*

---

## 1. What it means, in plain terms

Suppose an observer has run its experiments and holds a bundle of readings. Two questions follow. First: *is the thing I actually care about now pinned down?* That is **identification** — whether the target is a function of the evidence. Second: *how much of the system have my readings reached into at all?* That is **knowledge volume** — a count of the independent directions the readings span.

The two questions are not the same, and the gap between them is where the whole theory earns its keep. Two source states that read identically through every allowed measurement are **observationally indistinguishable**; they form a hidden fiber. A target is known exactly when it never disagrees across such a fiber. And when a prediction *does* depend on the hidden fiber, there is an exact, unbeatable error you are stuck with — the **hidden-fiber prediction-error theorem** says precisely how large it is.

## 2. Why it is necessary in the framework

A finite observer cannot reconstruct the whole world, and SUCC's earlier architecture once wrongly demanded that every observer jointly recover the entire hidden state. That requirement was too strong and was corrected: the right notion is **target-relative** (`docs/CARRIER_RELATIVE_TARGETS.md:11-19`). You do not need to know everything to know the one thing you are after; conversely, spanning many directions ("large volume") does not mean the specific target is resolved, nor that it is numerically recoverable. Keeping identification, volume, and quantitative recovery as three separate measurements is what prevents the recurring overclaim that "we observed a lot, therefore we know the answer."

## 3. How it differs from the conventional use

The underlying facts are classical — target factorization is elementary set theory, the error bound is optimal-recovery theory (Foucart–Liao), and knowledge volume is the dimension of a span. What SUCC adds is the *typing and the firewall*. Identifiability is split from executable identification and from source adequacy as three non-mergeable obligations; the error bound is stated with an explicit hidden kernel $`N=\ker P`$ so that "a hidden horizon" becomes target-dependent rather than absolute; and knowledge volume is explicitly forbidden from being read as a probability of truth, an analytic mass, or a count of computational path-names (`research/2026-11-24/principia_math_of_math/KNOWLEDGE_VOLUME.md:18,106`).

## 4. Rigorous definition / the declared model

**Target identification (PO-K1).** Let $`\Omega`$ be a declared class of admissible sources, $`E:\Omega\to Z`$ an interpreted evidence map, and $`P:\Omega\to V`$ the target. A unique factor $`\bar P:E(\Omega)\to V`$ with $`P=\bar P\circ E`$ exists iff

```math
\forall x,x'\in\Omega,\quad E(x)=E(x')\ \Longrightarrow\ P(x)=P(x').
```

In words: a target is identified exactly when the evidence map *loses no distinction the target needs*. Only a nonempty fiber licenses identification; an empty fiber is incoherent/out-of-model, not a license for vacuous truth. **Status: CLASSICAL / existing SUCC result** (`docs/principia_observatoris/03_knowledge_proof.md:18-42`).

**Observational indistinguishability.** Write $`x\sim_E y`$ when $`E(x)=E(y)`$. An evidence value is a class $`[x]`$, not a reconstructed ontic state; the hidden fiber is the whole class (`docs/CARRIER_RELATIVE_TARGETS.md:11-19`).

**Knowledge volume.** For a finite-dimensional $`\mathbb Q`$-space $`V`$, a readout $`P:V\to W`$, and admissible linear actions $`A_a`$, the counterfactual report bank through horizon $`m`$ spans

```math
\mathcal K_m=\mathrm{span}_{\mathbb Q}\bigl\{\lambda\,PA_w:\lambda\in W^*,\ |w|\le m\bigr\}\subseteq V^*,\qquad \mathcal K_m\subseteq\mathcal K_{m+1}.
```

Its dimension is the exact toolkit-relative **linear knowledge volume**: a target functional $`t`$ is determined by all reports through $`m`$ iff $`t\in\mathcal K_m`$; otherwise annihilator duality produces a nonzero hidden witness $`v`$ on which every report vanishes but $`t(v)\neq0`$. **Status: CLASSICAL linear algebra** (`research/2026-11-24/principia_math_of_math/KNOWLEDGE_VOLUME.md:9-20`).

**The hidden-fiber prediction-error theorem (CG-03).** Let $`V,W`$ be finite-dimensional Hilbert spaces, $`P:V\twoheadrightarrow W`$ a surjection with $`N=\ker P`$, and $`F:V\to Z`$ linear into a normed space. Let $`\Pi_N`$ be the orthogonal projection onto $`N`$. Then the best possible worst-case error over *all* predictors, even nonlinear ones, is the size of $`F`$ restricted to the hidden fiber:

```math
\inf_{g:W\to Z}\ \sup_{\lVert x\rVert\le 1}\lVert Fx-g(Px)\rVert=\lVert F|_N\rVert=\lVert F\Pi_N\rVert,
```

attained by the linear predictor $`g_*(y)=FP^\dagger y`$, where $`P^\dagger`$ inverts $`P`$ on $`N^\perp`$. **Status: PROVED-LOCAL** (elementary optimal recovery, self-contained) (`docs/principia_observatoris/02_causality_geometry.md:100-158`).

The three readings fit together: $`F|_N=0`$ is exactly PO-K1 identifiability for the linear target $`F`$; a nonzero $`\lVert F|_N\rVert`$ is the irreducible debt the hidden fiber charges.

## 5. A simple worked example

Take $`\Omega=\{0,1\}^3`$ with evidence $`E(x,y,h)=(x,y)`$ and target $`P(x,y,h)=x\oplus y`$. The pair $`(x,y)`$ is visible, so XOR factors through $`E`$ and is identified; but $`h`$ is free in every fiber, so the full state is not recovered. Identification of the needed target coexists with permanent ignorance of $`h`$ (`03_knowledge_proof.md:33-34`).

For knowledge volume, take $`V=\mathbb Q^3`$, readout $`P=(1,0,0)`$ and the nilpotent shift $`A`$ sending $`e_1\mapsto 0,\ e_2\mapsto e_1,\ e_3\mapsto e_2`$. The lawful reports are $`P=(1,0,0)`$, $`PA=(0,1,0)`$, $`PA^2=(0,0,1)`$, so the volumes grow

```math
(\dim\mathcal K_0,\dim\mathcal K_1,\dim\mathcal K_2,\dim\mathcal K_3)=(1,2,3,3).
```

The third coordinate was real from the start but invisible to the initial readout; two lawful steps transport it into view, and no information is fabricated. Duplicating a report or adding differently named identity actions adds **no** rank — a built-in stop against counting correlated paths as independent knowledge (`KNOWLEDGE_VOLUME.md:24-49`).

## 6. Main established results (with status labels)

- **PO-K1 target factorization** — necessary-and-sufficient semantic identification. **CLASSICAL** (`03_knowledge_proof.md:18-42`).
- **Three non-mergeable obligations** — identifiability, executable identification, and source adequacy are distinct; each can fail while the others hold. **CLASSICAL / PROVED-LOCAL** (`03_knowledge_proof.md:44-56`).
- **CG-03 hidden-fiber error** — exact minimax prediction debt $`\lVert F|_N\rVert`$; one-step form $`\inf_B\lVert PA-BP\rVert=\lVert K_A\rVert`$. **PROVED-LOCAL** (`02_causality_geometry.md:100-158`).
- **Retained-evidence monotonicity (PO-K3)** — extending a *retained* record can only shrink the compatible fiber, so a once-identified fixed past target stays identified: $`h\preceq h'\Rightarrow B_{h'}\subseteq B_h`$ and $`I(B_h)\subseteq I(B_{h'})`$. **CLASSICAL** (`03_knowledge_proof.md:139-162`).
- **Knowledge volume** — exact rational rank of $`\mathcal K_m`$; full rank does **not** imply a uniform detection bound. **CLASSICAL** (`KNOWLEDGE_VOLUME.md:9-20,51-71`).

## 7. Limitations and counterexamples

- **Identifiability is not executability.** With $`\Omega=\mathbb N`$, $`E(n)=n`$, and $`P(n)=`$ "program $`n`$ halts," PO-K1 holds but no total computable decoder exists — the classical halting obstruction (`03_knowledge_proof.md:51-55`).
- **Single-copy destruction.** A three-state witness has every pair separated by *some* probe, yet no single-copy policy determines $`1_{\{C\}}`$ because the first probe merges two states with opposite target values (`03_knowledge_proof.md:58-72`).
- **Distinct laws need not be finitely distinguishable (PO-K2s).** Bernoulli $`p=1/3`$ vs $`p=2/3`$ share full support; no zero-error almost-surely-finite policy identifies which law was used (`03_knowledge_proof.md:107-129`).
- **Full rank is not analytic mass.** With the shear $`A_N`$ fixing $`e_1`$ and sending $`e_2\mapsto e_2+\tfrac1N e_1`$, the two-row report matrix has determinant $`1/N`$: its rank is $`2`$ for every finite $`N`$, yet the hidden direction is seen only at scale $`1/N`$, so a finite-precision sensor still fails (`KNOWLEDGE_VOLUME.md:51-71`).
- **Do not compress to one scalar.** Rank, valuation, conditioning, source authentication, logical proof and completion are *different* diagnostics; "knowledge volume" is a family of constructible directions plus a typed vector of access/obstruction readings, never a single truth score (`KNOWLEDGE_VOLUME.md:106`).

## 8. Related concepts and PRINCIPIA chapters

Related articles: [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) (the observer that does the measuring), [The Finite Observer](The-Finite-Observer.md), [Proof Access and Method](Proof-Access-and-Method.md) (the `FieldClass` taxonomy for global targets), [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md) (the hidden-response map $`K_A`$ and causal reach), [Information Parallax and Hidden Causal Rails](Information-Parallax-and-Hidden-Causal-Rails.md), [Zero Is Not One Thing](Zero-Is-Not-One-Thing.md) (the measurement-kernel null $`\ker P`$ as one typed zero), and [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md). PRINCIPIA: [Bookset Vol I Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) (Liber Tertius, *De Cognitione et Demonstratione*, and Liber Secundus for CG-03); see [Mathematical Foundations and Prerequisites](Mathematical-Foundations-and-Prerequisites.md).

## 9. Exact repository references

- `docs/principia_observatoris/03_knowledge_proof.md` — PO-K1 (18-42), three obligations + halting (44-56), single-copy witness (58-72), PO-K2s common support (107-129), PO-K3 monotonicity (139-162).
- `docs/principia_observatoris/02_causality_geometry.md` — CG-02 hidden-response map (57-98), CG-03 optimal hidden-fiber error (100-158).
- `docs/CARRIER_RELATIVE_TARGETS.md` — target-relative correction and the observer algebra (11-19, §2).
- `research/2026-11-24/principia_math_of_math/KNOWLEDGE_VOLUME.md` — knowledge volume definition, ranks, det $`1/N`$ control, no-single-scalar firewall.
- `docs/AXIOM_OF_INFORMATION_CONSERVATION.md` — the fiber theorem underlying "A factors through the full update."

---

*Previous: [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) · Next: [Proof Access and Method](Proof-Access-and-Method.md).*
