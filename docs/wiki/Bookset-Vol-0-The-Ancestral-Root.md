# Bookset Vol. 0 — The Ancestral Root

**Reader’s first construction.** [Complete the successor ray and the successor loop](../ascensio/README.md). Compare their isotropy, then trace [the ordered carry](../ascensio/AFFINE.md) before passing to any quotient. This separates the motivating arithmetic intuition from the universal property that survives it.

*PRINCIPIA reading path — Part 1 of 10. ← Previous: start of path · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 2 · Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) →*

This volume is the root of the manuscript lineage: the layer the later books inherit from and never replace. It has two parts that are deliberately kept apart. The first is the project's **name** — the hedged homage to Whitehead and Russell's *Principia Mathematica*, carried by exactly one imported classical tool, the ancestral (hereditary-predicate) reachability criterion (origin #263), together with the exact counterexample that explains why the *original* source must stay attached. The second is the project's **substrate** — a handful of pre-Observatoris carrier bridges (#306, #309, #310, #417, #499, #504) that build the zero-seeded four-pole BBP recurrence, the universal successor carrier, the prime-Frobenius tap, and the virtual-gauge circle on which the entire later program runs.

Both parts are infrastructure. The ancestral criterion is **CLASSICAL** and is used classically; the carrier bridges are **PROVED-LOCAL** machinery. Neither proves any normality result, and nothing in this volume touches the open arithmetic frontier. That honesty is the point of putting them first.

---

## 1. The problem this volume inherits

The bookset does not inherit a problem from an earlier manuscript — it is the first volume. What it inherits instead is a *demand*, stated in the project's working agreement: every meaningful claim must carry its domain, definitions, hypotheses, quantifiers, status label, derivation, provenance, countermodels, and a next falsification opportunity. A library that aspires to that standard needs a declared starting point: a classical idea it can lean on without proving, and a concrete source it can compute against. Volume 0 supplies both, and — just as importantly — fixes the exact boundary of each, so no later chapter can quietly borrow more than was established here.

Two failure modes are guarded against from the outset. The first is a *naming* overclaim: letting the word "Principia" suggest that SUCC is a replacement foundation for mathematics, or that it claims historical influence or scholarly priority. The second is a *transport* overclaim: letting a clean reachability or invariance statement be read as if it controlled the signed averages that a normality proof actually requires. The counterexample in this volume is the receipt against the second failure mode; the explicit status line in the connection document is the receipt against the first.

---

## 2. The author's motivating intuition

The motivating picture is simple and is kept as *motivation*, separated from the theorem. Mathematical justification should be explicit: one should be able to say which premises are assumed, which steps are taken, and — crucially for a theory about observers — what survives when a source is seen only through a representation, a quotient, a computation, or a limit. *Principia Mathematica* (1910) is the canonical exemplar of making justification explicit, and its Part II, Section E develops induction through relations: §90 defines the **ancestral relation** using hereditary classes, crediting Frege. The intuition SUCC takes from this is that a statement "$`y`$ is reachable from $`x`$" can be pinned down not by drawing all possible transitions, but by quantifying over **every invariant that contains the start** — a far more disciplined handle. The companion intuition, which is SUCC's own, is that once an observer identifies states, that handle can silently break: the invariant you check may not be closed once two states are declared the same.

Picture, realization, theorem, open obligation are kept in that order throughout. The picture is "reachability is pinned down by invariants containing the start." The realization is the hereditary-predicate criterion below. The theorem is its exact equivalence, PAP-01. The open obligation is that reachability alone supplies no frequency or equidistribution law — the π frontier is untouched.

---

## 3. Mathematical language needed

The criterion is stated for an arbitrary set and an arbitrary relation; no finiteness, surjectivity, determinism, probability, or choice of fibre representative is assumed. Let $`S`$ (also written $`X`$) be a set and $`R\subseteq S\times S`$ a relation. Write $`R^*`$ for the **reflexive transitive closure**: $`R^*(x,y)`$ means a finite sequence of $`R`$-steps from $`x`$ to $`y`$, allowing zero steps. A predicate $`P:S\to\mathrm{Prop}`$ (equivalently a subset $`U\subseteq S`$) is **hereditary**, or **forward closed**, when it is preserved by one step:

```math
\forall u,v\in S,\qquad P(u)\land R(u,v)\ \Rightarrow\ P(v).
```

For the observer side, let $`q:X\to Y`$ be an **observation map**. Three derived objects carry the argument: the reachable set $`\mathrm{Reach}_R(x)=\{z: xR^*z\}`$, the saturation $`\mathrm{Sat}_q(U)=q^{-1}(q(U))`$ (every state observationally indistinguishable from something in $`U`$), and the **existential observation relation** $`Q`$ on $`Y`$,

```math
a\,Q\,b\ \iff\ \exists u,v\;\bigl(q(u)=a\ \land\ uRv\ \land\ q(v)=b\bigr).
```

Each $`Q`$-edge has a source witness, but two consecutive $`Q`$-edges may use **incompatible representatives** of the same observation fibre. That mismatch is exactly the defect audited in Part 6.

A convention is fixed carefully, because it is where the modern form departs from the 1910 text. SUCC's $`R^*`$ includes $`xR^*x`$ for every $`x`$, including isolated states; *Principia* §90 restricts the reflexive case to the **field** of the relation. The two agree on the field and differ only for empty relations and isolated points, so SUCC uses a *modern reformulation*, not a literal transcription.

---

## 4. The construction: the ancestral criterion (#263)

### 4.1 The hereditary-predicate characterization (PAP-01)

The central classical statement is the equivalence between a finite path and satisfaction of every invariant containing the start. For all $`x,z\in X`$:

```math
x\,R^*\,z\quad\Longleftrightarrow\quad \forall U\subseteq X\;\bigl(x\in U\ \land\ \mathrm{Closed}_R(U)\ \Rightarrow\ z\in U\bigr),
```

where $`\mathrm{Closed}_R(U)`$ is the forward-closure condition of Part 3. The proof is short and works without enumerating $`X`$ or its subsets. **Forward:** a finite path preserves membership in every forward-closed set, by induction on path length. **Reverse:** take $`U=\mathrm{Reach}_R(x)`$; it contains $`x`$, and appending one edge shows it is forward closed, so the right-hand side forces $`z\in\mathrm{Reach}_R(x)`$, i.e. $`xR^*z`$. The universal quantifier over predicates is mathematical, not an instruction to run infinitely many tests. This is PAP-01, status **CLASSICAL**, with a paper proof and a Lean declaration (`PrincipiaAncestral.lean`) whose kernel receipt exports the theorem type with no axiom dependencies.

This gives two clean proof routes. A **source path** witnesses reachability. A **hereditary invariant** that contains the source but excludes a proposed endpoint witnesses *non*-reachability. On a declared finite carrier both can be checked exactly; on an infinite carrier a symbolic invariant replaces an unbounded search.

### 4.2 Projection is sound in one direction only (PAP-02)

Observation never destroys a real path: for all $`x,z`$, $`xR^*z\Rightarrow q(x)\,Q^*\,q(z)`$ (project each edge, using that edge's own endpoints as the existential witnesses; an empty path projects to an empty path). Status **CLASSICAL**. The converse is where the subject becomes interesting — and where it fails without extra hypotheses.

### 4.3 When no endpoint is invented (PAP-03) and the selected-start criterion

The following four conditions are proved **equivalent** (status: classical elementary synthesis, main equivalence formalized in Lean):

1. **All-start endpoint exactness:** for every $`x\in X`$ and $`b\in Y`$, $`q(x)\,Q^*\,b\iff \exists z\,(xR^*z\land q(z)=b)`$.
2. **Reachable observation supports are constant on fibres:** $`q(x)=q(x')\Rightarrow q(\mathrm{Reach}_R(x))=q(\mathrm{Reach}_R(x'))`$.
3. **Images preserve hereditary predicates:** for every forward-closed $`U`$, $`q(U)`$ is forward closed under $`Q`$.
4. **Saturation preserves hereditary predicates:** for every forward-closed $`U`$, $`\mathrm{Sat}_q(U)`$ is forward closed under $`R`$.

The pointwise version of (1) for **one chosen** start $`x`$ is strictly weaker than its all-start form; a failure at another source state does not establish failure at the selected start. For a single chosen start there is an exact **selected-start criterion**:

```math
\bigl[\,\forall b,\ q(x)\,Q^*\,b\iff b\in q(\mathrm{Reach}_R(x))\,\bigr]\ \iff\ \mathrm{Closed}_R\bigl(\mathrm{Sat}_q(\mathrm{Reach}_R(x))\bigr).
```

So one chosen source requires only the closure of its own saturated reachable set — not the all-start law. Lean checks this as `selected_endpoint_exact_iff_saturated_reach_closed`.

---

## 5. Worked example: why the original source must remain attached

This is the load-bearing negative result of the volume, and it is an **EXACT COUNTEREXAMPLE**, not a numerical margin. Take three states and a single edge:

```math
X=\{a,b,c\},\qquad b\,R\,c\ \text{(the only edge)},\qquad q(a)=q(b)=0,\quad q(c)=1.
```

The existential observation relation then has $`0\,Q\,1`$, because the edge $`b\,R\,c`$ realizes it. So the observed picture shows a path $`0\to 1`$. But the selected start $`a`$ has $`\mathrm{Reach}_R(a)=\{a\}`$: there is **no source path from $`a`$ to any state observed as $`1`$**.

The invariant $`U=\{a\}`$ diagnoses the failure exactly. It is closed under source steps (no edge leaves $`a`$). Expanding it to every observationally indistinguishable state gives $`\mathrm{Sat}_q(U)=\{a,b\}`$, which is **not** closed, because $`b\,R\,c`$ escapes it. Observing first and composing observed steps silently switched the representative that supplies the next step — from $`a`$ to $`b`$. A valid observation of individual edges is therefore insufficient to authenticate a path from the selected source.

Two sharper facts are proved around this example (status: proved paper, PAP-04). First, three states are **minimal** for a false endpoint report: on at most two states $`q`$ is either injective (paths lift uniquely on the image) or constant (the only reachable report is the start's). Second — the subtle part — even exact commutation of the *unpointed* closure diagram does not rescue the selected start. With the direct image $`q_*S=\{(q(u),q(v)):uSv\}`$, this example satisfies

```math
q_*(R^*)=(q_*R)^* = \{(0,0),(0,1),(1,1)\},
```

yet the pair $`(0,1)`$ on the left is witnessed by $`b\,R\,c`$, not by any path from $`a`$. Commuting diagrams of unrooted relations lose the root; the rooted condition keeps it.

A third variant shows that even when endpoint exactness *does* hold for every start (change the relation to the chain $`a\,R\,b\,R\,c`$), it has deliberately forgotten **steps, time, and cost**: the quotient suggests reaching report $`1`$ in one action at cost $`1`$, while the source from $`a`$ needs two actions at cost $`2`$. Endpoint analysis answers an existential *eventual*-access question and nothing finer.

From this the volume extracts a concrete, reusable sequence of obligations for any later transport claim:

1. Specify the original carrier, step relation, and selected starting state.
2. State the property to transport and prove its preservation under the actual steps.
3. If observations identify states, prove the required path-or-endpoint lifting property.
4. Establish the property at the selected start; an ensemble statement does not supply it.

A checkable **obstruction certificate** (PAP-05) packages the negative case: a selected $`x`$, a proposed endpoint report $`b`$, a finite quotient path from $`q(x)`$ to $`b`$, and a set $`U\ni x`$ closed under every declared source edge with no $`u\in U`$ having $`q(u)=b`$. Then the quotient endpoint is reachable but has no source lift from $`x`$ — the quotient path is the positive witness, the closed set is the independently checkable non-reachability witness, and validity does not depend on trusting any search.

---

## 6. The pre-Observatoris carrier bridges (#306, #309, #310, #417, #499, #504)

Where Parts 4–5 give the *logical* root, this part gives the *computational* root: the concrete source the later program observes. These six origins predate the bookset proper and are grouped here as infrastructure. All are **PROVED-LOCAL** and none proves a normality result.

**The authenticated four-pole BBP source (DEFINITION).** The arithmetic substrate is the zero-seeded hexadecimal recurrence with the four-pole Bailey–Borwein–Plouffe residue

```math
r(n)=\frac{4}{8n-7}-\frac{2}{8n-4}-\frac{1}{8n-3}-\frac{1}{8n-2},\qquad U_0=0,\quad U_n=16\,U_{n-1}+r(n),
```

whose Green tail $`T_n=\sum_{j\ge 1}16^{-j}r(n+j)`$ completes the identity $`U_n+T_n=16^{n}\,\pi/16`$. This is the declared object the whole π program acts on; it enters the bookset through the Oily–Macaroni source bridge (#309, "four-pole atoms and graded error comparison") and its two-loop packet grammar and Mellin shadow (#310). The obstruction base beneath them is the Skeleton Key Main XII **signed pushforward obstruction** (#306), which is explicitly the base of #309 in the provenance chain and already records that a signed pushforward can fail to be controlled — the first appearance of the firewall that keeps a physical or semantic covariance from being read as a source-derived positive Weil form.

**The carrier defect that accumulates to a logarithm (CLASSICAL).** The Gamma-seed carrier carries the one-term defect $`\delta(x)=\tfrac1x-\log\!\bigl(1+\tfrac1x\bigr)`$, whose accumulation is $`E_1(x)=\log x`$. This is the classical "log moat" quantity; the volume records it here only to fix that it **normalizes to 1, not to 0** — it is not an $`o(N)`$ result and is not π progress.

**The universal successor carrier and Pascal–Gamma (#417).** This bridge supplies the shift / successor and prime-dilation operators used everywhere downstream, with the braid law

```math
S\,|n\rangle = |n+1\rangle,\qquad V_p\,|n\rangle = |p\,n\rangle,\qquad V_p\,S = S^{\,p}\,V_p,
```

and the factorial diagonal $`G=\mathrm{diag}(n!)`$ (the Gamma seed). These are the generators the later Gamma-coupled manuscripts reuse.

**The prime-Frobenius tap and the virtual-gauge circle (#499, #504).** Origin #499 adds the prime-Frobenius tap action with a four-group character quotient; origin #504 adds the source-coupled angular/radial null and the virtual-gauge circle. Together they provide the prime-indexed tap and the circle on which selected-winding observables later live.

The exact entry points and validation receipts for all six are collected in the register ([docs/principia/PACKETS.md](../../docs/principia/PACKETS.md), rows for #306–#504) and the provenance table ([docs/principia/SOURCES.tsv](../../docs/principia/SOURCES.tsv), lines 3–8).

---

## 7. Failed approaches, countermodels, and negatives

The volume's most useful content is negative, and the negatives are preserved as corpses, not deleted:

- **Observe-then-compose is not a valid path authenticator.** The three-state counterexample (Part 5) kills it exactly: a valid observation of each edge produced a spurious endpoint from the selected start.
- **Unpointed commuting diagrams do not authenticate a rooted endpoint.** The same example has $`q_*(R^*)=(q_*R)^*`$ and still fails at the root. A commuting square of unrooted relations is not a receipt for selected-source reachability.
- **Endpoint exactness forgets steps, time, and cost.** The chain variant passes the endpoint condition for every start and still mis-states the number of actions and the charged cost. One must switch to the stronger future-safe interface when those quantities matter.
- **A finite audit is a claim about its table only.** The executable adapter ([observational_succ/ancestral_observer.py](../../observational_succ/ancestral_observer.py)) certifies a claim about the declared finite edge table — not the empirical authenticity of its source labels, and not any real system beyond the table. A truncated edge table is not a certificate for a larger system.

---

## 8. What this volume establishes, and what it does not

**Establishes (labeled).** The ancestral characterization PAP-01 (**CLASSICAL**), one-directional projection PAP-02 (**CLASSICAL**), the four-way endpoint-exactness equivalence and selected-start criterion PAP-03 (classical elementary synthesis, Lean-formalized), the strict-hierarchy and attach-the-source negatives PAP-04 (**PROVED PAPER**, exact finite models), and the obstruction certificate PAP-05 (**PROVED PAPER**, executable adapter). On the substrate side, the four-pole BBP source as a **DEFINITION**, and the six carrier bridges as **PROVED-LOCAL** machinery.

**Does not establish (PAP-06, status NOT ESTABLISHED).** This bridge does **not**, by itself, prove selected-source frequency cancellation, base-16 normality of π, the Riemann Hypothesis, or a foundation equivalent to *Principia Mathematica*. Explicitly: a finite hereditary invariant or an exact orbit representation does **not** bound signed Fourier averages; reachability supplies no probabilities, visit frequencies, fairness, or universal liveness. A normality proof still needs the authenticated BBP initial condition **and** the required all-horizon cancellation — i.e. control of the actual selected orbit's signed correlations, which existential eventual reachability lacks entirely. The ancestral viewpoint helps *locate* an unproved transport or starting-state premise; it does not remove it. These verdicts agree with the keystone scoreboard [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md) and the table in [Theorem Status and Open Problems](Theorem-Status-and-Open-Problems.md).

The naming boundary is equally firm. "Principia" is a hedged homage, recorded as "historical comparison plus a classical mathematical tool"; it is **not** a claim of historical influence, a replacement foundation, or academic priority. The ancestral principle and induction are classical (Frege via Whitehead–Russell §90); SUCC's contribution is the source-and-observer *application* of that tool, with scholarly novelty not claimed.

---

## 9. How this volume motivates the next

The counterexample converts into a research program: once an observer quotient is in play, every later transport claim must either exhibit a source path from the selected start or an invariant certificate excluding the endpoint. That is precisely the discipline the founding layer takes up. [Volume I](Bookset-Vol-I-Principia-Observatoris.md) answers what a finite embodied observer can infer about a source it acts on, and its centre — the target-descent / hidden-fibre error theorem — is the quantitative form of "which properties survive a quotient" that Volume 0 posed qualitatively. The carrier bridges of Part 6 are the concrete source those later observers measure. The open obligation PAP-06 leaves standing — control of the selected orbit's signed correlations — is the same gap the Talisman quintet and the proof spine sharpen in [Volume II](Bookset-Vol-II-Genesis-to-Proof-Spine.md) and that remains the open **TARGET PS** inequality.

---

## 10. Links to proofs, programs, and validation records

- Historical connection and the practical ancestral principle: [docs/PRINCIPIA_CONNECTION.md](../../docs/PRINCIPIA_CONNECTION.md) (§"A practical ancestral principle"; the counterexample section "Why the original source must remain attached").
- Technical supplement with the full PAP-01…PAP-06 ledger: [docs/CLAIM_SUPPLEMENT_PRINCIPIA_ANCESTRAL.md](../../docs/CLAIM_SUPPLEMENT_PRINCIPIA_ANCESTRAL.md).
- Executable adapter over SUCC's finite `Machine` model: [observational_succ/ancestral_observer.py](../../observational_succ/ancestral_observer.py); stronger future-safe contract: [observational_succ/future_safe_quotient.py](../../observational_succ/future_safe_quotient.py).
- Lean declarations (no mathlib, pinned Lean 4.14): `formal/PrincipiaAncestral.lean` (`selected_endpoint_exact_iff_saturated_reach_closed`), with kernel receipt [research/2026-10-24/principia_receipts/kernel.json](../../research/2026-10-24/principia_receipts/kernel.json) and finite-model receipt `exact-model.json`.
- Reproduce: `python -m unittest discover -s tests -p 'test_ancestral_observer.py' -v`; `python scripts/principia_ancestral_probe.py`; `python scripts/check_principia_lean.py --output /tmp/principia-kernel.json`. The tests compare BFS with independent Boolean-matrix transitive closure and enumerate every hereditary subset for all 2,594 relation/partition models on one to three states, and reject a forged path escaping a closed set.
- Carrier bridges #306, #309, #310, #417, #499, #504: [docs/principia/PACKETS.md](../../docs/principia/PACKETS.md) and [docs/principia/SOURCES.tsv](../../docs/principia/SOURCES.tsv) (lines 3–8); the Principia bridge report [research/2026-10-24/PRINCIPIA_BRIDGE_REPORT.md](../../research/2026-10-24/PRINCIPIA_BRIDGE_REPORT.md).

---

**Related concepts:** [Proof Access and Method](Proof-Access-and-Method.md) · [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) · [Reality Carriers and the Vacuum Hierarchy](Reality-Carriers-and-the-Vacuum-Hierarchy.md) · [The Law of Inferential Dichotomies](The-Law-of-Inferential-Dichotomies.md) · [SUCC FUCC Duality and the Gamma Seed](SUCC-FUCC-Duality-and-the-Gamma-Seed.md) · [Authenticated BBP and Selected Winding](Authenticated-BBP-and-Selected-Winding.md) · [Source Authentication and Adversarial Controls](Source-Authentication-and-Adversarial-Controls.md) · [The Oily Macaroni Principle](The-Oily-Macaroni-Principle.md)

*PRINCIPIA reading path — Part 1 of 10. ← Previous: start of path · Contents: [The Complete PRINCIPIA Bookset](The-Complete-PRINCIPIA-Bookset.md) · Next: [Part 2 · Principia Observatoris](Bookset-Vol-I-Principia-Observatoris.md) → · Scoreboard: [What SUCC Has and Has Not Proved](What-SUCC-Has-and-Has-Not-Proved.md)*
