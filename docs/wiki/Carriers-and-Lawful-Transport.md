# Carriers and Lawful Transport

*Status: every reconstruction on this page is a CLASSICAL theorem realized exactly in finite code; the downstream step carrier ⇒ Weil positivity ⇒ RH is **OPEN** (RH PROVED: NO). This page explains the machinery, not a proof of anything downstream.*

This is the central mathematical machinery of Observational SUCC. If you read only one technical page, read this one: almost everything else is either a worked example of what follows, or a honest account of where it stops.

The big idea in one breath: a finite observer cannot hold an infinite object in its hand, but it can **build a lawful interface to a larger object out of smaller objects it does control** — and, crucially, it can keep an exact receipt of what survived the trip and what did not. The objects are called *carriers*; the trips are *lawful operations*; the receipts are *carrier reconstruction certificates*, collected in the *Carrier Atlas*. See [What Is SUCC](What-Is-SUCC.md) and [The Finite Observer](The-Finite-Observer.md) for the surrounding story; this page is the engine room.

---

## 1. What a carrier is

**In plain terms.** A *carrier* is a working surface you can actually stand on and compute with: a number world, together with the operations that make it that world. The counting numbers are a carrier. The integers are a carrier. The rationals, the reals, the complex numbers are carriers. There are also stranger ones you may not have met — the *p-adic numbers*, which measure closeness by divisibility rather than by distance on a line — and these are carriers too. The point of the word is to stop talking about "sets of numbers" and start talking about *places a finite observer can take a reading*, each with its own rules about what you are allowed to do there.

**The bridge.** SUCC works with an explicit roster of carriers:

```math
\mathbb{N},\quad \mathbb{Z},\quad \mathbb{Q},\quad \mathbb{R},\quad \mathbb{C},\quad \widehat{\mathbb{Z}},\quad \mathbb{Q}_p,\quad \mathbb{A}_f,\quad \mathbb{A}_{\mathbb{Q}}
```

Read left to right, each symbol is a place to stand. $`\mathbb{N}`$ is the counting numbers; $`\mathbb{Z}`$ the integers; $`\mathbb{Q}`$ the fractions; $`\mathbb{R}`$ the real line; $`\mathbb{C}`$ the complex plane. Then $`\widehat{\mathbb{Z}}`$ is the *profinite integers* (all compatible remainders at once), $`\mathbb{Q}_p`$ the *$`p`$-adic numbers* for a prime $`p`$, $`\mathbb{A}_f`$ the *finite adeles* (all the $`\mathbb{Q}_p`$ bundled together with a restriction), and $`\mathbb{A}_{\mathbb{Q}}`$ the *full adeles* (the finite ones together with $`\mathbb{R}`$). A carrier is never just the underlying set: it always comes wearing a structure — it is a **group, ring, field, topological space, or category** — and the only maps between carriers that count are the ones that respect that structure, the *structure-preserving morphisms*.

**The precise statement.** The carriers and admissible morphisms are listed in the repository's ["central mathematical objects" section](../../README.md) and realized as exact code in [`observational_succ/edge_carrier_reconstruction.py`](../../observational_succ/edge_carrier_reconstruction.py). **Status: CLASSICAL** — these are the standard objects of algebra and number theory; SUCC does not invent them, it organizes them. All arithmetic in the code is exact (Python `Fraction`/`int`); a finite program certifies only the specific finite examples it runs, never the whole (often uncountable) carrier. That boundary is not a footnote — it is the discipline the rest of this page is about.

---

## 2. The move that matters: build an interface, not a bigger set

**In plain terms.** The naive picture of "getting to bigger numbers" is that you pour more elements into a bucket until the bucket is big enough. SUCC rejects that picture. You do not swallow the ocean. Standing on your island (a small carrier you fully control), you **build a dock** out to the larger carrier using a short list of construction moves that are each individually justified. The larger carrier was already there as an ideal object; what you *built* is the lawful interface to it, plus an honest account of how much of the far shore your dock actually reaches. The slogan in the repository is exact: *the point is never "bigger sets"; it is constructing a lawful interface to the larger carrier from smaller source carriers and their admissible edges.*

**The bridge.** The admissible construction moves — the only ways you are allowed to build a dock — are:

