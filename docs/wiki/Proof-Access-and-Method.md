# Proof Access and the Method

*Status: RH is OPEN — RH PROVED: NO. $`\pi`$ base-16 and base-3 normality are OPEN. This page explains how the project decides what is reachable and how it labels what it knows; it proves no new theorem.*

This is the "how do we know what we know?" page. Observational SUCC starts from a stubborn question — how does a *finite* observer, who can only ever look at finitely much, come to know things about *infinite* mathematical objects? — and it answers in two linked parts.

1. **Proof access** decides, for a given problem, *whether the answer is even reachable* with the tools we have. It does not try to answer the problem; it classifies the problem.
2. **The method** — *steelman → crucible → verdict* — is the discipline that turns a promising intuition into a claim carrying an honest status label, so the project never fools itself into thinking it has proved something it has only hoped.

Everything below is organized in three layers for each idea. First **in plain terms** (the picture). Then **the bridge** (the actual math, with every symbol tied back to the picture). Then **the precise statement** (the rigorous version, its honest status label, and — crucially — what it does *not* establish). The point of the three layers is that by the time you reach the exact formula, you are already carrying the right intuition for it. The one thing we never simplify is the epistemic status: a friendly picture that overstates how sure we are is the single lie this project forbids.

The sources this page is built on are the repository's own:
[OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md),
[METHOD.md](../../docs/METHOD.md),
[CLAIM_LEDGER.md](../../docs/CLAIM_LEDGER.md),
[FOUNDATIONS.md](../../docs/FOUNDATIONS.md), and
[AGENTS.md](../../AGENTS.md).

---

# Part I — Proof access: deciding what is reachable

## 1. Reachability is not a property of the problem alone

### In plain terms

Our instinct is to call a mathematical fact "hard" or "easy" as if difficulty were baked into the fact itself. SUCC rejects that. Whether you can *reach* an answer depends on three things together: **what the world actually is** (the source), **what you are trying to read off it** (the target), and **what moves you are allowed to make** (your tools). Change any one and the same question can flip from trivially answerable to permanently out of reach. A map is readable by someone with a magnifying glass and unreadable by someone in the dark — the map did not change; the triple did.

This matters because it keeps the project honest. When we cannot settle something, we are not entitled to say "this is impossible." We are only entitled to say "with *this* source, *this* target, and *these* tools, we cannot currently decide it." That is a much weaker — and much more truthful — statement.

### The bridge

The classification is written as a function of three arguments, not one:

```math
\text{FieldClass}(\text{Source},\ \text{Target},\ \text{Tools})
```

- $`\text{Source}`$ is the lawful thing generating the data — the rule the universe (or the number theory) is actually following.
- $`\text{Target}`$ is the global interface you are asking for — the coordinate, the value, the yes/no you want out.
- $`\text{Tools}`$ is the *effective toolkit*: the finite actions and readouts you are permitted, including what counts as "computable" for you.

The whole point is that the label sits on the triple. Formally the same $`\text{Target}`$ can be one class under one $`\text{Tools}`$ and a different class under another. There is no slot in this function for "intrinsic difficulty of the target."

### The precise statement

**CLASSICAL / project framing.** The governing rule of
[OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md)
is: *a field label is never intrinsic to a mathematical object; it is a property of the triple* $`\text{FieldClass}(\text{Source}, \text{Target}, \text{Tools})`$. The canonical definition lives in
[field_limit_compactness.py](../../observational_succ/field_limit_compactness.py)
(`source_dependent_field_frontier`) with the trichotomy proof in
[field_limit_trichotomy.py](../../observational_succ/field_limit_trichotomy.py).
**Boundary:** this is a *framework* for classifying access, not a claim about any specific unsolved problem. It does not, by itself, decide RH, $`\pi`$-normality, or anything else.

---

## 2. The four classes

### In plain terms

Given a triple, the answer lands in one of four buckets. Think of a filing clerk handed a request for a document from an archive.

