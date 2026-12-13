# What Is SUCC?

*Status: π base-16 normality is **OPEN**, and π base-3 normality is **OPEN**. The Riemann Hypothesis is **OPEN** — RH PROVED: **NO**. This page explains the program and its honest limits, not a proof of any of these.*

Welcome. This is the 10,000-foot orientation page for **Observational SUCC** (ObsSUCC). Its job is to tell you, in plain language first and precise mathematics second, what this project actually *is*, what it has and has not shown, and where to read next.

ObsSUCC is a **freestanding mathematical theory** of how a *finite, embodied observer* builds, relates, and justifies mathematical knowledge from lawful, causal interactions with a *source*. Two famous problems — normality of π and the Riemann Hypothesis — appear here only as **downstream applications**, rigorously separated and firewalled from the core. They are hard tests the theory is pointed at, not its definition ([README](../../README.md)).

A word about how this wiki reads every concept. The project's single strongest cultural rule is: **never overclaim.** So each idea below is built in three connected layers — the plain-terms picture, then the actual mathematics with every symbol tied back to that picture, then the precise statement with an honest **status label** and an explicit **boundary** (what it does *not* establish). The one simplification we never allow is dumbing down the epistemic status. An analogy here may illuminate, but it is not allowed to promise more certainty than the math has earned.

### The rest of this wiki

- [The Finite Observer](The-Finite-Observer.md) — the observer, the observation stage, and the successor dynamics.
- [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) — how a lawful interface to a larger number system is built from smaller ones.
- [Proof Access and Method](Proof-Access-and-Method.md) — what a finite observer can reach, and how claims are graded.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the working moonshot, its one open gate, and the next probe.
- [The Genesis Intuition](The-Genesis-Intuition.md) — the circle → line → triangle / φ⁻¹ / γ motivating picture.
- [The Riemann Connection](The-Riemann-Connection.md) — the firewalled downstream application to RH.
- [Navigating the Research](Navigating-the-Research.md) — how to find any result in the repository.
- [Glossary](Glossary.md) — the jargon, defined once and gently.

---

## 1. The question SUCC is built to answer

**In plain terms.** Before anyone writes a theorem, they are already a physical thing in a physical world — a person with instruments, who notices things in a particular order, and who only ever makes *finitely* many observations. SUCC takes that seriously and asks: starting from a finite observer who can only poke at the world a bounded number of times, how does lawful, justified *mathematical knowledge* get built, related, and completed? The physical picture is the historical motivation. It is **not** a prerequisite, and nothing here claims that a human brain literally performs these computations.

**The bridge.** The framework separates five *levels*, and asks which maps between them are faithful:

```math
\text{physical carrier} \longrightarrow \text{causal record} \longrightarrow \text{semantic representation} \longrightarrow \text{mathematical structure} \longrightarrow \text{global report}.
```

Each arrow is a different *kind* of thing. A **physical carrier** is a system with dynamics and a measuring instrument. A **causal record** is the ordered, provenance-tagged list of outcomes — not the same object as the observer's physical state. A **semantic representation** is a revisable model. A **mathematical structure** is formally defined objects and proofs. A **global report** is an invariant extracted from a *completed* history, with explicit axioms and domains. The theory's central question is literally: *which of these arrows are faithful, causal, regular, computable, and justified?* ([FOUNDATIONS §1](../../docs/FOUNDATIONS.md)).

**The precise statement.** **STATUS: HYPOTHESIS / research program.** The founding frame is explicitly a *proposal plus cited and classified mathematics*, not a finished theory of cognition and not a proof of RH ([FOUNDATIONS](../../docs/FOUNDATIONS.md), version line). **Boundary:** the originating claim is *not* "Hilbert space is logically greater than the integers," and no brain-to-mathematics functor is assumed to exist. The architecture's stated goal is to keep this general observer/knowledge theory **independent of RH**, with a small auditable core and the number-theoretic machinery kept as *optional applications* ([ARCHITECTURE, Goal](../../docs/ARCHITECTURE.md)).

