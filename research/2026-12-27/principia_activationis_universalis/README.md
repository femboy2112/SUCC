# PRINCIPIA ACTIVATIONIS UNIVERSALIS
## Native computational shell activation, positive spectral coercivity,
## and the No Child-Atom Left Behind principle

Parent PRINCIPIA EXHAUSTIONIS CAUSALIS (EC), draft #1138,
`000656ce6a862ba5861cf370301ad854f121d9f5`.
Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
Additive packet; no inherited mathematical claims promoted without proof.
Universal activation is not universal termination.

### Author orientation

Leah's proposal: activate each integer at the same time, in shells
correlated to families of computational measures; "no child-atom left
behind". Inherit her encoding-first clarification from EC. The
mathematics is a positive mixture of actual marked histories and
finite cylinder-wise refinements, not infinite physical computation,
a quantum superposition or an assumption of simultaneous termination.
We prove exact coverage, quantization and spectral estimates, then
state explicitly the missing universal discharge estimate.

## AU-01. A proper activation filtration and positive normalized mass

Objects are source centered addresses k≥0, actual odd x=2k+1. Let

    ell(k)=floor(log_2(k+1)),
    I_l=[2^l−1, 2^(l+1)−2]∩Z,  l≥0,
    mu(k)=3/(4·8^ell(k)).

Each I_l is finite, nonempty, disjoint, cardinality 2^l, the union
is all k≥0. Shell mass is w_l=3/4^(l+1).
Geometric summation gives Σ mu(k)=1 and

    mu({ell>L})=4^(−(L+1)),
    Σ_k mu(k)(k+1)=7/4.

The latter is exact: mean k+1 in I_l is (3·2^l−1)/2, and
sum the two geometric series. Every individual source receives
strictly positive mass; this is a declared ensemble, not a natural
probability distribution on positive integers. Do not identify it
with 2-adic Haar measure or empirical randomness.

Additional computational shell labels may be any **total finitely
computable** invariant on the source/window, e.g. rail primitive,
initial growth run, target phase deck, marked prefix, or whether
phase-extraction threshold h is reached before the first root
(decidable by EC-02). Refine I_l by such labels. Each finite
partition retains every atom exactly once without changing measure.
For multiple partitions use their common refinement, not a sum
over overlapping families (which would double count). Unknown
whole-history reserve or stopping time is NOT a valid presumed
total shell compiler. An activation schedule can dovetail finite
l,n windows; the infinite ensemble is the well-defined limit of
finite sums, not an actually executed infinite number of operations.

Categorically, take the discrete category of source atoms with
their marked actual paths in the positive Collatz path category;
a shell assignment is a map on sources and its fibres form a
partition. Pushforward of the positive atomic measure is uniquely
defined by summing its fibre weights. Under refinement the fibre
measures push forward to the coarser partition exactly. Nothing
is removed from the underlying marked object; row projections only
discard information when explicitly declared.

## AU-02. Exact co-terminal rail compression, with raw marks retained

By EC-01 every common-future fibre is a unique rail
R^j(x), R(x)=4x+1, based at a least positive odd primitive x.
Put k=(x−1)/2. Its lift has

    k_j+1=4^j(k+2/3)+1/3.

Let l=ell(k). For j≥1 this formula yields
ell(k_j)=l+2j except when k+1=2^l, in which case ell(k_j)=l+2j−1.
Proof: if k+1=2^l then 4^j2^l−(4^j−1)/3 lies strictly below
4^j2^l but above half that power. Otherwise k+1≥2^l+1,
so the expression lies between 4^j2^l and 4^j2^(l+1).
In both cases the upper and lower bounds directly locate its binary
shell. This yields the exact infinite rail mass

    sum_(j≥0) mu(k_j) =
       (64/63) mu(k)  if k+1 not a power of 2,
       (71/63) mu(k)  if k+1 is a power of 2.

For any J≥1, its tail is (64/63) mu(k_J).
This is not an approximation or a finite truncation of the fibre.

Every lift has a reconstructible index j and exact first-letter
shift a+2j; for all subsequent chronological states the tails
coincide. The full word and each P,H,C,B,D are reconstructed
from these marks; EC's twisted phase (raised to 4^j) has identical
order. Thus for every n, q_n of IC agrees across the rail, including
n=0 (q_0=1). The soft observation can be summed exactly over the
whole rail using the above mass. Rooted-status indicators can
also be compressed; however first-hit time at the root itself
versus its nontrivial rail differs (0 versus 1), so finite-time
ground occupancies and timing-sensitive records cannot blindly
use the primitive's first-hit time. Retain and handle this exception.
Outside the root rail, the whole finite-time root occupancy agrees.

