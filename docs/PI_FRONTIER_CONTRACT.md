# The π Frontier Contract

*Coherent Main X (2026-10-24). The companion to the
[π Gearbox Atlas](PI_GEARBOX_ATLAS.md): the exact open estimates that would close
the base-16 normality of π, each stated with its quantifiers, normalization,
logical target, and current status.*

**Standing status.** Every route below is **OPEN**. This document states *what
must be proved*, not what has been. π normality, its logical independence, RH,
and absolute/decimal normality remain open. Finite numerical agreement is **not**
a certificate; a conditional criterion is **not** its hypothesis.

## Common objects and normalization

Fix the authentic source of the [Atlas §0](PI_GEARBOX_ATLAS.md): $U_0=0$,
$U_{n+1}=16U_n+r(n+1)$, $\alpha=\pi/16=\lim U_n/16^n$. Write $x_t=\{16^{t-1}\pi\}$
for the base-16 orbit point read off the authenticated state at time $t\ge1$
(the certified hex digit of the Atlas). For a fixed nonzero integer $h$ the
relevant **selected signed exponential sum** is

$$S_N(h)\;=\;\sum_{t=1}^{N} e^{2\pi i\,h\,x_t}.$$

By Weyl's criterion, base-16 normality of $\alpha$ is **equivalent** to
$S_N(h)=o(N)$ for every fixed $h\ne0$. The trivial bound is $|S_N(h)|\le N$.
Every route is a different arithmetic handle on *exactly this* cancellation; none
is permitted to replace $x_t$ by an independently sampled surrogate, or to swap
prime-depth, source-time, and completion limits without a theorem controlling the
exchange.

---

## Exact preliminary reduction — one authentic rational orbit, no unresolved phase tail

The same original Coherent Main X four-pole source has a finite rational
unwrapped state $U_0=0$, $U_{n+1}=16U_n+r(n+1)$ and a **source-defined**
positive future Green correction $T_n=\sum_{j\ge1}16^{-j}r(n+j)$.
Their complementary equations imply
$U_n+T_n=16^{n-1}\pi$ for $n\ge1$.
A proved $\ell^1$ bound for the **entire selected tail** gives

$$
\boxed{\sum_{n\ge1}T_n\le\frac{17}{648},\qquad
\left|S_N(h)-\sum_{n=1}^N e^{2\pi i h U_n}\right|
<\frac{119}{648}|h|,\quad
N\ge1,\ h\in\mathbb Z\setminus\{0\}.}
$$

This is a **paper-proved source-authentic continuous-character transport**
with exact rational finite interval instruments; see the
[Signed Gamma–BBP Green dossier](../research/2026-10-25/SIGNED_GAMMA_BBP_GREEN_COHERENCE.md)
and [SGO claim supplement](CLAIM_SUPPLEMENT_SIGNED_GAMMA_BBP.md).
The corresponding normalized Weyl sums differ by $O_h(1/N)$, so
base-16 normality of π is **equivalent** to cancellation of the original
rational $U_n$ phases. It is NOT a proof that these rational phases cancel:
the new target is

$$
\sum_{n=1}^N e^{2\pi i h U_n}=o(N)
\quad\text{for each fixed }h\ne0.
$$

Unlike a single fixed rational approximation of π, $U_n$ is the actual
ever-refined original BBP recurrence; unlike a sampled independent prime
measure, its integer lift, source signs and initial condition are unchanged.
Direct digit indicators are discontinuous and require separate boundary-cell
costs. The Gamma signed moment inequalities **cannot substitute** for this
still-open arithmetic cancellation.

---

## New matrix-valued proof gate — one external successor, retained internal Fourier correlations (IMW)

The authentic exact rational states $U_n$ feed a matrix observer
$v_n=(e(0),e(U_n),\ldots,e((H-1)U_n))$ and its source Gram
$G_{N+1}=G_N+v_{N+1}v_{N+1}^*$, $A_N=G_N/N$.
The **finite algebraic spectral identity**

$$
\boxed{\operatorname{tr}(A_N^2)-H=
2\sum_{j=1}^{H-1}(H-j)|S_N^U(j)/N|^2}
$$

makes exact Fourier cancellation an *internal-matrix* question. If a
growing window $H_N\to\infty$ obeys
$\operatorname{tr}(A_{N,H_N}^2)-H_N=o(H_N)$, then Weyl and the proven
SGO Green-tail source transport imply π base-16 normality. **This
quantitative matrix estimate is OPEN; it is not implied by Gram
positivity or circle symmetry.**