---

## 2. The finite observer and the successor step

**In plain terms.** Picture a lab notebook that only ever grows forward. At each stage the observer has: the events recorded so far, a journal of *where those events came from*, the current context it is working in, and the list of pokes (probes) it is still allowed to make. "Taking one more step" means writing down one event that has *actually happened* — never a guess about the future. This forward-only, finite, honest bookkeeping is the atom of the whole theory.

**The bridge.** A finite recorded stage is written

```math
O_n = (\text{events through } n,\ \text{source journal},\ \text{field context},\ \text{admissible probes}),
```

and the observation **successor** arrow is

```math
O_n \longrightarrow O_{n+1},
```

which *appends a realized event*. Read the tuple as the notebook: the first slot is what you have seen, the second is the provenance of each sighting, the third is the world you are currently measuring in, the fourth is what you are still permitted to do. The arrow is the pen moving one line down. Transformations of the representation may be invertible or lossy, but **erasing a derived residual is not erasing the original observed fact** ([FOUNDATIONS §2](../../docs/FOUNDATIONS.md)). This additive successor has a multiplicative/dilation companion the project calls **FUCC**; the two appear together as the "successor/FUCC dynamics" and are related along prime powers by $`V_p S_d = S_{pd} V_p`$ ([ARCHITECTURE](../../docs/ARCHITECTURE.md)).

What happens "at the end of time"? The theory is scrupulous here. The *ideal* limit of the growing notebook, and a *report* read off that limit, are two different operations:

```math
O_\omega = \mathrm{colim}_{n\lt \omega} O_n, \qquad R_{\omega+1} = \mathsf{Report}(O_\omega).
```

$`O_\omega`$ is a colimit of compatible records; $`R_{\omega+1}`$ is a *new typed operation* that may need its own axioms, topology, or theorem to mean anything.

**The precise statement.** **STATUS: CLASSICAL (for the limit theorem) / proposed typed structure (for the stages).** A colimit $`O_\omega`$ is an **ideal** limit; it is **NOT** physical infinite elapsed computation, and the word "report" supplies no positive sign and no theorem by itself ([FOUNDATIONS §5](../../docs/FOUNDATIONS.md)). The one sharp theorem in the neighborhood is classical compactness for an increasing chain of first-order theories $`T_n`$:

```math
\Big(\bigcup_{n\lt \omega} T_n\Big) \vdash_{\mathrm{finite}} \varphi \iff \exists  n\lt \omega:\ T_n \vdash_{\mathrm{finite}} \varphi.
```

**Boundary:** every finite proof uses finitely many axioms, all already present at some finite stage — a *formal limit manufactures no new finitary proofs*. See [The Finite Observer](The-Finite-Observer.md).

---

## 3. A value can vanish while its source survives

**In plain terms.** The most SUCC-flavored idea in the whole project is this: a quantity can come out to **zero**, and yet the *reason it is there* can still be fully on the record. Zero is not a metaphysical "nothing"; it is a relation that holds *under a stated interpretation*. Keeping the bookkeeping of "why" separate from the arithmetic of "how much" is what lets the theory tell a genuine structure apart from a convincing fake.

**The bridge.** Start with an arithmetic source — a sequence $`a(n)`$ normalized so $`a(1)=1`$ — and form its *causal Dirichlet logarithm* $`b = \log_* a`$ (reconstructible by $`a = \exp_* b`$). At two independent primes $`p, q`$,

```math
b(pq) = a(pq) - a(p) a(q).
```

