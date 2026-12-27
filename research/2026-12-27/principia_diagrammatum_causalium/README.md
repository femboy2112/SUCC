# PRINCIPIA DIAGRAMMATUM CAUSALIUM
## Native arithmetic Feynman rules, virtual-pole interactions and closed-diagram rigidity

2026-12-27. Additive research child of **PRINCIPIA OCCUPATIONIS SINGULARIS**
(#1148, a046da6b503a246647bf15f46e8495451b0b5b64). Actual positive odd
accelerated Collatz, three-place marked history, all carry retained. No
main merge, no quantum field theory or universal Collatz claim.

**Leah's probe:** the integer object moves through a carrier whose virtual
poles appear to exchange virtual particles with it. The faithful
reconstruction is a diagram calculus of source-tagged affine arrows,
with free rails, discharge vertices, exact gates, chronological Gamma,
and Talisman compatibility. A virtual line denotes a *term in the exact
arithmetic evaluation*, not a particle, independent physical energy, new
source, or a summation over fictitious performed histories.

![Actual odd-state line and discharge source diagrams](diagrams.svg)

## DG01 — Category, two coordinate charts, and the free rail

Let \(X=2\mathbb N+1\) denote positive odd integers, including 1. On
the same marked source define \(T_k(x)=(3x+1)/2^k\),
\(k=v_2(3x+1)\ge1\). The graph has an object for each realized state
at a marked source and epoch; its chronological path category has
actual edges labelled by k, full source coordinates and carry, with
identity the empty history. Composition sews only co-terminal,
source/epoch-compatible paths. Equivalently its paths are a free
composition of these *lawful* generators; the universal property is
that any assignment of a target object and arrow to each graph object
and edge extends uniquely to a functor preserving identities and
concatenation. A partial branch on all x has domain
\(D_k=\{x:v_2(3x+1)=k\}\); a formal word without its domain is not an
actual arrow. The marked converse/localized object of Ascensio is
distinct from the forward performed category; algebraic inversion is
not automatically a performed inverse.

Use the two chart coordinates

    u = x+1,           w = x+1/3 = u-2/3,
    k = v2(w),        x' = (3/2^k)w,
    u' = a_k u + b_k, a_k = 3/2^k, b_k = 1-2^(1-k).

Here -1 is an actual fixed point of the algebraic k=1 branch and a
virtual center for positive orbits; -1/3 is the singular valuation
center in the binary place, with no finite k at the center itself.
The second chart is rational, but -1/3 is **not** a point of Z_3.
The symbol w in the ternary chart is in Q_3, not assumed integral.

If k=1 then b_k=0. Conversely v2(x+1)>=2 iff k=1 (use
3x+1=3u-2). Write x+1=2^a 3^c e with e coprime to 6. A free
edge decreases a by one and increases c by one, retaining e. At a=1
there is a genuine k>=2 discharge, followed by a new a',c',e'.
The latter are determined by the whole affine numerator; they are
not independent draws. At a discharge y=T_k(x), y mod 3=2^(-k),
hence c'>0 iff k is odd. The exact nonresonant/resonant phase
formula of RF and Newton common-source compiler further determine
c'; this statement does not assign a ternary integer to -1/3.
No finite positive integer can stay on a free rail forever.

The rational affine representation sends a word to the product of

    M_k = [[a_k, b_k], [0,1]]

acting on column (u,1). Rational diagonal embedding gives the same
matrix in R, Q_2, Q_3, wherever the corresponding gated readout is
defined. This representation forgets the source/chronological
occurrence (so it does not replace the marked category). It is not
Abelian: words (1,2) and (2,1) give the same linear part 9/8 but
different translations 1/2 and 3/4. Both have positive integer
cylinders, but not the same source cylinder. No commuting of raw
Collatz edges is justified.

## DG02 — Exact diagram Feynman rules and the carry cocycle

For a word k_0,...,k_(n-1) put

    V_j = sum_{i<j} k_i, P_j=2^V_j, Q_j=3^j,
    C_0=B_0=0,
    C_(j+1)=3 C_j+P_j,
    E_j=P_j(2^k_j-2),
    B_(j+1)=3 B_j+E_j.

Then for every admitted source x_0,

    P_j x_j = Q_j x_0 + C_j,
    P_j (x_j+1) = Q_j (x_0+1)+B_j,
    B_j = C_j+P_j-Q_j.

The first identity follows by substituting the branch; shifting
proves the second and third. Induction gives full chronological
propagation:

    u_n = (Q_n/P_n)u_0 + sum_{j<n} b_k_j prod_{j<i<n} a_k_i.

**Rules.** External integer line attaches to its executed source/epoch.
Each directed segment j->l has multiplier \(G(l,j)=\prod_{j\le i<l}a_{k_i}\).
A one-leg discharge insertion at j->j+1 has amplitude b_k_j, or
equivalently integer numerator E_j at its specified denominator P_(j+1).
Free edges have no insertion. Carry paths sum after transport to a
common endpoint. Loop identification requires exact equality of source
and target, not only equality of a rank or phase. Every edge must pass
the source/port gates of DG03.

Pass to the interaction picture (inverse propagation):

    gamma_j=P_j/Q_j,
    d_j=gamma_(j+1)*b_k_j=E_j/Q_(j+1),
    W_j=gamma_j(x_j+1),
    W_(j+1)=W_j+d_j, W_0=x_0+1.

All d_j>=0; d_j=0 exactly when k=1. In this transported frame the
carry insertions lie in the additive group (Q,+); W_n is a sum, not a
replacement for the ordered history. For a segment let g be its inverse
propagator and D its sum with locally reset gamma_0=1. Chronological
sewing law is

    (g_alpha,D_alpha) then (g_beta,D_beta)
        = (g_alpha*g_beta, D_alpha+g_alpha*D_beta).

Associativity follows from the distributive law, identity (1,0).
This is the affine semidirect product / multiplicative-clock
one-cocycle. It proves precisely where the Abelian object lives:
the additive carry fiber *after specified transport*; the affine
semidirect product itself remains noncommutative. The executable
representation checks both bases, preserving the original occurrence
tags through the actual source record. Independent abstract orderings
of virtual lines are not additional computed histories.

On 7->11->17->13->5->1 the executed ranks are (1,1,2,3,4).
The first two edges have zero vertex, then

    (d_0,...,d_4) = (0,0,8/27,32/27,1792/243)
    W_5 = 8+sum d_j = 4096/243.

This is a literal positive source, not a fitted schematic.

## DG03 — Admissibility: Newton gating and native Gamma/Talisman sewing

For a fixed word, the formal numerator is integral and the exact
source cylinder is

    x_0 = t + 2 P_n q, q>=0,
    t = (P_n-C_n) Q_n^(-1) mod 2P_n, 1<=t<2P_n.

Indeed the condition says that the final state is odd in Z_2.
Starting from that odd endpoint, inverse edge
\(x=(2^k y-1)/3\) is odd in Z_2 and v2(3x+1)=k exactly. Backwards
induction gives all intermediate odd 2-adic states. The forward
formulas from x_0 have denominators powers of two only, so the
2-adic integrality is integer integrality; positivity follows
from the forward positive affine branches. Thus the full word gate
is necessary and sufficient, including all intermediate valuations.
No endpoint-only scalar with C erased supplies this gate. Newton
inverse computes Q_n^(-1) mod 2P_n by precision doubling. At each
prefix the same q-source is retained and nesting follows from
the equivalence. The empty word has t=1, P=1.

The ternary endpoint is simultaneously

    x_n = y_t + 2 Q_n q,  y_t=(Q_n t+C_n)/P_n,
    x_n == P_n^(-1) C_n mod Q_n.

The binary source digit and ternary endpoint cell are linked by the
same quotient q. No product of independent new ternary choices can
replace this ledger. In the completed product Haar *reference* on odd
Z_2 times Z_3, the binary word has mass 2^-V_n and the ternary endpoint
given that word is Haar on its displayed coset (pushforward of the
original Z_3 coordinate under multiplication by Q_n/P_n).
The conditional law is not a temporal law of a fixed integer, and
successive ternary endpoints retain their past digits. There is no
claim about a selective law under arbitrary finite observer conditioning.

**Authentic Gamma.** The existing chronological filter
\(\mathcal G_{s,\rho}\) on finite tapes has at s=1 geometric
kernel rho^j and inverse s=-1 first difference. Accordingly:

    (C_1,...,C_n)=G_(1,3)(P_0,...,P_(n-1)),
    (B_1,...,B_n)=G_(1,3)(E_0,...,E_(n-1)),
    (gamma_0,...,gamma_n)=G_(1,2/3)(1,d_0,...,d_(n-1)),
    (W_0,...,W_n)=G_(1,1)(x_0+1,d_0,...,d_(n-1)).

The inverse filters reconstruct the exact tapes, including zero free
slots. Other finite Gamma shapes can be applied and inverted on these
same tapes, but are not additional physical propagators or analytic
proofs. The integer lanes P,Q,C,B,E,V,k, source residue and output
ternary cell are read by the authentic Talisman masked-seam port with
a declared sufficient aperture; the rational d is their *ratio*, not
a sign inferred from lossy residue data. PP-word replay and Gamma
completion must agree on the actual states. The native macro interface
calls OS.source_reserve -> DC.actual_history -> IC.native_history,
recovers the executed word k=(1 repeated ell-1, r+1) for each
completed block, joins all native Newton mark cells and marked
Gamma/Talisman bilateral seams at the **same actual endpoint**.
No canonical head's virtual extra phase is counted as actual time.

One can also use gated pullbacks on functions on X:

    (K f)(x) = sum_{k>=1} 1_{D_k}(x) f(T_k(x)).

For a finite word the corresponding ordered product of gate operators
has at most one nonzero branch on each actual x. Iterating this sum
is exact as a pointwise finite evaluation (one surviving word per x
at fixed length); it is not a probabilistic path integral, and there
is no infinite sum over simultaneously realized integer paths.
Dropping the gates would produce formal ghost histories.

## DG04 — All-order chronological jet diagrams

On a fixed word's congruence cylinder the affine formula has a unique
polynomial continuation in the rational chart. Its jets mean these
polynomial observables, not derivatives of a globally discontinuous
valuation-selected function. On monomials u^m every local vertex
transports

    (a u+b)^m = sum_{l=0}^m binom(m,l) a^l b^(m-l) u^l.

The representation on degrees 0 through m is triangular;
\(J_m(F\text{ then }G)=J_m(G)J_m(F)\) acting on the vector of
monomials. The coefficient is a multiplicity for selecting l
propagating and m-l source legs. Equivalently the exponential
generating observable is transported by
\(\exp(t(au+b))=\exp(tb)\exp(at u)\).
The affine one-particle matrix's upper triangular interaction has
square zero after diagonal transports; this terminates multiple
insertions into a single affine leg, **not** the symmetric powers.
The latter contain genuinely multiple carry insertions.

In the Gamma interaction frame the full generating observable is

    Z_n(t)=exp(t(x_0+1)) prod_{j<n} exp(t d_j).

The exact coefficient evaluated as the m-th derivative at t=0 is

    W_n^m = sum_{i_0+...+i_n=m} m!/(i_0!...i_n!)
             * (x_0+1)^i_0 * prod_{j<n} d_j^i_(j+1).

This is a complete rooted multileg/forest expansion, with no omitted
carry or cancellations hidden by a scalar count. For example, at
second order its cross-vertex term is 2 d_i d_j, i<j, and both the
source-vertex products and self terms remain. Use dynamic binomial
convolution to evaluate the multiplicities instead of enumerating
exponentially many diagrams. No claim of a Wick/quantum vacuum
expectation, functional integral or physical renormalization.
Matching a terminal value constrains all jets of this *fixed affine
continuation* once the slope is known; different hidden marked
histories can still share a coarse report. These jet observables
alone do not prove retrospective injectivity of discarded provenance.

## DG05 — Closed diagrams: exact rational ghost and integer gate

![Rational ghost loop versus root loop](loops.svg)

Take any nonempty formal word, P=2^V, Q=3^n, C>0. Since P!=Q,
its unique formal closed state is

    x_* = C/(P-Q),    u_* = B/(P-Q).

The second agrees with x_*+1. P-Q is odd and prime to 3, and C is
odd (P_0=1, subsequent P_j even). Thus the rational fixed state is
odd in Z_2, integral in Z_3. Reverse the word from this odd endpoint:
all intermediate rational states are odd in Z_2 and each rank gate
is exact. Since the denominators initially prime to 6 and the
chosen powers of two cancel by this gate, the intermediate
denominators are also prime to 6. For P>Q the state and all its
forward intermediate states are positive, a genuine rational
cycle; for P<Q the fixed state is negative. The word can be realized
as a *positive integer* closed diagram **iff**

    P>Q AND (P-Q) divides C.

The proof is both directions by the exact source gate; if x_* is a
positive integer, each forward step is an actual accelerated step.
Period might divide the word length; primitive closure requires
separate minimality.

This exposes the precise global obstruction. Positive rational
ghosts need neither perturbative singularities nor violations of
2-adic branch rules. E.g. the word (1,3) has P=16,Q=9,C=5:

    5/7 --k=1--> 11/7 --k=3--> 5/7.

The loop passes the exact 2-adic gates and lies in Z_3 and R_+ but
fails integer divisibility. A missing prime outside 2,3 is carried
in its denominator. The root word (2) has P=4,Q=3,C=1, passes
all gates, and returns 1. All-one word closes at -1 (not positive).
These are concrete constraints, not a rank-resonance exclusion of
all cycles. By rationality, all-prime integrality would characterize
integer membership, but checking only the 2,3 gates cannot supply it.

**Fixed-source repeated-word rigidity.** If an odd positive integer
x differs from x_*, after t genuine repetitions its displacement
from x_* equals (Q/P)^t(x-x_*). Every repeated endpoint and x_* are
odd in Z_2, hence the displacement has valuation >=1. Therefore
t <= floor((v2(x-x_*)-1)/V). This is a finite exact ceiling for
each specific word and fixed source that is not its rational
closure, extending the earlier normalized-mark repetition bound
to actual accelerated words with all carries. It is not a uniform
ceiling over an evolving word family. If x=x_*, the integer
divisibility test above applies and the word repeats indefinitely.
The fixed source could wander through unboundedly different words.

## DG06 — Native positive discharge charge: exact Gamma and reserve sum rule

Let RC/OS ordinary product
\(A_j=\prod_{i<j}(1+1/(3x_i))=1+C_j/(Q_j x_0)\).
Then \(\gamma_j x_j=x_0 A_j\).
Our *actual diagram insertion* d_j is not the prior rank impulse
\((k_j-1)\gamma_j\). Instead the return-line vertex gives exactly

    d_j=gamma_(j+1)-(2/3) gamma_j
       = ((2^k_j-2)/3) gamma_j
       = (1-2^(1-k_j)) gamma_(j+1).

Thus on a discharge k>=2,

    (1/2) gamma_(j+1) <= d_j < gamma_(j+1).

This is a genuine and selective two-clock transfer: the charge of an
interaction is controlled on its **receiver** (outgoing integer
line), not the incoming generic rank-impulse observer. The ratio
d_j/((k_j-1)gamma_j) is unbounded across large valuations.
E.g. even k and x=(2^k-1)/3 gives a genuine single-step source to 1,
d=(2^k-2)/3. It also shows that a source-independent depth bound
for normalized incoming vertex mass is impossible: all nonzero
vertex mass lies at an arbitrarily deep incoming -1/3 cell. The
source changes with k, so it does not refute fixed-source exclusion.

Summing the exact recurrence and ordinary RC telescope gives

    D_[m,n) = sum_{m<=j<n} d_j
            = (1/3)sum_{m<=j<n} gamma_j+gamma_n-gamma_m
            = x_0 (A_n-A_m)+gamma_n-gamma_m.

In particular W_n=x_0 A_n+gamma_n=x_0+1+D_[0,n).
This is a positive cocycle, no hidden negative or omitted carry.
The pulse response gamma_n=(2/3)^n+
sum_{j<n}(2/3)^(n-1-j)d_j is the authentic first Gamma filter with
one initial pulse and subsequent discharge pulses. Every vertex
creates an exact positive increment in the transported coordinate
and its geometric response is the subsequent inverse-clock line.

### Injective escape (conditional, no example of infinite escape asserted)

RC-07b: an equal-time-separated set has dyadic origin occupancy
#(S intersect [1,X])<=128 X^(39/40), with sharper factor 3 at
X>=2^256. Here an injective infinite positive odd orbit is
equal-time-separated (on the shortcut map); the inherited proof
uses the parity bijection and the strict binomial margin, and its
reciprocal bound is

    sum_{x in S, x>=m}1/x <= 16384 * 2^(-floor(floor(log2 m)/40)),

with 384 instead of 16384 when floor(log2 m)>=255 (OS04).
This is not inferred from finite distinct prefixes. Consequently
A_n->A_infty<infty, sum gamma_j<infty, gamma_j->0, and

    sum_{j>=0} d_j = x_0(A_infty-1)-1 < infinity,
    sum_{j>=m} d_j = x_0(A_infty-A_m)-gamma_m >=0,
    W_infty = x_0 A_infty.

The total is strictly positive: an injective integer orbit cannot
remain free forever; indeed infinitely many discharges occur,
because a final all-one tail is impossible. Thus for each m,
A_infty>A_m(1+1/x_m), and the future reciprocal sum satisfies
sum_{j>=m}1/x_j > 3 ln(1+1/x_m) by ln(1+t)<=t. The lower bound
is compatible with RC's upper bound. At every fixed degree all
multileg forest weights are nonnegative and their absolute sum
equals W_infty^m. The exponential generating observables converge
uniformly on compact subsets of complex t to exp(t x_0 A_infty);
all derivatives converge. This follows by bounded monotone W_n
and elementary exponential uniform continuity on compact sets (or
the exact powers); no analytic continuation of a divergent series
is used. **All-order carry regularity is compatible with hypothetical
escape.** The unnormalized actual u_n=(x_n+1) can still diverge
because gamma_n->0. It would be a mistake to infer termination from
analyticity of an interaction-picture coordinate.

### Eventual periodicity

Every noninjective positive deterministic orbit is eventually
periodic. Over a period l starting at j, closure gives

    Lambda=gamma_(j+l)/gamma_j=2^(V_(j+l)-V_j)/3^l
          = A_(j+l)/A_j=prod_{i=j}^{j+l-1}(1+1/(3x_i)) >1.

There is at least one discharge per period (a nonempty free-only
period cannot return to its start), and d at that phase grows by
Lambda each revolution. Hence sum gamma and sum d diverge for any
eventual positive integer cycle, INCLUDING the known root.
Thus finite total normalized vertex charge on an entire positive
integer history is equivalent to **injectivity** (using RC-07b),
not to Collatz convergence. Every finite prefix has finite charge.
It is not physical energy and not a fixed positive cost per event.
This verdict reverses the tempting but false claim that a finite
interaction budget by itself excludes endlessly many events.

## DG07 — True temporal resolvent and three spectral regimes

To distinguish virtual coordinate poles from time-generating poles,
write the formal power series

    H(z)=sum_{j>=0} gamma_j z^j, D(z)=sum_{j>=0} d_j z^j.

By DG06, coefficient by coefficient,

    (1-(2/3)z) H(z) = 1+z D(z).

These are actual chronological generating functions. On a witnessed
periodic tail with onset m and period l, the Gamma series is a finite
prefix plus

    z^m (sum_{i=0}^{l-1} gamma_(m+i) z^i) / (1-Lambda z^l).

The positive real radius R=Lambda^(-1/l) is a genuine simple pole
because the numerator is strictly positive there and the denominator
has simple zero. No requirement that other complex poles survive
cancellation. D has the same positive real pole, since 1-(2/3)R>0.
For the root Lambda=(4/3)^l so R=3/4. On a hypothetical nonroot
positive integer cycle all x>=3 and each factor <=10/9, hence
9/10<=R<1. On an injective history DG06 establishes absolute
convergence on the closed unit disk; H and D analytic in the open
disk, radius of H at least 1 and at most 3/2 (gamma_j>=(2/3)^j).
There is no pole with |z|<1, and no pole at z=1 (bounded along the
interior radial approach); boundary analyticity is not claimed.
These classifications are an exact **conditional spectral trichotomy**,
not a theorem eliminating either nonroot regime. A single finite
prefix does not identify a radius; only an actual recurrent state
certifies periodicity. Code returns witnessed rational series and
exact R^l, never a fitted decimal pole.

## DG08 — Pole vertex occupation and the precise remaining transfer wall

Use the finite positive edge measure on (incoming x_j, outgoing x_(j+1))
with weight d_j. Define outgoing cells U_D={y:y+1=0 mod D},
D=2^b 3^c (b>=1,c>=0), and incoming binary V_b={x:3x+1=0 mod 2^b}.
From d_j<=gamma_(j+1)=x_0 A_(j+1)/y and the OS04 deep reciprocal
bound on separated receivers,

    sum_{j<n, y in U_D} d_j
        <= x_0 A_n B(D),
    B(D)=(16386+80 ceil(log2 D))/D.

It also bounds the joint incoming/outgoing selection. For any
injective source and all horizons after its first discharge,
normalization by the positive prefix vertex sum is bounded below
by that first d>0; A_infty is finite. Thus a fixed-source-uniform
O(log D/D) upper bound on normalized *receiver-side* virtual
occupation follows, with source-dependent constant. For an
eventually periodic source the finite state support eventually
misses all sufficiently deep cells (including the finite transient).
This excludes receiver-side singular -1 vertex occupation for every
positive source in the declared charge observer.

On the **incoming** -1/3 pole the OS05 r gamma bound cannot be
substituted (DG06 hostile family). Instead for a finite history,
take M>=1 and archive K_M=max rank of a nonzero vertex whose
receiver y<M, default 1. Every vertex with k>K_M has receiver>=M.
Hence, conditional on equal-time separation of the receivers,

    sum_{j<n, k_j>K_M} d_j <= x_0 A_n
      * 16384 * 2^(-floor(floor(log2 M)/40)),

with the sharper 384 constant above its threshold. This is a
retrospective finite gate: K_M is read from the supplied history,
not a predicted future cutoff. On an actual hypothetical injective
orbit there are at most M-1 distinct receivers below M, so the
all-time K_M is finite, though not constructible from a current
finite prefix without a last-visit certificate. With M tending to
infinity this gives qualitative fixed-source uniform incoming pole
exclusion in the vertex measure; equivalently use summability of d
and dominated convergence. The proof does not provide an explicit
source-only rate in the incoming binary depth b. Eventual periodicity
again has finite support, and both proofs require a nonzero
normalizer (before first discharge use the zero measure, not a
probability).

**Raw occupation is still different.** OS08's conditional ordinary
time balance beta=log2(4/3)+g+eta, where beta is the actual -1 time
atom and eta the rank-impulse -1/3 atom, is unchanged. The new
d-weighted measure is a third, distinct observer and carries neither
of those probabilities automatically. DG06 shows why: injective
escape can have infinitely many nonzero d_j whose sum converges,
while raw clock count is infinite. The prior h=2^(4m)-1
source family separates raw occupation and reserve weighting.
The present x=(2^k-1)/3 family separates the incoming coordinate
and the true vertex intensity, even before considering an infinite
history. A uniform lower price per vertex or unqualified transfer
between these measures is refuted.

**Next discriminating attack.** Prove a source-relative constraint
coupling the *unweighted* receiver-height/rank distribution to the
transported vertex intensities, in particular on long expansion
tails AFTER original Newton quotient exhaustion. One exact approach
is to bound the raw count/length of outgoing long rails in each
dyadic receiver-height shell, jointly with the incoming rank and
the full Newton/Talisman carry cell. To force OS07's adaptive
raw-tail gate, it is not enough to make the sum of d finite or its
deep-cell mass small: show that a persistent original source
cannot sustain the required rare, long raw expansions or cannot
produce indefinitely growing shell distortion. A fixed-source bound
on the minimum height of first-passage witness starts (RC03) or
a closed-loop divisibility theorem (DG05) would address separate
open survivor arms. No independent random or new-prime source
has been smuggled into the diagram calculus.

## Verification and reproducibility

- Independent literal halving and affine recurrence on 384
  deterministically sampled positive odd sources in [16001,21999]:
  12,288 actual odd turns, 5,117 free edges, 7,171 nonzero discharge
  vertices; 174 prefixes show a repeated state. Exact first four
  normalized jet orders, actual pole cell counts, retrospective
  receiver cutoff, and all carry lanes cross-checked. Not a sample
  from the law of an infinite fixed-source orbit.
- Seven canonical sources with four completed actual discharges,
  including root, 7, 31, 55, 127, 255, 10087; native source reserve,
  Newton, Gamma and Talisman ports executed and matched to the
  independent literal odd trajectory. All original q exhausted by
  this horizon; non-descent examples remain explicitly finite.
- All 340 words of lengths 1..4 and ranks 1..4 have exact rational
  closure; 317 positive, 313 positive noninteger ghosts, four
  integer loops (repetitions of root), 23 negative. This is a finite
  catalog, not an upper bound on possible periods. Three positive
  source cylinder lifts per word, plus a mutated odd residue,
  tested against independent halving. Root rational series exact
  coefficients; positive and negative ghost controls; same-rank
  order mutation; even k up to 128 actual high-rank source family.
- The SVGs are generated from exact actual/ghost diagram data and
  visually checked. No physical image or numeric inference involved.

Run from repository root:

    python -m unittest discover -s tests -p 'test_principia_*.py'
    python research/2026-12-27/principia_diagrammatum_causalium/probe.py
    python research/2026-12-27/principia_diagrammatum_causalium/probe.py --svg
    python research/2026-12-27/principia_diagrammatum_causalium/probe.py --loops

Compare the outputs to receipt.json, diagrams.svg and loops.svg.
See [claim ledger](CLAIMS.md) and [provenance](PROVENANCE.md)
for the exact boundaries. Collatz (nonroot cycles and injective
escape), physical virtual particles, and global ordinary-time pole
exclusion are not established.