- **group completion** (formally add inverses so a monoid becomes a group),
- **localization** (formally invert some elements so a ring gains fractions),
- **quotients and gluing** (collapse by a relation; stitch local charts together),
- **Cauchy and topological completion** (fill in the limit points of approximating sequences),
- **inverse and direct limits** ($`\varprojlim`$ and $`\varinjlim`$ — assemble an object from a compatible system of finite stages),
- **Yoneda reconstruction** (recover an object from the pattern of all maps into or out of it),
- **Pontryagin duality** (replace a group by its group of characters),
- **Fourier / Mellin / Poisson transport** (carry a problem to the dual/frequency side and back).

Each move takes a *source carrier* you control and produces an *interface* to a target carrier, written as a comparison map such as the inclusion $`\iota : \mathbb{Z} \hookrightarrow \mathbb{Q}`$ or the projection $`\widehat{\mathbb{Z}} \to \mathbb{Z}/n\mathbb{Z}`$.

**The precise statement.** The operation list is fixed in the [README](../../README.md) and each operation is instantiated exactly in the [Carrier Atlas](../../docs/CARRIER_ATLAS.md). **Status: CLASSICAL** for every operation individually (group completion, localization, profinite/CRT limits, completion, adeles, Pontryagin duality, adelic Poisson, idelic Mellin are standard and **CLOSED**). One caution that returns later: an inverse or direct limit is an **ideal** object. Writing $`\varprojlim_n \mathbb{Z}/n\mathbb{Z}`$ does not mean a machine ran infinitely many stages — a colimit or $`\omega`$-limit is an ideal limit, **not** actual completed infinite computation. The dock is real; it is not a supertask.

---

## 3. The seven distinctions — the whole discipline in one list

**In plain terms.** Here is the heart of the method, and the part most easy to fudge. When your dock reaches the far shore, there are *seven genuinely different things* that can be true about the relationship, and conflating any two of them is how people accidentally "prove" false theorems. Is the far carrier *the same object* you started with, dressed differently? Or a *bigger object your small one sits inside*? Or a *squashed image* of yours? Or just *structurally interchangeable for a stated purpose*? These are not shades of one thing. They are different claims with different consequences, and the project's rule is to **name which one you mean, every time.**

**The bridge.** The seven, with their notation:

1. **Original (smaller) carrier** — where you actually stand, e.g. $`\mathbb{Z}`$.
2. **Completed carrier** — the target the construction builds, e.g. $`\mathbb{R}`$ as the completion of $`\mathbb{Q}`$.
3. **Proper embedding** $`A \hookrightarrow B`$ — $`A`$ sits faithfully inside $`B`$ but is *not all of it* ($`\mathbb{Z} \hookrightarrow \mathbb{Q}`$).
4. **Quotient** $`B \twoheadrightarrow B/{\sim}`$ — you *collapse* $`B`$ by a relation; information is deliberately merged.
5. **Categorical equivalence** $`\mathcal{C} \simeq \mathcal{D}`$ — two *categories* carry the same structural information for every purpose expressible in their language, without being literally identical.
6. **Isomorphism of a particular structure** $`A \cong B`$ — a genuine, invertible, structure-preserving identification *of a named structure* (as rings, as topological groups, …).
7. **Finite executable representation of one point** — a concrete finite program or data record that names *one* element, e.g. a rational Cauchy name for one real number. This is never the whole carrier.

Notice how 3, 4, 5, 6 each use a different arrow ($`\hookrightarrow`$, $`\twoheadrightarrow`$, $`\simeq`$, $`\cong`$) precisely because they are different claims.

**The precise statement.** The repository states the rule directly: *distinguish rigorously between the original smaller carrier, its completed carrier, a proper embedding, a quotient, a categorical equivalence, an isomorphism of a particular structure, and a finite executable representation of one point* ([README](../../README.md); typed-boundaries discussion in [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md)). **Status: this is a methodological invariant, not a theorem** — it is the discipline under which every theorem below is stated. The payoff is immediate and is the subject of the next section.

---

## 4. "An equivalence between completed objects does not mean the originals were equivalent"

**In plain terms.** This one sentence is doing enormous work, so it gets its own section. Two rivers that empty into the same sea were not the same river upstream. If you only ever measure at the river mouth, you will declare them identical — and you will be wrong about everything that happened inland. In carrier language: two different small carriers can have *completions that are genuinely isomorphic*, while the small carriers themselves are not isomorphic at all. The equivalence is a fact about the far shore. It says nothing about the islands you left. Forgetting this is the single most common way to over-claim, which is why the project prints the warning in the README.