This is a mass-preserving quotient by immediate co-terminal
equivalence, not quotients of the graph by arbitrary equal heights,
and not a reduction of all computational components to one.
The infinite fibre still exists with its original source labels
and first-letter carries; no child atom disappears merely because
a particular observed quantity factors through its equivalence class.

## AU-03. Exact finite shell compiler: all children, not sampled seeds

For a formal word w use the SA/EC canonical deck
k=U+P t, k_n=W+H t, t≥0. Its legal source cylinder intersects
a shell [lo,hi]=I_l in the exact integer interval

    t_lo=max(0,ceil((lo−U)/P)),
    t_hi=floor((hi−U)/P).

The number of atoms is max(0,t_hi−t_lo+1).
This count is independent of real rounding or phase-angle
tolerance. Root occupancy for that word is exactly one if W=0
and t_lo=0, and zero otherwise: root requires W+Ht=0.
In contrast the phase depth d_n=log_3(H/gcd(H,B)) is constant
on the ENTIRE deck because P is a 3-unit and the carry is
shared. Do not conflate these two projections before sufficient
source-resolution depth.

At every node append positive valuations a. For fixed shell cap
X=2hi+1, IC-02 proves V_(n+1)≤2(n+1)+floor(log_2 X) on each
lawful child, so only finitely many a need be considered.
Keep precisely the children with nonempty interval; their source
sets are disjoint (valuation uniquely determined for each actual
source) and their union is the parent's source interval.
At a terminal layer n, the sum of all counts is exactly 2^l.
No source discarded for excessive growth or incomplete local
observation. This gives exact counts of root contact, entire
phase histograms and arbitrary fixed-word predicates by summing
whole cylinders, not individually walking each initial source.
Efficiency is not claimed uniform: sufficiently deep cylinders
can become singletons.

### Independent inverse-child compiler

Every positive odd target y divisible by 3 has no accelerated
odd children. A positive odd ternary unit y has the entire
preimage rail x_j=R^j(x_min) with x_min=(2^a y−1)/3,
a=1 if y≡2 mod 3 and a=2 if y≡1 mod 3; valuations a+2j.
For finite source cap X and chronological depth n,
all lawful intermediate states from sources≤X obey

    x_i ≤ (3/2)^i (X+1)−1.

Enumerate backwards from target 1 at depth n, taking every
child with x_i≤floor((3/2)^i(X+1))−1 at its particular
chronological index i. At i=0 this is exactly X. Each target
has its full finite rail portion at that layer; duplicates
cannot occur at the same layer because T is deterministic.
All resulting words are lawful and every source≤X hitting 1 by
n is included (root loop pads to n). A constant cap X at
all levels would be wrong: 7→11→17→13→5→1 leaves the source
cap and returns. Keep the chronological envelope and compare
against the forward deck compiler. Finite-depth No Child-Atom
Left Behind is now an exact census, not a claim of full eventual
root-basin coverage.

## AU-04. Quantized shell-wise reserve extraction and exact frontier mass

Let R(x)=sup_n d_n(x) be EC's extended reserve and define

    E_l(h)=# {k∈I_l : R(2k+1)≥h},  h≥1.

This is computable without a termination assumption. For a shell
cap X, stop at depth N=ceil(log_2(((X+1)/2)·3^h)).
By EC-02, every source still nonroot at N has extracted level h
by then (strict phase lower bound). To compute the count without
a per-seed scan, use AU-03's cylinder tree: stop the whole
cylinder the first time its common d_n≥h; otherwise refine
until N. Those that survive without threshold at N are precisely
the sources rooted before threshold. They are singleton root
cylinders: P≥2^N>hi, so t=0 and W=0. The first-threshold
cylinders form a prefix-free disjoint set. Every source
appears on either an extracted leaf or a rooted-before-level
leaf; keep the original w,P,H,C,B,D and integer interval.
This is a complete finite decision for each shell and each h.

Shell extraction mass is e_l(h)=mu_l E_l(h),
mu_l=3/(4·8^l). It decreases with h, and is a nonnegative
integer multiple of the atom weight. Thus

    e_l(h)<mu_l  implies e_l(h)=0,

which certifies all atoms in that shell rooted by the explicit
N, not just a majority or an averaged certificate. The counts
eventually stabilize for each finite shell because the sets
are nested on a finite domain (unknown stabilization time).
Limit E_l(infinity) counts nonrooted sources by EC-02.
The limit may be positive; stabilization does not force zero.

