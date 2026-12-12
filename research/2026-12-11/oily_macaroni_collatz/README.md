# Operation Oily-Macaroni · Collatz at a selected integer

**Research draft · December 11, 2026 · Collatz remains open.** The two unresolved cases are a nontrivial positive cycle and an orbit leaving every finite set. No randomization of the selected seed is assumed in the arguments about either case.

[Source reconstruction](PROVENANCE.md) · [Claims, counterexamples and proof dependencies](LEDGER.md) · [Validation and replay](VALIDATION.md) · [Initial questions](CONTRACT.md)

Use the shortened map $T(x)=(3^b x+b)/2$ with $b=x\bmod2$. At time $j$ write $A_j(x)=3^{s_j}/2^j$ where $s_j$ counts odd inputs before that date. For $a>1$ the normalized Green cost in the pinned reciprocal graph is $G_a(x)=\sum_{j<\tau_x}(T^jx/x)^a$ until first entry into $\{1,2\}$, infinite on any unpinned component. The following results use three different ways of approaching infinity.

## Second investigation · after drafts #884–887

[**Start with the results and dependency ledger**](ROUND2.md) · [Incoming papers](PROVENANCE.md) · [Execution receipts and the #884 parity correction](VALIDATION.md)

* [Strict peak law](GAINS.md). A large terminal integer can be a new record at least $G$ times some earlier starting label with frequency asymptotic to a positive constant times $G^{-2}$ in the specified growing range. The same coefficient holds within every fixed component. The ternary record law has local dimension $0.682479\ldots$ on [support of dimension $0.949955\ldots$](HORIZON.md). [Coupled observation](COUPLING.md) distinguishes the available relational modes from the energy actually observed in them.
* [Finite marked cells](OCCUPANCY.md), [component transfer](TRANSFER.md) and [timed descent](DESCENT.md) keep real scale, binary prefix, ternary class and the first-hit clock. The strongest marked range uses the [linear conductor proof](LINEAR.md). The weaker ranges and the operator results have separate derivations.
* [The full open Hardy interval](FLUX.md), [quadratic critical exponent](SHARP.md) and [fixed-vertex harmonic response](POINT.md) distinguish the possible fates of an individual input. [General parity separation](ROTATIONS.md), [effective complexity exclusions](WINDOWS.md), [consecutive records](RECORDS.md) and [jump-weighted pairs](SHELL.md) constrain the two unresolved cases.

The sections below describe the **first investigation**. Its finite estimates remain useful independently of the stronger results above.

## 1. Keep one integer in view

Fix a positive integer $x$. Take larger and larger **terminating** integers $n$ agreeing with $x$ to increasing precision in both bases 2 and 3. Put $S_a(x)=\sum_{j\ge0} A_j(x)^a$, following the ordinary parity bits even past the pins. [D1–D4](DIAGONAL.md) prove

$$
 \boxed{\text{all possible limits of }G_a(n)=[S_a(x),+\infty].}
$$

This is the extended interval, possibly the singleton at infinity. Each partial sum defining its lower endpoint is computable. There is no uniform finite algorithm here for deciding that the series converges. The proof uses the variance rail $(4^j-1)/3$ to terminate **any** prescribed finite journal in **any** input ternary class. A constructive continuation selects the remaining cost.

For $x=1,a=2$ the endpoint is $52/7$. The [receipt](diagonal.json) gives addresses agreeing through 37 places in each base whose costs are within $2\cdot10^{-9}$ of $52/7$, $10$ and $1000$. Thus the unregulated cost has no continuous extension from these terminating lifts to the paired arithmetic coordinates. This rules out a whole class of bounded normalized supersolutions.

Keep the regulator positive while taking those same arithmetic limits. The spectral measure now has a **unique** weak limit. Removing the regulator afterwards gives exactly $S_a(x)$. Write $\sigma_x$ for the original pinned spectral measure at the unit ket and $\sigma_x^\infty$ for the weak limit. For $x>2$ the two zero-frequency masses distinguish the logical alternatives.

| Future | $\sigma_x(\{0\})$ | $\sigma_x^\infty(\{0\})$ |
|---|---|---|
| Hits the pins | 0 | 0 |
| Enters a different cycle | Positive | 0 |
| Escapes | Positive | Positive |

[H1–H4](HOLONOMY.md) give the exact atom and show how a change of edge multiplier removes every positive cycle from a second kernel. Retaining a lap coherently instead of unfolding its visits changes its cost by $(1+q)/(1-q)$ where $q$ is the product of amplitude multipliers around the lap. [X1–X5](EXIT.md) recover the escape kernel through a monotone trace, finite inverse searches and a count of pairs that merge at a prescribed delay. This table is a theorem of implications. No positive example of either exceptional row is claimed.

**The obstruction is quantitative.** [Y1–3](FIBRES.md) combine the universal inverse fibre from #882 with the certified inverse estimate. For every weak component of the ordinary positive graph and every fixed input residue class modulo $2^m3^r$, there are at least $cX^{5/6}$ labels of that component in that class below $X$ for all sufficiently large $X$. The constant depends on the component and the marks. Even the convergence or divergence of each positive-power reciprocal sum is unchanged by restricting the component to the specified class. If any exceptional component exists it must share the entire paired arithmetic support of the terminating basin.

## 2. Charge the selected path for its actual constraints

* [F1–F3](FLOOR.md) bound the entire real correction to the multiplicative approximation before a repeat, uniformly in the horizon. With distinct odd inputs all at least $X$, its relative size is $O(X^{h-1}/\sqrt{1+\log X})$, $h=H_2(\log_3 2)$. If the floor is $2^{256}$, a ratio $2^K/3^m\ge1.001$ forces descent below the initial odd input. Here $m$ counts accelerated steps and $K$ is their total number of binary divisions. For the first $m\ge\log_2 X$ accelerated steps, the number of surviving simple starts in $[X,2X)$ with one prescribed terminal residue modulo $3^m$ is
  $$
  O\!\left(X^{h^2}/(1+\log X)^{(3+h)/2}\right).
  $$
  [SV-1–5](SURVIVORS.md) supply the killed word estimates, arithmetic lift counts, and stronger short-time bounds. The carry estimate for one source and the tail law for a random word have separate proofs.
* [P1–P5](PARALLAX.md) follow the rational periodic point of the current length-$p$ word as it moves. Its signed defect has a 2-adic unit source exactly at each lag disagreement. Before merger, a fixed number of disagreement intervals on a length-$L$ window with $p=o(L)$ and sublinear log starting height must cover at least $(\log_3 2-o(1))L$ dates. This concerns interval width, not the number of mismatches.
* [Q1–Q4](QUANTITATIVE.md) bound the number of bad dyadic lengths uniformly across admissible starts and shifts. For fixed source and shifts $1\le p\le N^\alpha$, $\alpha<1$, nonmerger through date $N$ requires $\gg_\alpha\log N\log\log N$ disagreements. The effective onset given is enormous. [CY-1–6](CYCLES.md) give finite thresholds and couple the lag's additive order to its disagreement count on a hypothetical primitive cycle. The growth order has precedents. See the comparisons before drawing novelty conclusions.

## 3. Compare the spectral experiments

| Experiment | Proved within the stated convention | Where the distinction matters |
|---|---|---|
| [Terminating basin](GREEN.md) | Zero lies in continuous essential spectrum even here | Removing exceptional components cannot restore a gap |
| [Unpinned weight $n^{-b}$](INVERSE.md) | Positive gap for $0<b\le5/6$ using a finite integer certificate, no such gap at $b=1$ | Component indicators need not belong to this space |
| [Pinned boxes](GREEN.md) with exterior leakage and [I3](INVERSE.md) | At $a=2$, $\lambda^{3/2}/\log^{11/4}(1/\lambda)\ll\nu_2([0,\lambda])\ll\lambda^{19/14}$ | The limiting measure has a finite first inverse moment. There is no uniform bound here on every finite-box inverse |
| [Infinite graph](EDGE.md) averaged at ordinary labels | Positive low-energy exponents $1/a$ at vertices and $2/a$ at edges, up to logarithms | Matching nonzero spectral data does not equate coordinate averages |
| [Uniform-label limit](LIMIT.md) | The paired regulated responses converge jointly to independent binary and ternary series even for the specified polynomially closing regulator | A selected label can behave differently. Compare D1–4 |
| [Autonomous action](ACTION.md) | Reversible history, a controller with work exchange, a source-derived quantum metric, and an explicit classical Einstein–Klein–Gordon solution | The rotor admits unbounded negative momentum. The folded mass is nonlocal and tuned. This supplies no physical fuel limit or quantum-gravity inference |

## First investigation targets and subsequent progress

**Escape.** In [X5](EXIT.md), let $B_{w,d}$ measure the contribution to a new height record $w$ from pairs that meet after $d+1$ steps. Prove $\sum_{w\le X} B_{w,d}=o(\log X)$ for one fixed $d$ and one $a>1$. X5 would then exclude escape. The current shell bound is polynomial. Try the following decomposition before estimating any averages. Group pairs by the common suffix's first return below the meeting label. For the group that stays above it, use F2's uniform carry bound and F3's narrow terminal intervals at fixed binary time. For the complementary group, charge to the new lower start and track multiplicity by the disjoint record columns of X2. A proof must sum over compatible binary times and record targets **without paying for a fresh arbitrary target at every cut**. This is the missing estimate. Counting independent futures of the pair fails immediately because the suffix is shared.

**Cycles.** [U4](ROTATIONS.md) now handles the bounded-order gap below. The order-sensitive bound Q4 is weakest at bounded order, including a near half-turn. Attack this remaining structure with the unequal-weight interval charge at several phases and the large-valuation-letter alternative CY-6. Retain the primitive denominator and test every proposed obstruction on the positive rational necklaces in [cycles.json](cycles.json). A proof also has to address cycles with no good approximate rotation at all.

**Transfer back to the original observer problem.** For the BBP complementary winding, repeat the D1 test before asserting that access to all finite marks implies a unique unregulated observable. That would require a source-specific lift or rigidity argument. No conclusion about the digits of $\pi$ follows from the Collatz odometer.
