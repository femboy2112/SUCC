# The Riemann Connection

*Status (Main XXX, 2026-12-14): RH PROVED: NO. No SUCC result proves RH or contributes to a proof of it, and no construction in this repository yields Weil positivity. SUCC's own route to RH remains unproved. Externally, RH has a machine-checked Lean proof, certified by the Lean FRO and the Mathlib Initiative and not yet refereed in human form; SUCC has not replayed it (§8). This page explains where SUCC touches RH, and — just as importantly — the firewall that keeps the two apart.*

The Riemann Hypothesis (RH) is the most demanding place the Observational SUCC program reaches toward. It is a **downstream application**, not the reason the theory exists — the mission ([What Is SUCC](What-Is-SUCC.md)) is how a finite, embodied observer builds mathematical knowledge from causal interactions, and RH is one brutally hard test case that keeps the whole framework honest.

This page does two jobs at once. It shows the genuine mathematical bridge: a single intuition about SUCC — *the meaningful comparison is a second-order one* — lands, through classical theorems, exactly on an object whose positivity is equivalent to RH. And it shows the **firewall**: a disciplined list of the specific ways one could *fool oneself* into thinking the bridge had been crossed, each one blocked. If you take away one sentence, take this: everything on the right side of the bridge is classical or honestly open, nothing here proves RH, and the places where a careless reader would overclaim are exactly the places this repository marks REFUTED or OPEN.

Every concept below is presented in three layers — **In plain terms**, **The bridge** (the real mathematics, with each symbol tied back to the words), and **The precise statement** (the rigorous claim, its honest status label, and the boundary of what it does *not* establish).

---

## 1. Why the *second* derivative is relational

### In plain terms

Imagine an observer who keeps comparing what they see to the model in their head. The first comparison is already a kind of derivative: *how did my model have to change to fit the new observation?* But a single observer's running correction is "first-order" — it tracks one stream of change. The interesting mathematical structure shows up when you compare **relations among** changing observations: not "how did my reading change?" but "how did the *relationship between two readings* change?" That is a second-order comparison, and it is inherently **relational** — it needs two moving parts, not one.

The clean way to capture "the relationship between two readings" is a two-input quantity: a number $`K(t,u)`$ that depends on observation-time $`t`$ *and* observation-time $`u`$ together. The relational second derivative is what you get when you nudge *both* inputs and ask what survives.

### The bridge

Let $`K(t,u)`$ be a **two-time kernel** — a report indexed by two observation times $`t`$ and $`u`$. Nudge the first time by a small step $`h`$ and the second by a small step $`k`$. The finite relational second difference is

```math
\Delta_t^{h} \Delta_u^{k} K = K(t+h, u+k) - K(t+h, u) - K(t, u+k) + K(t, u).
```

Read the four terms as a story. $`K(t+h,u+k)`$ is "both readings moved." The two middle terms, $`K(t+h,u)`$ and $`K(t,u+k)`$, are "only one reading moved" — these are the *single-observer* contributions. The last term $`K(t,u)`$ is "nothing moved." The alternating signs make the two single-observer terms **cancel against the corners**: what is left is purely the part that depends on *both* nudges at once — the genuinely relational signal. When $`K`$ is smooth enough and we normalize by $`hk`$ and shrink the steps, this becomes the mixed partial derivative

```math
\partial_t \partial_u K .
```

So $`\partial_t\partial_u K`$ is the infinitesimal version of "how the relationship between two readings responds when both readings move" — the formal skeleton of the plain-terms picture. The symbol $`\partial_t\partial_u`$ *is* the "relational second derivative."

### The precise statement

For a continuously indexed two-time kernel $`K(t,u)`$, the finite mixed second difference $`\Delta_t^h\Delta_u^k K`$ is defined exactly as above, both single-observer contributions cancel, and its normalized limit, where it exists, is $`\partial_t\partial_u K`$ ([FOUNDATIONS §3](../../docs/FOUNDATIONS.md)). **Status: this is elementary classical finite-difference calculus.**