The exact one-step purity differential is a Fejér sum over all
source-selected phase differences with the new $U_{N+1}$. The
frequency-ladder Koopman matrix also has a **provably nonvanishing moving
high-frequency source twist** at scales $n^2$, and the differentiated
matrix at $n^3$; hence fixed finite Fourier matrix convergence cannot be
promoted to uniform operator-norm convergence. These are source-specific
constraints/obstructions, NOT the missing estimate. The
[full IMW dossier](../research/2026-10-25/SUCC_INTERNAL_MATRIX_WALK.md),
[status ledger](CLAIM_SUPPLEMENT_SUCC_INTERNAL_MATRIX.md) and
[research handoff](../research/2026-10-25/ASTRA_MATRIX_WALK_NEXT_MOONSHOT.md)
identify how Pascal, Walsh, cyclotomic and original integer-lift clocks
could try to produce a genuinely new bound without inventing any
independence assumption.

---

## Validated narrower matrix gate — conductor-flat signed innovation (OSP)

The [Spectral Purity dossier](../research/2026-10-25/OPERATION_SPECTRAL_PURITY.md)
proves a source-specific removal at a **prescribed** width. Define the
monotone source conductor, not the last state's reduced denominator, by

$$
Q_n=\operatorname{lcm}_{1\le j\le n}\operatorname{den}(r(j)),\qquad Q_0=1,
\quad H_N=\max\left(2,1+\left\lfloor\sqrt{\lfloor\log_2N\rfloor}\right\rfloor\right).
$$

For $X=8N$, $L=\lfloor\log_2X\rfloor$, $K=\lceil\log_2X\rceil$, put

$$
B_N=\min\left(N,L\lfloor\sqrt X\rfloor+\frac{4(2^K-1)}L\right).
$$

Authentic conductor-growth times inject into odd prime powers at most $8N$.
Elementary Chebyshev counting and $|q-H|\le H(H-1)$ prove

$$
\frac{2}{N^2H_N}
\sum_{\substack{1\le m<N\\Q_{m+1}>Q_m}}m|q_{m,H_N}-H_N|
\le\frac{2(H_N-1)B_N}{N}=o(1).
$$

This is an **unconditional PAPER-PROVED partial-timeline saving**, with exact
finite count and budget instruments. Therefore the surviving sufficient gate is

$$
\boxed{\limsup_{N\to\infty}\frac{2}{N^2H_N}
\sum_{\substack{1\le m<N\\Q_{m+1}=Q_m}}m(q_{m,H_N}-H_N)\le0.}
$$

The discrepancy between this signed flat-step sum and $D_{N,H_N}/H_N$ is
at most $(H_N-1)/N+2(H_N-1)B_N/N$, which tends to zero. Nonnegativity of
$D$ then closes the implication if the boxed estimate is proved.
**The boxed source-selected estimate remains OPEN.** The flat timeline has
weight asymptotic to $N^2/2$; exact source authentication supplies no bound
on its signed correlations by itself.

Additional validated boundaries:

- The unrestricted existence of an arbitrarily slow purity window is
  **equivalent to equidistribution** by an explicit diagonal proof. It is
  not an independent saving. No equivalence to qualitative normality is
  asserted for the particular prescribed rate above.
- A new original-source Green theorem gives
  $|\sqrt{D^U_{N,H}/H}-\sqrt{D^\pi_{N,H}/H}|\le\sqrt{7(H^2-1)/24}/N$,
  so every prescribed $H=o(N)$ transports purity in both directions.
- Relative cyclotomic trace does not bound the selected innovation: actual
  BBP $q_{1,3}>5$ while its new $3^2$-layer trace equals $3$.
- Matching any finite prefix and endpoint jet, all positive moment signs,
  odd denominators and all fixed leading critical bands still permits a
  positive rational nonnormal counterfeit. A separate positive counterfeit
  retains even the entire authentic conductor tower. Both change the
  exact four-pole law; neither refutes normality of the authentic source.

See [OSP-01--14](CLAIM_SUPPLEMENT_SPECTRAL_PURITY.md) for precise authority.
Ten finite real-kernel declarations are Lean-checked; the arithmetic density,
analytic Green transfer, counterfeit existence and infinite-limit implications
are paper proofs. Pi normality remains **OPEN**.