Define the global extraction mass E(h)=Σ_l e_l(h). For any
shell cutoff L, the exact finite computation yields

    Σ_(l≤L)e_l(h) ≤ E(h) ≤ Σ_(l≤L)e_l(h)+4^(−(L+1)).

It follows by monotone convergence of the decreasing indicators
under the probability measure that E(h) tends to the total
nonroot mass Delta. Collatz iff lim E(h)=0 iff every shell
has some finite h with E_l(h)=0. Any proof of a uniform
upper bound E(h) tending to zero would suffice, despite E(h)
being a mass average: the FULL SUPPORT measure is on the
countable positive source atoms, not a Haar continuum where
individual integer atoms are null.

For every h, EC's finite minimum-source frontier M_phase(h)
exists. Let l*=ell((M_phase(h)−1)/2). Then

    mu_l* ≤ E(h) ≤ 4^(−l*),

and a tighter upper bound uses the part of shell l* at and
above that minimum plus its tail. Lower bound is the minimum
source's own positive weight; upper bound is the full mass of
all shells at or beyond l*. Thus E(h)→0 iff M_phase(h)→∞.
If E(h)<mu_L for some h, all shells 0..L have zero extraction
and root within their explicit horizons. A sufficiently small
certified global bound can be converted into a finite individual
certificate, without exchange of fixed-source and moving-source
limits. None of these equivalences supplies that global bound.

## AU-05. Uniform shell-wise coercivity of low-phase survivors

IC-03 gives for each actual nonroot prefix d_n,

    3^d_n > 2^n/(k+1).

If nonroot d_n≤h (h nonnegative integer), then k+1>2^n/3^h.
The source must lie in a far-out shell. For X≥1 the total
mass of k+1>X is at most 4^(−floor(log_2 X)) ≤4/X^2;
for X<1 the trivial bound 1 suffices. Therefore the total
mass of low-phase nonroot aliases satisfies the unconditional
global estimate

    mu({x_n≠1, d_n≤h}) ≤ min(1, 4·3^(2h)/4^n).

In particular choose h=floor(eta n), any 0<eta<log_3 2:
the global low-phase alias mass tends to zero exponentially.
This holds for the actual deterministic ensemble, not a
random-independence estimate on valuations. It localizes all
surviving nonroot mass among rapidly deepening phases. It
does NOT bound the complementary high-phase mass.

### Paid moving aperture

On shells 0..L, k+1<2^(L+1). Choose the least m with

    3^m·2^n ≥ 3^n·2^(L+1).

If m≤n, then IC-03's moving aperture gives
3^m divides B_n iff x_n=1, for every such source.
Equivalently d_n≤n−m. For all sources define
P_(n,m)=Σ mu(k)1_(B_n≡0 mod 3^m).
Then, with m selected as above and m≤n,

    0≤P_(n,m)−G_n≤4^(−(L+1)),
    G_n=Σ mu(k)1_(x_n=1).

No root is excluded by this aperture; any false positive is
in the shell tail. Choose L=floor(c n) with 0<c<1 (m≤n
eventually), for an exponentially decaying error. The exact
native admission depth m is about
n log_3(3/2)+(L+1)log_3 2 with a ceiling. IC-07's
cost Theta(3^m) is still paid; this is not a free modulus.
This is a global uniformly accurate arithmetic projector even
for an unknown nonroot sector. It is detection, not a proof
that G_n→1.

## AU-06. Ensemble Gamma, holomorphic remainder and positive Abel strength

Use s=1 for the explicit probability mass above (other s>0
with finite mu-moment of (k+1)^s work as well).
Let f_n(k)=q_n(k)^−1, G_n as above, and F_n=Σ mu f_n.
Each f_n∈(0,1], so the source sum exists absolutely,
and from IC-04's same-source estimate,

    0≤F_n−G_n≤(7/4) 2^−n.

Let tau(k)∈N_0∪{infinity} be first root time, and

    A(z)=Σ_(tau finite) mu(k) z^tau(k),
    F(z)=Σ_n F_n z^n.

On |z|<1 exchange the absolutely convergent sums; then

    F(z)=A(z)/(1−z)+R(z),
    R(z)=Σ_n(F_n−G_n)z^n,
    |R(z)|≤(7/4)/(1−|z|/2),  |z|<2.

R is holomorphic there by locally uniform convergence.
A is analytic on |z|<1 and continuous on the closed unit
disk by uniform absolute convergence of the source sum.
We do NOT assume it extends across |z|=1: a global pole
may have more singular subleading behavior due to the distribution
of root-hitting times. The normalized Abel strength is

    lim_(r↑1)(1−r) F(r)=A(1)=1−Delta,
    Delta=lim_h E(h).