**Boundary.** The identification of this mixed difference with *comparative cognition* is an explicitly declared research model of how an observer compares relations — **it is not a measured neurophysiological mechanism**, and FOUNDATIONS says so in the same breath. The mathematics here commits you to nothing about brains; it only fixes what "relational second derivative" will mean when we feed it a specific kernel. The deeper "second derivative is relational" motivation is developed in [The Genesis Intuition](The-Genesis-Intuition.md).

---

## 2. Suzuki's screw function: where the relational kernel becomes the Weil distribution

### In plain terms

Now feed the machine a *specific* two-time kernel — one built from number theory. There is a classical construction (due to Suzuki) of a kernel assembled from a single one-variable function $`\Psi`$, arranged so that it only ever cares about the **difference** of the two times. When you run the relational-second-derivative machine on it, something striking falls out: the answer is a famous object from the theory of the Riemann zeta function, the **Weil distribution**. And here is the punchline that makes RH a genuine test case for SUCC: asking whether this kernel is "positively correlated across *all* configurations of times" is not merely *related* to the Riemann Hypothesis — it is **equivalent** to it. Same question, two languages.

The catch — and this is the whole game — is that nobody has shown the positivity. The equivalence is a bridge; crossing it is RH.

### The bridge

Suzuki's **even screw function** builds the two-time kernel from one function $`\Psi`$:

```math
K_\Psi(t,u) = \Psi(t)+\Psi(u)-\Psi(t-u).
```

Notice the shape. The $`\Psi(t)`$ and $`\Psi(u)`$ pieces are the "each reading on its own" terms; the $`-\Psi(t-u)`$ piece is what couples them, and it depends only on the *gap* $`t-u`$ between the two observation times. Run the relational second derivative from §1 on this kernel and the self terms die (they have no $`u`$, respectively no $`t`$, to differentiate), leaving only the coupling term:

```math
\partial_t \partial_u K_\Psi = \Psi''(t-u) = W_{\mathrm{Weil}}(t-u),
```

**as a distribution**. In words: the relational second derivative of the screw kernel *is* the second derivative of the generating function evaluated on the time-gap, and — for the arithmetically correct choice of $`\Psi`$ — that second derivative is exactly $`W_{\mathrm{Weil}}`$, the **Weil distribution** attached to $`\zeta`$. The intuition from §1 ("the surviving signal is the pure two-body coupling") is literally the reason only the $`\Psi(t-u)`$ term contributes.

The RH-relevant question is about **positive-definiteness of the completed kernel**: do all the finite correlation matrices $`\big(K_\Psi(t_i,t_j)\big)_{i,j}`$ come out positive (no negative eigenvalues), for every finite choice of times $`t_1,\dots,t_m`$? Call that property $`K_\Psi \succeq 0`$ globally. The classical fact is:

```math
K_\Psi \text{ globally positive-definite (completed kernel)} \quad\Longleftrightarrow\quad \text{RH.}
```

### The precise statement

The identity $`\partial_t\partial_u K_\Psi = \Psi''(t-u) = W_{\mathrm{Weil}}(t-u)`$ as a distribution is **classical mathematics** (Suzuki's screw function; see [FOUNDATIONS §3](../../docs/FOUNDATIONS.md) and the bibliography there — Suzuki 2023, Schoenberg's theory of negative-type kernels). Global positive-definiteness of the *completed* kernel is **RH-equivalent** — and, in the exact words of the source, **"not established."**

**Status: the equivalence is CLASSICAL; the positivity itself is OPEN and is precisely RH.**

