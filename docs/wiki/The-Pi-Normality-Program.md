# The Pi-Normality Program

*Continue into Main XXIX · [Whiting out and π](Bookset-Vol-VII-Whiting-Out-and-Pi.md)*

*Status (Main XXX, 2026-12-14): π base-16 normality is **OPEN**. π base-3 normality is **OPEN**. TARGET PS is **OPEN**. RH PROVED: **NO** — no SUCC artifact proves RH, and the SUCC route to RH is a separate frontier (for the external status of RH see [The Riemann Connection](The-Riemann-Connection.md)). Main XXX adds the zero-seed results of §14 and no cancellation estimate on the selected source (XB-03 is a conditional, linear-in-$`n`$ anti-locking bound, not a cancellation estimate). This page explains the program and exactly where it stands; it is not a proof, and nothing on it should be read as claiming π is normal, probably normal, or nearly normal in any base.*

This is the centerpiece of the Observational SUCC research program: the working moonshot that everything else is, in one way or another, instrumentation for. The question is old and famous, and it is still unanswered. What is new here is not an answer — it is a very sharp, very honest map of *what the answer would have to look like*, built by treating the digits of π as something a finite observer reads off a single concrete source, step by step.

Before we start, a word on how to read this page. Every mathematical claim below carries an explicit **status label**, because the whole culture of this repository is *never overclaim*:

- **CLASSICAL** — an established result from the mathematical literature.
- **PROVED (LOCAL)** — proved on paper inside this project, in its stated domain, with its stated hypotheses.
- **TESTED MODEL** — checked only on finite data; **a finite check is never a proof** of anything asymptotic or universal.
- **CONDITIONAL** — a valid implication whose hypothesis is itself still open.
- **OPEN** — the missing theorem. Not proved, not "almost" proved.
- **REFUTED** — killed by an explicit counterexample.

If you take one thing away: the central cancellation estimate in this program is **OPEN**, and every genuine advance so far either reduces to it, bounds it from the wrong side, restates it as an equivalence, or closes off a tempting shortcut. That is real progress. It is not a proof.

---

## 1. The plain question: are the hex digits of π fair?

**In plain terms.** Write π in hexadecimal (base 16), so its "digits" are the sixteen symbols `0`–`9`, `a`–`f`:

```math
\pi = 3.243\text{f}6\text{a}8885\text{a}308\text{d}3\ldots_{16}
```

Now ask the gambler's question: in the long run, does each of the sixteen digits show up equally often — each about $`1/16`$ of the time? And does each *pair* of digits show up about $`1/256`$ of the time, each *triple* about $`1/16^3`$, and so on for every finite block? A number whose digits pass **all** of these fairness tests, in a given base, is called **normal** to that base. Informally, a normal number's digits look like fair coin-flips with no detectable pattern, forever.

Here is the strange state of the art. Almost every real number is normal — "normal" is the rule, not the exception, in the precise sense that the non-normal numbers form a set of measure zero (CLASSICAL, Borel 1909). And yet, for the specific famous constants we actually care about — π, $`e`$, $`\sqrt 2`$, $`\log 2`$ — **nobody has ever proved normality in any base**. We believe π is normal because its computed digits look fair out to trillions of places, but *looking fair for a trillion digits is not a proof*, and no one has closed the gap.

**The bridge.** "Fairness of every block of digits" sounds like infinitely many separate conditions. The first move of the whole program is to replace that infinite checklist with a single, cleaner object. The hexadecimal digits of π are read off by repeatedly multiplying by 16 and looking at the part before the point; equivalently, the relevant object is the sequence of *fractional parts*

```math
x_t = \lbrace  16^{ t-1} \pi \rbrace , \qquad t = 1, 2, 3, \ldots
```

where $`\lbrace y\rbrace `$ means "$`y`$ minus its integer part." Each $`x_t`$ lives on the circle $`[0,1)`$, and the hexadecimal digit at position $`t`$ is just which of the sixteen equal arcs $`x_t`$ lands in. "The digits are fair" becomes "**these points spread out evenly around the circle**."

**The precise statement.** Base-$`b`$ normality of a real number $`\alpha`$ is **equivalent** to the sequence $`(b^{ t}\alpha)`$ being *equidistributed modulo 1* — its fractional parts fill $`[0,1)`$ with uniform density (CLASSICAL). For π in base 16, the relevant orbit is $`x_t=\lbrace 16^{t-1}\pi\rbrace `$ (see [`docs/PI_FRONTIER_CONTRACT.md`](../../docs/PI_FRONTIER_CONTRACT.md), "Common objects"). This replaces the infinite digit-block checklist with one geometric statement about one orbit on the circle. **Status of the conclusion we want (π normal base 16): OPEN.**

---

## 2. Weyl's test: fairness as a wave that cancels