For r∈[0,1), the inference interval

    A(r)≤(1−r)F(r)≤A(r)+(7/4)(1−r)/(1−r/2)
    A(1)≥(1−r)F(r)−(7/4)(1−r)/(1−r/2)

is exact. All sources have positive weight. Delta=0 iff all
positive odd sources root. A nonroot atom has at least its
own weight as deficit; another atom cannot compensate since
root occupancy is bounded by one. This is No Child-Atom
Left Behind at the infinite ensemble level, a precise necessary
and sufficient certificate. It is not established that Delta=0.

**Meromorphic caution.** Even an abstract ensemble in which
every source roots with tau_l=4^l on shell l has A(1)=1
but A'(1−)=Σ_l w_l 4^l=infinity. This synthetic hitting-time
assignment is not asserted lawful Collatz; it demonstrates that
from positive mass and eventual discharge alone one cannot
conclude analytic continuation of A across 1. A sufficient
stronger condition is an exponential hitting-time moment
Σ_(tau finite)mu(k)r_0^tau(k)<∞ for some r_0>1.
No such bound is obtained here.

Apply authentic computational Gamma, order alpha>0 and rho=1,
to each soft history before summing, or to F_n afterwards.
At each finite n there are only finitely many convolution lags;
the weighted source sum is absolutely convergent and interchange
is exact linearity. Keep the marked per-source lanes P,C,B,D
and raw input q_n separately; the aggregate does not recover
those from one scalar. Gamma's generating multiplier gives

    lim_(r↑1)(1−r)^(alpha+1) Σ_n [Gamma_alpha F]_n r^n = A(1).

Coefficient version:
n^(−alpha)[Gamma_alpha F]_n→A(1)/Gamma_classical(alpha+1).
Proof: as in IC-06, the exponentially small R input contributes
O(n^(alpha−1)) plus an exponentially small tail. Each root
input is a step shifted by finite tau, so its Gamma response
normalized by n^alpha tends to 1/Gamma(alpha+1); uniformly
bounded by the unshifted positive step response. Dominated
convergence over source weights proves the claim, with zero
ground contribution from nonroot sources. This is native
Gamma normalization, not an extra source of positive mass.

Finite truncation: on shells ≤L, the omitted f_n or g_n mass
is at most 4^(−(L+1)), uniformly n; consequently the omitted
normalized Abel signal is at most that tail. For finite
chronological depth N also the omitted normalized Abel tail
is at most r^(N+1). These allow exact rational enclosure
of the normalized finite approximation for rational r∈[0,1).
Combining with the above lower bound for A(1), if its
complement upper bound is <mu_L, every source in shells ≤L
is rooted. No numerical guess or CI claim needed; direct
root certificates can also be extracted by actual replay.

## AU-07. Native Talisman shell quantization, costs and limits

After counting all marked paths with AU-03 or extracting AU-04
leaves, an unresolved count c_l is an integer 0≤c_l≤2^l.
Use an admitted bank ((3,m),) with 3^m>2^l. The native scaled
Talisman birth first_birth(3,m) admits the paired turn
c_l/3^m of that declared bounded operand. Its exact zero
is equivalent to c_l=0. At this point no shell's unresolved
children can vanish through modulo aliasing; a smaller bank
with 3^m≤2^l cannot guarantee this property. This readout
summarizes the verified marked counts; it does not produce
those counts independently or pay for derivation of ancestry.
The test compares native paired reads with the exact deck counts.
To read the rational finite soft mass itself one could clear
with 4·8^L·3^n for the chosen s=1, retaining the denominator
and all source rows, then pay a suitable bank for the bounded
integer. No general historical source admission budget assumed.

No Child-Atom Left Behind has two precise layers: finite
census completeness via exact disjoint child intervals, and
infinite positive mass exhaustion iff the extraction frontier
vanishes, equivalently iff all sources root. The first is
proved; the latter is the outstanding Collatz theorem.

Next discriminator: derive an actual uniform upper bound
E(h)=o(1) from the original-source generator/compensation
constraints, not from the low-phase alias estimate (that
suppresses only one sector). Alternatively produce shell-bound
h(l) from native ancestry, with E_l(h(l))=0, without first
running every seed until root or assuming a finite reserve.
Test on EC's arbitrary-depth near-root lifts, signed or moving
countermodels, root-rail timing exception, and shell weights
with deliberately omitted atoms. No inference from a finite
computed frontier to universal termination.