**Boundary.** This is the sharp edge of the whole program. SUCC supplies a *motivation* for staring at $`K_\Psi`$ — the relational-second-derivative story makes $`K_\Psi`$ feel inevitable rather than arbitrary — but a motivation is not a proof. Writing down the kernel, naming the Weil distribution, and reciting the equivalence moves you **zero distance** toward RH. The architecture document states the boundary flatly: covariance positivity is cheaply available in physical/statistical models, but *identification with the completed arithmetic Weil distribution is a separate RH-hard equation* ([ARCHITECTURE, "Physical Hilbert metric → Weil geometry"](../../docs/ARCHITECTURE.md)). **RH PROVED: NO.**

---

## 3. The positivity firewall, part I: positive *curvature* is not positive *correlation*

### In plain terms

Here is the first and most seductive mistake, and the firewall's first wall. You might reason: "The generating function $`\Psi`$ curves upward everywhere — its second derivative is positive at every point — so surely the correlations built from it are positive too." This feels airtight. It is false. **Pointwise positive curvature** (the graph of $`\Psi`$ bends the same way everywhere) and **positive-definite correlations** (every correlation matrix you can build has no negative eigenvalues) are *different properties*, and neither one implies the other. The repository carries two blunt counterexamples that break the implication in both directions.

### The bridge

Take $`\Psi(t)=t^4`$. Its values are nonnegative everywhere ($`t^4\ge0`$) and its curvature is nonnegative everywhere ($`\Psi''(t)=12t^2\ge 0`$). By the tempting intuition, its correlations should be positive. Build the two-time Gram matrix from $`K_\Psi(t,u)=\Psi(t)+\Psi(u)-\Psi(t-u)`$ at the two times $`t=+1`$ and $`t=-1`$:

```math
G  = \begin{pmatrix} K_\Psi(1,1) & K_\Psi(1,-1)\cr K_\Psi(-1,1) & K_\Psi(-1,-1) \end{pmatrix} = \begin{pmatrix} 2 & -14\cr -14 & 2 \end{pmatrix}, \qquad \det G  =  2\cdot 2-(-14)(-14) = -192.
```

A negative determinant means $`G`$ has a negative eigenvalue: the "correlations" are **indefinite**, not positive — even though $`\Psi`$ and $`\Psi''`$ were nonnegative at every single point. (You can check the entries by hand: $`K_\Psi(1,1)=1+1-0=2`$, and $`K_\Psi(1,-1)=1+1-2^4=1+1-16=-14`$.)

Now the converse, to show curvature-positivity is not even *necessary*. Take $`\Psi(t)=1-\cos t`$. Its curvature $`\Psi''(t)=\cos t`$ **changes sign** — positive here, negative there. Yet the corresponding Hilbert Gram is positive. So: a sign-changing pointwise curvature can still give genuinely positive correlations.

```math
\underbrace{\Psi(t)=t^4}_{\Psi''\ge 0 \text{ everywhere}}\ \Rightarrow\ \text{Gram indefinite}, \qquad \underbrace{\Psi(t)=1-\cos t}_{\Psi'' \text{ sign-changing}}\ \Rightarrow\ \text{Gram positive}.
```

The two arrows point opposite ways on purpose: they sever the link between "bends upward" and "correlates positively" in both directions.

### The precise statement

Both examples are stated in [FOUNDATIONS §3](../../docs/FOUNDATIONS.md): for $`\Psi(t)=t^4`$ the two-time Gram at $`t=\pm1`$ is

```math
\left(\begin{smallmatrix}2&-14\cr -14&2\end{smallmatrix}\right)
```

with determinant $`-192`$; for $`\Psi(t)=1-\cos t`$ the Hilbert Gram is positive while the pointwise curvature changes sign. **Status: CLASSICAL (elementary, exactly computable).**

**Boundary.** The lesson is a prohibition, not a result: *do not confuse pointwise positive curvature with positive-definite correlations.* This is the single most common way to believe you have made RH progress when you have not. The screw kernel's RH content lives entirely in the **global** positive-definiteness of §2, which these small examples show cannot be read off from the local sign of $`\Psi''`$.

---

## 4. The positivity firewall, part II: cheap positivity, fake sources, and the critical half-density

