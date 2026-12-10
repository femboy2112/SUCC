# π base-16 normality — Main XXVIII frontier

_Current integration: Main XXVIII (repository main `40a20286`). The criterion and its status are unchanged; the human-readable exposition is in the [π-normality wiki page](https://github.com/femboy2112/SUCC/wiki/The-Pi-Normality-Program) and the [frontier ladder](https://github.com/femboy2112/SUCC/wiki/The-Frontier-Ladder-R0-R1-and-TARGET-PS). Dated sections below are the historical record._

**2026-12-08. TARGET PS, π base-16 normality, R1 and R0 remain OPEN.** The preferred criterion is one signed pair count at one fixed width. Its proof uses the actual BBP chronology and the literal zero seed. The completed Weil positivity and RH obligations belong to a separate program. [Proof spine](principia/PROOF_SPINE.md) · [Source passport](principia/SOURCE_PASSPORT.md) · [Principia library](principia/README.md) · [RH handoff](RH_HANDOFF.md)

A follow-up verifies four genuine selected clock pairs in the moving tube, decodes all four numerators, and bounds the cost of persistent tracking on the full signed tent. The all-shell upper bound for the selected source remains open. [Chronological carry and the moving center](../research/2026-12-08/chronological_tent/README.md)

## Main XXVII selected carry target

Take every integer shell $I_B=[B,2B)\cap\mathbb Z$. Keep the original $U_n$ of §1, $x_n=\{U_n\}$ and $z_n=\{16^n\pi/16\}$. The P/Q null tape with its instantaneous supports recovers $x_n=a_n+v_n$ with $v_n=k_n/H_n$, $0\le a_n<1/H_n$, $H_n=\operatorname{lcm}(3,\text{odd integers}\le2n-1)$. The exact affine recurrence for $k_n$ retains its integer carries. The logarithmic-depth binary fresh-injection decoder supplies a complementary check on source selection. [#747 local conductor and first-clock correction](../research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md) · [#748 fresh rigidity](../research/2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md)

Start blocks at $B$ and every $B<t<2B$ with $2t-1$ prime. Write $S_B$ for the ordered pairs more than $\lfloor B^{1/5}\rfloor$ blocks apart and $d_{n,l}=\|v_l-v_n\|_{\mathbb R/\mathbb Z}$. The missing statement is that for every $\epsilon>0$ there exists $B_0$ such that for **every integer** $B\ge B_0$,

$$
\sum_{(n,l)\in S_B}(1-16d_{n,l})_+\ \le\ |S_B|/16+\epsilon B^2 .
$$

**Conditional theorem.** This inequality is necessary and sufficient for π to be base-16 normal. Integrating one shared origin makes the full centered quadratic form a nonnegative sum over all frequencies indivisible by 16. At fixed width each such mode has strictly positive weight. The actual radix shift covers the remaining modes. Excluding nearby blocks costs $O(B^{-11/40})$ in the normalized signed sum by Baker–Harman–Pintz. Transport from cofactor to completed phase costs $O(1/H_B+B^{-2})$. The [proof spine](principia/PROOF_SPINE.md) gives the exact integer pair numerator, the converse and the PNT-only alternative. [#741 primitive projection](../research/2026-12-07/persistent_mode_boundaries/PRIMITIVE_COLLISIONS.md) · [#749 signed carry criterion](../research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md)

At lag $h$, cofactor pairs with $d_{n,n+h}\le h/(1024B^3)$ have normalized count $O(1/\log B)$. Within a wider tip of radius $Wh/B^3$, $W=1+\lfloor\log_2 B\rfloor$, all but $O(B^2\log\log B/\log B)$ ordered pairs there lie within $h/(WB^3)$ of the signed forcing offset $(r_P(n+1)-r_P(n+h+1))/15$, with the earlier clock first. MC-01 bounds hits on a fixed center per lag at radius $h/[B^3(1+\lfloor\log_{16}B\rfloor)^2]$. MC-02 sharpens the count to $O(B/\log B+B^4w/h)$ uniformly for each lag $1\le h<B$, each center for that lag and each radius $0\le w\le h/B^3$. Thus even radius $h/(B^3\log B)$ costs only $O(B/\log B)$ starts per lag. The surviving clock-dependent tube and the intermediate distances through $1/16$ still require an all-shell signed occupation bound. [SP1/SP2](principia/SELECTED_PAIR_ESTIMATE.md) · [MC-01/02 and independent audit](integration/main_xxvii/MATHEMATICAL_AUDIT.md)

SP3 sums the two fresh forcing terms over the full far mask. With $L_B(1)=B^{-2}\sum_{S_B}[16(1-16d_{n,l})_+-1]$, it gives
$$
\liminf_{B\to\infty}\big(15|S_B|-B^2 L_B(1)\big)\ \ge\ 12-16\log 2 .
$$
The locked seed $-\pi/16$ attains the constant for the same forcing. It saves order $B^{-2}$ from the normalized maximum $15|S_B|/B^2$, which tends to 15. TARGET PS requires $\limsup L_B(1)\le0$ on the selected zero seed and remains **OPEN**. [SP3 proof and sharpness](principia/SELECTED_PAIR_ESTIMATE.md)

At a prescribed growing resolution $q\asymp B^{1/5}$ the near-block cost is $O(B^{-3/40})$ and a subpolynomial signed far sum would suffice, via the single-residue amplification. That moving-width estimate is also **OPEN**. [Growing-bank lower bound and its provenance](../research/2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md)

The weaker **R1** asks for $\limsup_B |W_B(1)|<1$ and implies **R0**, $\limsup_B\operatorname{Re}W_B(1)<1$. A positive lower density on all late shells of raw two-step returns in the middle half would prove R1. A period-three control already satisfies this density condition. The five measured source shells certify finite counts. [#745 NIBBLE](../research/2026-12-07/bbp_observer_talisman/NIBBLE.md) · [Claim ledger](CLAIM_LEDGER.md)

## Main XXVI and earlier frontiers

The following dated sections retain the previous source, observer, ladder and alternative sufficient criteria. [Byte-for-byte Main XXVI frontier](archive/main_xxvi/PI_NORMALITY_FRONTIER.md) · [Main XXVII audit and handoff](integration/main_xxvii/README.md)

**Research continuation, 2026-12-03:**
[Curvatura III](../research/2026-12-03/curvatura_source_defect/README.md)
adds quantitative return-to-observer/Weyl transport with explicit branch,
tail, chronology and information costs. Two source implementations certify
one finite collision count; the tested two-state predictor consequence is
dominated by a simpler digit-support bound. These verify the instruments,
not the all-large-shell arithmetic premise. The
[next selected occupation target](../research/2026-12-03/curvatura_source_defect/NEXT_ARITHMETIC.md)
is genuinely weaker than normality and sufficient for R0, but remains OPEN.
The canonical Main XXVI conclusions and source contract below are unchanged.

Maintained 2026-11-16. **Source-selected signed cancellation, original-zero
hexadecimal parity balance and parity words, π base-16 normality, completed Weil
positivity, and RH remain OPEN.** Main XXIV consolidates the source, identity and
observer machinery; it supplies no missing statistical estimate. Main XXV adds the
exact ladder of signed statements below the canonical target, thresholds for its rungs
in the canonical units, the necessary Diophantine cost of any saving, and a settled
restricted-exponent probe (§9); it also supplies no estimate. The Main XXV
[audit](SUCC_MAIN_XXV_INTEGRATION_AUDIT_2026-11-12.md),
[manifest](SUCC_MAIN_XXV_INTEGRATION_MANIFEST_2026-11-12.json) and
[claim supplement](CLAIM_SUPPLEMENT_MAIN_XXV.md) record this integration; the
[Main XXIV entrypoint](archive/PI_NORMALITY_FRONTIER_MAIN_XXIV_2026-11-12.md) is preserved
byte for byte. The Main XXIV
[audit](SUCC_MAIN_XXIV_INTEGRATION_AUDIT_2026-11-11.md),
[manifest](SUCC_MAIN_XXIV_INTEGRATION_MANIFEST_2026-11-11.json), and
[claim supplement](CLAIM_SUPPLEMENT_MAIN_XXIV.md) record exact integration and
validation authority. The [Main XXIII entrypoint](archive/PI_NORMALITY_FRONTIER_MAIN_XXIII_2026-11-11.md)
is preserved byte for byte, including earlier sufficient criteria and references.

## Main XXVI integration boundary

Main XXVI preserves the source and every open asymptotic quantifier below. It reconciles
54 active research endpoints through their ancestry, corrects the arithmetic-gauge claim,
and connects carry readout to the complex Gamma/Green observer with an explicit error.
See the [claim supplement](CLAIM_SUPPLEMENT_MAIN_XXVI.md),
[Constructive Interference Atlas](MAIN_XXVI_CONSTRUCTIVE_INTERFERENCE_ATLAS.md),
[source/phase interface](MAIN_XXVI_SOURCE_PHASE_INTERFACE.md),
[observer transport](MAIN_XXVI_OBSERVER_TRANSPORT.md),
[audit](SUCC_MAIN_XXVI_INTEGRATION_AUDIT_2026-11-16.md), and
[handoff](MAIN_XXVI_HANDOFF.md). The previous [Main XXV frontier](archive/PI_NORMALITY_FRONTIER_MAIN_XXV_2026-11-16.md)
is preserved verbatim.

The strongest new composite interfaces are quantitative observation transports, not
source-selected cancellation. For fixed real Gamma labels with nonzero reference amplitude
`a`, the normalized carry/Gamma readout recovers selected carry density with error at most
`7 sqrt(2)/(8 |a| B)`. This does not establish a positive density. The carry-tail transfer
from #652 has error `O(1/log B)` and its failed-carry endpoint set has Hausdorff dimension
`7/8`; neither determines membership of the specific endpoint `pi/16`.

The **smallest open rung remains R0**: there exist `eta>0,B0` such that
`Re W_B(1)<=1-eta` for every integer `B>=B0`. A sufficient focused offensive is positive
lower density of `floor(U_n) mod4 in {1,2}` on every late shell, derived from the original
signed rational/cofactor history. Fixed-label Gamma transport is an equivalent instrument
for that statistic. The stronger clocked three-count budget and entropy thresholds retain
their explicit unpaid hypotheses. No invented independent prime clocks are substituted.

A subexponential coboundary with `g(0)=0` gives `U'_n=U_n+g(n)` and `T'_n=T_n-g(n)`.
It preserves the completed real orbit but can change 2-adic addresses and integer carries.
In particular `g(n)=2n^2` changes the source passport, not pi. The fixed original positive
tail and four-pole hypotheses cannot be silently transferred to that mutant.

## 1. Source → exact carrier → authenticated origin

For integer $`n\ge1`$, retain the source and literal zero seed:

```math
r(n)=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},
\qquad U_0=0,\qquad U_n=16U_{n-1}+r(n).
```

Set $`x=\pi/16`$, $`P_n=\sum_{j=1}^n16^{-j}r(j)`$, and
$`T_n=\sum_{j\ge1}16^{-j}r(n+j)`$. The classical BBP evaluation and exact recurrence give

```math
U_n(0)=16^nP_n,\qquad U_n(0)+T_n=16^nx=16^{n-1}\pi,
\qquad 0<T_n<\frac{r(n+1)}{15}.
```

The [rational source](../observational_succ/duck_bbp.py),
[integer carrier](../observational_succ/integer_bbp_carrier.py), and
[selected orbit](../observational_succ/selected_orbit.py) retain their distinct coordinates.
For $`C_n=\lfloor U_n\rfloor`$, the literal carry is
$`\kappa_n=C_n-16C_{n-1}`$; retain carry 16 before any reduction.
The critical-carry bit in `selected_orbit` is a different observable. Original
imports are authenticated by the [frozen provenance manifest](../provenance/IMPORT_MANIFEST.json).

For seeds in the declared symbolic module $`s=a+bx`$, $`a,b\in\mathbb Q`$,

```math
U_n(s)=16^n(s+P_n),\qquad
Z_n:=16^{-n}U_n(s)-P_n=s,\qquad U_n(s)+T_n=16^n(x+s).
```

The [zero-anchor kernel](../research/2026-11-10/circle_line_lr_observer/zero_anchor_identity/THEOREMS.md)
checks exact coordinates, using imported π irrationality for uniqueness. The coherent
seed $`s=-x`$ produces a zero completed orbit but has recovered seed $`(0,-1)`$.
The rational shift $`1/16`$ aliases later phases but has seed $`(1/16,0)`$.
Authentication distinguishes both. Later circle statistics cannot distinguish the
rational alias; this is a loss of information, not a failed statistical test.
Equality in this module does not decide equality of arbitrary computable reals.

## 2. Claim status and authority

| Claim | Required treatment | Supporting domain / boundary |
|---|---|---|
| Exact four-pole BBP recurrence | **Established source contract** | Original coefficients, rational clock and literal $`U_0=0`$; [source contract](PI_FRONTIER_CONTRACT.md) |
| Geometric and BBP π identification | **Classical identity with source provenance** | Euclidean arclength and classical BBP evaluation; finite overlap of names alone is insufficient |
| Finite L/R observer productivity | **Proved within declared hypotheses** | Correct shrinking intervals and imported irrationality; unbounded integer registers |
| Complete Dedekind-cut reconstruction | **Proved within declared category** | Labelled rational probes; strict/closed and order/action distinctions retained |
| Finite-height Farey exclusion | **Proved within declared domain** | Every integer $`H\ge1`$, source-selected irrational in the initial Farey bracket |
| Symbolic zero-seed recovery | **Exact algebraic identity** | $`\mathbb Q+\mathbb Qx`$, with imported irrationality for coordinate uniqueness |
| Certified finite Weyl/Haar observations | **Finite mathematical certificates** | Exact rational intervals, paid approximation errors and branch guards |
| Source-selected signed cancellation | **OPEN** | All-large-epoch signed estimate for the actual source and zero seed is missing |
| Ladder of signed rungs, thresholds, saving–exponent law (§9) | **Proved within declared hypotheses** | Every real number, hence every seed; same-model paper proofs with one independent audit each; exact carry lemmas kernel-checked |
| R0: `limsup Re W_(B,1) < 1` (binary digit changes of π have positive lower shell density) | **OPEN** | The weakest open signed statement; its necessary restricted Diophantine exponent `< 1` is itself open for π |
| Original-zero parity balance | **OPEN** | Conditional prime balance does not bound the real complementary contrast |
| π base-16 normality | **OPEN** | Requires the all-nonzero-mode Weyl criterion below |
| Completed Weil positivity sufficient for RH | **OPEN** | Universal positivity on the valid completed test-function domain remains unproved; the classical criterion is retained |
| Riemann hypothesis | **OPEN** | Independent completed prime–Archimedean program |

“Proved” here refers to the stated paper derivations or classical imports. Finite
implementation checks and scoped Lean identities carry their own authority. No
full compiler, signed estimate or infinite theorem becomes kernel-verified by
passing native tests. Exact candidate receipts belong to the integration audit.

## 3. Identity → computational observers

Strict original-source intervals

```math
P_L<x<P_L+\frac{r(L+1)}{15\,16^L}
```

define a unique real and a computable rational cut. The
[irrational-cut formulation](../research/2026-11-10/cursed_categories_dedekind_yoneda/CUT_YONEDA_THEOREMS.md)
uses $`F_x(q)=\{*\}`$ iff $`q<x`$ on $`\mathbb Q_{\le}^{op}`$.
The [real restricted nerve](../research/2026-11-10/cursed_categorical_computation/round_iii_dedekind/DEDEKIND_YONEDA.md)
uses $`q\le x`$. They agree for irrational targets and differ at rational endpoints.
Each specified embedding is fully faithful; equivalence is onto its stated essential
image. Rational affine/projective action groupoids are separate categories.
The category of rational witnesses has its labelled colimit in the real completion,
not generally in the rational category.

The [geometric observer](../research/2026-11-10/circle_line_lr_observer/README.md)
derives rational beta and rotation sources from the Euclidean circle/line metric.
Stern–Brocot endpoint matrices $`E=\left(\begin{smallmatrix}a&c\\b&d\end{smallmatrix}\right)`$
have determinant -1; L/R updates multiply on the right by determinant-one shears.
Residual charts swap the generator convention. The conic lift respects projective
scalar classes and retains the rational metric-distortion cocycle. Geometric radians
are distinct from Fourier arguments measured in turns.

Productivity follows under imported irrationality. [Aperiodic cycle rejection](../research/2026-11-10/aperiodic_circle_observer/README.md)
additionally imports nonquadraticity; its quantitative uniform budget imports the
named transcendence measure. A strictly decreasing interval potential alone does
not imply nonperiodic output, as the retained quadratic periodic control shows.
[Height shields](../research/2026-11-10/circle_line_lr_observer/height_shield/HEIGHT_SHIELD_THEOREMS.md)
give, for each $`H`$, a finite Farey certificate and rational $`\delta_H>0`$ satisfying
$`|\pi-p/q|>\delta_H`$ for **all** reduced rationals with $`1\le q\le H`$.
Coherent finite cut restrictions reconstruct the full cut mathematically; no infinite
physical computation is asserted.

The [canonical typed compiler](../research/2026-11-10/zero_anchored_lambda_haar/COMPILER.md)
and [alternative implementation](../research/2026-11-10/zero_anchored_lambda_haar/README_ALTERNATIVE_589.md)
preserve rational source states and capture-free finite reductions. Tail contraction
is in source/observer depth. Statistical contraction is in temporal sample length
and remains OPEN. Cross-front checks cover the rational restriction of the symbolic
seed kernel; a full irrational-module-to-typed-compiler reflection theorem is
**UNVERIFIED**. Exhausted computation returns UNKNOWN/UNRESOLVED.

## 4. The canonical signed target and the Basel bridge

Let $`e(t)=\exp(2\pi i t)`$, with $`t`$ measured in turns, and $`Y_n=16^nx`$.

```math
W_{N,h}=\frac1N\sum_{n=0}^{N-1}e(hY_n),
\qquad \forall h\in\mathbb Z\setminus\{0\}:\quad W_{N,h}\longrightarrow0.
```

This all-mode criterion is equivalent to π base-16 normality. The
[Basel–Tauberian theorem](../research/2026-11-10/basel_crt_omega_phasebridge/SIGNED_BASEL_TAUBERIAN.md)
provides an exact equivalent gate. Define, for integers $`A\ge1`$,

```math
F_h(A;0)=\sum_{n=A}^{\infty}\frac{e(hY_n)}{n^2},\qquad
\omega_A=\sum_{n=A}^{2A-1}n^{-2},\qquad
B_A(h)=\frac{F_h(A;0)-F_h(2A;0)}{\omega_A}.
```

For bounded phases, signed summation by parts gives

```math
\frac1A\sum_{n=A}^{2A-1}e(hY_n)\to0
\quad\Longleftrightarrow\quad A F_h(A;0)\to0
\quad\Longleftrightarrow\quad B_A(h)\to0.
```

The original chronological two-/three-block Ω-Haar commutators supply an exact
six-frame directed-trace realization of $`F_h`$ for $`A\ge11`$, retaining the real
phase and Archimedean weight $`n^{-2}`$. Unphased Basel energy only gives
$`|F_h(A;0)|=O(1/A)`$. The needed **signed** saving is $`o(1/A)`$ for every fixed
nonzero mode. The [handoff](MAIN_XXIV_HANDOFF.md) states its quantifiers and a
weighted correlation lemma worth attacking.

The [zero-seed microscope](../research/2026-11-10/zero_seed_microscope/MICROSCOPE_THEOREMS.md)
separately measures energy over seed cylinders. Coarse depth $`K=o(N)`$ decays for
any source, even a nonnormal control. At $`K=N-o(N)`$, its energy criterion recovers
the pointwise Weyl obligation. The fixed-depth signed fingerprint is established;
its deep cumulative signed estimate is OPEN.

## 5. Sixteen-child Haar and the signed chronological CDF overlap

Put $`z_n=\{Y_n\}`$, $`\mu_N=N^{-1}\sum_{n<N}\delta_{z_n}`$ and

```math
T(z)=\{16z\},\qquad B_a(y)=\frac{a+y}{16},\qquad
C\nu=\frac1{16}\sum_{a=0}^{15}(B_a)_*\nu,\qquad Q\nu=C T_*\nu.
```

Here $`Q`$ replaces the leading digit uniformly **while retaining the full future
phase**. All sixteen children are required. It is also the average of the sixteen
translations by $`a/16`$ modulo one. $`C`$ contracts ordinary interval Wasserstein
distance by $`1/16`$; $`Q`$ is idempotent and is not a strict contraction.
Binary conditional Haar, prime-local Haar and seed-cylinder Haar are distinct tools.

With ordinary interval cost $`|u-v|`$ on $`[0,1]`$, set
$`H_\nu(t)=F_\nu(t)-F_{Q\nu}(t)`$ and $`D(\nu)=\int_0^1|H_\nu(t)|\,dt`$.
For adjacent temporal blocks of length $`M`$, use $`\mu^-_M`$ on clocks $`0\le n<M`$
and $`\mu^+_M`$ on $`M\le n<2M`$, and write $`H_\pm=H_{\mu^\pm_M}`$.
The [exact signed identity](../research/2026-11-10/zero_anchored_lambda_haar/CONSTRUCTION.md) is

```math
\Omega_M=\int_0^1\min(|H_-(t)|,|H_+(t)|)
\mathbf1_{H_-(t)H_+(t)<0}\,dt,\qquad
D_{2M}=\frac{D(\mu^-_M)+D(\mu^+_M)}2-\Omega_M.
```

This is a decomposition, not a proved all-$`M`$ overlap gain. A sufficient route would
control both the late-block defect and overlap with independently bounded vanishing
errors. Odd lengths require the weighted version: $`p=L/N`$, $`q=(N-L)/N`$,
$`L=\lfloor N/2\rfloor`$, and
$`D_N=pD_-+qD_+-2\int\min(p|H_-|,q|H_+|)\mathbf1_{H_-H_+<0}`$.
Dyadic observations alone do not pay all integer lengths.

For consecutive orbit laws, the proved endpoint-corrected reconstruction gives

```math
W_1(\mu_N,\lambda)\le\frac{16}{15}D_N+
\frac{|z_N-z_0|}{15N}.
```

The [finite backend](../research/2026-11-10/zero_anchored_lambda_haar/BACKEND_PROOFS.md)
certifies each phase inside one hexadecimal cell. At grid denominator $`q=16^k`$,
its absolute defect error is at most $`2/q`$ and overlap error at most $`4/q`$.
The [identity kernel](../research/2026-11-10/circle_line_lr_observer/zero_anchor_identity/THEOREMS.md)
also supplies rational-midpoint bounds: if each phase interval stays in one digit
chart with midpoint error $`\epsilon_n`$, then
$`|D_N-\widehat D_N|\le2N^{-1}\sum\epsilon_n`$; combine the two half-block and
whole-block errors through the displayed overlap identity. Global interval-Lipschitz
translation across a branch seam is false. Neither backend silently changes to the
circle geodesic metric. Finite exact overlap, improved precision and source-tail
contraction provide no asymptotic signed saving.

## 6. Parity, prime marginals and joining obstructions

Preserve the #572 source-clock sign
$`s_n=(-1)^{\lfloor U_n+T_n\rfloor}`$. For $`n\ge2`$ this is the parity of the
$`(n-1)`$st fractional hexadecimal digit. Its full CRT factorization is

```math
s_n=(-1)^{n+\sum_m k_{m,n}+\ell_n+\varepsilon_n}=a_nb_n,
\qquad a_n=(-1)^{k_{p_A,n}}.
```

The complement $`b_n`$ retains all other prime powers, global winding, the clock and
the real-tail boundary. In contrast, $`f(t)=(-1)^{\lfloor16\{t\}\rfloor}`$ satisfies
$`f(U_n+T_n)=s_{n+1}`$. The corresponding epoch means differ by
$`(s_{2A}-s_A)/A`$, at most $`2/A`$. Discrete digit parity is the digit-group
$`h=8`$ character, not the single smooth real character $`e(8t)`$.

With both prime-sign fibers populated, the
[two-fiber identity](../research/2026-11-09/aphex_two_fiber_haar/PROOFS.md) is

```math
\beta_A^*=\frac{u_+(A)-u_-(A)}2,\qquad
\mathbb E_A[s]=\beta_A^*+m_At_A,\qquad
|\mathbb E_A[s]-\beta_A^*|\le|m_A|.
```

Here $`u_\pm=\mathbb E_A[b\mid a=\pm1]`$, $`m_A=\mathbb E_A[a]`$ and
$`t_A=(u_++u_-)/2`$. The balanced-prime estimate remains conditional on its stated
PNT/AP, exponential-sum and completion hypotheses; the fixed-Gram statement requires
$`p\nmid h`$. It pays the prime marginal, not $`u_+-u_-\to0`$.
The [odd-eight route](../research/2026-11-09/cayley_source_observer/BOUNDARY_PROOFS.md)
plus its boundary payments is sufficient for fair parity words and is weaker than
full normality. Its source-selected premise remains OPEN.

The [3/2 ratio fiber](../research/2026-11-10/basel_crt_omega_phasebridge/prime_archimedean/RATIO_FIBER_TORUS.md)
retains exact prime ratios and complete real winding. The
[2→3 joining dossier](../research/2026-11-10/basel_crt_omega_phasebridge/ratio_fiber_joinings/README.md)
constructs individually normal/Haar marginals with locked, nonproduct joint laws,
and a nonproduct joining with a selected mixed coefficient zero. Neither two Haar
marginals nor one vanishing mixed mode implies independence. A bound on this distinct
mixed fiber alone would not imply ordinary Weyl decay.

## 7. Hostile controls a proof must survive

| Control | What it rules out |
|---|---|
| Coherent same-forcing $`s=-x`$ | Source-blind decay: completed phase is zero, $`A F_h(A;s)\to1`$, $`D_N=15/32`$, $`\Omega_M=0`$ |
| Rational shift $`1/16`$ | Later phases do not authenticate a seed; reject it through $`Z_n`$ |
| Epoch-dependent p-integral PPP-08 | Identical selected prime history can have $`b=a`$, contrast 2, parity 1 and zero fitted loss |
| Factorial-sparse computable irrational | Productivity, Farey separation and complete cut identity coexist with nonnormal digits |
| Rational periodic orbits | Exact source-style computations and Fourier transport can preserve a non-Haar law |
| Positive additional-pole and matched-moment mutants | Finite samples, positive moments and bounded fixed points do not identify the original four-pole source |
| Correct local prime marginals, incorrect full winding | Prime Haar does not determine the real/CRT complement |
| Normal locked 2→3 orbits; nonproduct mixed-zero joining | Marginal uniformity and one mixed mode do not identify joint laws |
| False universal Haar contraction | Retained quantization/discrepancy controls forbid the claimed too-small remainder |
| Hexadecimal branch seams and omitted carries | Interval transport needs a common chart and complete integer lift |

The [Main XXIII archive](archive/PI_NORMALITY_FRONTIER_MAIN_XXIII_2026-11-11.md)
retains the earlier collision floors, Fejér, Galois, prime-clock, Gamma and carry
criteria with their exact references. Those tools remain available under their
original hypotheses. The [Gaussian-circle/primitive-character front](../research/2026-11-10/gaussian_circle_long_lag/README.md) supplies a
separate conditional anticlustering route; no source-attested long-lag saving is
silently imported from a geometric model.

## 8. Completed Weil remains a separate open program

The [completed prime–Archimedean packet](../research/2026-11-10/basel_crt_omega_phasebridge/prime_archimedean/WEIL_PACKET_PROOFS.md)
keeps genuine prime powers, the involution $`f^\sharp(x)=x^{-1}f(1/x)`$, valid smooth
test domains and Gamma/pole terms. Ordinary positive Hilbert overlap and the signed
completed Weil quadratic form are different objects. Positivity, even when supplied
conditionally by RH, gives no source-selected off-diagonal overlap decay.
Fake composite and matched non-Euler controls remain mandatory; no nontrivial zero
positions are construction inputs. **Universal completed Weil positivity and RH
remain OPEN.** See the [RH handoff](RH_HANDOFF.md),
[typed Gamma table](MAIN_XXII_GAMMA_OBSERVABLES.md), and
[Main XXIII tool atlas](MAIN_XXIII_TOOL_ATLAS.md).

## 9. Main XXV: the ladder below the canonical target

The statements of this section hold for **every real number** `ξ` (so for every seed and
every source completing to it). They prove nothing about π's statistics. Proofs,
falsifiers and audits: [innovation × arithmetic decoupling](../research/2026-11-11/innovation_arithmetic_decoupling/README.md)
(IAD, SWT, ZSC) and [frontier rungs](../research/2026-11-12/frontier_rungs/README.md) (LMF, RDT).

**Shell means and limit measures.** With $`z_n=\{16^n\xi\}`$ and integers $`B\ge1`$, put

```math
W_B(h)=\frac1B\sum_{n=B}^{2B-1}e(hz_n),\qquad
\nu_B=\frac1B\sum_{n=B}^{2B-1}\delta_{z_n},\qquad
M(\xi)=\{\text{weak-* limit points of }(\nu_B)\}.
```

$`M(\xi)`$ is nonempty, compact, connected, consists of $`\times16`$-invariant measures and
depends only on the completed point; normality is $`M(\xi)=\{\lambda\}`$ (LMF-01). A real
saving at mode $`h`$ on all large shells is the exclusion from $`M(\xi)`$ of the invariant
measures on periodic points $`p`$ with $`hp\in\mathbb Z`$ (LMF-02).

**The ladder** (LMF-03; every implication is strict, with explicit witnesses):

| Rung | Signed form | Digit form |
|---|---|---|
| R0 | $`\limsup_B\operatorname{Re}W_B(1)<1`$ | binary digit changes have positive lower shell density |
| R1 | $`\limsup_B\lvert W_B(1)\rvert<1`$ | no shell limit is a single fixed-point mass |
| (CH) | $`\limsup_B\operatorname{Re}W_B(15)<1`$ | hexadecimal digit changes $`d_n\ne d_{n+1}`$ have positive lower shell density |
| (CH$`_k`$) | $`\limsup_B\operatorname{Re}W_B(16^k-1)<1`$ | $`d_n\ne d_{n+k}`$ with positive lower shell density |
| normality | $`W_B(h)\to0`$ for all $`h\ne0`$ | — |

normality ⟹ (CH$`_k`$) ⟹ (CH) ⟹ R1 ⟹ R0. For the literal zero seed, (CH) is also a statement
about the literal carries $`\kappa_n`$ (ZSC-03). **For π all rungs are OPEN.**

**Thresholds in the canonical units of §5** (LMF-04, LMF-05; interval cost on $`[0,1]`$,
$`D(\nu)=W_1(\nu,Q\nu)`$):

```math
\limsup_B D(\nu_B)<\tfrac14\ \Rightarrow\ \text{R1},\qquad
\limsup_B D(\nu_B)<\tfrac1{60}\ \Rightarrow\ \text{(CH)},\qquad
\limsup_B D(\nu_B)<\tfrac1{4(16^k-1)}\ \Rightarrow\ (\text{CH}_k),
```

and the same with $`W_1(\nu_B,\lambda)`$ in place of $`D(\nu_B)`$; for prefixes,
$`\limsup_ND_N<15/256`$ implies R1 and $`\limsup_ND_N<1/256`$ implies (CH). The constants $`1/4`$
and $`1/60`$ are sharp for shells. The coherent control has $`D=15/32`$. Thresholds are
sufficient conditions; a finite set of shells below a threshold is not evidence.

**Necessary Diophantine cost** (ZSC-01, ZSC-02, LMF-03). A real saving $`\eta`$ at one mode
on all large shells forces

```math
\lVert16^m\xi\rVert\ \ge\ c\,16^{-\frac{2-\eta}{2+\eta}m}\qquad(m\ge m_0),
```

a restricted exponent strictly below 1 at the denominators $`16^m`$. No bound on the
irrationality exponent can supply it ($`v_{16}\le\mu-1`$, $`\mu\ge2`$): an unrefereed claim
$`\mu(\pi)=2`$, even if correct, yields no saving. The refereed record is
$`v_{16}(\pi)\le6.1033`$. The cost is necessary, not sufficient: explicit points have
$`v_{16}=0`$ and no saving. For algebraic irrationals the cost is paid (Ridout, ineffective)
and a positive density of digit changes is still not known.

**Restricted exponents** (RDT). From a linear form $`A\xi-B=I`$ the bound at denominators
$`g\,b^m`$ beats the unrestricted bound of the same form exactly by the $`b`$-adic imbalance
of $`A`$ over $`B`$. Rivoal (2007, import) gives
$`v_{16}(\log(16/15))\le0.8813`$; $`\log(16/15)=\sum_{n\ge1}16^{-n}/n`$ is a proper
zero-seeded element of the seven-dimensional period space $`V`$ of the source class
(ZSC-06), and the local extension to $`15\cdot16^m`$ gives a digit change in every large
shell for that element. For π, the families examined show no gain (observed), and the
effective base of the relevant logarithm series is $`\sqrt2`$ (the BBP point
$`x=(1\pm i)/2`$, $`|x|=2^{-1/2}`$) against the $`\ge12`$ used by the import. Not claimed:
that $`v_{16}(\pi)<1`$ is false.

**Source moduli** (ZSC-06). Sources $`(g,s)`$ with the gauge
$`(g-(16-z^8)h,\ s+\int_0^1h)`$ share the completed point and all phase statistics; seed,
poles, literal carries and seam are not gauge-invariant. In proper form the zero seed says
exactly that $`\pi/16\in V`$. A fixed zero-seeded rational source with positive
$`O(n^{-2})`$ forcing and complete census is coherent on every shell: no transfer using
only those properties can work.

**Kernel authority.** Thirty-three exact statements behind ZSC-02 (locality lemma), ZSC-03
(renewal lemma) and ZSC-06 (null relation) are checked in Lean 4.14.0 against the pinned
mathlib, with nine refuted mutants. No statistical or asymptotic statement is
kernel-checked.

Additional hostile controls a proof must survive: points with $`v_{16}=0`$ on the wrong
side of each rung (LMF-03); the two-digit run point (R1 holds, (CH) fails); the lift $`1`$
of the fixed point $`0`$ on the interval (the error in a provisional threshold of this
round); the null source and the hostile source of ZSC-06.

Resume with the [Main XXV handoff](MAIN_XXV_HANDOFF.md) and, for the full signed theorem,
the [Main XXIV handoff](MAIN_XXIV_HANDOFF.md): prove a genuinely source-derived signed
bound with all integer-epoch and all-mode quantifiers.

## 2026-11-15 follow-up: carry quadrature and calibrated source excitation

The [carry-quadrature assault](../research/2026-11-15/carry_quadrature_assault/README.md)
proves a finite source echo with a uniform nonzero response at logarithmic
delay, and a bounded reference decoder for the authentic fourth-root carry
phase. It also identifies the exact joint winding-residue/ending-sign cells
whose positive lower shell mass would imply R0. The inherited logarithmic
anti-lock rate is not improved. The original carry-density gate, R0, and
normality remain **OPEN**.

New controls preserve the global analytic zero pin and, for any chosen fixed
precision, all authentic source-clock bits, while changing the finite source
law and violating the carry gate. Thus the next signed estimate must retain
the literal four-pole arithmetic and the zero-selected real cofactor together.
The dossier includes an exact 32,768-index source probe and records the complete
carry-Haar normality equivalence separately from this single sufficient gate.

## 2026-11-15 follow-up: floor volumes and a sharp maximum-law certificate

The [floor-volume weaving dossier](../research/2026-11-15/floor_volume_weaving/README.md)
proves the exact finite inequality `d >= P(K=1)+P(J=K=0)-P(J<2,K<2)` for
the selected difference-residue gate. Uniform marginals and the square-root
maximum law imply `d>=1/16`, sharply even for continuous joint densities.
The literal source coordinates are `J_n=n mod4` and `K_n=[{U_n}]_4`, with
dyadic rational reduction. An eventual positive lower bound on those three
empirical masses would prove the current anti-lock target; it remains open.

The dossier also connects the slope sign `11,11,3,3` to Walsh/quadratic/Clifford
forms, gives a calibrated ordered Haar rotation model, and derives the actual
carry mask's `sech`/Gamma/Dirichlet-beta transform. These exact constructions
do not identify an auxiliary sampling law with the authentic BBP trajectory.
Explicit controls retain the entire maximum law while isolating the cofactor
marginal needed for the positive bound. No new asymptotic pi estimate is claimed.

## 2026-11-15--16 follow-up: three-count Hail Mary and exact exceptional set

The [three-count assault](../research/2026-11-15/three_count_hail_mary/README.md)
collapses the proposed budget to the signed clock/carry cells
`+(2,1)+(3,2)-(1,1)`. A periodic same-forcing changed-seed control has uniform
carry residues and density 1/2 but budget -1/4. Eight shifted/reflected
certificates sum exactly to the selected gate, removing an unnecessary fixed
clock orientation without proving the source density.

For the selected gate and these masks, raw-to-completed floor transfer now
has a deterministic error `ceil(B/(1+floor(log_16(64B^2))))/B` on every
integer shell. The bound uses matching values at residues 0 and 3, not rarity
of all raw borrows. Sparse-marker endpoints show its logarithmic order and
leading constant are sharp even for the exact four-pole tail.

The failed-gate endpoint set `E={beta:liminf_B d_B(beta)=0}` has exact
Hausdorff dimension 7/8. Its raw and completed definitions agree by that
transfer. Dense eventual-Thue--Morse controls in E have irrationality
exponent 2 and restricted exponent 0, so those approximation properties
and finite prefix correctness do not alone exclude the canonical point.

An explicit rational seed can prescribe any finite carry word while
preserving the literal forcing and arbitrary fixed dyadic depth, with
height at most `2^(L+4N+8)+1`. This refutes a seed-uniform bounded-potential
route, not an estimate using exactly zero seed. Conditional entropy
thresholds are sharp: the fixed budget costs more than 3.9794 bits per
hex digit; the selected event only needs a fixed all-limit margin above
3 bits, or separately above 1 bit per mod-four residue. No such original
source entropy premise is proved.

A frozen certified extension through 131072 passed all 32768 fresh integer
shells 32769<=B<=65536 at the inherited one-sided tolerance 1/32. This is
finite evidence only. The original three-count budget, selected carry
density, R0, and pi normality remain **OPEN**. The next task is a
source-specific exclusion of `pi/16` from E, or another genuine all-shell
signed estimate; the dimension statement itself does not perform it.
