# PRINCIPIA EXHAUSTIONIS SPECTRALIS
## Exact analytic transfer, ternary lift contraction and fixed-source anchor exhaustion

2026-12-27. Additive child of [PR #1160 PRINCIPIA MENSURAE CONTINUAE](https://github.com/femboy2112/SUCC/pull/1160), immutable head
`20432c63d52233c048c4c4156003a5c736a0f23f`. Dependencies:
MC-01/03/04/05/06/07/08; RP-02/04/05/07/08; SF-05–08; AO-2–3.
[Claims](CLAIMS.md) · [Implementation](spectral_exhaustion.py) ·
[Validation](VALIDATION.md) · [Receipt](receipt.json) · [Deep frontier receipt](frontier_receipt.json).

Leah's request: derive native analytic bounds on Z_N and fixed-source
spectral exhaustion, retaining every carry. Faithful approach:
disintegrate the actual safe maximum-carry source set into its
finite family of least-source **anchors** and all other lifts of
their arithmetic rails. The lifts admit an unconditional geometric
moment decay, with exactly a factor 1/3 for the second inverse-stride
moment. Their two-variable chronological generating function is entire
in time away from the spatial unit circle. The genuine remaining
obstruction is survival of actual anchored atoms, not control of
infinitely many lifted ghost sources. The block hazard theorem below
specifies sufficient quantitative estimates. No proof of their global
hypotheses or of Collatz is asserted.

## ES-01 — Exact marked local transfer on the safe Pascal tree

Work on positive odd x>=13. For an accelerated word w of length N,
V=sum w, P=2^V, H=3^N and C the full chronological carry, we have

    P y=H x+C; C=B+D; D-B=P-H.

Let S_N be the actual source set safe at every prefix (all endpoints
>= the original x) and maximum-carry in every same-rank co-terminal
fiber, as MC-08/RP-08. At N=0 S_0 is all odd x>=13. At any finite N
there are finitely many nonempty, disjoint marked cells, using
55j-34 V_j>0 at every nonempty safe prefix (FR-02/03, proof in MC-08).
A cell records its labelled word and full affine marks plus the least
source x_0, actual endpoint y_0, and q interval:

    x=x_0+2P k, y=y_0+2H k, 0<=k<K;
    K integer >=1 or infinity.

x_0 is the actual least source of the clipped cell at the chosen floor,
not necessarily the unrestricted binary residue representative.
Use d=2P (source stride). Real positivity, user floor and all prefix
inequalities have been imposed before forming the cell. When terminal
parity is not checked one would erroneously use P rather than 2P.

For the next valuation a>=1, the equation

    v2(3(y_0+2H k)+1)=a

is equivalent to the explicit residue

    k=q_a mod 2^a,
    q_a=[2^(a-1)-(3 y_0+1)/2] (3H)^(-1) mod 2^a.

Proof: divide the even expression by 2 and demand exact binary
valuation a-1. Since 3H is odd, the congruence is uniquely solvable.
Set m=2^a. Restrict k=q_a+m j to the parent K interval. The child's
first source and endpoint are

    x'_0=x_0+d q_a,
    y'_0=(3(y_0+2H q_a)+1)/m,
    P'=mP, H'=3H, C'=3C+P.

Retain B',D' from the same signed formula, the actual a and q_a.
If P'>H', the new safe inequality is x<=(C'/(P'-H')); impose its
integer floor as a further upper bound. If the proposed first source
is unsafe the entire child is unsafe: when P'>H' the height difference
decreases with x, and when P'<=H' positive C' guarantees safety.
Discard empty intersections. Require the native maximum bucket at
(N+1,V+a,C' mod H') to equal C'. All other prefixes are inherited.
No subsequent branch can restore a discarded prefix.

Consequently the direct local update produces exactly S_{N+1}, without
running the global prefix interval solver again. The overlap comparison
uses the common parent coordinate; the two child legs are injective.
The marks form a rooted tree of nonempty cells, with inclusions of
source intervals and labelled affine transport of endpoints. Composition
is the pullback of matching occurrences, canonical rebracketing of
triples (AG-1). At fixed cut, disjoint union followed by counting
commutes with the source projections. Unwrapped carry and word
remain on the edge; counting forgets them only for the declared
spectral observable, not for the validity test. Code compares the
complete child records against the original RP/MC global solver at
each tested depth. Two paths share the authenticated bucket oracle;
this is cross-implementation arithmetic validation, not independent
proof of the older theorem.

For real 0<z<1 or complex |z|<1, define the actual source PGF,

    Z_N(z)=sum_{x in S_N} z^(2x-1).

A cell has G_c(z)=z^(2x_0-1) (1-r^K)/(1-r), r=z^(2d).
For K=infinity use numerator one. For a surviving child, its spectral
term is

    G_child(z)=z^(2x_0-1) r^q_a (1-r^(m K'))/(1-r^m),

where K' is the exact clipped count (again infinite numerator one).
Thus the spectrum is transported by geometric splitting, but the
allowed transitions and the clipping are determined by full affine
carry/word. This is an exact positive transfer; at each parent its
child sum is coefficientwise <= the parent PGF. The residual
polynomial or series is the actual source loss. Complex phases are
not ordered, so bounds on them use absolute coefficients and |z|.

## ES-02 — Anchor rebase, finite source exposure and the birth/death ledger

Let A_N be the set of x_0 from the Nth layer. Define, with distinct
notation for the analytic polynomial,

    J_N(z)=sum_{x in A_N} z^(2x-1),
    R_N(z)=Z_N(z)-J_N(z).

All cells are disjoint, hence anchors are distinct and R_N has positive
coefficients. On each child x'_0-x_0=d q_a with q_a>=0; q_a=0 is
the only possibility for the old anchor to persist. There is at most
one such child because the valuation of the old endpoint is unique.
If q_a>0, then the child anchor is an actual new birth with

    x'_0>=x_0+d>=13+2^(N+1).

Different parents cannot give the same anchor because source domains
are disjoint. A source that has been an anchor persists as the least
source of its unique child exactly as long as it survives, since no
source below it can enter that child. Once lost it never returns.
Thus every source has at most one anchor birth and at most one death.
In particular the set of anchor birth times of x<=B lies below the
explicit exposure horizon

    e(B)=min{n>=0: 13+2^(n+1)>B}.

Indeed for depth n>=e(B) there can be no non-anchor source <=B,
since every other lift in a cell is >=13+2^(n+1). All remaining
sources up to B are literally the anchors, and no later births at
that scale are possible. This is logarithmic finite SOURCE EXPOSURE,
not a bound on the lifetime of any exposed source. The source cap is
external and auditable, not a global cap for Collatz.

Form the disjoint birth and death sets
B_{N+1}=A_{N+1}\A_N and D_{N+1}=A_N\A_{N+1}; their PGFs are
b_{N+1}(z) and d_{N+1}(z). Then coefficientwise

    J_{N+1}=J_N+b_{N+1}-d_{N+1},
    0<=b_{N+1}<=R_N.

A birth never counts in the mass of the parent anchor; its parent's
deck translation is a separately conserved source mark. A death is
certified by actual next chronological descent or by the native
max-carry winner. In the latter case same-rank carry gap H'e>0 gives
a positive smaller odd rival x-e with the same endpoint (RP-04,
MC-08). It need not be a safe rival: it is a lawful smaller source.
The code produces a literal rival replay and preserves P,H,C,B,D
in both parent and child mark, winner word/gap, and endpoint. A
descent receipt records the actual next mark and does NOT pretend
to have searched all carry rivals when a descent already suffices.

On a marked anchor lineage, raw deck increments d_j q_j accumulate
by the native chronological Gamma G_1(1,L_-). G_-1 recovers the
increments, including zeros, with all affine ranks and raw q_j
retained. A birth/death mass tape at a supplied real z or rational
reciprocal moment is likewise an order-one additive Gamma convolution
of the separately booked birth/death impulses and initial anchor
mass. Inverse Gamma recovers the signed increment, not its components
if the two lanes were discarded. A capped exact rational tape in the
receipt checks this. It is crucial to distinguish the **deck rebase**
d_j q_j (source of child cell changes) from RP's **carry innovation**
e (same endpoint, different source rival). A q=0 anchor can die by
positive carry innovation; q>0 is not evidence of losing a Collatz
source. No statement identifies these two different operations.

## ES-03 — Unconditional real and moment bounds; exactly ternary contraction

At depth N every source stride d>=2^(N+1). Write z=exp(-t), t>0.
The tail of each cell begins at x_0+d. Because a clipped geometric
tail is at most the shift of its own full (possibly clipped) PGF,

    0<=R_N(z)<=z^(2^(N+2)) Z_N(z)
             <=z^(2^(N+2)) Z_0(z),
    Z_0(z)=z^25/(1-z^4).

Proof for finite K: shifting the full list by d includes every
non-anchor and one extra term; for an infinite cell it is equality
with common factor z^(2d). Sum the bound. For complex |z|=r<1
use |R_N(z)|<=R_N(r). Hence the off-anchor spectrum disappears
super-exponentially in N on every compact subdisk. This by itself does
not bound J_N.

Define the inverse-stride p-proxy, p integer >=2,

    L_{N,p}=sum_{cells c}(2 d_c)^(-p).

Unlike density this charges each cylinder according to a p-th
moment of its actual binary stride. The child stride is d_c 2^a
and at most one nonempty child exists for each a. Therefore

    L_{N+1,p} <= L_{N,p} sum_{a>=1} 2^(-pa)
              = L_{N,p}/(2^p-1),
    L_{0,p}=4^(-p).

This bound ignores the extra actual exclusions, so is valid for
every native child tree, including finite clips. For p=2 it is a
literal contraction by 1/3. Neither statistical independence nor
the equidistribution of an orbit is required. The missing carry
information would be in deciding WHICH children exist, not in
this bound over the complete allowed positive valuation menu.

Let W_p(S)=sum_{x in S}(2x-1)^(-p). On a cell, each non-anchor k>=1
contributes <= (2d k)^(-p). The sum is <=zeta(p)(2d)^(-p), with
zeta(p)<=1+1/(p-1) by an elementary integral. Thus

    0<= W_p(S_N)-W_p(A_N)
       <= zeta(p) L_{N,p}
       <= [p/(p-1)] 4^(-p) (2^p-1)^(-N).

In particular, using the classical zeta(2)=pi²/6,

    0<= W_2(S_N)-W_2(A_N) <= pi²/(96*3^N) < 1/(8*3^N).

There is also a direct continuum-field bound for every real t<=13.
For each non-anchor x=x_0+d k, k>=1, one has x-t>=d k. The MC
cardinal interpolation formula therefore yields

    F_(S_N\A_N)(t) <= sin²(pi t)/(24*3^N).

The integer-grid cases are zero because each such source lies strictly
above 13. At t=1/2 this is exactly the normalization
F_lifts(1/2)=4 W_2(lifts)/pi². This gives a uniform analytic bound
at the entire origin-side real aperture, not merely a bound on a
finite numerical census. The same local-uniform convergence on a
complex compact follows for large N by |x-t|>=d k/2 and bounded
|sin(pi t)| there. No analogous vanishing estimate for the anchor
field is obtained.

This is unconditional spectral exhaustion of ALL NON-ANCHOR LIFTS.
The exact native proxy often sharpens the upper bound substantially.
The moment of an actual birth cohort at N+1 is <= the lift moment at
N. Therefore the total future birth mass after N has the geometric
bound obtained by summing the displayed expression. The associated
chronological lift-moment and birth-moment series converge at least
on |lambda|<2^p-1 (for p=2, disk of radius 3).

For a separate real estimate uniform near z=1, write
delta_N=sum_c 1/d_c (a full-cylinder aperture even for clipped
cells, not necessarily the natural density of the clipped union).
The FR bound V<(55/34)N and the exact full odd-domain Haar weights
2^-V give a direct rank Chernoff bound: with h=42/55,

    delta_N <= (1/2) [(21/34) (55/42)^(55/34)]^N
              <= (1/2) (24/25)^N.

For the first inequality, multiply the independent full-cylinder
enumeration weights by h^(V-(55/34)N)>=1 on the safe rank range.
The unrestricted factor sum_a 2^-a h^a=h/(2-h)=21/34.
The strict second inequality follows by raising to power 34 and
checking (21/34)^34 (55/42)^55 < (24/25)^34 in Q. This is an
estimate of the full envelope, not frequency statistics along
an actual path. Also

    R_N(e^-t) <= delta_N exp(-2^N*2*t)/(2t)

by 1/(exp(2dt)-1)<=exp(-dt)/(2dt) (2sinh(dt)>=2dt).
This supplies a bound uniform in jointly varying N,t.
Alternatively e^-v<=p! v^-p and the inverse-stride proxy give
R_N(e^-t)<=p! zeta(p) t^-p L_{N,p}. These separate regimes
identify which real scales are controlled. Integrating the first
bound is valid for p>1; the sharper inverse-stride inequality
above directly controls the full positive MC Gamma integral.
No new density-to-source-inference step is claimed.

## ES-04 — Native Talisman aperture for a rebased source deck

The endpoint transport is y_0+2*3^N k. At admitted ternary depth
N its entire deck aliases y_0. At depth N+d the raw difference
of endpoint turns, with baseline y_0 subtracted, is

    2k/3^d mod 1.

A declared aperture 0<=k<3^d then decodes k uniquely, since
2 is a unit. Reading k as an already constructed operand at
depth d is cheaper but not the same operation. The actual code
uses the inherited first_birth and masked_family through MC's
paid_turns adapter on the two separate finite operand tables;
both epochs are retained, and the shallower alias is checked.
Raw and computed quotient are not silently interchanged.
If an anchor is inside a fixed B-cap after exposure depth, its
k=0 is already paid by source geometry; this does not prove that
its next valuation or competing carry will kill it. The chronology
must still supply the actual next a,C and admissible same-fiber
comparison. Decoding a lift or resolving its phase is NOT a
strict spectral-loss certificate.

For a source-capped observer, at an earlier stage use
k <= floor((B-x_0)/(2P)), so 3^d larger than that bound suffices.
If the bound fails, k and k+3^d give the same residue, and
Talisman cannot distinguish them at that depth. The implementation
rejects undeclared/out-of-aperture queries rather than extrapolating.
All turns are simulated exact historical comparisons on supplied
integer operands, not a claim of a paid continuum measurement
at every source in an infinite rail.

## ES-05 — Two-variable spectral separation and the remaining pole

For |lambda|<1, |z|<1 define

    calZ(lambda,z)=sum_{N>=0} lambda^N Z_N(z)
    calJ(lambda,z)=sum_{N>=0} lambda^N J_N(z)
    calR(lambda,z)=sum_{N>=0} lambda^N R_N(z).

By ES-03, calR is ENTIRE in lambda, locally uniformly in the spatial
disk |z|<1: on |z|<=r<1, |lambda|<=M, bound the terms by
M^N r^(2^(N+2)) Z_0(r), a summable majorant for every finite M.
The same proof makes the birth series calB(lambda,z)=sum_{N>=1}
lambda^N b_N(z) entire in lambda. Thus neither transported
non-anchor lifts nor delayed births can supply a pole at the
chronological exhaustion limit.

The anchor death series calD(lambda,z)=sum_{N>=1} lambda^N d_N(z)
is analytic in the open unit time disk and continuous on its
closed disk, locally uniformly in z, since each source dies at
most once and sum_{x odd>=13} r^(2x-1)<infinity. The native
chronological addition Gamma on the birth/death tape gives

    (1-lambda) calJ(lambda,z)=J_0(z)+calB(lambda,z)-calD(lambda,z).

Formal coefficient proof is ES-02; the convergent power series
prove the analytic identity. It is exactly the order-one
resolvent of chronological increments with rho=1, not the
unwrapped physical BBP time nor classical Gamma(z).

For any fixed z in (0,1), by monotone survival and dominated
countable sums Z_N(z)->Z_infty(z)=sum_{x in intersection S_N}
z^(2x-1). The same convergence is locally uniform in |z|<1.
The Abel limit along real lambda up to 1 is

    lim (1-lambda) calZ(lambda,z)
        =lim (1-lambda) calJ(lambda,z)
        = J_0(z)+calB(1,z)-calD(1,z)
        = Z_infty(z).

Proof: the R term tends to zero and the death series has the
stated convergence; alternatively use bounded coefficient
Abel convergence of Z_N. For one actual x odd>=13, coefficient
of z^(2x-1) in calZ is exactly (1-lambda^tau)/(1-lambda)
if its first failure is depth tau>=1; it is 1/(1-lambda)
if it never fails. Its anchor subseries starts at its exposed
birth b and contains all N from b to tau-1. Any source never
born must fail before exposure. Every lifetime can be partitioned
without losing the source identifier. The Abel residue is a
positive analytic function of actual surviving integers; at any
one z in (0,1) it is zero iff no integer survives. By MC-08,
this is equivalent to Collatz. For a general series one should
call this an Abel residue, not assert a meromorphic continuation
of the death term through lambda=1. Even with all sources dying,
unbounded lifetimes could produce other boundary singularities.

This is the new spectral separation: the complete lift sector
has an unconditional entire chronological correction, while
any nonzero exhaustion residue belongs to actual permanent
anchors. We have not proved that the latter residue vanishes.

## ES-06 — Block coercivity sufficient for actual fixed-source exhaustion

Choose a real z in (0,1), or the positive reciprocal weight
w(x)=(2x-1)^-p. Use F_N for the weighted mass of S_N,
J_N^w for the anchor mass, R_N^w=F_N-J_N^w for the explicit lift
bound. For M>N, let eta_{N,M} be the fraction of the anchor
weight at depth N certified to die by M, 0<=eta<=1. It is
enough to certify a subset of deaths (use a rigorous lower
bound for eta). Inherited anchors surviving M must still be
anchors; all other possible survivors originated in R_N.
Consequently

    F_M <= (1-eta_{N,M}) J_N^w+R_N^w
         = (1-eta_{N,M}) F_N+eta_{N,M} R_N^w.

This is a rigorously source-relative spectral loss inequality.
It can use actual chronological descent or a witnessed strict
same-fiber carry improvement (SF-07), not a formal periodic
resonance. We do not need a quantitative estimate of any
individual non-anchor birth after cut N.

**Sufficient block hazard theorem.** For unbounded cuts n_j,
if certified eta_j=eta_{n_j,n_{j+1}} satisfy sum_j eta_j=infinity,
then F_N->0. Proof: R_{n_j}^w->0 by ES-03. For epsilon>0 let
j0 large so R_{n_j}^w<=epsilon. Subtract epsilon from both
sides of recurrence; the positive part of F_{n_j}-epsilon
is multiplied by at most 1-eta_j. The product tends to zero
since log(1-eta)<=-eta (a unit hazard gives immediate reset).
Then limsup F_N<=epsilon by monotonicity, so F_N->0.
The geometric rate of R alone does not give a rate for F. The
weight (z or p) is FIXED throughout the theorem; varying p->infinity
can artificially shrink every weight even for a permanent anchor.
If every anchor at each cut dies in some later finite block,
choose eta_j=1; then the exact explicit upper bound is
F_{n_{j+1}}<=R_{n_j}^w. Such complete anchor exhaustion is
equivalent to Collatz (finite layer, all eventually fail if
Collatz holds). This is a new finite-anchor attack frontier,
not a claimed proof that any unbounded sequence of such block
certificates exists.

A finite cap B illustrates the filtered observer: after e(B),
there are no new births <=B, so if every currently exposed
anchor <=B can be given a descent/innovation witness then
that whole cap is excluded as a location of the least
counterexample. No larger source can masquerade as a smaller
one by moving to a different child cylinder. The actual
finite cap receipt exercises this with exact native Gamma
loss impulses. This does not impose a common finite lifetime
for sources outside the cap.

## ES-07 — Hostile actual control: no uniform per-rail loss at fixed real z

For every even N>=4, consider x=2^(N+1)-1 and the native
word w=(1,...,1), N letters. The whole rail
x+2^(N+1)k, k>=0, follows all one valuations and grows:
x_i+1=(3/2)^i(x+1), and for i<N the current x_i=3 mod4.
There is only one word at rank V=N, so it is maximum-carry.
The anchor endpoint is y=2*3^N-1. For even N, N+1 is odd,
3^(N+1)-1=2 mod4, so v2(3y+1)=2. Its next endpoint
(3^(N+1)-1)/2 is >=x for N>=4.

The child word (1^N,2) has n=N+1, V=n+1. Every word of that
rank has exactly one valuation 2. Its carry is the all-one
carry of length n plus the sum of all terms AFTER that 2,
because all later binary exponents shift by 1. This increment
is nonnegative and <3^n (indeed < all-one carry 3^n-2^n).
These increments strictly decrease as the position of the 2
moves right, since at each move one positive term is removed.
Thus all carries lie in a range of width <3^n and are distinct;
the child is maximum in its terminal C mod 3^n fiber.
The native anchor survives that step with q=0.

On this infinite parent rail at fixed z in (0,1), the
relative mass of all non-anchor lifts is exactly z^(2d)
= z^(2^(N+2)). Since the next safe maximum child includes
the anchor, the relative mass lost in that step is <=
z^(2^(N+2)), tending to zero super-exponentially.
This is an actual, lawful, safe maximum-carry family at
unbounded depth; it REFUTES a positive uniform per-cell
one-step fractional loss theorem in the fixed real-z
geometry, even with authentic carry and Talisman constraints.
It does NOT refute a global weighted contraction bound, a
block hazard theorem, or Collatz. The anchors in this family
depend on N and escape to infinity; they are not one fixed
surviving positive integer. The control is also not a
counterexample to the separate p-moment proxy contraction,
which does not concern anchor lifetimes.

## ES-08 — Verdict, numerical receipt, and next analytical gate

The exact lift bound and entire chronological correction are
proved. At depth 12 the probe has 8,028 distinct safe cells,
each with a least-source anchor, and the lift moment enclosure
is below 6.0e-8 (exact rational interval in the receipt).
Anchor moment is approximately 9.88948e-4. Thus essentially
all observed mass is in actual least sources, not lifts.
This is a pronounced separation, not a fit of an asymptotic
lifetime law. Birth/death and all local marks are deterministically
reconstructible; the receipt gives counts, rational intervals,
representative full replays and paid masks.

The six observed strict carry anchor deaths at turn 12 include
the independent prior RP control 2815 -> common future with
2809, displacement 6. The other five have displacement 2.
No claim of minimality among arbitrary seeds, of asymptotic
death density, or of global hazard from these counts. A finite
block loss bound can be tightened by certifying additional
actual ancestors that die in that block, especially the low
sources carrying the most reciprocal moment.

### Held-out deep source aperture and actual global bounds

A separate clipped-domain run retains every source <=32767 from
the original floor 13 (16,378 possible odd sources). It compares the
direct cell tree with independent incremental literal (y,V,C) replay
on each actual seed at every cut, with the same native maximum
bucket on each route. Exact set equality holds through depth 66.
This is a cap certificate, not an uncapped enumeration of the deep
Pascal tree. Whenever the clipped set is nonempty, its minimum is
also the uncapped minimum: every excluded outside seed is larger
than the cap. The held-out frontier extends the prior RP/MC data:

| Accelerated depth | Surviving sources <=32767 | Actual global minimum if present |
|---:|---:|---:|
| 36 | 64 | 27 |
| 37 | 57 | 703 |
| 50 | 5 | 703 |
| 51 | 2 | 10087 |
| 60 | 1 | 10087 |
| 65 | 1 | 10087 |
| 66 | 0 | >32767 (no exact uncapped minimum asserted here) |

The zero-rebase anchors 27,703,10087 actually die by strict descent
at turns 37,51,66, to 23,157,961 respectively. 1407 and 703 share
the same actual endpoint 3349 at turn 50 and then 157 at turn 51;
their total valuation clocks at turn 51 are 84 and 83 respectively.
This is a legitimate merger with different rank clocks, not an
invented equal-rank carry innovation. All marks for the selected
deep witnesses remain in frontier_receipt.json.

If m is the first possible source at a certified cut, positivity
and nesting give the actual uncapped analytic bound at that cut
and ALL later cuts,

    Z_N(z) <= z^(2m-1)/(1-z^4), 0<z<1,
    W_2(S_N) <= (2m-1)^(-2) + 1/(4*(2m-1)).

Consequently at N>=51 the numerator exponent is at least 20173
and W_2<=20177/1627799716. At N>=66 it is at least 65537
and W_2<=65541/17180393476 (about 3.815e-6). These are explicit
global spectral upper bounds from exact finite source exclusion,
not an extrapolation of the counted source density. A single
fixed cap gives a single positive bound, not convergence to zero.
A family of such certificates with arbitrarily large caps would
establish exhaustion; no general terminating construction of
those certificates is proved.

The next discriminating probe is to price the lifetime of a
zero-rebase anchor through actual paid co-terminal seam
comparisons (SF-05/06/07) and prefix real surplus. A successful
analytic inequality must give divergent cumulative weighted
anchor hazard or equivalent cancellation of J_0+calB(1)
against calD(1), not merely disjoint death sets and finite total
weight, nor uniform loss of a hypothetical unrestricted lift.
It must survive the actual hostile family ES-07 and the anchored
density counterexample MC-06. The native lift contraction,
including the factor 1/3, is separate from this unresolved
selected-source obligation. No theorem here forces it globally.