### In plain terms

The second wall blocks a subtler self-deception. Many perfectly ordinary constructions in physics and statistics hand you *positive correlations for free*. A probability model's "spread" is always a positive quantity; a quantum state's covariances are positive; you can manufacture positivity almost anywhere. So if you build *some* positive correlation structure out of arithmetic data and notice it is positive, you have learned **nothing about RH** — because a deliberately **fake** arithmetic source (one that is not the real zeta data at all) produces the very same cheap positivity. Positivity that any impostor can fake cannot be the positivity that RH is about. To connect a positive correlation to the *Weil* form you need a separate theorem that pins down *which* source produced it, and no such theorem is established here.

There is also a more delicate trap right on the critical line, where one's finite approximations can quietly lose the very structure they seem to carry.

### The bridge

The "cheap positivity" comes from the **exponential-family normalizer**. For a positive semantic evidence distribution built from source coefficients $`a(n)`$ and feature vectors $`v(n)`$,

```math
Z(\theta) = \sum_n a(n) e^{ \theta\cdot v(n)}, \qquad \nabla^2 \log Z  =  \mathrm{Cov}(v,v) \succeq 0 .
```

The Hessian of $`\log Z`$ is a **covariance matrix**, and covariance matrices are *automatically* positive semidefinite (the $`\succeq 0`$). That is where the free positivity comes from — it is a structural fact about $`\log`$-partition functions, true for *any* coefficients $`a(n)`$. In particular, feed in a counterfeit $`a(n)`$ (not the real arithmetic source) and you still get $`\mathrm{Cov}(v,v)\succeq 0`$. Hence:

```math
\underbrace{\mathrm{Cov}(v,v)\succeq 0}_{\text{positive, from } \log Z} \quad\not\Longrightarrow\quad \underbrace{K_\Psi \succeq 0 \text{ for the completed Weil form}}_{\text{the RH-equivalent statement}} .
```

The missing arrow is exactly the **source-sensitive identification theorem**: a proof that *this* positive covariance *is* the completed Weil form of *the* zeta data, not of some impostor.

The critical-line trap is a statement about limits and topology. On the critical half-density, you can build normalized finite arithmetic Hilbert vectors $`\xi_N`$ with $`\lVert \xi_N\rVert = 1`$ for every $`N`$, yet

```math
\xi_N \rightharpoonup 0 \quad(\text{weakly}), \qquad \text{while } \lVert\xi_N\rVert = 1,
```

i.e. each vector keeps full length but the sequence drifts, in the weak sense, to the zero vector — its positive phase correlations can even converge to a *discontinuous* limit. This is a **representation/topology countermodel**, not a pathology of RH or of observers.

### The precise statement

The normalizer identity $`\nabla^2\log Z = \mathrm{Cov}(v,v)\succeq 0`$, the explicit warning that **fake arithmetic sources also produce positive semantic covariances**, and the critical-half-density weak-convergence-to-$`0`$-at-unit-norm countermodel are all in [FOUNDATIONS §4](../../docs/FOUNDATIONS.md). The architecture boundary restates it: *"Identification with the completed arithmetic Weil distribution is a separate RH-hard equation"* ([ARCHITECTURE](../../docs/ARCHITECTURE.md)). **Status: the positivity-for-free facts are CLASSICAL; the identification with the Weil form is an independent MISSING theorem (UNVERIFIED — never silently asserted).**

**Boundary.** This is codified as a rule the whole repository obeys: a positive physical, semantic, or Gram covariance does **not** equal and does **not** imply completed-Weil positivity. The [claim index](../../docs/CLAIM_INDEX.md) even logs the *refuted shortcuts* by name — attempts to force positivity from self-duality together with Euler factors and poles are marked **REFUTED**, carrying explicit negative certificates (the $`\zeta`$ Weil distribution is negative on a suitable test bump, with a recorded strict bound), precisely because "it ought to be positive" is not a proof that it is.