**The bridge.** Take the cleanest example from the atlas. Start from the free one-object category on one looping arrow, call it $`B(\mathbb{N})`$, whose arrows are just "apply the loop $`k`$ times" for $`k \in \mathbb{N}`$. Group-complete it — formally invert the loop $`s`$ — and you land on $`B(\mathbb{Z})`$:

```math
\mathrm{Gr}\big(B(\mathbb{N})\big)  \cong  B(\mathbb{Z}).
```

That $`\cong`$ is a true isomorphism — **of the group completion**. But the source inclusion is only a **proper embedding**,

```math
\mathbb{N} \hookrightarrow \mathbb{Z},
```

and as plain categories $`B(\mathbb{N}) \not\simeq B(\mathbb{Z})`$: the monoid $`\mathbb{N}`$ is *not* the group $`\mathbb{Z}`$ (you cannot subtract in $`\mathbb{N}`$). The completed objects coincide; the originals do not. Nothing was lost in the embedding itself ($`\mathbb{N}`$ is cancellative, so $`\mathbb{N}\hookrightarrow\mathbb{Z}`$ is injective) — and still the upstream carriers are different worlds.

**The precise statement.** From the [Carrier Atlas](../../docs/CARRIER_ATLAS.md), row EC-01: *iso $`\mathrm{Gr}(B(\mathbb{N}))\cong B(\mathbb{Z})`$; source inclusion $`\mathbb{N}\to\mathbb{Z}`$ is a proper embedding; $`B(\mathbb{N})\not\simeq B(\mathbb{Z})`$ as categories.* **Status: CLASSICAL / PROVED (PAPER) / FINITE EXACT TESTED.** The same pattern recurs everywhere: $`S^{-1}\mathbb{Z} \cong \mathbb{Q}`$ as fields does not make $`\mathbb{Z} \cong \mathbb{Q}`$ as rings; the completion of $`\mathbb{Q}(i)`$ being $`\mathbb{C}`$ does not make $`\mathbb{Q}(i) = \mathbb{C}`$. The analogy (rivers meeting the sea) is faithful *because* it refuses to upgrade "same mouth" into "same river" — exactly the inference the discipline forbids.

---

## 5. The Carrier Atlas and the reconstruction certificate

**In plain terms.** Every dock SUCC builds comes with a shipping manifest — a customs declaration that says, in fixed columns: what you started from, how you built the crossing, where you landed, *how strong* the crossing is, what structure arrived intact, and what got left at the dock. The collection of all these manifests is the **Carrier Atlas**, and it is the backbone of the theory. The manifest matters more than the destination: two docks can reach the same shore with very different manifests, and the manifest is what keeps you honest about which of the seven distinctions you actually earned.

**The bridge.** A *carrier reconstruction certificate* is one atlas row. Its fields are:

```math
\big(\underbrace{\text{source}}_{\text{where you stand}},  \underbrace{\text{construction}}_{\text{the move}},  \underbrace{\text{target}}_{\text{far shore}},  \underbrace{\text{comparison map}}_{\text{the dock}},  \underbrace{\text{strength}}_{\text{how good}},  \underbrace{\text{preserved}}_{\text{arrived intact}},  \underbrace{\text{lost}}_{\text{left behind}},  \underbrace{\text{status}}_{\text{epistemic label}},  \underbrace{\text{evidence}}_{\text{code/proof}}\big)
```

The **strength** field is a fixed vocabulary, strongest to weakest:

- **iso** ($`\cong`$) — a genuine invertible identification of the named structure;
- **equivalence** ($`\simeq`$) — categorically interchangeable, not literally equal;
- **(proper) embedding** ($`\hookrightarrow`$) — faithful inclusion, not onto;
- **dense embedding** — inclusion whose image is topologically dense but still not everything;
- **quotient / surjection** ($`\twoheadrightarrow`$) — onto but collapsing, not injective.

Three real rows, read straight off the atlas (grounding the vocabulary):

