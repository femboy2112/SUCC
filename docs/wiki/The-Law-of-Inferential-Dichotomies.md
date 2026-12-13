# The Law of Inferential Dichotomies

*Status: this is Leah's proposed law, developed inside Observational SUCC. Its core statements (Sections 1–4 of the source) are PROVED-LOCAL — finite and set-theoretic deductions under stated hypotheses, reusing classical signed-graph balance and SUCC's target-factorization theorem. The π application is a set of countermodels and an OPEN source question, not a resolution. π base-16 normality and RH remain OPEN. The authoritative scoreboard is [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md).*

---

## 1. What it means, in plain terms

People reason by forcing a fork: "either it's $`P`$ or it's $`Q`$." Classical logic lets you do that with *any* proposition and its own negation — "$`P`$ or not-$`P`$" is always safe. The dangerous move is the quiet substitution that replaces "not-$`P`$" with a **named rival** $`Q`$. The Law of Inferential Dichotomies says that this move is not free: treating two named explanations as an exclusive binary owes **two separate proofs**.

1. **Complementarity** — that $`P`$ and $`Q`$ really cover all the possibilities, so eliminating one forces the other. (Otherwise there is a gap: a case where *neither* holds.)
2. **Distinguishability** — that the observation you plan to use actually tells $`P`$ and $`Q`$ apart. (Otherwise there is an overlap: a case where *both* hold, and your evidence cannot separate them.)

Skip either proof and the fork leaks. The law makes both debts explicit and attaches an exact cost to each.

## 2. Why it is necessary in the framework

Observational SUCC spends most of its discipline refusing false binaries: "normal or periodic," "independent or non-normal," "signal or noise," "this source or that source." Each of those is a named dichotomy, and each hides the same risk — that the two labels neither exhaust the admissible models nor are separated by the toolkit at hand. The law is the general theorem that turns this recurring worry into a checklist. It is also where the ontology shows its hand: the cost of a wrong fork is computed *relative to the declared space of possibilities and source interpretation*, exactly the carrier-relative stance the rest of the theory insists on.

## 3. How it differs from the conventional use

Classical logic already has excluded middle, disjunction, and De Morgan duality; none of that is new. What the law adds is the **typed accounting** peculiar to SUCC. The two obligations are tied to concrete sets — a *gap* set and an *overlap* set — that can be exhibited as refuting witnesses. The "causal reverse dual" gives the backward inference a genuine quantifier (May/Must) and a domain, instead of pretending a unique inverse cause exists. And the question of whether local binary distinctions can share one global pair of names is answered by the classical signed-graph balance criterion, reused on explanatory labels rather than on social ties.

## 4. Rigorous definition / the declared model

Let $`X`$ be the nonempty set of admissible histories or models under the declared premises, and interpret the explanations $`P,Q`$ by subsets $`A,B\subseteq X`$. Define the **gap** and **overlap**

```math
G=X\setminus(A\cup B),\qquad O=A\cap B.
```

Each intended inference costs a specific emptiness condition (`docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md:8-21`):

- "$`P`$ or $`Q`$" (equivalently $`\neg P\Rightarrow Q`$) requires $`G=\varnothing`$; a refuting witness is a case where neither applies.
- "$`Q\Rightarrow\neg P`$" requires $`O=\varnothing`$; a refuting witness is a case where both apply.
- Substituting $`Q`$ for $`\neg P`$ in *every* context requires full complementarity $`B=X\setminus A`$; the symmetric difference is exactly $`B\mathbin{\triangle}(X\setminus A)=G\sqcup O`$.

**The causal reverse dual.** Fix an intervention and record which causes can produce which effects as $`R_i\subseteq X\times Y`$; for a reported effect $`y`$, its feasible causes are $`F_y=\{x:(x,y)\in R_i\}`$, and only nonempty fibers license inference. For $`A\subseteq X`$,

```math
\mathsf{May}(A)=\{y\in Y_*:F_y\cap A\neq\varnothing\},\qquad \mathsf{Must}(A)=\{y\in Y_*:F_y\subseteq A\},
```

and these are Boolean duals, $`\mathsf{Must}(A)=Y_*\setminus\mathsf{May}(X\setminus A)`$. A classifier of every realized effect exists iff the overlap of the possible-cause sets is empty — this is PO-K1 applied to the binary target (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:23-36`). **Status: PROVED-LOCAL.**

**Exact finite error budget.** For finite $`X`$, a deterministic evidence map $`f:X\to Y`$, nonnegative weights $`w_x`$ summing to one, and $`A_0=A\setminus B`$, $`B_0=B\setminus A`$, the least possible error of any forced binary decoder is

```math
w(G)+w(O)+\sum_{y\in f(X)}\min\{\,w(F_y\cap A_0),\ w(F_y\cap B_0)\,\}.
```

The gap and overlap mass is always lost; each remaining fiber loses whichever side you do not name. Refining the evidence can only weakly decrease the sum (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:38-45`). **Status: PROVED-LOCAL.**