---

## 5. The certified prime side — and the term deliberately left un-enclosed

### In plain terms

If positivity is so easy to fake, how does the program make *any* rigorous, honest contribution near RH? By doing one piece exactly and refusing to pretend about the rest. The Weil/Suzuki object splits, roughly, into a **prime part** (contributions indexed by prime powers — the part arithmetic can pin down) and an **archimedean part** (the $`\Gamma`$-factor and the pole — the analytic completion). The repository contains a module that encloses the *prime part* in **certified exact rational intervals** — no floating-point hand-waving, provable upper and lower bounds — and then, with unusual discipline, **declares out loud that it has not enclosed the $`\Gamma`$-factor and pole**. The honesty of the boundary is the point: a certified half is not a certified whole, and the module says so.

### The bridge

The certified object is the prime-source screw contribution. For a fully integrated finite arithmetic source $`a(1),\dots,a(N)`$ normalized by $`a(1)=1`$, with finite Dirichlet-convolution logarithm $`b=\log_* a`$,

```math
\Psi_{\mathrm{prime},a}(t) = -\sum_{n\ge 2} b(n) \frac{\log n}{\sqrt n} \big(\lvert t\rvert-\log n\big)_+ ,
```

where $`(x)_+=\max(x,0)`$ is the "ramp," active only once $`\lvert t\rvert`$ exceeds $`\log n`$. For genuine zeta, $`a(n)\equiv 1`$ forces $`b(p^k)=1/k`$ and $`b(n)=0`$ off prime powers, so $`b(n)\log n = \Lambda(n)`$ (the von Mangoldt weight): the interval encloses exactly the **prime part** of Suzuki's source-defined screw function. The module evaluates this in **exact `Fraction` interval arithmetic**: logarithms via a positive $`\mathrm{atanh}`$ series with a *proved* geometric remainder, inverse square roots via exact integer square-root bounds, the ramp enclosed without guessing which side is active.

The firewall discipline shows up as a *working control*, not a slogan. Swap in a counterfeit composite, $`a(6)=2`$ (the real source has $`a(6)=1`$). Then the new connected coefficient is $`b(6)=a(6)-a(2)a(3)=1`$, and on the first exposed window $`\log 6 \lt  t \lt  \log 12`$,

```math
\delta\Psi_{\mathrm{prime}}(t) = -\frac{\log 6}{\sqrt 6} \big(t-\log 6\big) \lt  0 ,
```

a strictly negative difference whose sign the implementation certifies with rational upper bounds. The fake source is *detectable* and its effect is *signed* — which is exactly what a source-faithful instrument must be able to do.

### The precise statement

The certified prime-side enclosure lives in [`observational_succ/source_prime_certificates.py`](../../observational_succ/source_prime_certificates.py), with the full handoff write-up at [handoffs/rh/2026-10-10-prime-source-certification.md](../../handoffs/rh/2026-10-10-prime-source-certification.md). It is a *source-faithful, zero-input, finite* arithmetic component of a candidate RH-kernel instrument, with an exact fake-six control. **Status: PROVED LOCAL + computationally verified bounded exact rational instrument. RH PROVED: NO.**

**Boundary — stated by the module itself.** It **deliberately does not claim** the complete $`\Gamma`$/pole (archimedean) term has been enclosed ([FOUNDATIONS §7](../../docs/FOUNDATIONS.md)). So it establishes none of: an independently certified archimedean $`\Gamma`$-and-pole interval oracle; a strict negative finite witness for the *completed* Weil/Suzuki kernel; positive-definiteness of the complete Weil form; or RH. The logic of what a completed certificate would buy you is precise: *with a certified **completed** source evaluation, a single strict negative Gram witness would refute global positivity* (and hence RH) — but a finite failure to find such a witness is **not** evidence either way, and the RH-equivalent sign remains an independent **missing theorem** ([FOUNDATIONS §7](../../docs/FOUNDATIONS.md)). Finite numerical agreement is never, by itself, a proof certificate.