- **EC-05, the profinite integers.** Source: the inverse system $`\lbrace \mathbb{Z}/n\mathbb{Z}\rbrace `$ with divisibility bonding. Construction: inverse limit plus CRT. Target: $`\widehat{\mathbb{Z}} = \varprojlim_n \mathbb{Z}/n\mathbb{Z} \cong \prod_p \mathbb{Z}_p`$. The limit *is* $`\widehat{\mathbb{Z}}`$ by definition (**iso**), but the diagonal $`\mathbb{Z} \to \widehat{\mathbb{Z}}`$ is a **proper dense embedding, not a ring iso**. Preserved: all compatible residues, $`+`$, $`\times`$, the profinite topology, CRT idempotents. **Lost: a finite-code description of a *general* point** — $`\widehat{\mathbb{Z}}`$ is uncountable and only a subclass of its points has finite programs. **Status: CLASSICAL / PROVED (PAPER) / FINITE EXACT CRT TESTED.**
- **EC-04, the complex numbers.** Source: $`\mathbb{Q}(i)`$. Construction: metric completion in the complex absolute value. Target: $`\mathbb{C}`$. Strength: **iso** of complete topological fields; the inclusion $`\mathbb{Q}(i)\hookrightarrow\mathbb{C}`$ is a **proper dense subfield embedding**. Lost: a finite computable name of a general point (non-computable complex numbers exist). **Status: CLASSICAL / PROVED (PAPER)** with an exact $`\sqrt{2}+ir`$ specimen.
- **The Hilbert space-filling chart.** Source: finite $`4^k`$ dyadic Hilbert address cells (a *finite executable chart*). Construction: nested 2D Hilbert ordering, order $`\to \infty`$. Target: a continuous measure-preserving surjection $`[0,1]\to[0,1]^2`$. Strength: **quotient / surjection — NOT injective, NOT bi-Lipschitz.** Preserved: Lebesgue measure, $`L^2`$ inner products. Lost: injectivity, $`H^1`$ derivatives, inverse locality — *and the finite path is not the limit*. **Status: CLASSICAL + PROVED (LOCAL)** finite (bijective/self-inverse through $`k=5`$).

**The precise statement.** The master table lives in [`docs/CARRIER_ATLAS.md`](../../docs/CARRIER_ATLAS.md), generated from `carrier_interface_contract()` in [`observational_succ/edge_carrier_reconstruction.py`](../../observational_succ/edge_carrier_reconstruction.py); the paper-style schema is the [Carrier Foundations Synthesis](../../research/2026-10-15/SUCC_CARRIER_FOUNDATIONS_SYNTHESIS.md). The atlas instruction is blunt: **read the types literally.** A proper embedding is not an isomorphism; a dense inclusion is not an equality; a finite executable chart is not the full carrier. (I give three rows here; the atlas carries more — see the file as of this writing rather than trusting a fixed count.)

---

## 6. Harmonic transport: Fourier, Poisson, Mellin

**In plain terms.** Some of the most powerful docks do not go to a "bigger" carrier at all — they go to the **frequency side** of the one you have, solve the problem where it is easy, and come back. This is the Fourier idea, and in the arithmetic world it has two famous forms: *Poisson summation* (a sum over a lattice equals a sum over its dual) and the *Mellin transform* (which turns a decaying function into something whose analytic life encodes the Riemann zeta function). These are the docks that actually touch the border of the hard problems — which is exactly why the next section exists.

**The bridge.** On the adeles $`\mathbb{A} = \mathbb{A}_{\mathbb{Q}}`$, adelic Poisson summation reads

```math
\sum_{q\in\mathbb{Q}} f(q)  =  \sum_{q\in\mathbb{Q}} \widehat{f}(q), \qquad f \in \mathcal{S}(\mathbb{A}) = \mathcal{S}(\mathbb{R}) \otimes_{\mathrm{alg}} \mathcal{S}(\mathbb{A}_f),
```

where $`\widehat{f}`$ is the adelic Fourier transform. Feeding the canonical Tate test function — a Gaussian at the real place times $`\prod_p \mathbf{1}_{\mathbb{Z}_p}`$ — through the idelic Mellin integral reproduces the completed zeta integrand,

```math
Z_{\mathbb{R}} \left(e^{-\pi x^2}, s\right) = \pi^{-s/2} \Gamma(s/2) =: \Gamma_{\mathbb{R}}(s), \qquad \Gamma_{\mathbb{R}}(s) \zeta(s) \ \text{ for } \mathrm{Re}(s) \gt  1.
```