**In plain terms.** How do you *measure* whether points are spread evenly around a circle, as opposed to clumping somewhere? You listen to them with pure tones. Wrap a wave of frequency $`h`$ around the circle and add up its value at every point of your orbit. If the points are evenly spread, the wave is positive as often as it is negative, and the contributions **cancel**: the running total stays small compared to the number of points. If the points clump, some tone will fail to cancel and the total will grow. Checking *every* whole-number frequency $`h`$ is exactly checking fairness at every scale.

**The bridge.** The "pure tone of frequency $`h`$" is the complex exponential

```math
e(x) := e^{2\pi i x},
```

a unit arrow that spins once around as $`x`$ goes from $`0`$ to $`1`$. Summing it over the orbit gives the **Weyl sum**

```math
\sum_{t=1}^{N} e(h x_t).
```

Each symbol is a piece of the picture: $`x_t`$ is where the $`t`$-th point sits on the circle, $`h`$ is which tone we are testing with, $`e(h x_t)`$ is that tone's arrow at that point, and the sum is "all the arrows laid tip-to-tail." Even spread means the arrows point every which way and the walk stays near where it started. The trivial bound is that $`N`$ unit arrows can reach no farther than $`N`$.

**The precise statement.** **Weyl's criterion (CLASSICAL):** a sequence $`(x_t)`$ is equidistributed mod 1 **iff** for every fixed nonzero integer $`h`$,

```math
\frac{1}{N}\sum_{t=1}^{N} e(h x_t) \longrightarrow 0 \quad\text{as } N\to\infty,
```

equivalently $`\sum_{t\le N} e(h x_t) = o(N)`$ (grows strictly slower than $`N`$). So π base-16 normality is equivalent to: **this Weyl sum is $`o(N)`$ for every fixed $`h\neq 0`$.** This is a faithful restatement, not a step toward a proof — it tells us precisely what quantity must be shown to cancel. **The cancellation itself: OPEN.**

---

## 3. The source: the BBP spigot and the four-pole recurrence

**In plain terms.** Most ways of computing π give you all the digits at once, tangled together. In 1995 Bailey, Borwein and Plouffe found a startling formula — a *spigot* — that lets you compute a hexadecimal digit of π deep in the expansion *without* computing the earlier ones. That formula is the "authentic source" of this whole program. The philosophy of SUCC is that a finite observer does not get the digits from heaven; it gets them from a concrete, lawful process it can actually run. The BBP spigot is exactly such a process, and the program insists on using *that* process, with its exact arithmetic, signs, and starting point intact, rather than some statistically convenient stand-in.

**The bridge.** The classical BBP series is

```math
\pi = \sum_{k=0}^{\infty}\frac{1}{16^{k}}\left(\frac{4}{8k+1}-\frac{2}{8k+4}-\frac{1}{8k+5}-\frac{1}{8k+6}\right) \quad\text{(CLASSICAL).}
```

The four fractions inside are the **four poles**; the $`1/16^k`$ is the engine that turns each step into one more hexadecimal place. In the repository the same object is written as a step-by-step recurrence. Define the single-step forcing term

```math
r(n)=\frac{4}{8n-7}-\frac{2}{8n-4}-\frac{1}{8n-3}-\frac{1}{8n-2}=\frac{120n^2-89n+16}{(2n-1)(4n-1)(8n-7)(8n-3)},
```

and unwrap π one digit at a time by

```math
U_0 = 0, \qquad U_{n+1} = 16 U_n + r(n+1).
```

Read this as a clock: at each tick we shift left by one hex place (multiply by 16) and add the next pole contribution $`r`$. The four poles are the gears; the $`\times 16`$ is the escapement. The numbers $`2, 3, 5`$ are special to this source (its "bad primes"): the resultant and discriminant of the pole data factor as powers of exactly $`2,3,5`$, so $`7`$ is the first "clean" prime, and the natural scaling unit is $`\lambda = 1+i`$ with $`\lambda^8 = 16`$ — which is *why* base 16 is the natural base for this spigot (PROVED (LOCAL); see [`docs/math_memory/RELATION_GRAPH.json`](../../docs/math_memory/RELATION_GRAPH.json), node "Exact bad-reduction prime set {2,3,5} and lambda^8=16").