---

## 6. The handoff protocol: exporting honestly, and never using the answer as an input

### In plain terms

Because the program genuinely produces number theory now and then, it needs a rule for when a result is allowed to "travel" to a Riemann-Hypothesis repository — and a rule to prevent the oldest cheat in the book. The export rule says: hand something over **only** when it makes a *concrete* difference to a *specified* RH obligation (a lemma, a construction, a certificate, a negative control, or a quantified obstruction), never because an analogy *feels* like progress. And the anti-cheat rule is one line, absolutely load-bearing: **do not read the locations of the nontrivial zeros of $`\zeta`$ while building the construction.** If you feed the zeros in, you can "predict" them back out, and you have proved nothing. Every handoff must be reproducible by someone who was handed no zeros.

### The bridge

A handoff is a structured document — think of it as a contract with named fields, each one a guard against a specific failure. It must carry:

- a **precise statement** — objects, domains, parameters, hypotheses, quantifiers, sign/continuity conditions;
- a **research status** label and a separate explicit line reading exactly **"RH PROVED: no"** unless it truly is;
- **origin and authorship** — the exact originating commit SHA, source paths, primary references;
- a **construction method** that distinguishes real Euler data from a fake source, a proper conductor/$`\Gamma`$, the half-density, the prime phase, and every analytic boundary term — and that obeys *"do not read nontrivial zero locations during construction"*;
- **what changes** — whether the result is a new lemma, a necessary condition, a no-go, a certified finite evaluator, or just a useful coordinate;
- **controls** — the fake composite at $`6`$, a changed prime weight and $`\log`$ phase, a wrong half-density, and matched Euler/Hecke versus **non-Euler Davenport–Heilbronn** comparisons where relevant;
- **reproduction** — zero-independent code, exact or rigorously-bounded interval certificates, independent numerical calibration;
- the **missing theorem** — what still stands between the result and a valid global Weil-positive conclusion, with no circular sign assumptions.

Read that list as the §1–§5 firewall turned into paperwork: the "fake composite at $`6`$" field is §5's $`a(6)=2`$ control; the "no zero locations" rule is what keeps §2's equivalence from being gamed; the mandatory "RH PROVED: no" line is §2–§4's boundary made unskippable. The matched/mismatched controls (Euler and Hecke sources that *should* behave alike, versus the non-Euler Davenport–Heilbronn function, a standard example of a zeta-like function whose zeros wander off the critical line) are the test that an instrument is reacting to the *arithmetic*, not to generic positivity.

### The precise statement

The export contract is [docs/RH_HANDOFF.md](../../docs/RH_HANDOFF.md), with a fill-in [template](../../handoffs/rh/TEMPLATE.md) and an index of current candidates at [handoffs/rh/README.md](../../handoffs/rh/README.md). Its mandated status vocabulary — CLASSICAL / PROVED LOCAL / TESTED MODEL / HYPOTHESIS / UNVERIFIED / REFUTED, plus the standalone "RH PROVED: no" — is the same labeling discipline used everywhere in the project. **Status of the protocol: this is a governance rule, not a theorem; it is in force.**

**Boundary.** A handoff document is explicitly **not** an assertion of an RH proof. The README that collects the current candidates ends with exactly that sentence, and the candidates themselves wear their missing pieces in their titles — "$`\Gamma`$+poles and global Weil positivity are missing," "auxiliary object, NOT identified with completed Weil," "restricted cone only, not all-test positivity or RH." Nothing is silently promoted; a new status requires an independent proof, and a refutation requires a receipt (a counterexample, a cited theorem, or a typed contradiction), per the project method.

---

## 7. Where this actually stands — two open gates, neither crossed

### In plain terms