Each symbol is a reading on a carrier: the left-hand Mellin integral is taken on the real place, $`\mathbf{1}_{\mathbb{Z}_p}`$ is the unit-ball indicator on $`\mathbb{Q}_p`$, and the product assembles the archimedean and finite places into one adelic statement.

**The precise statement.** Adelic Poisson is **CLASSICAL / PAPER PROVED, CONDITIONAL** on classical real Poisson / LCA duality (two independent routes, with explicit seminorm tail bounds); it is **not** a derivation of real Poisson from SUCC axioms, and it executes **no** infinite numeric $`\omega`$-sum. The Mellin/Gamma identification is **CLASSICAL / PAPER PROVED** on $`\mathrm{Re}(s)\gt 1`$, then classical continuation and functional equation are *imported*, not re-proved. The correctly normalized archimedean factor is exactly $`\Gamma_{\mathbb{R}}(s)=\pi^{-s/2}\Gamma(s/2)`$ — **not** $`\Gamma(s)`$ and **not** $`\Gamma_{\mathbb{R}}(s)/2`$ (**Status: CLASSICAL / EXACT**). Evidence: [`observational_succ/tate_schwartz_functor.py`](../../observational_succ/tate_schwartz_functor.py), [`observational_succ/tate_idelic_zeta.py`](../../observational_succ/tate_idelic_zeta.py). These docks reach the water's edge of the Riemann problem — and stop there, which is the firewall.

---

## 7. What is CLOSED, and what SUCC itself contributes

**In plain terms.** It would be easy to read all of the above and think SUCC *invented* the adeles or Pontryagin duality. It did not. The honest division of credit is simple: the classical reconstructions are *finished mathematics* that SUCC reuses; SUCC's own contribution is the **bookkeeping that keeps a finite observer honest while reusing them** — the manifest format, the access taxonomy, the anti-forgery rules, and the exact finite charts that carry their own counterexamples.

**The bridge.** Draw a line through the dependency chain:

```math
\underbrace{B(\mathbb{N}) \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}(i) \to \mathbb{C}, \quad \lbrace \mathbb{Z}/n\mathbb{Z}\rbrace  \to \widehat{\mathbb{Z}} \to \mathbb{A}_f \to \mathbb{A}_{\mathbb{Q}}, \quad \widehat{\mathbb{Z}}^{\vee} \cong \mathbb{Q}/\mathbb{Z}}_{\textbf{CLOSED — classical theorems, realized as exact finite source charts}}
```

```math
\Big\downarrow \ \textbf{[FIREWALL]}
```

```math
\underbrace{\text{carrier} \Rightarrow \text{source-derived PSD Weil form} \Rightarrow \text{RH}}_{\textbf{OPEN}}
```

Everything above the line is **CLOSED** and realized exactly. SUCC's four genuine additions, all living *above* the firewall, are: (i) the **typed certificate schema** — the manifest format itself; (ii) the **proof-access taxonomy** — classifying a target's reachability as a property of the triple (Source, Target, Tools), see [Proof Access and Method](Proof-Access-and-Method.md); (iii) the **no-ghost gluing** — a discipline that forbids stitching local charts into a global claim that no honest observer could have reached; and (iv) **exact finite source charts with preserved counterexamples** — code that keeps its own refuting cases rather than quietly deleting them.

**The precise statement.** From the [README](../../README.md): *Classical reconstructions … are closed and realized exactly. SUCC's own contributions are the typed certificate schema, the proof-access taxonomy, the no-ghost gluing, and the exact finite source charts with preserved counterexamples.* **Status: the classical layer is CLASSICAL; the four contributions are SUCC's organizational/finite-exact work, not new classical theorems.** The downstream Tate/Weil/RH application has only *scoped* high-subspace and short-window positivity results; the low Schur sign, the low/high resolvent coupling, the $`\lambda \downarrow 0`$ behaviour, and the source $`\to`$ Weil typed morphism all remain **OPEN**.

---

## 8. The firewall: where lawful transport stops