**The precise statement.** The standard BBP sum equals π (CLASSICAL identity; machine-formalized in the project's Lean `BBPIntegral.lean`/`PiSource.lean` as claim DUCK-17 in [`docs/CLAIM_SUPPLEMENT_DUCK_PRINCIPLE.md`](../../docs/CLAIM_SUPPLEMENT_DUCK_PRINCIPLE.md)). The source law — the exact $`r(n)`$, the time indexing, the initial state $`U_0=0`$, the exact integer lift and the sign information — is declared **fixed and not to be altered**; see [`docs/PI_GEARBOX_ATLAS.md`](../../docs/PI_GEARBOX_ATLAS.md) §0. These are "the shafts the gears turn on." Carriers that re-present $`U_n`$ differently (a natural-number state machine, an odd-conductor integer state) are proven to compute the *same* $`U_n`$, so they are two charts of **one** source, not two sources (EXACT; [`observational_succ/bbp_natural_carrier.py`](../../observational_succ/bbp_natural_carrier.py), [`observational_succ/integer_bbp_carrier.py`](../../observational_succ/integer_bbp_carrier.py)).

---

## 4. The real orbit $`U_n`$ and why its fractional parts carry the digits

**In plain terms.** There is a subtlety that is easy to get wrong, and getting it wrong trivializes the problem. The recurrence $`U_{n+1}=16U_n+r(n+1)`$ can be read two ways. If you only kept *whole-number carries* — integers — the associated tone-sum would be a sum of $`1`$'s and would just equal $`N`$: no information, nothing to prove. The real content is that $`U_n`$ is a **real number carrying a fractional tail**, an ever-refined rational that approximates a true shift of π, and it is the *fractional part* of $`U_n`$ that encodes the digit. The orbit is a genuine walk on the circle, not a bookkeeping identity.

**The bridge.** The exact relationship is

```math
U_n + T_n = 16^{ n-1}\pi \quad (n\ge 1), \qquad T_n = \sum_{j\ge 1} 16^{-j}  r(n+j),
```

where $`T_n`$ is the **future tail** — the part of the spigot not yet unwrapped at time $`n`$. So $`U_n`$ is $`16^{n-1}\pi`$ minus a small, controllable remainder; its fractional part $`\lbrace U_n\rbrace `$ sits right next to the true orbit point $`x_n=\lbrace 16^{n-1}\pi\rbrace `$. The tail is genuinely small: the entire selected tail satisfies $`\sum_{n\ge 1} T_n \le \tfrac{17}{648}`$ (PROVED (LOCAL)). In words: at every step, where $`U_n`$ lands on the circle is where π's hex digit is, up to a provably tiny, summable correction.

**The precise statement.** $`U_n = 16^{n-1}\pi - T_n`$ with $`T_n`$ the source-defined positive future Green correction (MM-T-017 in [`docs/math_memory/TOPIC_ATLAS.md`](../../docs/math_memory/TOPIC_ATLAS.md); the $`\ell^1`$ tail bound and the $`U_n+T_n=16^{n-1}\pi`$ identity are in [`docs/PI_FRONTIER_CONTRACT.md`](../../docs/PI_FRONTIER_CONTRACT.md), "Exact preliminary reduction"). Crucially, **$`U_n`$ is the real four-pole orbit mod 1, not an integer carry recursion** — for the integer version the Weyl sum is trivially $`N`$ and says nothing (firewall note, [`docs/math_memory/INDEX.md`](../../docs/math_memory/INDEX.md)). This distinction is load-bearing and must never be blurred.

---

## 5. The reduction (PROVED): normality becomes one cancellation

**In plain terms.** Now we connect the two threads. The orbit we care about is the true one, $`\lbrace 16^{n-1}\pi\rbrace `$. The orbit we can actually *run and reason about arithmetically* is the spigot's, $`\lbrace U_n\rbrace `$. Because the gap between them (the tail $`T_n`$) is provably tiny and summable, listening to one orbit with any fixed tone gives essentially the same reading as listening to the other — the small difference cannot accumulate to anything of size $`N`$. So we are allowed to swap the real target for the exact rational orbit. This swap is a genuine theorem, hand-re-derived, and it is one of the solid floorboards of the program.

**The bridge.** Compare the two Weyl sums at frequency $`h`$. The reduction bounds their difference by a constant that does *not* grow with $`N`$:

```math
\left| \sum_{n\le N} e \left(h 16^{ n-1}\pi\right) - \sum_{n\le N} e(h U_n) \right| \lt  \frac{119}{648} |h|, \qquad N\ge 1,\ h\neq 0.
```

The right side is a fixed number (it depends on $`h`$ but not on $`N`$). So dividing by $`N`$ and letting $`N\to\infty`$, the two normalized sums have the *same* limiting behavior. Define the spigot's own Weyl sum

```math
\widehat S_N(h) = \sum_{n\le N} e(h U_n).
```

**The precise statement.** **Reduction (PROVED (LOCAL); claim SGO-09 / PR #293).** For all $`N\ge 1`$ and $`h\neq 0`$ the displayed $`O_h(1)`$ bound holds, hence

```math
\ \pi \text{ is base-16 normal} \iff \widehat S_N(h) = \sum_{n\le N} e(h U_n) = o(N)\ \text{ for every fixed nonzero integer } h.\
```

This is an elementary, $`O_h(1)`$ Weyl-level transport; **it supplies the equivalence, not any cancellation** ([`docs/PI_SELECTED_CATEGORICAL_FRONTIER.md`](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) §0; MM-T-030 in the Topic Atlas). The boundary is explicit: the Gamma / signed-moment machinery around PR #293 is **not** load-bearing for this bridge, and summable amplitudes cannot by themselves create $`N`$-scale cancellation (SGO-12 is itself a no-go). This theorem tells us *what* to prove. It does not prove it.

---

## 6. The gate: $`\widehat S_N(h)=o(N)`$ — the whole game

**In plain terms.** Everything now funnels into a single sentence. For each fixed tone $`h`$, the tip-to-tail arrow-walk of the spigot orbit must end up *much shorter* than the number of steps — not just a little short, but vanishingly short as a fraction of the walk. If that happens for every tone, π's hexadecimal digits are fair. This one statement is the gate. It is not a metaphor for the problem; by the reduction it *is* the problem, exactly.

**The bridge.** The gate is

```math
\frac{1}{N} \widehat S_N(h) = \frac{1}{N}\sum_{n\le N} e(h U_n) \longrightarrow 0 \qquad\text{for each fixed } h\neq 0.
```

The trivial fact is $`|\widehat S_N(h)|\le N`$ (the arrows can at most all point the same way). The gate demands a *power of cancellation* below that ceiling — not $`|\widehat S_N(h)|\le N-(\text{something small})`$, but $`|\widehat S_N(h)|/N\to 0`$.

**The precise statement.** For every fixed nonzero integer $`h`$, $`\widehat S_N(h)=o(N)`$. **Status: OPEN.** It is an *unproven required cancellation, not an existing bound* ([`docs/math_memory/INDEX.md`](../../docs/math_memory/INDEX.md) firewall; [`docs/PI_GEARBOX_ATLAS.md`](../../docs/PI_GEARBOX_ATLAS.md) §3). No object in this repository — 2-adic Haar measures, moving-CRT energies, golden-ratio "Oily" packet covariances, log-germ coefficients, rank-$`r`$ bulk, certified digit handles, solenoid equivalences — **is** that estimate; several are proven to *not* be it. The gate has several equivalent arithmetic shapes (Routes A–D in the Frontier Contract), and discharging any one of them, unconditionally and source-faithfully, would close normality. None has been discharged.

---

## 7. The best proven moat: carry packing and the logarithmic modulus loss

**In plain terms.** We cannot yet prove the arrows cancel down to nothing. But we *can* prove they cannot all line up perfectly: there is a provable, source-forced reason the walk must fall at least slightly short of the maximum. Two results form this "moat." First, the places where the spigot produces a fresh carry are *sparse* — they cannot pack densely along the timeline. Second, each such event forces a small, unavoidable loss, and these losses accumulate slowly (like a logarithm). The honest catch is in the arithmetic: a loss that grows like $`\log N`$ is *nothing* next to a walk of length $`N`$. Shaving a logarithm off the ceiling does not make the fraction go to zero. The moat keeps the trivial bound from being sharp; it does not get us across.

**The bridge.** Carry packing: the number $`K_N`$ of conductor-birth carries up to time $`N`$ satisfies

```math
K_N = O \left(\frac{N}{\log N}\right) \quad\text{(PROVED (LOCAL); MM-T-031/032).}
```

The absolute modulus loss (a series of sharpenings of the *same* result) currently reads, for one universal but **uncomputed** onset constant $`J`$,

```math
|\widehat S_N(h)|  \le  N - \frac{1}{14} \max \Big(0,\ \lfloor\log_8 N\rfloor - \max\big(J,\ 1+\lceil\log_{64}|h|\rceil\big)\Big).
```

Read the right side: it is $`N`$ minus a term of size $`\log N`$. Divide by $`N`$: the subtracted term divided by $`N`$ goes to $`0`$, so the **normalized bound tends to $`1`$, not to $`0`$.** The constant $`1/14`$ is the best proven as of this writing; it was sharpened in stages $`1/1250 \to 1/29 \to 1/14`$, the $`1/29`$ step via an exact "adjacent-coefficient norm" $`546 = 16^2 + 17^2 + 1`$ (see [`docs/PI_SELECTED_CATEGORICAL_FRONTIER.md`](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) §1–2 and the "Global Signed" update in [`docs/PI_FRONTIER_CONTRACT.md`](../../docs/PI_FRONTIER_CONTRACT.md)). Each sharpening improves the constant only; none changes the logarithmic order, and none is $`o(N)`$.

**The precise statement.** The displayed inequality is a **modulus upper bound** (PROVED (LOCAL), given the published $`\mu(\pi)\lt 15/2`$; the branch states so explicitly, PSF-14). **It is emphatically not $`\widehat S_N(h)=o(N)`$ and does not close the gate**: normalized, it tends to $`1`$. Saying otherwise would be exactly the overclaim the whole program forbids. Note also that the onset constant $`J`$ (the $`J_0/J_1/J_2`$ of successive versions) is proved to *exist* but has **not** been numerically extracted (`threshold_numerically_certified=False` in [`observational_succ/bbp_diophantine_coherence.py`](../../observational_succ/bbp_diophantine_coherence.py)), so no explicit finite-$`N`$ rate follows from it.

---

## 8. Why a fact about how well π is approximated by fractions sneaks in

**In plain terms.** To prove even the modest logarithmic moat, the argument needs to rule out a nightmare: that over some long stretch the spigot's phases line up *too* perfectly. If they did, you could read off an impossibly good rational approximation to π — better than π is known to allow. So the moat borrows one external fact about π: that π is not *too* close to simple fractions. This is a real, published theorem about π's "irrationality measure." It is used only as a lever, and only at a strength far below what is actually known.

**The bridge.** The needed input is a Diophantine inequality: there is a rational constant $`C\in(0,1]`$ with

```math
\left|\pi - \frac{p}{q}\right| \ge C q^{-15/2}\qquad\text{for all fractions } p/q.
```

Only the *exponent* $`15/2`$ is used. The published irrationality measure of π gives much more room: $`\mu(\pi) \le 7.103205334137`$ (Zeilberger–Zudilin, [arXiv:1912.06345v2](https://arxiv.org/abs/1912.06345v2)), and since $`7.103\ldots \lt  15/2 = 7.5`$, the exponent we need is comfortably available. The "width-8 blocks" in the proof are essential — a width-4 version fails to clear the $`15/2`$ margin.

**The precise statement.** $`\mu(\pi)\lt 15/2`$ and the existence of such a $`C\gt 0`$ are CLASSICAL (claim PSF-01, [`docs/CLAIM_SUPPLEMENT_PI_SELECTED_PHASE.md`](../../docs/CLAIM_SUPPLEMENT_PI_SELECTED_PHASE.md)). No numerical $`C`$ is extracted, and this is used only inside the modulus moat (§7). A tighter bound attributed to a 2026 preprint in a prep handoff is **not** independently verified here, is **not** needed, and must not silently replace the published input. Two boundaries are worth stating because they are easy to over-read: the Diophantine fact is necessary for the moat, but **it is not sufficient for the gate** — see Control C in §11 — and it is not formalized in Lean (§12).

---

## 9. The CRT Plancherel energy gate (open sufficient test)

**In plain terms.** There is a second, equivalent-or-stronger way to phrase what must be shown, and it is worth knowing because it reframes "arrows cancel" as "a certain energy drains away." Build a growing bank of observers that watch the orbit through many coprime arithmetic windows at once (powers of 16 and powers of 3). There is an *exact* accounting identity — a conservation law — that ties the total Fourier energy across all these windows to the very Weyl sums we care about. If that energy decays fast enough along an allowed schedule of window sizes, the gate closes. The order of choices matters. A fixed modulus and a prescribed growing sequence can have different answers.

**The bridge.** Collect phases into an observer matrix and form the time-averaged Gram matrix $`A_N`$. The exact spectral identity is

```math
\mathrm{tr}(A_N^2) - H = 2\sum_{j=1}^{H-1}(H-j)\left|\frac{\widehat S_N(j)}{N}\right|^2,
```

which makes Fourier cancellation an *internal-matrix* question: the left side is a measurable "purity excess," the right side is built from exactly the sums in the gate. In the CRT (Chinese Remainder Theorem) form, one asks for decay of a cross-window energy $`E_{N,M}(h)`$ along admissible moduli $`M = 16^{k}3^{L}`$.

**Which schedule?** Fix a modulus. CRT energy decay at every fixed nonzero frequency is equivalent to base-16 normality. Existence of a single sufficiently slowly growing schedule $`M_N=3\cdot16^{j(N)}=o(N)`$ working for all of them is also equivalent. **Prescribing** a divergent schedule in advance asks for extra uniformity. A normal tape can fail that test. See [E2–E5](../../research/2026-10-27/PI_CRT_ENERGY_REFINEMENT_OBSTRUCTION.md). The selected decay for π remains open.

---

## 10. The existential energy criterion

**In plain terms.** Given all of the above, what is the *least* you could prove that would still crack the whole thing open? The program has distilled it to a single, concrete demand. You do not have to handle all window sizes, or all the machinery at once. You need to show that for *one* well-chosen, slowly growing window schedule, the cross-window energy drops to zero for every fixed tone. That one statement, by the equivalences above, delivers π's base-16 normality.

**The bridge.** Find admissible moduli $`M_N = 16^{k}3^{L} = o(N)`$ such that

```math
E_{N, M_N}(h) \longrightarrow 0 \qquad\text{for every fixed } h\neq 0,
```

which is equivalent (via §5 and §9) to the selected real Weyl statement $`\widehat S_N(h)=o(N)`$.

**The precise statement.** Prove $`E_{N,M_N}(h)\to 0`$ for **one** admissible $`M_N=16^{k}3^{L}=o(N)`$ and every fixed $`h\neq 0`$. This sufficient route remains **open**. The current fixed-width equivalence is [TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md).

---

## 11. Honest limitations found under adversarial review (preserved)

This program is developed by a steelman–crucible–verdict discipline: every proposed route is attacked, and the surviving boundaries are recorded *in the dossier* so no later reader mistakes a near-miss for a result. Six of the limitations recorded in [`docs/PI_SELECTED_CATEGORICAL_FRONTIER.md`](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) §3 are preserved below (that section records two further audit-specific refutations of proposed shortcuts as well); they are *why* we can say the moonshot is open with a straight face.

1. **The sparse-carry transport budget is asymptotic-only and numerically vacuous.** The headline "removes all conductor-birth carries" is a true statement about $`N\to\infty`$ with **no usable finite-$`N`$ content**. In the actual receipt the per-mode error upper bound is $`6.13,\ 3.88,\ 1.25`$ at $`N = 2^{16}, 2^{64}, 2^{256}`$ — each above the $`\le 1`$ a single normalized mode would need — and the decay rate is a glacial $`t^{-1/4}`$, so the gate **cannot be numerically corroborated at any accessible $`N`$**. A finite table here would prove nothing even if it looked good.

2. **The Walsh-energy "obstruction" is generic.** The oft-cited energy lower bound is a Parseval fact about *any* $`N`$-point multiset in $`\mathbb{Z}/M`$ — it uses **no π data at all**. It rules out one naive strategy; it is **not** evidence against the gate, and it supplies no smallness criterion. An analogy that treated it as "π resists cancellation" would be false.

3. **The coordinatewise method has a structural ceiling.** The finite single-step inverse lemma forces its parameter $`a\lt 1/34`$, hence an *absolute* per-block loss below $`2/289`$, independent of block length. **No amount of such additive block bounds can reach $`o(N)`$.** Escape requires a genuinely signed or cumulative estimate across consecutive $`\times 16`$ steps.

4. **Diophantine input alone cannot suffice (Control C).** The number $`\xi=\sum_k 16^{-2^k}`$ has irrationality exponent $`2`$ (very poorly approximable by fractions) yet its Fourier sums are $`N + O_h(\log N)`$ — i.e. it is **not** normal. So "π is hard to approximate by fractions" cannot by itself force cancellation; any proof must use the actual source, the zero anchor $`U_0=0`$, not merely an irrationality bound.

5. **A fixed positive-proportion relative block loss is insufficient (SK2-A1, PROVED).** Even if every block of a positive-density family satisfied $`|S_B(h)|\le(1-c)|B|`$ for a fixed $`c\in(0,1)`$, the triangle inequality yields only $`|\widehat S_N(h)|\le(1-c')N`$ — still linear, still not $`o(N)`$. For a uniform per-mode bound $`|A_N(h)|\le 1-c_N`$, sufficiency needs the stronger rate $`H_N(1-c_N)^2\to 0`$; merely $`c_N\to 1`$ is not enough.

6. **The occupancy baseline is not the gate (SK2-TRAP, PROVED).** A tempting "how evenly are the bins filled" ratio of the form $`(H-1)/N`$ is **phase-blind**: it is identical for the authentic π orbit and for the non-normal $`\xi=\sum 16^{-2^k}`$. It is not the Weyl statistic, which is the *evaluated complex* quantity that actually separates π from counterfeits. A rational "$`R^2`$" read off a coefficient is the collision baseline, never the gate. See [`observational_succ/signed_pushforward.py`](../../observational_succ/signed_pushforward.py).

A general lesson threads through all six: **finite numerical agreement is never a proof certificate**, and a positive/collision quantity that any fair-looking sequence would also satisfy is not evidence about π specifically. The program's counterfeits — rational, non-normal sources that match any prescribed finite band, all positive moment signs, even the whole conductor tower — exist precisely to enforce this. A route that a counterfeit also passes has not used π.

---

## 12. What the category theory does — and does not — do

**In plain terms.** A lot of the surrounding machinery is categorical: observers as maps out of one source, commuting squares, pushforwards under coarsening. It is genuinely useful, but its *job* is specific and limited. Category theory here **predicts where an obligation or an obstruction must live** — it tells you which square has to commute, which sign cannot be ignored, which "free lunch" is actually a hidden debt. It does **not** certify the analytic estimate. A tidy diagram is not a cancellation theorem.

**The precise statement.** The one genuinely new classical product of the categorical round is a *firewall*: signed-amplitude base change under a coarsening $`f`$ (sending a kernel $`K`$ to $`P_f K P_f^{*}`$) is lawful **iff the square is cartesian** (a Mackey condition), and realization-faithfulness is **necessary but not sufficient** — a "redundant-realizer" square passes the ghost firewall yet breaks signed transport, with an explicit defect $`-e(1/3)`$ (PROVED (LOCAL), the `is_cartesian` firewall, MM-T-040; [`observational_succ/signed_pushforward.py`](../../observational_succ/signed_pushforward.py), [`docs/CATEGORICAL_OBSERVER_ATLAS.md`](../../docs/CATEGORICAL_OBSERVER_ATLAS.md)). Explicitly: a "category score," a matching numerical invariant, a $`\zeta(2)`$ or KZ-associator appearance, or a *positive* Gram matrix is **not** the theorem and does not authenticate a BBP functor. Positivity is cheap; fake arithmetic sources reproduce it. The missing saving must be a *source-derived* within-cell coherent-energy bound, which category theory does not supply. See [`docs/PI_SELECTED_CATEGORICAL_FRONTIER.md`](../../docs/PI_SELECTED_CATEGORICAL_FRONTIER.md) §4.

---

## 13. Status summary — what to carry away

- **π base-16 normality: OPEN.** π base-3 normality: OPEN. Never "normal," "probably normal," or "nearly normal."
- **The gate** $`\widehat S_N(h)=\sum_{n\le N}e(hU_n)=o(N)`$ for every fixed $`h\neq 0`$ **is UNPROVEN.** It is the whole game, and it is not proved, likely, or nearly proved.
- **PROVED and solid:** the reduction (§5), the carry-packing and logarithmic *modulus* moat (§7), the Diophantine input (§8), the exact trace/Plancherel identity (§9), the `is_cartesian` firewall (§12). These are real results in their stated domains.
- **The moat is a modulus bound** ($`N-O(\log N)`$, normalizing to $`1`$) — **not** a cancellation / $`o(N)`$ result.
- **Lean authority is narrow.** [`formal/SelectedPhase.lean`](../../formal/SelectedPhase.lean) kernel-checks only a handful of finite scalar declarations; the complex inverse argument, the Diophantine theorem, and normality itself are **not** in Lean. A finite certificate is a finite certificate.
- **RH PROVED: NO.** The SUCC route to RH is OPEN and is a separate frontier; the external status of RH is recorded on [The Riemann Connection](The-Riemann-Connection.md) (Route F is explicitly fenced off from π). No construction in this repository yields Weil positivity or an RH proof, and positive physical/semantic/Gram covariance does not equal completed-Weil positivity.
- **No nontrivial zero of ζ is used as a construction input anywhere in this program.**
- **Main XXX (§14):** forcing-level arguments are seed-blind, fixed rational mutations are harmless, a source-specific anti-locking bound holds conditionally, and the remaining wall is a density statement such as (CH). None of these is a cancellation estimate.

The gears are built and they mesh. The one force that must cross the real-circle boundary is a single sublinear estimate on the selected signed sum. Until it is proved — unconditionally and faithfully to the actual source — π's normality is not proved. It is not proved here, and this page does not claim it is.

---

## 14. Main XXX: the zero-seed discriminator (2026-12-14)

**In plain terms.** Main XXX asked a sharp question: which arguments can tell the real π source, started at exactly zero, apart from impostors that obey the same recurrence from a different starting value? The answer is mostly negative and therefore useful. Any argument that uses only the recurrence and its forcing works equally well for every starting value, so it cannot prove anything special about π. Adding a fixed fraction to the start changes nothing that matters. One genuinely π-specific fact does exist: π's digits cannot repeat a short pattern for too long, by a published bound on how well π can be approximated by fractions. But that fact controls lock lengths only up to a linear rate, and normality needs much finer control. What is still missing is a statement about how *often* the digits change, a density statement.

**The localized obstruction.** After Main XXX the open problem sits in one place: **the authentic prime-complement CUCC diagonal must cancel on the actual zero-seeded chronology.** In `principia_gandalf` GA-19–21 the transverse directions are settled, conditional on the imported Bourgain–Chang theorem. What remains is the common resonant diagonal of GA-17 and GA-22, the convergence $`\lVert t_{B,q}-u_q\rVert_1\to0`$ for each fixed $`q`$ on the literal source. This target is equivalent to selected equidistribution, so it is a restatement, not progress. Three same-forcing wrong-origin controls keep the prime rails and still lock this diagonal (GA-24, HB-06, TD-07). Any proof must therefore use the zero origin itself. Status: **OPEN** ([π frontier, Main XXX](../../docs/PI_NORMALITY_FRONTIER.md)).

**The REDITUS XB results.** Notation as in §3: $`\alpha=\pi/16`$, $`U_0=0`$, $`U_n=16U_{n-1}+r(n)`$. Each result was checked by one proof auditor and one refuter, both same-model agents ([XB manuscript](../../research/2026-12-14/principia_reditus/bbp/MANUSCRIPT.md), [packet README](../../research/2026-12-14/principia_reditus/README.md)).

- **XB-01, seed-blindness — BOUNDARY (PROVED).** A statement that survives $`U_n\mapsto U_n+16^nc`$ holds at every seed. This covers the recurrence, the completion identity, tail bounds, and digit or carry extraction from the completed orbit. The same-forcing seeds realize every real orbit. Finitely many digits, finite words or registers to finite precision cannot certify normality, because non-normal seeds are comeager in the consistency interval. The exact datum $`U_0=0`$ is not finite observational data in this sense: it pins the seed.
- **XB-02, rational mutations — PROVED / PROVED-FINITE.** A fixed rational mutation acts on the Green energy as exact transport. The arithmetic-progression energy $`E_P`$ is exactly invariant. A base-16 masking family ($`P=2`$, $`c=1/17`$) shows that no linear transfer exists. So the tent law cancels for $`\alpha+c`$ at every fixed $`q`$ iff it cancels for $`\alpha`$: fixed rational mutations are harmless.
- **XB-03, source-specific anti-locking — CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020.** Every $`P`$-periodic stretch of hexadecimal digits of $`\pi/16`$ that starts after position $`n\ge1`$ has length $`k_n^{(P)}<41n+42P-41`$. Asymptotically $`\kappa_P(\alpha)\le\mu(\pi)-1\le6.103205334137`$, using $`\mu(\pi)\le7.103205334137`$ (the same published input as §8). The audit's reading is accepted: XB-03 is Mahler's theorem restricted to denominators $`16^{n-1}(16^P-1)`$, and it uses the BBP chronology only through $`16\alpha=\pi`$. The bound fails for the coherent seed $`-\alpha`$ and for the GA-24-type and HB-06 locks. The unrefereed claim $`\mu(\pi)=2`$ is not used.
- **XB-04, Diophantine ceiling — PROVED (imports named).** Normality implies lock depth $`o(n)`$, and $`o(n)`$ is sharp. A bound $`O(\log n)`$ is neither necessary nor sufficient. No bound on $`\mu`$ can give $`\kappa_1(\alpha)<1`$: Shallit's number has $`\mu=2`$ and $`\kappa_1=1`$ (compare Control C in §11).
- **XB-05, the density wall — BOUNDARY (PROVED given the named imports).** For every $`N`$ there is a fixed same-forcing control whose resonant line collapses. It matches the forcing, the first $`N`$ digits of $`\alpha`$, Mahler's inequality, $`\mu=2`$, transcendence and XB-03 all at once. Uniformly bounded lock depth excludes collapse, and so does (CH), with the margin
  $`t_{B,q}(0)\le1-\min(1,q/256)\cdot(\text{digit-change density on the shell})`$.
  Every lock bound $`g(n)\to\infty`$, however slow, is compatible with collapse. The minimal missing input is a **density** statement such as (CH), which is OPEN (see [The Frontier Ladder R0 R1 and TARGET PS](The-Frontier-Ladder-R0-R1-and-TARGET-PS.md)). XB-05 does not cover arguments that use the exact datum $`U_0=0`$ beyond the listed consequences.

Any proposed source-specific diagonal inequality must be *false* for the XB-05 controls, scripted in [xb_probe.py](../../research/2026-12-14/principia_reditus/bbp/xb_probe.py). Its proof must use a property of π that these controls lack.

**UNITATIS UK-1–3, as corrected.** The packet labels these DISCLOSED ([BBP_AND_WEIL.md](../../research/2026-12-14/principia_unitatis_cucc/BBP_AND_WEIL.md)). Main XXX reads them through the [claim audit](../../docs/integration/main_xxx/CLAIM_AUDIT.md#principia-unitatis-926) and the [REDITUS reconciliation](../../research/2026-12-14/principia_reditus/RECONCILIATION.md). UK-1, an adaptive polynomial obstruction, is conditional on the imported Bourgain–Chang theorem and holds for every seed, including $`-\alpha`$, so it is **not source-specific**. UK-2 gives an exact lower bound on the loss from complete lock, but the bound tends to zero, so it gives no uniform escape from lock. UK-3's rational seeds are shell-dependent near-coherent locks that violate the XB-03 bound for $`B\ge22`$; they are not fixed rational mutations. UK-2/UK-3 and XB-05 agree on the next test: use the exact zero anchor to bound a *density* of departures from a locked phase.

**Donor criteria (#916–#920).** TRANSDUCTIONIS TD-04 makes normality equivalent to $`J(\bar\mu_B-m)\to0`$ over all integer shells, a resource-calibrated criterion. HOLOGRAPHIAE HB-06 gives a sufficient coherent-energy target. BIFURCATIONIS BF-05 gives an inverse polyphase transport criterion. All are criteria or sufficient targets; none is progress on the gate. **Receipt erratum:** the stored TRANSDUCTIONIS value `certified_upper.E16` at $`B=16384`$ is too small by a factor of 100 and is a false certificate as stored. The rerun gives $`194958860407480499/4697620480000000000\approx0.0415016`$ ([rerun](../../docs/integration/main_xxx/errata/transductionis_channel_probe_rerun.json)). TD-04 is unaffected.

| Statement after Main XXX | Status |
|---|---|
| π base-16 normality; TARGET PS; R1; R0; (CH) | **OPEN** |
| Cancellation of the prime-complement CUCC diagonal on the zero-seeded chronology | **OPEN**; equivalent to selected equidistribution |
| XB-01, XB-05 | BOUNDARY (proved limits of method) |
| XB-02 | PROVED / PROVED-FINITE |
| XB-03 | CONDITIONAL on Mahler 1953 and Zeilberger–Zudilin 2020; linear in $`n`$ |
| UK-1 | DISCLOSED; conditional on Bourgain–Chang; not source-specific |
| TD-04, HB-06, BF-05 | Criteria or sufficient targets, not progress |

---

## Where to go next

- [The Finite Observer](The-Finite-Observer.md)
- [Carriers and Lawful Transport](Carriers-and-Lawful-Transport.md)
- [The Riemann Connection](The-Riemann-Connection.md)
- [Navigating the Research](Navigating-the-Research.md)
- [Glossary-and-Notation](Glossary.md)