Read $`b`$ as "the genuinely *new* information at this index, beyond what the primes already explained." For real zeta-like data, $`b(6) = 0`$ **but** $`a(6) = 1`$: the value at $`6`$ is nonzero, yet there is nothing new there — the composite $`6`$ was fully explained by the primitive channels at $`2`$ and $`3`$. Now feed in a deliberate counterfeit, $`a(6) = 2`$. It gives $`b(6) = 1`$: the forgery announces itself as spurious "new" structure exactly where none should exist ([FOUNDATIONS §2](../../docs/FOUNDATIONS.md)). The same instinct appears geometrically: for a finite source with coordinate ring $`R`$ and a set $`B`$ of still-possible states, the *currently justified* zeros are

```math
I(B) = \lbrace   f \in R : f(s) = 0 \text{ for every } s \in B  \rbrace ,
```

and shrinking the possibilities ($`B' \subseteq B`$) can only *add* justified identities ($`I(B) \subseteq I(B')`$) — learning narrows the world ([FOUNDATIONS §0](../../docs/FOUNDATIONS.md)).

**The precise statement.** **STATUS: CLASSICAL**, realized here as an exact finite construction. The Dirichlet-logarithm distinction ($`b(6)=0`$ while $`a(6)=1`$; counterfeit $`a(6)=2 \Rightarrow b(6)=1`$) is elementary and exact, and the project treats it as *vital even for applications unrelated to number theory* ([FOUNDATIONS §2](../../docs/FOUNDATIONS.md)). **Boundary:** a current-tense justified identity is not a universal law; lawful movement can invalidate a *local* identity without erasing its earlier witnessed truth.

---

## 4. Carriers and lawful transport

**In plain terms.** The number systems — whole numbers, fractions, reals, complex numbers, the *p*-adics, the adeles — are the "places" the theory works in. SUCC calls them **carriers.** The project's crucial move is *not* "build a bigger set." It is: **build a lawful, well-documented interface to a larger carrier out of smaller ones**, using only operations you can justify, and *keep a ledger of what each step preserves and what it loses*. The punchline you must internalize: just because two *completed* objects turn out equivalent does **not** mean the smaller things you started from were already equivalent.

**The bridge.** The central carriers are

```math
\mathbb{N},\ \mathbb{Z},\ \mathbb{Q},\ \mathbb{R},\ \mathbb{C},\ \widehat{\mathbb{Z}},\ \mathbb{Q}_p,\ \mathbb{A}_f,\ \mathbb{A}_{\mathbb{Q}},
```

together with groups, rings, fields, topological spaces, categories, and their structure-preserving maps. Read this list as a progression of "places," each reached from earlier ones by an *explicitly justified* operation: group completion, localization, quotients and gluing, Cauchy and topological completion, inverse and direct limits, Yoneda reconstruction, Pontryagin duality, and Fourier / Mellin / Poisson transport ([README, "central mathematical objects"](../../README.md)). The discipline is to never blur the original smaller carrier, its completion, a proper embedding, a quotient, a categorical equivalence, an isomorphism of one structure, and a finite executable representation of a single point:

```math
\textbf{An equivalence between completed objects} \ \neq\ \textbf{the original smaller carriers were already equivalent.}
```

**The precise statement.** **STATUS: CLASSICAL reconstructions are CLOSED and realized exactly.** Group completion, localization, profinite/CRT limits, completion, adeles, Pontryagin duality, adelic Poisson, and idelic Mellin are settled classical mathematics, implemented as exact finite *source charts* ([README, "Established vs. open"](../../README.md)). SUCC's own contribution is the bookkeeping around them: a typed *carrier reconstruction certificate* recording construction, comparison map, strength, what is preserved, what is lost, status, and evidence. **Boundary:** this is honest classical algebra plus a disciplined interface layer — it does not, by itself, yield any arithmetic theorem downstream. Full detail: [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md) and the [Carrier Atlas](../../docs/CARRIER_ATLAS.md).

---

## 5. Proof access: what a finite observer can actually reach

**In plain terms.** Being *true* and being *reachable by a particular observer with a particular toolkit* are different things. SUCC makes "can I get there from here, with these tools?" into a first-class, classified question. Crucially, "I cannot currently see it" is **not** the same as "it is impossible" — the project is careful never to inflate a toolkit limitation into an impossibility theorem.