- **SimpleField** — the clerk has a reliable finite procedure: ask for page $`k`$ and it comes back, correctly, in finite time. You may never see the *whole* (possibly infinite) archive, but any specific page you name is retrievable, with a guarantee it is the real page.
- **IdealHardField** — the document provably *exists* and the archive is genuinely complete, but there is no procedure that can *hand you* the exact one you want. Existence is certain; a mechanical way to produce the witness is provably absent. Not "slow" — provably absent.
- **FuckedField** — the request is broken at the root, in one of three distinct ways: the thing you asked for provably *doesn't exist* as a single whole; or your tools genuinely *cannot tell apart* two situations that have different answers; or every finite stretch is matched by *some* document but *no single* document matches the whole run.
- **Unresolved** — honestly, we cannot currently prove it is any of the above. This is a statement about *us and our tools right now*, not a theorem that the problem is impossible. The project's own name for it is **"toolkit-relative dark,"** with the explicit warning that darkness is not an impossibility proof.

### The bridge

Each class is a precise mathematical condition on the triple. Writing $`z`$ for a candidate global source and $`z_N`$ for its truncation to the first $`N`$ observations:

- **SimpleField:** there is a finite program $`P`$ and a proof of lawful source-compatibility such that for any requested finite coordinate $`k`$, $`P(k)`$ returns it in finite time. A finite program *plus a proof* — not an infinite lookup table.
- **IdealHardField:** the source laws give a finite classical proof that the global target exists / is true, yet the toolkit has **no computable selector** for the exact witness — and that absence is itself *proved*.
- **FuckedField**, three disjoint modes:
  - *nonexistence* — every finite horizon $`z_N`$ is satisfiable, but the global $`z`$ provably does not exist;
  - *nonidentifiability (toolkit)* — the permitted action/readout closure forces distinct source states carrying different target values to look identical;
  - *phantom source-map* — the quantifier order is $`\forall N \exists z_N`$ but **not** $`\exists z \forall N`$. For every finite stage some source matches it, yet no one source matches every stage.
- **Unresolved:** none of the above is *proved*. "We cannot currently prove or disprove this within this toolkit."

The phantom-source quantifier swap, $`\forall N \exists z_N`$ versus $`\exists z \forall N`$, is the mathematical heart of the whole taxonomy: the difference between "every finite view is explainable" and "there is one thing that explains them all" is exactly the gap between what a finite observer sees and what globally exists.

### The precise statement — with the project's own calibration examples

**PROVED (various labels, per the source table).** The repository calibrates each class against a concrete, checked example so the classes are not just words. From the table in
[OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md) §2
(mechanisms in
[field_limit_trichotomy.py](../../observational_succ/field_limit_trichotomy.py)
and
[source_field_inverse_limits.py](../../observational_succ/source_field_inverse_limits.py)):

