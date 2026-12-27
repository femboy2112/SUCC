# Selected paths and the price of realizing a transport

**ASC-F1 to F4 · PROVED LOCAL.** These are deductions about actual source
restrictions, with two distinct open problems at the end. No priority claim.
[Integer certificates](../../observational_succ/ascensio_frontiers.py) and
[hostile controls](../../tests/test_ascensio_frontiers.py) accompany the proofs.

**Continuation.** [ASC-F6](SUFFIX.md) now classifies the first surviving Collatz gap for bounded ancestor tests. [ASC-F5](DECK.md) rules out fast simultaneous real and binary deck transport on nested blocks. [ASC-F7](JETS.md) and [ASC-F8](MIXING.md) give individual lower bounds at large depths.

The common question is whether a proposed comparison can be supported on
the original records with adequate capacity at both ends. For finite sets
with costs, an elementary weak duality rule is useful. If a value at record
$i$ is bounded by a residual $e_i$ plus charges
$\sum_j c_j w(P_j i)$, with nonnegative costs and each partial $P_j$
injective into a common finite target, the sum is at most
$\sum e_i+(\sum c_j)\sum w$. This follows by counting each target at
most once **per map**. For permutations, every target appears once, giving
actual couplings. Overlapping images within one map invalidate the bound
(two unit charges reaching the same unit target suffice). We build the
injections on the Collatz history. For BBP we calculate a local permutation
and bound the cost of a hypothetical simultaneous real one.

## ASC-F1. Several shifts of the same Collatz segment