**Global naming (signed-graph balance).** If $`X`$ is covered by local binary labelings whose names may be freely swapped per context, a single global pair of names (up to one swap per connected component) exists iff on every overlap the label difference is constant and around every cycle those differences XOR to zero — the Harary balance criterion applied to explanatory labels (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:49-54`). **Status: PROVED-LOCAL / CLASSICAL.**

## 5. A simple worked example

On $`X=\{a,b,c\}`$ take $`A=\{a,b\}`$ and $`B=\{b,c\}`$. The two explanations are **exhaustive but overlapping**: eliminating $`P`$ selects $`Q`$ (there is no gap), but *observing* $`P`$ leaves $`Q`$ still possible at $`b`$ (the overlap $`O=\{b\}`$ is nonempty). So the "or" is sound while the "excludes" is not — exactly one of the two debts is paid.

Swap to $`A=\{a\},B=\{b\}`$ on the same $`X`$: now the explanations are **disjoint but incomplete**. Collecting evidence against $`P`$ at $`c`$ still leaves $`Q`$ false — the gap $`G=\{c\}`$ leaks.

For global naming, take three overlapping contexts $`(x,y),(y,z),(z,x)`$ each with local labels $`(0,1)`$. Every local partition is coverage-and-exclusivity sound, each overlap forces a flip, and the three flips sum to one — an **odd cycle**. No single global binary label can carry all three distinctions; at least three global labels are needed, and three suffice (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:49-56`).

## 6. Main established results (with status labels)

- **Cost table and substitution theorem** — the exact $`G=\varnothing`$ / $`O=\varnothing`$ / full-complement conditions and $`B\triangle(X\setminus A)=G\sqcup O`$. **PROVED-LOCAL** (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:8-21`).
- **May/Must duality and the binary classifier criterion** — the causal reverse dual, grounded in PO-D1 transcripts and PO-K1. **PROVED-LOCAL** (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:23-36`).
- **Exact finite error budget** — the closed-form minimum decoder loss, weakly monotone under evidence refinement. **PROVED-LOCAL** (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:38-45`).
- **Signed-graph balance for shared names** — reuse of SUCC's MCD-05/06 closed-walk criterion and the odd-triangle witness (729 signed four-vertex graphs: 393 consistent, 336 obstructed). **CLASSICAL / PROVED-LOCAL** (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:49-58`).

## 7. Limitations and counterexamples

- **Distinguishable does not mean differently labelled.** Being able to tell two sources apart experimentally does **not** force them to carry distinct explanatory labels; an omitted rival dictionary is a source-adequacy issue, an unresolved distinction inside the admitted class is a toolkit issue (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:36,56`).
- **The π application is not a resolution.** Section 5 of the source applies the law to π base-16 normality. On the circle map $`T(x)=16x\bmod 1`$, normality is equivalent to the set $`\mathcal V(x)`$ of subsequential orbit limits being the single Lebesgue measure $`\lambda`$, so the exact rival is

  ```math
  \exists\,\nu\in\mathcal V(x)\quad\text{with}\quad \nu\neq\lambda .
  ```

  Specifying a *particular* failure mechanism (periodic, concentrated) as the sole alternative leaves a gap: there are atomless, full-support invariant laws and alternating-run constructions that are non-uniform in entirely different ways. Even the *existence* of a single limiting law needs proof when you name a failure mechanism. **Status: countermodels + OPEN source question** (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:60-72`).
- **Depth does not close the fork.** At any fixed measurement depth two stationary models can match all joint leading-word, carry and frequency statistics yet produce a Haar sum versus a periodic sum; and "independent" versus "non-normal" leave a gap even at infinite depth. A hostile rival built by changing the forcing cannot settle the global quantifier for the authentic π path (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:74-82`).
- **Scope.** A missing source model, an incompatible causal intervention, an unanchored dictionary, or an unequal pair of explanations on one feasible fiber each invalidates a proposed application (`LAW_OF_INFERENTIAL_DICHOTOMIES.md:70`).

## 8. Related concepts and PRINCIPIA chapters

Related articles: [Knowledge Volume and Identification](Knowledge-Volume-and-Identification.md) (PO-K1, the factorization the binary classifier rests on), [The Observer and the Act of Observation](The-Observer-and-the-Act-of-Observation.md) (PO-D1 transcripts behind the causal reverse dual), [Proof Access and Method](Proof-Access-and-Method.md) (source adequacy vs toolkit limits), [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) (hostile rivals and matched controls), [The Pi Normality Program](The-Pi-Normality-Program.md) and [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md) (where the exact π rival lives). PRINCIPIA: [Bookset Vol I Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) (the PO-D1 / PO-K1 machinery reused here) and [Bookset Vol II Genesis to Proof Spine](Bookset-Vol-II-Genesis-to-Proof-Spine.md) (the π frontier).

## 9. Exact repository references

- `docs/LAW_OF_INFERENTIAL_DICHOTOMIES.md` — cost table and substitution proof (8-21), May/Must causal reverse dual (23-36), exact finite error budget (38-45), signed-graph balance and odd triangle (49-58), π audit and exact rival (60-72), depth/same-cell and recent-injection applications (74-82), status and falsification (70).
- `docs/principia_observatoris/01_source_observer.md` — PO-D1 transcript construction (20-49) used by §2.
- `docs/principia_observatoris/03_knowledge_proof.md` — PO-K1 binary-target factorization (18-42).
- `research/2026-12-07/inferential_dichotomies/` — the finite probe and proof receipts.

---

*Previous: [Proof Access and Method](Proof-Access-and-Method.md) · Next: [Causality Horizons and Causal Proximity](Causality-Horizons-and-Causal-Proximity.md).*