**The bridge.** Reachability is a property of a **triple**

```math
(\text{Source},\ \text{Target},\ \text{Tools}),
```

sorted into four classes: **SimpleField**, **IdealHardField**, **FuckedField**, and **Unresolved**. Read them as "straightforward with these tools," "reachable only in an idealized/limiting sense," "provably blocked for this specific source/tool contract," and "not yet decided." The taxonomy comes with calibration examples (a Kleene-tree IdealHard case, a noncompact Fucked case, phantom source-maps) and a no-ghost discipline that refuses to mark a *merely possible* path as a *performed* one ([Observer & Proof-Access Foundations](../../docs/OBSERVER_PROOF_ACCESS.md)).

**The precise statement.** **STATUS: the four-class taxonomy and its fidelity criterion are exact (PROVED LOCAL / TESTED MODEL at the stated finite scope).** **Boundary:** "toolkit-relative dark" is explicitly *not* an impossibility theorem, and — read this twice — **RH is left Unresolved, not Fucked, pending a theorem** ([README](../../README.md)). Observer-reachability detects *invented* endpoints; it supplies no elapsed-time, cost, probability, or visit-frequency count. See [Proof Access and Method](Proof-Access-and-Method.md).

---

## 6. The working moonshot: π in base 16

**In plain terms.** A number is *normal in base b* if its digits in that base are statistically uniform — every digit and every finite block appears with the "fair-coin" frequency, with no long-run bias. Whether π is normal in *any* base is a famous unsolved problem. SUCC's working moonshot is the single target **base-16 normality of π**. The project has turned that target into one sharply stated arithmetic question — and has been relentlessly honest that the question is still **open**.

**The bridge.** Fix the convention $`e(x) := \exp(2\pi i x)`$ — a point running around the unit circle. The engine is one authentic BBP recurrence that spells out π's base-16 digits:

```math
r(n) = \frac{4}{8n-7} - \frac{2}{8n-4} - \frac{1}{8n-3} - \frac{1}{8n-2}, \qquad U_0 = 0, \qquad U_{n+1} = 16 U_n + r(n+1),
```

where the $`U_n`$ are exact unwrapped rationals and the observations are their fractional parts $`\lbrace U_n\rbrace `$. For a fixed nonzero integer $`h`$, form the **signed Weyl sum**

```math
S_N(h) := \sum_{n \le N} e(h U_n) \qquad (\text{written } \widehat S_N(h) \text{ in the frontier doc}).
```

Think of $`S_N(h)`$ as $`N`$ little arrows on the circle, one per digit-step: if the digits are genuinely uniform the arrows point every which way and *cancel*, so the sum stays much smaller than $`N`$. The whole program rests on one equivalence:

```math
\pi \text{ is base-16 normal} \iff S_N(h) = o(N) \ \text{ for every fixed nonzero integer } h.
```

This "the arrows cancel" condition, $`S_N(h) = o(N)`$, is **the gate** ([π selected-categorical frontier](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md)).

**The precise statement.** Three facts, each with its own honest label:

- **The reduction is PROVED.** For all $`N \ge 1`$ and $`h \neq 0`$, the π orbit and the rational BBP orbit stay a bounded distance apart, uniformly: $`\left\lvert \sum_{n\le N} e(h 16^{n-1}\pi) - \sum_{n\le N} e(hU_n) \right\rvert \lt  \tfrac{119}{648}\lvert h\rvert`$ (#293 / SGO-09). This is an elementary $`O_h(1)`$ transport — it *earns the equivalence above*, and supplies **no cancellation** on its own.
- **An absolute-modulus bound is PROVED (paper, conditional on a published irrationality bound — the proof uses only the Diophantine exponent $`15/2`$, which follows from $`\mu(\pi) \le 7.103`$, Zeilberger–Zudilin), and it is NOT the gate.** On the leading route there is an integer $`J_0`$ with
  $`\left\lvert \sum_{n\le N} e(hU_n) \right\rvert \le N - \frac{1}{1250}\max \Big(0,\ \lfloor \log_8 N \rfloor - \max(J_0,\ \lceil \log_{64}\lvert h\rvert \rceil)\Big).`$
  **Read the firewall carefully:** this is a *modulus upper bound*, its normalized value tends to $`1`$, and it is explicitly **NOT** $`S_N(h)=o(N)`$. The onset constant $`J_0`$ is proved to exist but is **not effective** (no number is extracted). A later integer-branch argument improves the coefficient $`1/1250`$ to $`1/29`$ — still a constant improvement only, still not $`o(N)`$.
- **The gate is OPEN.** $`S_N(h) = o(N)`$ is **UNPROVEN.** It is not proved, not "likely," not "nearly proved." One earlier proposed target is a *selected-source* collision estimate — whether $`K_p(1) = p^{o(1)}`$ holds on all sufficiently large good primes at scale $`c = 2/5`$ (SCE-07) — and that is itself **OPEN and UNVERIFIED** ([README](../../README.md); [frontier](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md)).

**Boundary:** **π base-16 normality is OPEN, π base-3 normality is OPEN**, and nothing here touches the *independence* of π-normality from PA/ZFC. Finite numerical agreement is **never** a proof certificate. Full story: [The Pi Normality Program](The-Pi-Normality-Program.md).

---

## 7. Category theory is scaffolding, not a shortcut

**In plain terms.** Category theory is the project's bookkeeping language for "this diagram of transformations is *consistent*." It is genuinely useful: it predicts what *must* hold if a construction is faithful (obligations) and flags where a construction *cannot* work (obstructions). But — and the project says this in its own front matter — it is **not a substitute for the one missing arithmetic estimate**. A beautiful commuting diagram does not make the arrows cancel.

**The bridge.** The honest content is "which square of maps actually commutes, *as maps*." A transport between two representations is only allowed to count as faithful when you have specified the actual functors/morphisms, the objects, the continuity/topology, the equivalence relation, and a theorem about what information is preserved. The slogan, verbatim from the architecture: *do not claim a commutative diagram because two paths look analogous* ([ARCHITECTURE, "Direction of future change"](../../docs/ARCHITECTURE.md)).

**The precise statement.** **STATUS: scaffolding / research-status apparatus.** Category theory here "predicts obligations and obstructions; it is not a substitute for the missing arithmetic estimate, and the actual source decides whether its lines describe π" ([README](../../README.md)). **Boundary:** a successful finite test or a coordinate-ring isomorphism does **not** establish categorical full faithfulness, and no amount of categorical coherence promotes a modulus bound to a cancellation theorem. The typed reuse map lives in the [Categorical Observer Atlas](../../docs/CATEGORICAL_OBSERVER_ATLAS.md).

---

## 8. The Riemann connection — present, and firewalled

**In plain terms.** The Riemann Hypothesis shows up because one classical route to it asks for a certain two-input correlation to be *positive-definite* — and "positive correlations built from observations" is exactly the kind of object SUCC produces. That resemblance is a tempting bridge. The project's discipline is to **refuse to cross it without a theorem**, because a cheap kind of positivity is produced even by *fake* arithmetic sources. So RH lives in a sealed-off downstream room.

**The bridge.** The sharp classical object is Suzuki's even screw function, whose mixed second derivative is the Weil distribution:

```math
K_\Psi(t,u) = \Psi(t) + \Psi(u) - \Psi(t-u), \qquad \partial_t\partial_u K_\Psi = \Psi''(t-u) = W_{\mathrm{Weil}}(t-u).
```

Separately, any positive semantic evidence law has an exponential-family normalizer $`Z(\theta) = \sum_n a(n) e^{\theta \cdot v(n)}`$ whose Hessian is a covariance, hence positive semidefinite:

```math
\nabla^2 \log Z = \mathrm{Cov}(v,v) \succeq 0.
```

Here is the trap, made explicit. **Pointwise positive curvature is not positive-definite correlation.** Take $`\Psi(t) = t^4`$: nonnegative, convex, yet its two-time Gram at $`t = \pm 1`$ is

```math
\begin{pmatrix} 2 & -14 \cr -14 & 2 \end{pmatrix}
```

, with determinant $`-192 \lt  0`$ — *not* positive-definite ([FOUNDATIONS §3](../../docs/FOUNDATIONS.md)).

**The precise statement.** **STATUS: the screw-function identity is CLASSICAL; the RH-equivalent positivity is NOT established.** Global positive-definiteness of the completed kernel is RH-equivalent and remains an *independent missing theorem* ([FOUNDATIONS §3, §7](../../docs/FOUNDATIONS.md)). **Boundary, stated as plainly as the repository does: the Riemann Hypothesis is OPEN — RH PROVED: NO.** No carrier equivalence in this repository produces Weil positivity; **fake arithmetic sources reproduce the cheap positive covariance**, so a positive physical/semantic/Gram covariance is *never silently identified* with the signed completed Weil form; and **no nontrivial zero positions of ζ are used as construction inputs** ([README, Status](../../README.md)). See [The Riemann Connection](The-Riemann-Connection.md).

---

## 9. How to read our claims

**In plain terms.** Because the project is a mix of settled classical math, new finite constructions, finite-tested models, and open conjectures, every claim wears a label telling you *exactly* how much to trust it. If you remember one thing from this page, remember to read the label before you quote the result. A thing that is only *tested on finite examples* is not a theorem, and the project will always tell you which it is.

**The bridge.** Claims are graded with labels including **CLASSICAL**, **PROVED (LOCAL)**, **TESTED MODEL** (finite-tested only), **HYPOTHESIS**, **CONDITIONAL**, **UNVERIFIED**, **OPEN**, and **REFUTED** ([ARCHITECTURE](../../docs/ARCHITECTURE.md); [CLAIM_LEDGER](../../docs/CLAIM_LEDGER.md)). Proposals earn their label through the **steelman → crucible → verdict** loop: reconstruct the strongest faithful reading, attack it adversarially *with a receipt* (a counterexample, a cited theorem, a ledger REFUTED entry, or a typed contradiction), and only then record a labeled verdict ([METHOD](../../docs/METHOD.md)). A genuine example of a clean **PROVED** result, independent of RH, is the data-processing inequality the project realizes as an exact finite module: for any stochastic readout $`C`$ and any two evidence laws $`p, q`$,

```math
\mathrm{TV}(Cp, Cq) \le \mathrm{TV}(p, q),
```

i.e. post-processing can only *lose* distinguishability, never create it ([FOUNDATIONS §4](../../docs/FOUNDATIONS.md)).

**The precise statement.** **STATUS: this is the project's standing method, not a result.** **Boundary:** a label is a promise about *scope*. "Lean kernel authority" covers only the finite lemmas explicitly formalized and does **not** propagate to a neighboring unformalized theorem; finite numerical precision is not a proof certificate unless backed by rigorous error bounds or sound interval arithmetic. To look anything up by name, use the [mathematical memory index](../../docs/math_memory/INDEX.md) and the [Claim Index](../../docs/CLAIM_INDEX.md); see [Navigating the Research](Navigating-the-Research.md).

---

## Where to go next

- [The Finite Observer](The-Finite-Observer.md) — meet the observer, the stage $`O_n`$, and the successor/FUCC dynamics up close.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the gate $`S_N(h)=o(N)`$, what is proved around it, and why it is still open.
- [Proof Access and Method](Proof-Access-and-Method.md) — the reachability taxonomy and the steelman–crucible–verdict discipline.
- [Glossary](Glossary.md) — every term on this page, defined once and gently.
---