The donor results are [Operation Macaroni Press IV, SA-7/8, #1120](https://github.com/femboy2112/SUCC/blob/c554a5ea4f73c1eae5705d030b99485785b92012/research/2026-12-26/principia_synthesis_arithmeticae/OCCUPATION.md)
and [RC-01, RC-07b, #1133](https://github.com/femboy2112/SUCC/blob/bc4842e993d3f777408fc4e7173265e68c1f486a/research/2026-12-27/principia_reservae_causalis/README.md).
We keep SA-7's dyadic tail and classical shortcut parity coding. In the
finite range we replace the single endpoint cutoff with five simultaneous
charges, each using a second target precisely where chronology guarantees
an unused slot. RC-07b gives a different, decaying bound as the floor grows.

Let $y_0,\ldots,y_m$ be any **distinct consecutive positive odd states**
of the accelerated map, all at least $X=2^b$. The first may be a
multiple of three. Write $S=\sum 1/y_i$ and
$A=\prod (1+1/(3y_i))$.

| Floor exponent | Uniform reciprocal bound | Uniform product bound |
|---|---|---|
| 70 | $S<149043106/10^9$ | $A<1051/1000$ |
| 75 | $S<121105696/10^9$ | $A<1042/1000$ |

### Why five ancestors enter the estimate

The first calculation in this investigation used only the information
that each noninitial state is a ternary unit. It left a possible crossing
gap of five. A parallel calculation also charged fixed forward odd lags
against the same selected history. The simpler certificate below retains
the five **incoming** steps, as suggested by the inverse support method
of [SA-6](https://github.com/femboy2112/SUCC/blob/c554a5ea4f73c1eae5705d030b99485785b92012/research/2026-12-26/principia_synthesis_arithmeticae/CROSSING.md).
The two exploratory calculations are superseded. Only the displayed
bounds from this certificate enter the ledger.

For $0\le d\le5$, let $v_d(y)$ be the smallest total valuation of
a legal $d$-step inverse path from the odd target $y$ back to an odd
ternary unit. Set it to infinity if none exists. For $d=0$ this costs
zero on units. At each positive depth take the minimum over $a\ge1$
of $a+v_{d-1}((2^a y-1)/3)$ for integral predecessors. Each such
predecessor is positive odd and executes the exact stated valuation.
These tests use only $y\bmod 3^{d+1}$. At a unit, one of $a=1,2$
makes the predecessor integral and at least one of that choice and
$a+2$ gives a unit, since the second predecessor equals four times
the first plus one. Thus $v_d\le4d$ on units, justifying the finite
search. A multiple of three has no nonempty inverse path.

Set $H(y)=243/2^{v_5(y)}$, with value zero for infinite cost.
For $i\ge6$ the actual input $y_{i-5}$ is a unit. By the exact
five-step product, with $D=(1+1/X)^{900}$,

$$
 \frac1{y_{i-5}}\le D\frac{H(y_i)}{y_i},\qquad H(y_i)\le243/32.
$$

The direction matters. This bounds an earlier reciprocal using
admissible incoming words. It imposes no rule that the cheapest one
is the actual history. Charge $S$ this way, paying separately at most
$6/X$ for the first input and last five odd states.

### The target capacity

Expand the segment through its last listed state using the shortcut
$z\mapsto z/2$ on evens and $(3z+1)/2$ on odds. Every state is
at least $X$. Repeated evens would give repeated odd states after
the same number of halvings. If an accelerated edge has valuation $a$,
the intermediate evens add $(1-2^{1-a})/y_{i+1}$ to the reciprocal sum.
Thus the entire expanded segment has reciprocal mass

$$
 B=2S-1/y_0-\sum_{i<m}2/(3y_i+1)
 \le (2-2X/(3X+1))S+1/X.
$$

For an odd state $y$ at shortcut time $t$, let $p$ be the integer with
$2916\cdot2^p\le y<5832\cdot2^p$. Call it low if $y<4374\cdot2^p$.
Between consecutive odds $y,y'$, the quantity $2^t y$ grows by
$3+1/y$. Consequently $t+p$ increases by at least one.
If **the later** state is low, it increases by at least two, since the
prior normalized mantissa is at least 2916 and $2916\cdot3/2=4374$.
For any fixed $g$, use targets $t+p-g$, adding $t+p-g-1$
precisely for low states. All these slots are disjoint for that $g$.
This gap calculation is essential to the second charge.

Use $g=0,14,28,42,56$, with weights $5/40,1/40,1/40,1/40,1/40$.
Apply only to $y_i<2^{900}$, $i\ge6$, discarding up to 899 final
shortcut positions. The corresponding earlier reciprocals cost at most
$899/X$. Then $b-12\le p\le899$ (with harmless extra coverage at the
top), and every charge lies on the segment.

### Exact upper certificate

Read the next $p$ parity decisions, starting odd. Each word specifies
one starting residue mod $2^p$, since lifting one bit changes the
current endpoint by an odd power-of-three factor, toggling parity.
After $j$ decisions with $k$ odd, the endpoint is at most
$3^k y/2^j+(3/2)^k-1$, by induction. In the low or high half
take $u=4374,5832$ respectively. Delete a path whenever
$(u2^{p-j}+1)3^k\le X$, which would put the endpoint below the floor.
The first step automatically clears the test for any actual input.

The exact product of corrections within the next $p$ shortcut
steps is again bounded by $D$. The reciprocal at $j=p-g$ is therefore at
least $2^j/(D3^k y)$. Its predecessor contributes at least half as
much for a final even decision and at least three halves for an odd
decision. Start each parity word at cost zero. For each charge add

$$
 \left\lfloor 40\, w_g\,2^j 3^{-k}
 (1+\mathbf 1_{\rm low}(1/2+\text{last bit}))\right\rfloor .
$$

If the resulting cost is $c$, the uncovered amount for $H(y)/y$
is at most $(H(y)-c/40)_+/y$ when actual charges are multiplied
by $D$. This uses one factor $D$ for the outgoing products in addition
to the one already used for the incoming path.

For each half-shell and word, at most one state per slot
$[q2^p,(q+1)2^p)$ is possible. Each half-shell has exactly two blocks
of 729 consecutive slots. The candidate integers in one block progress
by $2^p$, hence realize every residue modulo 729 once. Some may fail
other tests. Include them all for an upper bound. Replace $1/y$ by
$2^{-p}/q$. For each block, pair the largest values of $H$ with the
smallest $q$ by the rearrangement inequality, which applies also after
taking positive parts. This is a bound over permutations and does not
change the actual inverse path.

Let $E$ sum these residuals over admitted parity words.
`_histogram` appends either bit to counts indexed by $k,c$, shifting
the cost and dropping $c\ge304$ since $40\cdot243/32<304$.
Fields of $p$ bits suffice because there are only $2^{p-1}$ words.
For $p\ge200$ use the full residual at $c=0$ for every word with
$243\cdot3^k>4\cdot2^p$. Otherwise the terminal shift alone covers
$H$ (use the charge before rounding). This count is
$\sum_{k\ge k_p}\binom{p-1}{k-1}$ for the indicated threshold $k_p$.
When appending a bit the threshold stays or increases by one. In
the first case add the previous boundary count at $k_p-1$ to the
doubled count. In the second subtract the previous count at $k_p$,
where $k_p$ still denotes the old threshold. The tests check this
recursion against binomial sums and the packed arithmetic against
small literal parity trees. A second computation of all 729 costs
runs forward over all 15,504 five-part words of cost at most 20, with
the ordered carry and both possible initial units modulo three.

For completeness, above $2^{900}$ integrate the count below $u$
against $du/u^2$, overcounting the contribution of smaller states.
In each dyadic interval ending at $2^d$, $d=5h+i$, $h\ge180$,
$1\le i\le5$, shift by $5h$ shortcut slots. Allow $5h$ missing
terminal shifts. At weight $k\ge3h$, weighting each parity word by
$(3/2)^{k-3h}$ and allowing $2^i$ inputs per word bounds the
count divided by $2^d$ by $(3125/3456)^h$. Below this weight the
distinct shifted images are below $(2^i+1)27^h$ by the endpoint bound.
Summing in $i$, the tail is at most

$$
 R=\sum_{h\ge180}\left[5(3125/3456)^h+6(27/32)^h+5h/32^h\right].
$$

Combining incoming and outgoing estimates gives

$$
 S\le905/X+D(E+(243/32)R)+(9D^2/40)B.
$$

Substitute the displayed capacity and solve, with positive denominator.
`reciprocal_cap` evaluates the rational expression using the geometric
series and its derivative. Finally $A\le\exp(S/3)\le(1-S/96)^{-32}$.
The integer comparisons in `test_reciprocal_certificate` verify both
rows. These are finite certificates for uniform bounds, without any
table of checked orbits.

## ASC-F2. A restriction on the least exceptional source

If a least positive odd nonterminator $x$ exists, every later odd
state is at least $x$. At **all** cuts through the first repeat
(including the cut that repeats), apply ASC-F1 to the distinct inputs.
Write $P_n=2^{V_n}, H_n=3^n$. The exact ordered carry gives

$$
 1\le y_n/x=(H_n/P_n) A_n,\qquad
 A_n=1+C_n/(3^n x)<R_b,
$$
where $R_b$ is the table's product bound if $x\ge2^b$.
Thus RC's signed reserve obeys
$2n-V_n>n\log_2(4/3)-\log_2 R_b$.
For two strict crossings $P_i>H_i, P_j>H_j$ with $i<j$,
the ratio $2^{V_j-V_i}/3^{j-i}$ lies strictly between
$1/R_b$ and $R_b$. At both floors **all gaps 1 through 11 are excluded**, including the
five-step gap with valuation cost eight. Testing costs 1 through 23
suffices even through gap 12 since $2^{24}>2\cdot3^{12}$.
The first surviving pair on this test is (12, 19).
For a primitive cycle with minimum above the respective floor the
same product restriction holds for one traversal. Reusing it for
arbitrarily many laps is invalid. The floor assumptions are explicit.
No external stopping verification is presumed.

**Boundary.** There need not be any coefficient crossing on a given
prefix. The $k$ ones from $2^{k+1}-1$ illustrate this at every
length with varying sources. SA-3–5's [late cuts](https://github.com/femboy2112/SUCC/blob/c554a5ea4f73c1eae5705d030b99485785b92012/research/2026-12-26/principia_synthesis_arithmeticae/LATE_CUTS.md)
also defeat arbitrary fixed-lag tests based on a late word alone. The
[ancestor test](SUFFIX.md) now discards 31,222 words at (12, 19).
To handle all 602 survivors one needs more than a bounded comparison
from that suffix, for example the actual earlier ternary history. Even complete
crossing exclusion leaves the escaping branch to analyze.

## ASC-F3. Exact displacement law of the BBP binary deck

Use the [original machine](../../observational_succ/bbp_natural_carrier.py)
and [#981, TR-01 to TR-06](../../research/2026-12-21/principia_turris_radicalis/TURRIS.md)
at `9091b6aa954ce6e4298840d7fedd63324cd1da1e`, including its attribution
of the zero identity to #963 and the isometry to #960. Write

$$
 r(x)=\frac{120x^2-89x+16}{(2x-1)(4x-1)(8x-7)(8x-3)},\quad
 U_0=0,\quad U_n=16U_{n-1}+r(n).
$$

On $\mathbb Z_2$ the steady clock $F(x)=\sum_{i\ge0}16^i r(x-i)$
is the inherited surjective isometry with $F(0)=0$, hence
$F(n)=U_n$ for ordinary nonnegative times. The exact increment
$J(x)=F^{-1}(F(x)+1)$ forces a unique lag $h(x)=J(x)-x$.
This lag is odd. At depth $k$ **every** time correspondence
incrementing that binary clock by one must have displacement congruent
to $h(n)$ modulo $2^k$.

**Result.** There is one critical address $c$. In each shell
$v_2(x-c)=j\ge0$ the lag values form one ball of depth $2j+5$
at distance $2^{-(2j+2)}$ from $h(c)$. Each of its two equal halves
maps bijectively and uniformly onto this same ball.
Consequently the fraction of all lag residues needed for full coverage
on a complete depth-$k$ time block tends to **1/24**. Even a dictionary
chosen after seeing that block covers a vanishing fraction of times
if it uses $o(2^k)$ lag residues.

### Proof from the signed four poles

Use $v=v_2$, with $v(0)=+\infty$. The Taylor coefficients $a_i$
of $F$ at zero satisfy

$$
 a_1\text{ odd},\quad v(a_2)=1,\quad v(a_3)=2,\quad
 v(a_i)\ge i-1\quad(i\ge4).
$$

Indeed at **any** binary integer center each reciprocal denominator
factor expands geometrically with its degree-$i$ coefficient divisible
by $2^i$. The quadratic numerator has leading coefficient 120.
At zero the first three positive-degree coefficients of $r$ are
$1427/441,107650/9261,8064740/194481$.
Later chronological terms gain at least four powers of two. These
bounds justify uniform expansion, translation and differentiation
on the whole binary ring.

Put $G_u(x)=F(x+u)-F(x)$ for odd $u$. Its linear coefficient
has valuation at least two, its quadratic coefficient exactly two
(from $3u a_3$), and all higher coefficients at least four.
For the cubic coefficient use $4u a_4$ plus terms of degree at
least five in the original series. All these bounds persist on
recentring. Thus

* $v(G_u(y)-G_u(x))\ge v(y-x)+2$.
* $v(G'_u(y)-G'_u(x))=v(y-x)+3$ for distinct inputs, by the
  linear term of the derivative.
* $F'(x)\equiv a_1\pmod 8$, since
  $2a_2x+3a_3x^2\equiv4(x+x^2)\pmod8$.
  Also $v(F'(y)-F'(x))\ge v(y-x)+2$.

Since $G_{h(x)}(x)=1$ and changing the lag is isometric,
$v(h(y)-h(x))\ge v(y-x)+2$. Hence
$d(x)=G'_{h(x)}(x)$ takes values in $8\mathbb Z_2$ and
$v(d(y)-d(x))=v(y-x)+3$. The perturbation from changing the lag
has valuation at least $v(y-x)+4$. The isometry $d/8$ is onto
by permutation of every finite quotient. Its unique zero is $c$.

In shell $j$, $v(d(x))=j+3$. For $v(y-x)\ge j+2$
the linear term of $G_{h(x)}$ at $x$ strictly dominates all
higher ones. The isometry in the lag therefore gives

$$
 v(h(y)-h(x))=v(y-x)+j+3.
$$

Each of the two balls of depth $j+2$ inside this shell thus maps
onto a ball of depth $2j+5$, again by finite permutations after
rescaling. To see why they coincide, expand $G_{h(c)}$ at $c$.
The constant is 1, the linear term zero and the quadratic coefficient
has valuation two. Writing $x-c=2^j z$ with odd $z$, the
difference from 1 has valuation $2j+2$ and is constant modulo
$2^{2j+5}$ across the shell. Indeed odd squares agree mod 8, the
cubic term has valuation at least $4+3j$ with an extra bit in
differences of odd cubes, and degree four and higher terms have
valuation at least $4+4j$ with an extra bit in differences too.
To convert this difference to the lag correction, divide its negative
by the difference quotient of $F$ at $x+h(c), x+h(x)$.
This unit is $a_1$ modulo 8 by the derivative bound and the fact
that the arguments differ by a multiple of four (the second Taylor
coefficient is even). This proves the asserted common image and
separation of shells.

### Exact finite cost

At depth $k$, each $j$ with $2j+2<k$ contributes
$2^{\max(0,k-2j-5)}$ distinct residues, sharing $2^{k-j-1}$
inputs equally. The remaining critical ball contributes just one
residue. This is `lag_profile`. Summing the largest multiplicities gives
the sharp capacity for a finite lag dictionary. Dividing the support
count by $2^k$ gives the limit $\sum_{j\ge0}2^{-2j-5}=1/24$.
For any fixed number of initial shells the multiplicities there are
bounded as $k$ grows. The omitted shells after the first $J$
have total mass $2^{-J}$. This proves the vanishing-coverage claim.

**Guard.** Depth four permits only lags 1 and −3 modulo 16. Already
$U_1-U_0=47/15$ differs from 1 on the real first cover.
The entire law concerns an admitted local increment. It neither charges
an arbitrary real correspondence for an unrequested binary lift nor
provides the missing real carry comparison. By TR-05 the full
binary lift cannot even preserve ordinary positive time.

## ASC-F4. Real deck error forces chronological dispersion

On the normalized circle use $u_n=U_n/16\bmod1$ for $1\le n\le N$.
Let $P$ be any permutation of those times, and let $\beta$ be the
mean circular distance from $u_{P(n)}$ to $u_n+1/16$. Partial
bijections extend at cost at most half the omitted fraction. Define
$z_n=16^{n-2}\pi\bmod1$. The BBP identity and the literal
[positive tail bound](../../observational_succ/duck_bbp_fourier.py)
give $d(u_n,z_n)\le1/(16(8n+1)^2)$, with sum below $1/640$
by telescoping as in `bbp_shadow_sum_budget`. Set
$e=\beta+1/(320N)$. Then $P$ on the true $z_n$ costs at
most $e$, with no digit-boundary assumption.

Let $\mu$ be the empirical distribution of the $z_n$, $m$
circle Haar and $W=W_1(\mu,m)$ in the circle metric. The deck
coupling gives distance at most $e$ to the translate by $1/16$.
Averaging all sixteen translates costs at most $4e$, the mean
shortest cyclic distance in steps times $e$. This averaged measure is
the uniform inverse-image lift of $16_*\mu$, where $16_*$ denotes
pushforward by multiplication by sixteen. Uniform lifting contracts
Wasserstein distance by at least a factor of sixteen, since each
coupled pair can lift along the shortest arc from each preimage.
Haar is fixed by that lift. The literal time shift costs at most
$1/(2N)$ by coupling all but two endpoints identically. Therefore

$$
 W\le4e+(W+1/(2N))/16,\qquad W\le(64e+1/(2N))/15.
$$

For any integer $L\ge1$ and $0<t<1/16$,

$$
 \frac{\#\{n:|P(n)-n|\le L\}}{N}
 \le \frac e t+8Lt+\frac{2W}{t}\sum_{\ell=1}^L(16^\ell-1).
$$

Indeed discard errors larger than $t$ at cost $e/t$, ruling out
fixed points among the good ones. For each signed displacement
$\pm\ell$, the earlier member of the pair must have
$(16^\ell-1)z$ within $t$ of $\pm1/16$. For each sign and lag
the assignment to that earlier time is injective. Majorize this event
by a tent with plateau of radius $t$ and support of radius $2t$.
It integrates to at most $4t$ under Haar since a nonzero integer
multiplier preserves Haar. Its Lipschitz constant is at most
$(16^\ell-1)/t$. Coupling $\mu$ to Haar proves the bound.

In particular a successful real lift must escape **every fixed lag
window in density**, strengthening the positive lower fraction outside
each window in TR-06. Even growing windows have negligible mass if
$L16^L e\to0$, by taking $t=\sqrt{16^L e/L}$. This needs no
binary admission and applies to any Gamma-decoded or prime-adaptive
proposal retaining the same times and signed real carry.

### Gamma and Talisman on the same block

**TESTED MODEL.** For $N=2^k$, $k\ge4$, a binary increment at
depth $k$ determines a unique permutation of $1,\ldots,N$.
Its cost $\beta$ is exactly the mean circular change of the TL-02
turn $(U_n-(U_n\bmod 16)_{2})/16\bmod 1$. Indeed the subtracted
binary residue changes by one modulo 16. This is a mathematical readout
on the known rational lift, with no free measurement assumption.
`deck_block_error` computes it by the unwrapped machine. The test
recomputes $U$ by $\Gamma_1$ at $\rho=16$ on the four signed
poles, constructs a separate inverse table and compares the direct real
deck cost. At each depth 4 through 7, $1/4<\beta<27/100$ exactly.
At depth 8, $\beta>27/100$ already refutes extension of that band.
These examples cannot establish or refute asymptotic cancellation.

### What remains open

Arbitrary readout matching admits a converse even with a fixed-depth
binary increment. Conditional on normality, each time class modulo
$2^k$ has Haar real phase. Indeed its limiting measures along any
common subsequence are invariant under multiplication by $16^{2^k}$,
and average to Haar. Haar is ergodic for that map (Fourier coefficients
of invariant square-integrable functions vanish off zero), hence
extreme. The tail bound transfers the assertion to $u_n$.
For each fixed $k\ge4$, pair each time class to its forced deck
class and match real bins translated by $1/16$, using increasingly
fine partitions into multiples of sixteen equal bins. For each fixed
partition the unmatched fraction tends to zero. Diagonalization permits
slowly increasing precision in both coordinates. Thus arbitrary matching
has no independent proof value here. The constructive target is an
estimate $\beta=o(1)$ from the actual four-pole arithmetic. Testing
the critical shells of ASC-F3 against that terminal cost retains the
common time labels and gives a falsifiable next experiment.

Collatz requires a cheaper lawful source reaching the same state, or
another argument forcing a descent. BBP requires asymptotically
counting-preserving arrows inducing a specified translation. Capacity
bounds constrain both problems. They do not turn a formal inverse into
a positive execution or a locally perfect displacement into a real
translation. Both global problems remain **OPEN**.