| Class | Calibration example | Status in repo |
|---|---|---|
| SimpleField | the $`2`$-adic point $`x_n = \text{seed} \bmod 2^{ n}`$ with a uniform coordinate decoder and modular coherence | PROVED ELEMENTARY |
| IdealHardField | a decidable, finitely-branching **Kleene binary tree**: every level is inhabited (so an infinite path exists, by König's lemma) yet no path is computable (by self-diagonalization) | CLASSICAL / PROVED PAPER |
| IdealHard boundary | effective compactness + a **unique** path $`\Rightarrow`$ a computable path; hence a tree with no computable path must have at least two paths | PROVED CLASSICAL |
| FuckedField / nonexistence | the noncompact tail $`X_n=\lbrace m\ge n\rbrace `$, a strictly-decreasing-naturals tree: every finite level inhabited, empty global limit by well-foundedness | PROVED ELEMENTARY |
| FuckedField / phantom source-map | a profinite CRT "ghost" ($`x_2=1`$, $`x_p=0`$ for odd $`p`$): $`\forall N \exists z_N`$ matching $`N`$ stages, $`\neg \exists z \forall N`$ | PROVED EXACT (quantifier-correct) |
| FuckedField / toolkit | a hidden-tag source $`\lbrace (x,t)\rbrace `$ where the action flips $`x`$ and the readout sees $`x`$ only; $`(0,0)`$ and $`(0,1)`$ are indistinguishable for all words, until a new-tag probe repairs it | PROVED EXACT |
| Unresolved | the Tate/Suzuki completed-Weil sign: high-sector coercivity is proved, the all-radii low-Schur sign is uncertified $`\Rightarrow`$ **not classifiable** | UNVERIFIED / not classifiable |

**Boundary:** the Kleene-tree example shows IdealHard is a real, inhabited category (it is not empty), but it is a calibration *model*, not a statement about any target the project cares about. The toolkit example *repairs* — a richer probe can move a target out of the FuckedField/toolkit mode — which is exactly why "dark" never means "impossible."

---

## 3. Why RH is Unresolved, not Fucked

### In plain terms

It would be dramatic to announce that the Riemann Hypothesis is unreachable, undecidable, or impossible within SUCC's toolkit. The project refuses to say that, because it has not *proved* it. RH sits in the honest fourth bucket: we cannot currently classify its field type. Putting it in FuckedField would be claiming an impossibility theorem we do not have; that would be exactly the kind of overclaim the whole repository is built to prevent. "Dark to our current toolkit" and "provably impossible" are different statements, and only the first one is earned.

### The bridge

The classical bridge the project *does* have is the Weil criterion as a **conditional**, not a resolved sign. Writing $`K_\Psi`$ for Suzuki's even screw kernel,

```math
K_\Psi(t,u)=\Psi(t)+\Psi(u)-\Psi(t-u),\qquad \partial_t\partial_u K_\Psi=\Psi''(t-u)=W_{\mathrm{Weil}}(t-u),
```

the completed kernel being positive semidefinite (PSD) for every finite family is *equivalent* to RH. That is an "if and only if," with the sign on one side **unproved**. The arrow we are missing is the one that would certify that positivity — and nothing in this repository supplies it.

### The precise statement

**CLASSICAL EQUIVALENCE (sign unproved).** Ledger entry **O11**: *the completed Suzuki kernel is PSD for every finite family if and only if RH* (see
[CLAIM_LEDGER.md](../../docs/CLAIM_LEDGER.md), O10–O11; derivation in
[FOUNDATIONS.md](../../docs/FOUNDATIONS.md) §3).

**OPEN / firewall.** RH is *not* labeled IdealHard, impossible, undecidable, or Fucked anywhere. The repository's flags say so explicitly:
`RH_is_mathematically_unprovable = NOT_ESTABLISHED`,
`RH_intrinsic_field_type = UNVERIFIED`,
`not_authorized_to_label_RH_FuckedField = True`
(in
[field_limit_trichotomy.py](../../observational_succ/field_limit_trichotomy.py),
[field_limit_compactness.py](../../observational_succ/field_limit_compactness.py),
and
[source_field_inverse_limits.py](../../observational_succ/source_field_inverse_limits.py)).
**Boundary — stated plainly: RH PROVED: NO.** No SUCC construction in this repository yields Weil positivity or an RH proof, and no nontrivial zero of $`\zeta`$ is used as a construction input. "Toolkit-relative dark" is explicitly **not** an impossibility theorem. See [The Riemann Connection](The-Riemann-Connection.md) for the full account of what is and is not bridged.

---

## 4. Four supporting instruments of proof access

These are the smaller tools the taxonomy leans on. Each gets the plain picture, the key object, and its honest boundary.

### Compact gluing — a positive counterpart

**In plain terms.** Sometimes you *can* guarantee a global object exists purely from the shape of the finite constraints, without ever constructing it. If your space is compact and your finite observations are "closed" in the right sense and any finite batch of them is jointly satisfiable, then something satisfies all of them at once.

**The bridge.** With a compact Hausdorff space $`X`$ and closed observation fibers $`F_N\subseteq X`$ enjoying the finite-intersection property, $`\bigcap_N F_N \neq \varnothing`$; add a separation hypothesis and the global source is *at most one*.

**Precise statement.** PROVED CLASSICAL, **conditional** and **non-constructive**:
[field_limit_compactness.py](../../observational_succ/field_limit_compactness.py)
carries `construction_algorithm_delivered=False`. **Boundary:** it proves a witness *exists*; it does **not** hand you one. (The operator/Hilbert version via a weak-operator-topology Banach–Alaoglu ball proves finite constraints *would* glue, but it does not prove those constraints are feasible, and cannot be used across differing widths without coherent source-labeled embeddings.)

### The no-ghost / Farkas discipline

**In plain terms.** When we claim a family of observations can (or cannot) be glued into one coherent whole, we insist on a certificate that an independent checker can re-verify — not a plausible-looking diagram.

**The bridge.** Gluability is posed as a linear feasibility question and answered with an exact-rational **Farkas** primal/dual certificate: either a glued solution, or a dual vector proving no solution exists.

**Precise statement.** PROVED LOCAL / exact-rational, **model-relative**:
[no_ghost.py](../../observational_succ/no_ghost.py)
certifies "a declared finite model, not authentication of a physical instrument." **Boundary:** a braid/holonomy failure is a failure of a *chosen* map family, never a proof that no coherent family exists.

### The ordinal termination firewall

**In plain terms.** You can often prove a process must *stop* — it cannot run forever. It is tempting to think "it stops" smuggles in "and therefore the thing it computes has the good sign." It does not. Termination and sign are different facts.

**The bridge.** Goodstein / $`\varepsilon_0`$ well-foundedness gives *sure* pathwise finite termination; ranking supermartingales give *almost-sure* termination (and the two are genuinely different — there are summable-hazard stuttering and infinite-expected-length countermodels). Neither yields a signed Schur/Weil value.

**Precise statement.** PROVED, with an explicit **negative control**: a terminating normalizer reaches `schur = -3`, so `ordinal_termination_implies_original_Weil_PSD = False`
([OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md) §3). **Boundary:** termination is a firewall *against* reading a sign out of "it halts."

### Finite interface $`\neq`$ finite information

**In plain terms.** Being able to ask for any single digit of a number does not mean the number carries only a little information. A perfectly well-specified finite interface can sit in front of an object that secretly encodes unbounded knowledge.

**The bridge.** The real

```math
\Omega_4 = \sum_{e} 4^{-(e+1)}\cdot \mathbf{1}\big[\varphi_e(e) \downarrow\big]
```

is provably noncomputable, yet it has exact rational enclosures at every finite precision. Here $`\mathbf{1}[\varphi_e(e) \downarrow]`$ is $`1`$ exactly when the $`e`$-th program halts on its own index.

**Precise statement.** PROVED
([OBSERVER_PROOF_ACCESS.md](../../docs/OBSERVER_PROOF_ACCESS.md) §3). **Boundary:** a finite observer *handed* $`\Omega_4`$ would be holding unbounded halting information as an assumed oracle — a warning against mistaking "I can query it" for "I can compute it."

---

# Part II — The method: turning intuition into labeled claims

## 5. The governing commitment

### In plain terms

SUCC grows from physical and semantic intuition — hunches, analogies, "it feels like this should be an instance of that." Intuition is the fuel, but a hunch is not a theorem. The method is the engine that converts hunches into claims you can defend, each stamped with how sure we actually are. Its one-line creed: **charity in the reading, rigor in the testing.** Read every proposal in its strongest fair form; then attack that strong form without mercy. Never dismiss an idea on a weak reading, and never promote it on an attractive one.

### The bridge

The method is a three-stage loop applied to every proposal $`p`$ — a hypothesis, an analogy, a proposed arrow between pipeline levels, a candidate theorem:

```math
p  \xrightarrow{\ \text{Steelman}\ }  \hat p  \xrightarrow{\ \text{Crucible}\ }  \lbrace \text{receipt or named wall}\rbrace   \xrightarrow{\ \text{Verdict}\ }  \text{(label, scope)}.
```

Read $`\hat p`$ as "the honest strongest version of the idea," the Crucible as the adversarial test, and the output as a status label together with an explicit *boundary* — what the surviving claim does not buy.

### The precise statement

**Process, not a theorem.** [METHOD.md](../../docs/METHOD.md) fixes this loop and states outright that it "does not itself establish any mathematical result." It *complements*, and does not replace, the mandatory research discipline in
[AGENTS.md](../../AGENTS.md). **Boundary:** the method labels and scopes claims; it never manufactures truth.

---

## 6. Stage 1 — Steelman

### In plain terms

Before you test an idea, rebuild it in the strongest form its author would still recognize as their own. Keep their framing; do not quietly swap their object for the nearest textbook construction and then argue with the textbook. But there is a trap on the other side too: do not inflate the idea into something *grander* than was meant just so it is easier to knock down. A strawman in heroic armor is still a strawman.

### The bridge

The discipline is captured by a single distinction:

```math
\text{steelman} = \text{faithful-strong},\qquad \text{steelman} \neq \text{maximal-strong}.
```

"Faithful-strong" is the strongest reading *consistent with what was actually said*; "maximal-strong" is the strongest reading *imaginable*, which usually belongs to no one. The steelman must record the explicit objects, domains, hypotheses, and quantifiers it commits $`\hat p`$ to.

### The precise statement

**Per [METHOD.md](../../docs/METHOD.md) Stage 1.** Preserve the author's framing; reconstruct faithful-strong; surface the chosen reading in a line or two when it is load-bearing or ambiguous, and apply it silently when it is unambiguous; commit to explicit quantifiers (echoing [AGENTS.md](../../AGENTS.md) discipline item 4). **Boundary:** a steelman is still only a *reading*; testing a misread steelman wastes effort on a position no one holds.

---

## 7. Stage 2 — The crucible and the positivity firewall

### In plain terms

Now attack the steelman where it is weakest, using real instruments, not vibes. The instruments are: established classical theorems the claim must be consistent with; explicit counterexamples and the graveyard of already-REFUTED ideas; a check that the proposed arrow actually respects the project's typed pipeline rather than quietly jumping a boundary; exact or interval arithmetic for any sign or positivity claim (floating-point agreement is *never* a certificate); and the single most important instrument, the **positivity firewall**.

The positivity firewall guards against the project's most seductive mistake. Many natural quantities in SUCC are positive "for free": physical covariances, semantic covariances, pointwise-positive curvatures. It is tempting to slide from "this covariance is positive" to "therefore the completed Weil form is positive, therefore RH." That slide is invalid. **Fake, non-arithmetic sources reproduce the cheap positivity too** — so cheap positivity cannot be evidence for the specific, hard, arithmetic positivity that RH needs. Any proposal that leans on that implication is suspect by default until it supplies its own source-sensitive theorem.

### The bridge

Here is exactly where the cheap positivity comes from, and exactly why it is not enough. For a positive semantic evidence distribution with exponential-family normalizer

```math
Z(\theta)=\sum_n a(n) e^{\theta\cdot v(n)},\qquad \nabla^2 \log Z = \mathrm{Cov}(v,v)\succeq 0,
```

the Hessian of $`\log Z`$ is a covariance, so it is automatically positive semidefinite ($`\succeq 0`$). A square-root encoding turns that covariance into a Hilbert-space metric — genuinely positive, genuinely free. The firewall is the refusal to identify this $`\succeq 0`$ with completed-Weil positivity:

```math
\underbrace{\mathrm{Cov}(v,v)\succeq 0}_{\text{cheap; fakes have it too}}   \not\Longrightarrow   \underbrace{W_{\mathrm{Weil}}\succeq 0}_{\text{the hard, RH-equivalent fact}}.
```

The missing step is a genuine *source-sensitive* theorem; it cannot be a reused positivity of covariance, because the counterfeit arithmetic sources satisfy the left side without satisfying the right.

### The precise statement

**Firewall — HARD, per [AGENTS.md](../../AGENTS.md) item 6 and [FOUNDATIONS.md](../../docs/FOUNDATIONS.md) §4.** Positive physical/semantic/Gram covariance does **not** entail completed-Weil positivity; fake arithmetic sources also produce positive semantic covariances; "the equality with a particular Weil form requires its own source-sensitive theorem." The identification is flagged as the *missing typed morphism*, and is never silently asserted. **Boundary:** this is the firewall that keeps SUCC's positive-covariance machinery from being mistaken for RH progress. It is a wall, not a bridge.

---

## 8. The receipt rule

### In plain terms

Attacking an idea is cheap; *refuting* it must be expensive. The project forbids the casual "nah, that's wrong." To call something refuted you must produce a **receipt** — something concrete that an independent reader can inspect and re-verify. If you cannot produce a receipt, the idea is *not* refuted. Instead it is recorded as UNVERIFIED, and you must name the exact wall that stopped you. A refutation without a receipt is treated as a category error and is simply not allowed.

This rule cuts both ways and that is the point: it protects good ideas from lazy dismissal just as firmly as it protects the ledger from unproven promotions.

### The bridge

A refutation is admissible only if it carries one of four receipt types:

```math
\text{receipt} \in \lbrace \ \text{concrete counterexample},\ \text{cited classical theorem},\ \text{ledger REFUTED entry},\ \text{typed contradiction}\ \rbrace .
```

If no element of that set can be produced, the output is not "REFUTED" but

```math
\text{verdict} = \texttt{UNVERIFIED} + (\text{the precise wall that blocked the test}).
```

### The precise statement

**Hard constraint, per [METHOD.md](../../docs/METHOD.md) Stage 2.** "A refutation must carry a receipt: a concrete counterexample, a cited established theorem, an existing ledger REFUTED entry, or a typed contradiction — *demonstrated*, not asserted." No receipt $`\Rightarrow`$ recorded UNVERIFIED with the wall named. **Boundary:** the receipt rule governs *refutation*; it does not and cannot promote anything. An UNVERIFIED record is an honest IOU, not a defeat.

---

## 9. Stage 3 — Verdict and the status labels

### In plain terms

Every pass through the loop ends in a verdict — never a shrug. There are exactly three outcomes, and each one writes down *both* what we now believe *and* what we still do not. And here is the rule that keeps the whole project honest: **surviving a test is not a promotion.** A claim that passes the crucible keeps whatever status it already had. Moving a claim up to a stronger label costs a fresh, independent proof. Piling up agreeing observations — even a great many — never promotes anything, because the universe of "finite agreement" is exactly where counterfeits hide.

### The bridge

The three verdicts, and the invariant that no test promotes:

- **SURVIVES** — emit a label $`\in\lbrace `$ CLASSICAL, PROVED LOCAL, TESTED MODEL, HYPOTHESIS $`\rbrace `$ *and* the boundary (what it does not establish).
- **FAILS** — with its receipt, then one of: *repair* (restrict domain / weaken a quantifier / change the arrow), *pivot* (name the nearby true statement), or *retire* (record the labeled REFUTED corpse — never delete it).
- **PRODUCTIVE FAILURE** — the failed idea leaves a true residual constraint or a lemma target; record it as the next falsification opportunity.

The promotion invariant:

```math
\text{status upgrade} \iff \text{independent proof},\qquad \text{numerical agreement} \not\Rightarrow \text{promotion}.
```

### The precise statement — the ledger's labels

**Per [CLAIM_LEDGER.md](../../docs/CLAIM_LEDGER.md).** The repository's status vocabulary, used verbatim in the text of every claim:

- **CLASSICAL** — a previously established theorem, attributed and cited.
- **EXTERNAL THEOREM** — a published result used as a dependency; the local audit is not an independent rebuild of its proof.
- **EXTERNAL CLAIM** — an unrefereed (possibly machine-generated) external result used as a dependency: source-audited for hashes and faithfulness, not peer-reviewed or re-verified here.
- **PROVED LOCAL** — a mathematically justified finite-scope or elementary claim, with assumptions and a reproduction.
- **TESTED MODEL** — a specific executable example behaves as implemented; *not* a theorem about the physical universe.
- **HYPOTHESIS** — a proposed general claim, unproved.
- **UNVERIFIED** — a required identification, a noncircular global sign, or a comprehensive validation is *not* supplied.
- **REFUTED** — a specific candidate inference fails against a proof or an explicit counterexample.

The ledger's own policy line: *"An update to a theorem's status must link to an actual proof or regression evidence."* **Boundary:** the labels are the project's immune system. The friendliest-sounding one, TESTED MODEL, is still *only* "this code did what the code says," never "this is true of the world."

---

## 10. Worked example: O12, where positivity actually lives

### In plain terms

Here is the whole method in one real case, and it is the cleanest illustration of the positivity firewall. The intuition was reasonable: *in analysis, positivity usually spreads from local to global, so if a second-order observable is nonnegative everywhere, surely the global two-time correlation it induces should be positive too.* It feels almost obvious. It is false — and the counterexample is a four-line calculation anyone can check. The lesson that survives is not "the intuition was worthless" but "positivity for this theory does not live pointwise; it lives in the correlation algebra." That relocated intuition is worth more than the original guess.

### The bridge

Steelman the guess as: pointwise $`\Psi(t)\ge 0`$ and $`\Psi''(t)\ge 0`$ everywhere should force the two-time Gram matrix to be positive definite. Now take the honest test function $`\Psi(t)=t^4`$ (nonnegative value, nonnegative second derivative everywhere) and build the two-time Gram at the sample points $`t=\pm 1`$:

```math
G=\begin{pmatrix}2 & -14\cr -14 & 2\end{pmatrix},\qquad \det G = (2)(2)-(-14)(-14)=4-196=-192\lt 0.
```

A negative determinant means $`G`$ is **indefinite** — it has a negative eigenvalue — so it is not positive definite. The pointwise-positive function produced a sign-indefinite correlation. (The converse also fails, which pins the lesson down: $`\Psi(t)=1-\cos t`$ gives a *positive* Hilbert Gram while its pointwise curvature $`\Psi''`$ *changes sign*.) The Suzuki kernel these Grams come from is $`K_\Psi(t,u)=\Psi(t)+\Psi(u)-\Psi(t-u)`$ with $`\partial_t\partial_u K_\Psi=\Psi''(t-u)=W_{\mathrm{Weil}}(t-u)`$, which is why this toy calculation is a faithful rehearsal of the real Weil-positivity question — and why cheap pointwise positivity cannot stand in for it.

### The precise statement

**REFUTED (with receipt), ledger entry O12.** *Pointwise positive scalar curvature implies global correlation PSD* — refuted by $`\Psi=t^4`$, the $`2\times2`$ kernel determinant $`-192`$ (see
[CLAIM_LEDGER.md](../../docs/CLAIM_LEDGER.md) O12–O13 and
[FOUNDATIONS.md](../../docs/FOUNDATIONS.md) §3; the companion refutation O13 is $`\Psi=1-\cos t`$). The verdict is **productive failure**: the residual constraint is *derive covariance positivity only from bona fide positive states on the correct observable algebra*. **Boundary:** this refutes a *sufficiency* claim about positivity; it is not progress toward Weil positivity, and it uses no zero of $`\zeta`$.

---

## 11. A boundary in action: a proved bound is not a cancellation

### In plain terms

One more worked boundary, because it is the single most common way an onlooker could misread SUCC's $`\pi`$ work. There is a real, proved inequality that bounds a certain signed sum. It is tempting to hear "we proved a bound on the sum" as "we proved the sum is small — we're basically there." We are not. The bound we have proved is an *absolute-size* bound; once you normalize it, it tends to $`1`$, not to $`0`$. The thing $`\pi`$-normality actually requires is that the normalized sum tend to $`0`$ (genuine cancellation), and *that* is unproven.

### The bridge

Write $`e(x):=\exp(2\pi i x)`$ and let $`U_n`$ be the authentic source history. The gate for base-$`16`$ normality of $`\pi`$ is a *cancellation* statement — a little-$`o`$:

```math
\pi \text{ is base-16 normal} \iff S_N(h)=\sum_{n\le N} e\big(h U_n\big)=o(N)\quad\text{for every fixed integer } h\neq 0.
```

What is proved is only an **absolute-modulus** bound of the frontier form

```math
|S_N(h)| \le N - O(\log N)  \xrightarrow[\text{normalize by } N]{}  1,\qquad\text{which is } \neq o(N).
```

A separate proved estimate controls how closely the carrier sum tracks the true $`\pi`$ sum — a difference bounded by a constant, so $`O_h(1/N)`$ after normalizing — but that too "does not assert $`S_N(h)=o(N)`$." Reaching $`o(N)`$ would require, for a growing band of frequencies $`H_N`$, that $`H_N (1-c_N)^2\to 0`$; merely $`c_N\to 1`$ is provably insufficient.

### The precise statement

**OPEN, with the boundary stated in code.** The gate, the modulus frontier, and the warning all live in the signed-pushforward module
[signed_pushforward.py](../../observational_succ/signed_pushforward.py),
whose header reads "NO new general categorical theorem and makes NO progress on $`S_N(h)=\sum_n e(hU_n)=o(N)`$," with explicit flags `pi_normality_proved = False` and `occupancy_baseline_is_the_gate = False`. The absolute-modulus bound and the "does not assert $`S_N(h)=o(N)`$" caveat are recorded against the related claim supplements in
[CLAIM_LEDGER.md](../../docs/CLAIM_LEDGER.md). **Boundary — firewall:** $`\pi`$ base-16 normality is OPEN, $`\pi`$ base-3 normality is OPEN, and the signed gate $`S_N(h)=o(N)`$ is UNPROVEN. $`\pi`$ is *not* known to be normal, probably-normal, or nearly-normal in any base. A proved absolute bound is not the cancellation the gate requires. The full program is [The Pi Normality Program](The-Pi-Normality-Program.md).

---

## Why this page is the backbone of the project

Proof access tells you, before you spend a year on a problem, *which kind of unreachability you might be facing* — and forbids you from calling "I can't yet" by the grander name "it's impossible." The method tells you how to turn the intuitions this project runs on into claims you can defend, each carrying its honest label and its boundary. Together they are the reason a reader can trust a SUCC statement: nothing here is promoted by enthusiasm, numerical coincidence, or a pretty analogy, and the hardest things — RH, $`\pi`$-normality, Weil positivity — are all still, truthfully, OPEN.

## Where to go next

- [What Is SUCC](What-Is-SUCC.md) — the one-page orientation to the whole framework.
- [The Finite Observer](The-Finite-Observer.md) — who is doing the observing, and why "finite" is load-bearing.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the $`o(N)`$ gate and exactly what is and is not proved.
- [The Riemann Connection](The-Riemann-Connection.md) — the Weil criterion, the positivity firewall, and why RH stays OPEN.