It helps to name the open questions precisely, because the program touches **two** different hard problems and it would be easy to blur them. One is RH itself: is the completed screw kernel of §2 globally positively correlated? The other belongs to a *different* downstream application — whether the digits of $`\pi`$ are statistically uniform in a given base — and it has *its own* separate unproven gate. Both are OPEN. Neither is "probably true here," "nearly done," or "within reach" in this repository. The repository's culture is to say the true status out loud, every time, so here it is.

### The bridge

The RH gate is the §2 positivity: $`K_\Psi \succeq 0`$ globally for the completed kernel $`\iff`$ RH, and that positivity is **not established**.

The $`\pi`$-normality gate is a *different* object. Writing $`e(x):=e^{2\pi i x}`$ and letting $`U_n`$ be the authentic base-$`16`$ orbit of the program's $`\pi`$ source, base-$`16`$ normality of $`\pi`$ is equivalent to the signed Weyl-sum cancellation

```math
S_N(h) = \sum_{n\le N} e\big(h U_n\big) = o(N)\qquad\text{for every fixed nonzero integer }h .
```

This gate is **UNPROVEN**. What *is* proved is only an absolute **modulus** bound of the shape $`\lvert S_N(h)\rvert \le N - O(\log N)`$ — and this must not be mistaken for the gate: a modulus bound normalizes to $`1`$, not to $`0`$, so it gives **no cancellation and is not an $`o(N)`$ result**. Different object, different page: the full story is [The Pi Normality Program](The-Pi-Normality-Program.md).

Keep the two gates apart: proving $`S_N(h)=o(N)`$ would be a statement about $`\pi`$'s digits, **not** a proof of RH; proving $`K_\Psi\succeq 0`$ would be RH, **not** a statement about $`\pi`$. No construction in this repository yields Weil positivity, and no carrier equivalence here produces it either.

### The precise statement

*This section records the status of the SUCC route. The external status of RH is recorded in §8.*

- **RH:** OPEN. **RH PROVED: NO.** No SUCC construction in this repository yields Weil positivity or an RH proof; the "RH PROVED: NO" line appears throughout the [claim index](../../docs/CLAIM_INDEX.md). The original signed low-block Schur sign (the concrete finite shadow of the positivity question) remains OPEN across the recorded claim families.
- **$`\pi`$ base-$`16`$ normality and $`\pi`$ base-$`3`$ normality:** OPEN. The gate $`S_N(h)=o(N)`$ is UNPROVEN; the only proven bound is an absolute-modulus bound that does **not** give $`o(N)`$.
- **Identification of any positive covariance with the completed signed Weil form:** an independent MISSING theorem (UNVERIFIED); refuted *shortcuts* to it are logged as REFUTED in the claim index.

**Boundary.** A colimit or $`\omega`$-limit anywhere in the program is an *ideal* limit, not a completed infinite computation; finite numerical agreement is never a proof certificate; and no nontrivial zero positions of $`\zeta`$ are used as construction inputs. The honest one-line summary of the Riemann connection is: SUCC gives a genuine, classically-backed *reason* to care about Suzuki's kernel, and a disciplined set of walls against mistaking that reason for the missing proof. The missing proof is still missing.

---

## 8. External RH status (Main XXX, checked 2026-12-14)

### In plain terms

Someone outside this project has produced a computer-checked proof of the Riemann Hypothesis. The organizations that maintain the Lean proof assistant and its mathematics library have certified it. SUCC did not produce that proof, did not contribute to it and has not re-run it. Nothing on this page changes because of it: SUCC's own route to RH is still unproved, and the firewall above still applies to every SUCC construction.

### The record