---

## Validated selected loss and wider carry transport (PSF)

The [selected-phase dossier](../research/2026-10-25/PI_SELECTED_PHASE_FORGE.md)
proves a new upper bound on the actual signed sum. For one universal integer
$J_0$, all $N\ge1$ and $h\ne0$ satisfy

$$
|S_N^U(h)|\le N-\frac1{1250}
\max\left(0,\lfloor\log_8N\rfloor-
\max\left(J_0,\lceil\log_{64}|h|\rceil\right)\right).
$$

This **PAPER-PROVED logarithmic absolute loss** uses the authentic zero
anchor and the published bound $\mu(\pi)<15/2$. An almost maximally coherent
$(m,8m]$ block would yield an impermissibly accurate rational approximation
after exact Green cancellation. The numerical onset $J_0$ has not been
extracted. The normalized upper bound tends to one: this is not $o(N)$
cancellation and does not close the matrix gate.

A separate quantitative comparison removes **all conductor-birth carries**
from the derived bounded profile

$$
Y_n=\sum_{j\ge1}16^{-j}c_{n+j}=\{U_n\}+T_n,
\qquad c_n=\lfloor U_n\rfloor-16\lfloor U_{n-1}\rfloor.
$$

Call the censored profile $Y_n^{\rm flat}$, setting only carries with
$Q_k>Q_{k-1}$ to zero. The comparison pays each deleted carry's
$O(\log |h|)$ influence and the entire $O((\log |h|)^2)$ future boundary.
The proved birth count gives vanishing root-spectral error whenever
$\sqrt H\log H=o(\log N)$. One prescribed valid width is

$$
H_N=\max\left(2,1+\left\lfloor
\sqrt{\lfloor\log_2N\rfloor^3}\right\rfloor\right).
$$

At this width, an $o(1)$ normalized purity bound for $Y^{\rm flat}$ would
prove the same for pi. **That source-selected estimate is OPEN.** The
censored sequence is a defined observable of the original source, not an
independently generated or Haar-distributed replacement.

Two additional boundaries are now proved. Genuine sample-clock reweighting
costs at most $\sqrt{H/2}$ times its probability-measure $\ell^1$ change,
so $\sqrt H Q=o(N)$ suffices for its transport. Conversely, positive forcing,
the exact complete carry and conductor tapes, zero initialization and even
the scaled source sum $\pi/16$ admit a nonnormal rational-state control.
Its forcing and Green tail do not vanish. Common carries **plus vanishing
forcing difference** instead force asymptotic phase agreement by the exact
backward recurrence. These statements isolate a real source-map boundary;
none supplies the missing temporal cancellation.

See [PSF-01--14](CLAIM_SUPPLEMENT_PI_SELECTED_PHASE.md) for authority and
counterexamples. The eight new finite Lean declarations do not formalize
the analytic irrationality input or the infinite normality consequence.

**Post-#310 research update (October 26).** A new integer-branch total-energy
lemma improves the logarithmic absolute-loss coefficient to `1/29`, with one
extra geometric block in the frequency cutoff and a separately unspecified
onset. The [complete proof](../research/2026-10-26/OILY_DIRECT_ARITHMETIC.md)
states the all-`N`, all-nonzero-`h` quantifiers. This changes the constant, not
the logarithmic order or any open normality gate. The
[combined synthesis](../research/2026-10-26/OILY_CARRY_RESONANCE_SYNTHESIS.md)
records the new literal-carry and cumulant constructions and their limits.

---

## Selected inverse-branch gate — actual carry/arrival comparison (#312 continuation)