**In plain terms.** This is the most important section and the one the whole project's culture is organized to protect. Every dock above reaches a real shore. The one bridge that is **not built** is the bridge from "my carrier gives me a positive-looking quadratic form" to "therefore the Riemann Hypothesis." The danger is specific and sneaky: *positivity is cheap.* Quantum, statistical, and even deliberately **fake** arithmetic sources all produce a positive covariance — a nonnegative Gram matrix — and it *looks* exactly like the thing you want. But the thing you actually need, the completed arithmetic **Weil** positivity, is a different and harder object. Reading the cheap positivity as the hard one is the one mistake the firewall exists to prevent. So the project simply refuses to identify them, ever.

**The bridge.** Write the quantity the whole number-theoretic program ultimately cares about. For every fixed nonzero integer $`h`$, form the signed Weyl sum over the source orbit $`U_n`$,

```math
S_N(h)  =  \sum_{n \le N} e\big(h U_n\big), \qquad e(x) := \exp(2\pi i x),
```

and the central **gate** is the cancellation statement

```math
S_N(h)  =  o(N) \qquad \text{for every fixed } h \ne 0.
```

This gate is **UNPROVEN**. It is *not* the same as the absolute-modulus bound that *has* been proved,

```math
|S_N(h)|  \le  N - O(\log N) \quad\Longrightarrow\quad \frac{|S_N(h)|}{N} \le 1 - O \left(\tfrac{\log N}{N}\right) \to 1,
```

which normalizes to $`1`$, not to $`0`$. A bound that says "no bigger than almost-everything" is an **absolute-modulus bound** and gives you **no cancellation**; only $`o(N)`$ is cancellation. On the Weil side, the parallel refusal is sharp: the completed $`\zeta`$ Weil distribution is *negative* on an explicit test bump, with an exact certificate $`W \lt  -\tfrac{19}{75}`$ (claim CTW-12, **REFUTED** as a positivity shortcut), and self-duality plus Euler factors plus normalized poles provably do **not** force positivity (CTW-13, **REFUTED**).

**The precise statement.** The typed boundary is stated in [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md): *Physical Hilbert metric → Weil geometry: covariance positivity is available in quantum/statistical models, including fake arithmetic. Identification with the completed arithmetic Weil distribution is a separate RH-hard equation.* Concretely, [`observational_succ/signed_pushforward.py`](../../observational_succ/signed_pushforward.py) proves that *reorganizing* the carrier cannot help — coarsening a partition only moves mass between the diagonal and the signed cross term, so no partition choice lowers a gate summand — and it exhibits the **occupancy-baseline trap**: the phase-blind quantity $`(H-1)/N`$ is identical for the authentic orbit and for non-normal counterfeits, so it is **not** the gate. **Status, stated plainly and without hedging:**

- $`\pi`$ base-16 normality is **OPEN**. $`\pi`$ base-3 normality is **OPEN**. (This page does not assert $`\pi`$ is normal, probably normal, or nearly normal in any base.)
- The gate $`S_N(h)=o(N)`$ is **OPEN / UNPROVEN** — not proved, not likely-proved, not nearly-proved.
- **RH PROVED: NO.** The Riemann Hypothesis is **OPEN**. No construction in this repository yields completed Weil positivity or an RH proof, and *no nontrivial zero positions of $`\zeta`$ are used as construction inputs* anywhere.
- Finite numerical agreement, however precise, is **never** a proof certificate; a colimit or $`\omega`$-limit is an ideal limit, **not** completed infinite computation; and a positive Hilbert/measure/Gram covariance is **never** identified with the signed completed Weil form.

The analogy is kept faithful on purpose: the dock reaches the Weil island, but the last bridge is not built, and a positive-looking reading at the dock is cargo that counterfeits carry too. See [The Riemann Connection](The-Riemann-Connection.md) for why this border is exactly where it is, and [The Pi Normality Program](The-Pi-Normality-Program.md) for the gate in its own setting.

---

## Where to go next

- [Proof Access and Method](Proof-Access-and-Method.md) — the (Source, Target, Tools) taxonomy and the steelman–crucible–verdict discipline that labels every claim above.
- [The Riemann Connection](The-Riemann-Connection.md) — the downstream application, and a closer look at the firewall between positivity and RH.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the signed Weyl-sum gate $`S_N(h)=o(N)`$ in the setting where it is studied.
- [Navigating the Research](Navigating-the-Research.md) and the [Glossary](Glossary.md) — the map of the repository and the exact definitions of every term used here.