This section follows the [Main XXX claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#external-rh-status) and the [RH handoff](../../docs/RH_HANDOFF.md). Main XXX checked the primary sources on 2026-12-14.

- On 2026-11-20 Levent Alpöge released a Lean formalization proving Mathlib's `RiemannHypothesis` and GRH for Dirichlet L-functions.
- The community repository [leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) states five theorems in `src/Statements.lean`. Its `RiemannZetaZerosOnLine` says that every zero $`s\neq1`$ of `riemannZeta` that is not a trivial zero $`-2(n+1)`$ has real part $`1/2`$.
- Its Comparator setup checks the statements against a separate challenge file, restricts axioms to `propext`, `Quot.sound` and `Classical.choice`, and requires acceptance by both the Lean kernel and nanoda. The check is public, and the repository's main-branch workflow run at e25557aaf9 completed successfully.
- The [joint statement of the Lean FRO and the Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) of 2026-11-21 reads: "We hereby certify that both the statement and the proof of the Riemann Hypothesis are correct".
- No refereed human-readable account had been published by 2026-12-14.

### How to read SUCC's labels

- **External status.** RH has a publicly checkable machine-verified proof. It is certified by the Lean FRO and the Mathlib Initiative, its Comparator check is public and its CI passes. It has not yet been refereed in human form.
- **SUCC status.** `RH_PROVED` stays **NO**. Every `RH_PROVED` field in the repository means "proved by this SUCC artifact". No SUCC result proves RH or contributes to the external proof. **Main XXX did not replay the Lean proof**, the Comparator check or the CI run.
- **Historical "RH OPEN" lines.** Older "RH OPEN" lines, including §7 of this page and the dated dossiers, describe the open status of the SUCC route at their time. They are not current external judgments, and they are not mass-relabeled. The SUCC-internal programs (source-faithful Weil band, passive-response criterion, Cayley hierarchy) remain unproved routes. Their RH-equivalent criteria are criteria, not progress.
- **Off-line-zero branches.** Results conditional on an off-line zero — the ND-02 energy reservoir in [NORMALIZATION_DEBT_HORIZON.md](../../research/2026-12-12/principia_quadraturae/NORMALIZATION_DEBT_HORIZON.md), HM-06/07 in [HAAR_COVARIANT_MATTER.md](../../research/2026-12-12/principia_quadraturae/HAAR_COVARIANT_MATTER.md) and the BR results in [BACKREACTION_BRIDGE.md](../../research/2026-12-12/principia_quadraturae/BACKREACTION_BRIDGE.md) — now have hypotheses that are externally reported false, if the formal proof stands. They are retained as conditional mathematics.
- **No inference from a positive auxiliary form.** A positive inverse Green operator, a positive auxiliary kernel or a positive projected norm is a different object from the signed completed Weil form. Completed Weil positivity is never inferred from one. UNITATIS UZ-1 records why: the compensating differential filter inverts to convolution with $`e^{-\lvert x\rvert/2}`$, so inverting it on arbitrary compact data creates exponential tails that may leave the test class ([`principia_unitatis_cucc` BBP_AND_WEIL.md](../../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md)). The external proof does not supply a SUCC-derived Weil positivity either; that stays OPEN.
- **Donor wording corrected.** The QUADRATURAE frontier index calls the external proof "verified". The operative reading is the external status above, with no SUCC replay. QUADRATURAE ND-04 is an RH-equivalent trace-class reformulation, and RF-07 is a prime-free, small-lag, one-sided band-contrast bound, not "genuine local Weil positivity" ([claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#corrections-of-status-and-wording)).

The firewall of §§1–6 is unchanged. In particular, the handoff protocol still requires the explicit line "RH PROVED: no" on every outbound SUCC handoff, and no nontrivial zero position is ever a construction input.

---

## Where to go next

- [The Genesis Intuition](The-Genesis-Intuition.md) — the "second derivative is relational" idea in full, before it meets number theory.
- [The Pi Normality Program](The-Pi-Normality-Program.md) — the other hard downstream application and its own open $`o(N)`$ gate.
- [Proof Access and Method](Proof-Access-and-Method.md) — the steelman–crucible–verdict discipline and status labels that keep every claim honest.
- [Navigating the Research](Navigating-the-Research.md) — how the claim ledger, handoffs, and dossiers fit together.