**Stronger observer scope (continuation of #317, 2026-10-27 UTC).**
Let $P(E)=\prod_i(E^{\ell_i}-1)$, $d=\sum_i\ell_i$. For fixed $h\ne0$
and $0<\delta<1$, uniformly over all periods and lag tuples with
$p+d\le N^\delta$, the original zero-selected source satisfies

$$
\sum_{a=0}^{p-1}\left|\sum_{\substack{1\le n\le N\\n\equiv a\pmod p}}
e(hP(E)U_n)\right|
\le N-\frac{1-\delta}{14}\log_8N+O_h(1).
$$

This is **PAPER-PROVED** with the classical irrationality-measure input.
The full [joint theorem](../research/2026-10-27/MIXED_LAG_PERIODIC_COERCIVITY.md)
gives all-$N$ schedules, one universal uncomputed onset, and the complete
future comparison debt $11|h|/(112M)$, independent of lag order and span.
It also permits independently optimizing the periodic observer on each
eligible block. The proof retains the actual zero selector and the rational
periodic-branch denominator $|hP(16)|(16^p-1)16^m$.

This strengthens uniformity, not the logarithmic order. Sublinear signed
cancellation, conditional branch-energy decay and π normality remain **OPEN**.
The next source arithmetic must force growing within-block loss or signed
cross-block saving. The new exact carry-count/Green instruments do not
prove that growth; their quadratic version has a proved $2L/3$ loss ceiling.
See the [scoped authority ledger](CLAIM_SUPPLEMENT_CARRY_DEFECT.md).

**Latest selected signed advance (Global Signed, 2026-10-27 UTC).** The
[whole-block theorem](../research/2026-10-27/GLOBAL_BRANCH_COERCIVITY.md)
improves #311's coefficient from $1/29$ to $1/14$: one universal,
uncomputed $J_2\ge4$ gives, for every $N\ge1$ and integer $h\ne0$,

$$
|S_N^U(h)|\le N-\frac1{14}
\max\left(0,\lfloor\log_8N\rfloor-
\max(J_2,1+\lceil\log_{64}|h|\rceil)\right).
$$

The new inequality finds a quiet transition using the entire block's energy,
then uses the original zero-selected Green identity and classical
irrationality measure. **PAPER-PROVED; same logarithmic absolute-loss order;
no numerical onset or normality proof.** The generic constant-branch method
has a boundary-excursion ceiling $1-\cos(\pi/8)$.

The round also proves effective signed losses on quadratic and cubic moving
frequency bands. The same-forcing $V_n=-T_n$ has uniformly bounded full
cubic-band sums but fixed Fourier means tending to one. Authentic short
first-prime windows have vanishing Galois-averaged matrix excess and maximal
selected component reinforcement; their full sum differs from its complete
complement by at most $28|h|/(15\sqrt p)$. Neither observation substitutes
for the selected fixed-mode gate.

The missing arithmetic must force growing loss inside growing authentic
blocks or control their signed combination, retaining the zero selector and
full complementary phases. See the
[synthesis](../research/2026-10-27/GLOBAL_SIGNED_SYNTHESIS.md) and
[GS-1–GS-9](CLAIM_SUPPLEMENT_GLOBAL_SIGNED.md). The decay obligation below
remains **OPEN**.

This continuation is based on #312 at
`0c306a889f425418c29cbea3193205fb80c0575e`, with the carry/packet construction
of sibling #311 inspected at `a34c4484059e667202b97d5ab4102560987b1406`.
The sibling is not merged. Use $y_n=\{U_n\}$ in this section to distinguish
the rational state from the Green-corrected $x_n$ in the common objects.
Put $j_n=\lfloor16y_n\rfloor$, $t_n=\{16y_n\}$ and keep the literal carry
$c_{n+1}=\lfloor U_{n+1}\rfloor-16\lfloor U_n\rfloor$.

**New proved source estimate.** Scaled spills

$$s_k^{(a)}=\lfloor\{16aU_{k-1}\}+a r(k)\rfloor>0$$

force the next $L_a(k)=\max(0,\lfloor\log_{16}(4(k-1)^2/a)\rfloor)$
scaled carries to vanish. Thus their count $K_{N,a}$ on $2\le k\le N+1$
is at most

$$B(N,a)=\min\left(N,R-2+
\left\lceil\frac{N+2-R}{L_a(R)+1}\right\rceil\right),
\qquad R=\max(2,1+\lfloor(aN^2)^{1/4}\rfloor),$$

using $B=N$ if $R>N+1$. This proves $B(N,a_N)=o(N)$ for every prescribed
$a_N=o(N^2)$, without measuring a Fourier coefficient. Let $E,\Delta$ be
the #312 conditional energies for records $(\lfloor Mt_n\rfloor,j_n)$;
let $\widetilde E,\widetilde\Delta$ use the actual arrival records
$(\lfloor My_{n+1}\rfloor,c_{n+1}\bmod16)$. Then, uniformly in $h$,

$$\lvert E-\widetilde E\rvert\le
\frac{4[B(N,1)+B(N,M)]}{N},\qquad
\lvert\Delta-\widetilde\Delta\rvert\le
\frac{32[B(N,1)+B(N,M)]}{N}.$$

Both errors vanish at every preset $M_N=o(N^2)$. At $M=8N^2$, however,
every authentic bin label changes: the exact positive polynomial for
$8N^2r(N+1)-1$ proves $K_{N,8N^2}=N$. The subquadratic guarantee cannot
be extended to every quadratic scale by this argument. This is a statement
about record changes, not an energy lower bound.

**Narrower parity debt.** Prescribe $M_N=\max(2,\lfloor\log_2N\rfloor)$.
The carry-sensitive primitive mass in each actual arrival bin is
$\Phi_b=4/9+\Pr(c_{n+1}\text{ odd}\mid b)/9$. Exactly,

$$\widetilde E_{N,M}(8)=324\sum_b\widetilde p_b(\Phi_b-1/2)^2.$$

Proving this actual conditional variance tends to zero now suffices for
the original parity-energy target, with a proved $O(1/\log N)$ transport
error. **The variance estimate is OPEN**, and parity alone is insufficient
for all branch modes; quarter-turn and higher interactions remain.

**Weaker signed gate retaining cross-bin cancellation.** Put
$\tau_b=(b+1/2)/M$ and

$$\widetilde C_{N,M}(h)=\frac1N\sum_{n=1}^N
e\left(\frac{h(c_{n+1}+\tau_{\lfloor My_{n+1}\rfloor})}{16}\right).$$

The original recurrence proves, for all $N,M\ge1$,

$$\left|\frac1N\sum_{n=1}^Ne(hU_n)-\widetilde C_{N,M}(h)\right|
\le\frac{\pi|h|}{16M}
+\frac{\pi|h|}{8N}\sum_{n=1}^Nr(n+1).$$

Thus a source-derived $\widetilde C_{N,M_N}(h)=o(1)$ for every fixed
$h\ne0$ at the prescribed growing resolution would close normality.
That signed bound is **OPEN**; the displayed comparison is not a saving.

**Validated obstructions.** For the actual minimal odd prefix conductor
$Q_N$, every $M\ge Q_N$ gives $E(h)=1$ and $\Delta=15$. Exact conditioning
cannot inherit the 16-predecessor Haar gap. A fixed changed-seed history
with the *entire original forcing* can cancel any prescribed finite band,
have endpoint irrationality exponent two and donor-level logarithmic
absolute loss, yet have all conditional energies tend to one at every
fine growing resolution. It fails the zero selector; it does not refute
the π target. Neither finite-band tests nor Diophantine type replaces
the remaining selected conditional or signed estimate.

See the [full proofs](../research/2026-10-26/SELECTED_BRANCH_SYNTHESIS.md)
and [authority ledger](CLAIM_SUPPLEMENT_SELECTED_BRANCH.md). The inherited
arbitrary-slow-schedule normality equivalence is explicitly not counted
as new progress. No improvement to the best authentic signed-modulus
order is claimed.

---

## Retained-path continuation — Seinfeld inverse averaging and realized fields

The continuation of #313 at `79344c62c39c96755b742700b3d4d22fa60d86da`
now provides a lossless interface for the information removed by branch
averaging. For a labelled joint law, coarse pushforward plus its signed
fibre-null residual reconstructs the original law. The residual is a native
Seinfeld zero witness against coarse observables and can pair nontrivially
with the selected branch/tail observable. Separate source and branch
marginals do not recover that coupling, even for the first two authentic rows.

The exact rational branch codec consists of fields at modes $1,2,4,8$,
with dimensions $8+4+2+1=15$. Energies alone lose the phase: every Dirac
selector has the same stratum energies $(8,4,2,1)$. On a declared uniform
inverse tree, a character has one explicit reverse-revelation level; the
selection/observable covariance restores its selected phase at that level.
These are reconstruction identities and source-authenticated finite
interfaces, **not new temporal cancellation estimates**.

Two further proved boundaries constrain an operator interpretation. The odd
inverse character has sharp all-carrier uniform continuous approximation
error one when $16\nmid h$. A stochastic extension preserving the complete
deterministic arithmetic successor cannot attenuate its conditional
character; mass $\epsilon$ leaving that successor gives the sharp bound
$\max(0,1-2\epsilon)$. Neither statement prohibits cancellation across the
actual deterministic source times.

A declared field-growth model has equal-endpoint paths with odds $3/4$ and
an exact logarithmic history of nonharmonic normalizers. A twisted-kernel
reconvergence criterion is proved separately. **No field/BBP stochastic
identification or arithmetic application of that contraction is proved.**
The signed $\widetilde C_{N,M_N}(h)=o(1)$ gate above remains OPEN.

The earlier finite beta/golden–Gamma source also has an exact posterior
interpretation: uniform latent bias after $m-1$ conditionally independent
failures, rescaled by $m$. Its log coordinate is Exp(1) at every finite $m$,
and the Euler error equals the positive log-linearization defect
$\epsilon_m=\mathbb E(\log Z_m-\log X_m)$. The inherited source-specific
comparison $T_m\sim\epsilon_m^2/16$ now has this path-inference reading.
The Bayesian path law is still not authenticated as a BBP generation mechanism.

See the [synthesis](../research/2026-10-26/SEINFELD_INVERSE_AVERAGING_AND_REALIZATION.md),
[claim supplement](CLAIM_SUPPLEMENT_SEINFELD_REALIZATION.md), and
[next source-map handoff](../handoffs/SEINFELD_REALIZATION_NEXT_PI_2026-10-26.md).
π normality and the role of $\varphi^{-1}-\gamma$ as a cancellation
invariant are unchanged open obligations.

---

## Route A — selected harmonic / cyclotomic saving (#284)

**Statement to prove.** For each fixed nonzero integer $h$, with the authentic
weights $w_{K_N,k}\ge0$ and cyclotomic blocks $W_{k,N}(h)$ of the #284 harmonic
construction,

$$\frac{1}{N}\sum_{k<K_N} w_{K_N,k}\,\bigl|W_{k,N}(h)\bigr|\;\longrightarrow\;0.$$

**Normalization / quantifiers.** $h$ fixed; $N\to\infty$; $K_N$ the branch's
window schedule; weights normalized so the positive Fejér mixture has the proved
source error budget $88/1575$.

**What is already in hand (EXACT/CONDITIONAL).** The positive harmonic Fejér
mixture *has* that proved budget for authenticated growing cyclotomic lags, and
there is an integer critical logarithmic schedule. The naive signed $1/k$ kernel
**fails** positivity (negative at angle $\pi$, $K=4$), so positivity of the
mixture is not automatic and is not the same as cancellation.

**Debt.** Derive an arithmetic estimate **strictly stronger than the trivial
bound** from the original four-pole forcing, the selected initial state, the
signed carries, and controlled time/prime correlations — not a restatement of the
criterion.

**Implication if discharged.** A genuine $o(1)$ here feeds the van der Corput /
Fejér comparison already in the branch into $S_N(h)=o(N)$ for that $h$;
quantified over all $h\ne0$ it yields base-16 normality. **Status: OPEN.**

---

## Route B — prescribed real collisions and trimmed joint entropy

**Main XXIX clarification.** The earlier wording conflated two sufficient conditions. Both are open. Neither names the fixed-width [TARGET PS](principia/PROOF_SPINE.md).

- [SCE-07](../research/2026-10-24/PI_SOURCE_COLLISION_ENTROPY.md) takes primes $p=8u+1$ with $\operatorname{ord}_p(16)>\sqrt p/\log p$. Set $M=16^{\lfloor(2/5)\log_{16}p\rfloor}$. Count **all ordered pairs** of raw states at times in $[u+1,4u]$ within circle distance $1/M$. Multiply by $M/(3u)^2$. The desired upper bound is $p^\epsilon$ for each $\epsilon>0$ and all sufficiently large such primes.
- [The trimmed criterion](../research/2026-10-24/PI_TRIMMED_JOINT_ENTROPY.md) allows a vanishing exceptional mass with the stated transport and coverage. For example a uniform law on $b^d$ cells mixed with mass $1/d$ at a point returns to uniform by removing that mass. Before trimming its normalized collision is $1+(b^d-1)/d^2$. This finite example defeats an unqualified equivalence of the two budgets.
- [SB-3 residue energy](../research/2026-10-27/PI_CRT_ENERGY_REFINEMENT_OBSTRUCTION.md) measures signed progressions. Quantify over **every fixed nonzero frequency**. A fixed modulus or the existence of a sufficiently slow admissible growing schedule gives an equivalence. A preassigned divergent schedule can require more even on normal tapes (E3–E6). The signed phase and arithmetic labels distinguish this experiment from spatial collision counts.

Authentic real-circle transport and the original windows matter in each route. Dyadic residue collisions cannot be substituted.

---

## Route C — source-selected four-bit Walsh / Fourier jet (#271)

**Statement to prove.** A nontrivial (power-saving) estimate for the **signed
highest-order** four-bit Walsh/Fourier interaction $M_A$ with $A=\{1,2,3,4\}$ in
the exact decomposition

$$16Z-Q_0=\sum_{\varnothing\ne A\subseteq\{1,2,3,4\}} M_A.$$

**Normalization / quantifiers.** The 16-cell Walsh inversion is exact; the target
is the top interaction term over the source window, with the four-pole forcing
entering the Fourier jet at the branch's recorded point.

**What is already in hand (EXACT).** The complete sixteen-cell Walsh inversion,
and an even-parity **countermodel**: all lower-order bit marginals can be uniform
while the four-bit event is biased. Hence half-bit marginal control does **not**
substitute for the top interaction.

**Debt.** Bound the selected signed jet $M_{\{1,2,3,4\}}$ nontrivially; the
highest-order interaction is essential and is where the current error budget is
still unproved.

**Implication if discharged.** Controls the biased four-bit event the countermodel
exhibits, removing the obstruction to digit-block equidistribution at radix $16$.
**Status: OPEN.**

---

## Route D — the missing prime-window interaction (#277/#278/#279)

**Statement to prove.** A power saving for the **selected channel**

$$\sum_{t\in\mathcal{W}_p} e^{2\pi i\,4h\,16^{t}/p}\;e^{2\pi i\,h\,w_t},$$

where $w_t$ is the **actual complementary BBP source** (twisted-pair / Galois
differential), not independently sampled noise, and $\mathcal W_p$ is the genuine
moving prime window.

**Normalization / quantifiers.** $h$ fixed nonzero; $p$ ranging over the prime
family with its exceptional primes ($p=3,5$) and endpoint costs kept; the window
$\mathcal W_p$ transported, not frozen.

**What is already in hand (EXACT).** The genuine source rational function, pole
clocks, Galois differentials, Pascal source differences, and exact literal carry;
and the twisted-pair distinction between cancellation of
$Z_t(a)\overline{Z_t(b)}$ and cancellation of the **selected** channel $Z_t(1)$ —
no Gram/ensemble average may silently select the real channel.

**Debt.** Two separate obligations: (i) prove a power saving for the channel;
(ii) prove **separately** whether the resulting prime-family estimate genuinely
implies Route A or Route B — a saving here does not automatically transfer.

**Implication if discharged.** Only *via* a proved transfer to A or B; on its own
it is a prime-window bound. **Status: OPEN (including the transfer).**

---

## Route E — alternative bases (#270/#276/#280)

**Kept strictly separate.** Base-3 measure rigidity (conditional premise) and the
rational-base $11/10$ signed-decimal Pascal bridge are *distinct* research tracks.

- The dyadic refinement $P_{k+4}\le P_k/16+15N/16$ is proved **in its own domain**
  and does not prove real-circle $1/16$ frequencies.
- The $11/10$ algebra must **not** be promoted to decimal normality.
- No unproved cross-base normality transfer is assumed; primes below 16 are not
  assumed to suffice.

**Status: OPEN; no transfer claimed.**

---

## Route F — RH (separate frontier, #285/#286/#287)

**Kept strictly separate from π.** The completed Euler–Mascheroni / Li / Weil
boundary accounting may be *reused* as infrastructure, but the signed BBP temporal
bound remains a distinct theorem obligation. Explicitly **not** permitted:

- a finite Γ-jet authenticating ζ;
- a finite Li bound proving all-degree Li positivity;
- a positive generic graph / Hilbert kernel identifying the signed Weil form.

**Status: RH OPEN; no normality consequence either direction.**

---

## The one-line verdict

The gears are built and they mesh (Atlas §1–§2, machine-checked). The force that
must cross the real-circle boundary is a **single sublinear estimate on the
selected signed sum $S_N(h)$** — available in four candidate shapes (A–D), with
E and F explicitly fenced off. Until one of A–D is discharged **unconditionally
and source-faithfully**, π normality is not proved. It is not proved here.
