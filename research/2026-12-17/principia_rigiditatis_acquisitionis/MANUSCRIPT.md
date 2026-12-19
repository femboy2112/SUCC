# PRINCIPIA RIGIDITATIS ACQUISITIONIS
## Active ternary genealogy, exact SUCC–FUCC observation duality, and marked observer recharge

2026-12-17. Additive child of VC #963,
903d8468c8cb60d8a70e1a307774f1ceeee81634.
Direct donors: OC-01–05b exact literal zero-seeded
BBP clock, first ternary births and phase compiler;
CR-02–06 actual marked path semigroup and typed
Yoneda comparison; VC-01 exact binary origin, VC-03
selected aperture and VC-05–07 literal DU payload
budget and arbitrary marked histories at even births.
No core or archived donor changed.

**Verdict.** The literal zero-seeded source forces
an exact four-window active-ternary genealogy. The
active conductor NEVER vanishes at positive N; its
depth equals historical depth except on one terminal
segment of every even historical window, where it
drops by exactly ONE. Its leading unit recovers the
historical segment; no external N marker is needed.
The full active phase seam plus the genuine binary
gap h uniquely reconstructs N, and conversely N
and the exact zero seed reconstruct that entire code.
Even binary+ternary readouts of U are sufficient to
reconstruct N without the separate Collatz y readout,
at a finite source-imposed precision. At the binary
reference level the unary gap-prefix tree and the
literal BBP residue tree are isomorphic compatibly
at all resolutions: genuine Yoneda-compatible
observation equivalence. This is not equality of
the successor and Collatz endomorphisms or an
opposite-category equivalence between their bare
one-arrow graphs. With actual source graph addresses,
a marked lookahead aperture gives a closed
recharge/transport algorithm and exact signed DU
stress budget; actual cumulative gap-bit recharge
has a nontrivial linear bound, and the real-radix
discounted quadratic budget converges with explicit
tail. Relative DU norm has a strictly positive lower
bound, so unbounded native gaps forbid uniform
unweighted stress across source addresses.
No unique physical observation policy, unweighted
integer drift, physical work law, or pi normality
is inferred.

## AR-01 — Exact genealogy of the literal active ternary conductor

(PROVED for every positive integer source address.)

Use the ORIGINAL rational force in OC, with its terms
rearranged but not changed:

    r(n)=4/(8n-7)-1/(8n-3)
                 -1/[2(2n-1)]-1/[2(4n-1)].
    U_0=0, U_N=16 U_(N-1)+r(N).

OC-03 gives the first source denominator birth times
    N_a=(3^a+7)/8 if a even,
    N_a=(3^a+1)/4 if a odd,
and historical depth a iff N_a<=N<N_(a+1).
At a birth U has exact v3=-a and normalized leading
unit 1 mod3. OC-05b reduces the actual source at the
historical conductor by
    B_N=3^a U_N mod3^a.
Previously this merely allowed any degree of
primitive cancellation later in a window.

**Theorem.** Write q=3^a and take N in its historical
window. If a is odd, B_N=1 mod3 everywhere. If a is
even, set M=(q+1)/2, R=(5q+3)/8. Then

    N_a<=N<M:      B_N=1 mod3;
    M<=N<R:        B_N=2 mod3;
    R<=N<N_(a+1):  B_N=6 mod9.                       (AR-ACTIVE)

In particular the active denominator depth
d=-v3(U_N) is a on all but the last even-window
segment, and a-1 on that segment. It is ALWAYS
positive for N>=1. No other cancellation is possible.

Proof of leading residues. Since 16=1 mod3, only
pole terms of depth a contribute to 3^a U_N mod3
up through the window. The earlier source terms
are of lower depth by OC-03.

If a odd, q=3 mod8 and the upper next birth is
(3q+7)/8. The largest odd denominator before that
birth is less than 3q. Among the odd multiples
of q in allowed denominator classes, there is
only 4n-1=q, at N_a, with coefficient -1/2
giving 1 mod3. No other term of depth a occurs.

If a even, q=1 mod8, next birth (3q+1)/4. Among
the four possible denominator types and their
positive odd multiples of q before that birth,
the only depth-a events are
    8n-7=q  at n=(q+7)/8,
    2n-1=q  at n=(q+1)/2,
    8n-3=5q at n=(5q+3)/8.
Each scaled contribution is 1 mod3:
4, -1/2, -1/5 respectively. This proves the first
two regimes and vanishing mod3 on the final tail.

To determine the remaining active depth there,
work mod9 and set p=3^(a-1), p=3 mod8; q=3p.
Before next birth (9p+1)/4, enumerate ALL original
terms of depth >=a-1 from their denominator
congruences (positive odd denominators j p):

| Denominator | Allowed j | Coefficient | Scaled values mod9 |
| --- | --- | --- | --- |
| 8n-7 | 3,11 | 4 | 4,6 |
| 8n-3 | 7,15 | -1 | 6,7 |
| 2n-1 | 1,3 | -1/2 | 3,4 |
| 4n-1 | 1,5 | -1/2 | 3,6 |

The row counts follow from p=3 mod8 and the next
birth bound: for the first denominator j=3 mod8
and j<18, for the second j=7 mod8 and j<18,
for 2n-1 odd j<9/2, for 4n-1 j=1 mod4 and j<9.
At coincident addresses add the listed terms
(the a=2 edge cases are included). The scaled
contribution is 3c/j, integral at 3. All others
vanish mod9. Every listed event has occurred by
R=(15p+3)/8. For the five low-depth terms,
16=1 mod3, so their total contribution remains
6 mod9 throughout the tail. The three highest
events have times 2,2,0 mod3 respectively, and
16=7 has order 3 modulo9. Their cumulative
contribution at any N>=R is

    16^N (4*16^(-2)+4*16^(-2)+7)=0 mod9,

since 16^(-2)=7 mod9. The net is therefore 6
mod9 throughout the tail, proving AR-ACTIVE.

This result uses the literal pole locations,
coefficients and zero origin. For example a
different seed U_0=1/9 gives U_1=47/15+16/9 with
v3=-2 at N=1, contrary to the actual active
genealogy. Do not apply the theorem to a generic
generic four-pole force or arbitrary initial data.

## AR-02 — Current active phase determines its historical segment

(PROVED, exact finite decoder.)

Given actual positive source U_N, let d=-v3 U_N,
q=3^d, beta=q U_N mod q, 1<=beta<q and 3∤beta.
(The letter beta here is a ternary unit, not the
gap-power exponent of CR-05.)

By AR-ACTIVE, from ONLY d and beta mod3 one can
recover the original historical depth a and
the following half-open source interval I:

| d parity | beta mod3 | Historical a | Interval I=[lo,hi) |
| --- | --- | --- | --- |
| odd | 1 | d | [(q+1)/4,(3q+7)/8) |
| odd | 2 | d+1 | [(15q+3)/8,(9q+1)/4) |
| even | 1 | d | [(q+7)/8,(q+1)/2) |
| even | 2 | d | [(q+1)/2,(5q+3)/8) |

Indeed on the last even historical segment the
active depth is odd, and the divided primitive
unit is 2 mod3; no odd historical window can
produce that unit. For all other cases d=a and
the leading residue resolves the segment.

All endpoints are integers in the indicated
parity case. The four possible interval lengths,
in row order, are
    (q+5)/8, (3q-1)/8, (3q-3)/8, (q-1)/8.
Every length is <2q/3, including the a=1 case.

This recovers the original chronology's HISTORICAL
conductor from the CURRENT active phase. It is
not necessary to supply a historical maximum as
an observer's independent input. This rectangle
of source addresses is an authentic constraint
of the zero-seeded path.

### AR-02b — Binary/ternary source-coordinate inverse

At current phase d,beta choose
    B=ceil(log2 |I|), B=0 when |I|=1.
The actual binary readout z=U_N mod2^B gives
N mod2^B exactly by VC-01's isometry F_2^-1.
As |I|<=2^B there is at most one integer in I
of that class. Actual source data guarantee
existence. Thus we can decode the global positive
integer address N from the pair

    (d,beta ; U_N mod2^B)

without external address or full historical tape.
B is the least uniform binary aperture separating
ALL integers of I when only its interval constraint
is used; a full beta may supply more constraints,
so this is not an assertion of globally optimal
coding under every combined observation tag.

For a full exact rational U, an even stronger
constructive inverse is immediate: compute d from
its rational valuation, beta mod3^d, the interval
I and the above B, then invert its binary residue.
Authenticate by recomputing the zero-seeded rational
clock at the unique candidate and testing equality.
Reject absent or inconsistent candidates. This
gives a genuine terminating inverse on the
positive source image and a finite membership
test for rational numbers with odd denominator
and the required negative ternary valuation.
No arbitrary precision decimal real approximation
or search over all positive N is invoked.

## AR-03 — Marked binary gap + ternary phase decodes N uniquely

(PROVED.) The actual AQ/OC seam at N is
    y_N = eps beta 16^J mod3^d,
    eps in {+1,-1}, J mod3^(d-1),
    h=v2(3(2N-1)+1), y_N=(3(2N-1)+1)/2^h odd.
AR-01 shows that the primitive seam is present
at EVERY positive N. Define the native complete
local code

    K(N)=(d,beta,eps,J,h).                             (AR-CODE)

No address is included. From the first two
coordinates recover the source interval I by
AR-02. Let y0 be the unique ODD representative
of eps beta 16^J mod q in [1,2q), with q=3^d.
For genuine data 1+2^(h-1)y0 is divisible by3,
since the actual edge obeys 3N-1=2^(h-1)y_N.

Because the odd output y_N is congruent to y0
mod2q, this relation implies exactly

    N = (1+2^(h-1)y0)/3 mod 2^h 3^(d-1).              (AR-DECODE)

The modulus is >=2q/3 > |I|. So there is exactly
one positive integer candidate in I for genuine
data. Given an arbitrary formal code, check the
canonical ranges, orientation condition, interval
candidate and original modular zero-seeded
chronology at that candidate. This is a finite
authentication algorithm; not every formal tuple
is accepted. A fake h or phase can fail.

Thus the following are mutually recoverable on
their actual images:
    N,
    literal rational U_N,
    K(N),
    full positive odd edge (h_N,y_N).

The rational clock inverse is AR-02b. From the
full edge h,y, N=(1+2^(h-1)y)/3 directly; from N
all three are computed using actual source
chronology. The finite seam tuple achieves the
same recovery despite having only the active
ternary phase of y, not its unwrapped integer.
This is a concrete strengthening of CR-06's
shared-address relation: the shared address is
now decoded from the two places, not postulated
as an externally supplied observation.

Authentication matters: at a=4 tail, N=58 and
59 both have d=3, leading unit 2, and y mod27
equal, but their complete tuples are respectively
(3,23,+1,5,1) and (3,11,+1,0,5). The reduced
phase/leading-unit description aliases the
two addresses. The full decoder separates them.
We do not assert that h is necessary to globally
separate the complete (d,beta,eps,J) without h;
an empirical finite scan cannot settle that
different sufficiency problem.

### AR-03b — Depth dynamics and exact source clock transport

For actual accelerated K=C(N), K<=3N/2. Direct
comparison of the two explicit birth formulas
shows 3(N_(a+1)-1)/2 < N_(a+2) for either parity.
Hence a(K)<=a(N)+1 and from AR-01,

    d(K)<=d(N)+2.

Negative depth changes can be large. This bound
concerns available conductor depth, not phase
variation or a number of independent new trits
required to observe the next label.

Given full U_N and the decoded next K, update
the actual chronological source exactly using
its intervening rational force block. If K>=N,

    U_K=16^(K-N)U_N+sum_(j=N+1)^K 16^(K-j)r(j).

If K<N use the algebraic inverse of the block
transport from K to N (or solve each affine step
backwards). This preserves the zero-origin
actual clock by induction, even if the chosen
path transports backwards in natural address.
It is the chronological endpoint transport,
not CR's separately retained path-sampled tape.
Use U_K to compute the next active phase code
via AR-01/OC, and VC's F_2 to obtain its binary
residues. Real DU payload is recovered from
U_(K+1)=16U_K+r(K+1), the actual lcm carrier and
the real floor. The exact full rational clock
may grow in storage/precision; this is no
constant-storage or fast-integer stopping claim.

In particular the transition code -> decode N ->
compute K -> exact source clock and code at K is
closed under recursion. The same holds for
successor N+1. The full deterministic code makes
future data computable; the stress of a finite
binary marginal observer below is not a joint
Shannon uncertainty conditional on this full
address-identifying code.

## AR-04 — Yoneda black magic, made into actual prefix isometries

(PROVED.) On the entire Z2 address carrier,
use the genuine gap h=1+v2(3N-1); at the singular
address 1/3 define the gap as infinite. Encode a
finite gap h by the unary binary string of h-1
zeros then one. Concatenate under accelerated
iteration, in little-endian order. At a singular
preimage append infinitely many zeros once hit.
For a positive integer address, all h are finite
and this code has infinitely many ones.

Define the code at B-bit precision without needing
an infinite path:

    theta_0(N)=0.
    If 3N-1=0 mod2^B, theta_B(N)=0.
    Else h=1+v2(3N-1)<= B, and
    theta_B(N)=2^(h-1)+2^h theta_(B-h)(C(N))
                                               mod2^B.

Only N mod2^B is required, because a specified
finite branch expands differences by 2^h. The
coarse output is well-defined on the singular
prefix without selecting any unseen branch.
Conversely, if the B-bit word z is zero,
N=3^-1 mod2^B. Otherwise the first one determines
h=1+v2(z). Decode its remaining B-h bits to y
mod2^(B-h), then apply the affine inverse branch
phi_h(y)=(1+2^(h-1)(2y-1))/3 mod2^B.
The recursion strictly reduces B. Both constructions
are inverse, including B=0. Reduction of either
code or input commutes with the finite maps,
as follows inductively from the first-one
decomposition or equivalently the cylinder proof
of CR-03 plus a possible trailing incomplete mark.
Thus theta is an onto isometry of Z2, identifying
binary code space with the full reference frame,
including codes eventually all zeros representing
the singular preimage set. On infinite legal paths

    theta(N)=sum_(j>=0)2^(H_(j+1)-1) in Z2,
    theta(C(N))=(theta(N)-2^(h-1))/2^h.

The latter is the variable-length shift by one
complete unary gap word. Not the fixed-length
left shift or the ordinary successor.

Now define at every B
    Theta_B = theta_B composed with F_2,B^-1.
VC-01 says the actual zero-seeded U_N coordinate
IS F_2(N), so Theta_B is a canonical residue
permutation between the SUCC BBP binary word
and the FUCC unary Collatz word. All finite
reductions commute. The resulting tree of
source residue balls (with inclusion arrows)
is isomorphic to the tree of finite unary code
prefix cylinders (with inclusion arrows).
This is an ACTUAL equivalence of observation
categories, and reindexing gives equivalent
presheaf categories. Every representable
is carried to the corresponding representable:
the Hom tests (including their restriction
maps) agree under the isomorphism. Thus the
Yoneda embeddings commute up to the canonical
isomorphism. The full cofinal observation
families recover precisely the same reference
point. This is not the assertion that arbitrary
finite observations already recover a selected
positive integer.

To select genuine positive-integer codes,
invert theta at increasingly fine precision.
If the nonnegative integer address representatives
eventually stabilize at some N>=1, that code is
the code of that positive integer; conversely
every positive integer satisfies this criterion.
The VC-01 BBP coordinates correspond precisely
to those selected points after applying F_2.
All finite gap words are realized by positive
integers (CR-03), but most infinite unary codes
are NOT positive integer orbits. The stabilization
condition is a substantive constraint. No
positive integer descent follows merely from
the full prefix-tree isomorphism.

### AR-04b — Exact typed graph equivalence, not an opposite dynamics

At the selected positive integer level consider the
category of finite paths in the graph with two
typed edges S:N->N+1 and C:N->C(N), as in CR-06.
Present it once with actual rational U_N as its
vertices, and once with the authenticated AR-CODE
tuples as its vertices. In either presentation
the edge maps are transported by AR-03, including
the chronological labels, gap words, and identity
paths. The mutual inverse decoders induce inverse
functors on the typed paths, hence an isomorphism
of these two presentations. Full representable
Hom path tests correspond by this isomorphism.
Transporting the order of observation in the
source table uses successor; transporting the
integer by its own mark uses Collatz.

In particular one can read the complete legal
integer-indexed Collatz edge table from the
exact source tape via the BBP innovations, and
conversely reconstruct the exact zero-seeded BBP
tape from that complete ordered legal table
using r(N) and the affine recurrence. With
AR-CODE the table addresses themselves need
not be supplied externally; after decoding
they recover the ordering. This is a literal
information-presentation reciprocity on the
specified shared arithmetic carrier. It does
not claim that the local graph table of one
finite trajectory contains all source addresses
or that the scalar pi determines the full table
without the declared arithmetic schema.

The bare single-arrow successor and Collatz
dynamical systems are not conjugate as maps
on positive integers: S is injective, has no
fixed point and omits address 1; C is many-to-one
(e.g. N=1 and 3 both map to 1) and has a fixed
point. The above isomorphism retains BOTH typed
arrows rather than equating them. Nor does a
Yoneda embedding alone identify opposite causal
directions. "Yoneda dual" is defensible as this
natural equivalence of complete observation
presentations, not literal equality or an
anti-equivalence of the two bare dynamical graphs.
The scalar projection and finite-coarse-grain
limitations from CR-06 remain.

## AR-05 — Genuine DU payload has a strictly nonzero frame norm

(PROVED.) Use the real circle payload from VC-05
and its ACTUAL folded source z_N:
    X(z)=sum_(s in {1,2,4,8}) v_(s z),
    v_z=1_[z,z+1/2) - 1/2.

The norm function, with circle metric d_c, is
    ||X(z)||² = 4 - 2 sum_(j in {1,2,3,4,6,7}) d_c(jz,0).
All six differences of the four marks occur
once. It is continuous, piecewise affine in
z on [0,1], with all breakpoints among
    { n/(2j): j=1,2,3,4,6,7 ; 0<=n<=2j }.
Thus its extrema occur there. Exact rational
evaluation of the six breakpoint groups gives
the following minima over each group's own grid:

| j | min_{n=0..2j} norm² |
| --- | --- |
| 1 | 1 |
| 2 | 1/2 |
| 3 | 1 |
| 4 | 1/4 |
| 6 | 1/2 |
| 7 | 1/7 |

This finite evaluation is also independently checked
by exact half-circle interval integration in the
probe. Maximum 4 is immediate and attained at zero;
the minimum 1/7 is attained at 3/14 and 11/14.
Hence

    1/7 <= ||X_N||² <= 4                              (AR-FRAME)

for ALL actual literal DU folded features, without
any assertion about their real equidistribution.
No new coercive bound on their signed mixed
averages is implied.

## AR-06 — Closed observer recharge on an actual marked window

(PROVED on the explicitly specified observation
protocol; no unique physical protocol inferred.)

Use the exact code and clock transition of AR-03 to
transport an actual selected path N_t and its literal
DU payload X_t at each address. Let ell>=1 be a
chosen lookahead of COMPLETE unary gap marks, not
a fixed arbitrary number of bits:
    b_t = h_t+h_(t+1)+...+h_(t+ell-1).

This aperture is determined by the actual path
once ell is specified. It is the minimal length
of the binary prefix that contains those ell
complete marks; a prefix one bit shorter would
not certify the last complete gap. It is not
necessarily the minimal data for recovering those
marks when the entire address-identifying ternary
code is jointly given. For ell=1 the binary-only
mark readout is exactly h_t bits. Mark lengths are
computed by the genuine decoded source, and the
ternary label and real payload regenerate from
the actual source clock; no independent noise
distribution is introduced.

By the prefix-tree equivalence, passive transport
consumes the first complete mark, so the predicted
depth is
    d_t^pred=b_t-h_t.
The next observed window replenishes exactly
    b_(t+1)-d_t^pred=h_(t+ell).
This is an exact closed bit recharge policy, a
sliding window on the native marked code. Keep
it distinct from the active TERNARY depth d(N).

For the finite binary marginal density of VC-03,
lift the actual DU payload and define
    sigma_t=(rho_(b_t,U_(N_t))-1) tensor X_t,
    E_t=(2^b_t-1)||X_t||².
VC-06 now gives a closed selected-path stress
budget with every input computable from the
actual code and zero-seeded source:

    D_t=(2^b_t-2^(b_t-h_t))||X_t||²,
    A_t=2^(b_t-h_t)(2^h_(t+ell)-1)||X_(t+1)||²,
    W_t=(2^(b_t-h_t)-1)(||X_(t+1)||²-||X_t||²),
    E_(t+1)-E_t=-D_t+A_t+W_t.                         (AR-RECHARGE)

All coefficients are exact integers fixed by
the chosen mark window, not fitted rates.
In particular for ell=1 the predicted binary
marginal is Haar, W_t=0, D_t=E_t, A_t=E_(t+1).
For larger ell signed payload work survives.
The underlying fully decoded finite tuple
identifies a point; it is not a Haar conditional
density of that point. AR-RECHARGE is the binary
marginal stress accounting relative to a
finite-resolved observer, even when our full
simulation carries the true integer. This avoids
equating computationally regenerated data with
fresh independent Shannon information given
the fully decoded exact state. Comparing real
operational acquisition cost to this declared
marginal requires another axiom.

### AR-06b — Exact accumulated bit budget

The log-volume of renewed binary information
over T steps is exactly
    R_bits=sum_(t=0)^(T-1) h_(t+ell)
          = H_(T+ell)-H_ell.

By the authentic affine edge relation
    2^h k_next=3k+1,
multiplication of all marked steps in this
segment gives

    2^R_bits k_(T+ell)/k_ell
        = prod_(t=ell)^(T+ell-1)(3+1/k_t) <=4^T.

Therefore
    R_bits <= 2T+log2(k_ell/k_(T+ell))
           <= 2T+log2(k_ell).                        (AR-BITS)

Thus the average binary log-volume recharge is
at most 2 bits per accelerated step up to the
initial boundary term. This is an exact
per-orbit bound, no random gap hypothesis.
It bounds a cumulative log-volume, NOT the
quadratic energy or each individual gap.
A divergent integer orbit is consistent with
this upper bound. Logarithmic acquisition
volume is not a physical energy constant.

### AR-06c — Exact radix-discounted signed quadratic budget

For any fixed ell the same gain formula gives
    2^b_t k_(t+ell)/k_t <=4^ell.
Since k_(t+ell)>=1 and AR-FRAME holds,
    E_t<=4^(ell+1) k_t.
Also k_(t+1)+1 <= (3/2)(k_t+1), so with
    C_ell=4^(ell+1)(k_0+1)
we have E_t <= C_ell (3/2)^t.
In quadratic budget units D_t<=E_t,
A_t<=E_(t+1), |W_t|<=E_t+E_(t+1).
Consequently the literal radix-discounted
marked history of acquisition, loss and signed
work converges absolutely, with explicit tail

    sum_(t>=T) 16^-t (D_t+A_t+|W_t|)
         <= 5 C_ell (3/32)^T/(1-3/32).               (AR-TAIL)

The discount is the native BBP radix but its
use as this energy observation convention is
declared. The finite energy budget telescopes
exactly; its discounted infinite signed form is

    sum_(t>=0)16^-t (A_t+W_t-D_t)
        = -E_0+15 sum_(t>=1)16^-t E_t.               (AR-BALANCE)

Indeed finite summation by parts leaves
16^(-(T-1))E_T, which tends to zero by the bound
above. The signed sum need not be zero. In the
unweighted budget the terminal E_T may persist
or grow; the exact finite identity is
sum_(t<T)(A_t+W_t-D_t)=E_T-E_0.

**Hostile controls against universal acquisition
rigidity.** At the actual k=1 fixed point h=2
and ||X||²=3/4. Lookahead ell=1 gives E=9/4;
ell=2 gives E=45/4, with identical address and
actual ternary code. Both are exactly compatible
with the path and with the budget. Thus the
source and graph do not select a unique ell
or quadratic physical cost. Moreover VC-07
already proves each finite gap word is realized
at arbitrarily deep genuine even births.
For ell=1 and arbitrary prescribed first gap h,
AR-FRAME shows E >=(2^h-1)/7 there. Accordingly
the unweighted mark-aperture stress and its
reacquisition cost are unbounded across genuine
source addresses, even with exact zero seed.
This is a source-specific obstruction to claiming
a uniform absolute quadratic per-node reset bound.
It coexists with AR-BITS and AR-TAIL.

## AR-07 — Claim ledger and next falsifier

- AR-01/02 DISCLOSED exact active-depth and phase-leading
  genealogy; active depth never trivial at positive N.
  Larger historical-to-active drop, or historical
  segment requiring extra label at genuine N:
  REFUTED by the literal pole/mod9 theorem.
- AR-02b/03 DISCLOSED exact inverse for rational BBP
  source and finite authenticated binary/ternary seam.
  Separate address marker is unnecessary at complete
  code precision. Source labels authenticated rather
  than arbitrary phase tuples assumed realizable.
- AR-04 DISCLOSED finite-prefix tree isomorphism and
  natural equivalence plus typed graph isomorphism.
  Bare successor-Collatz dynamical conjugacy:
  REFUTED by injectivity/fixed-point mismatch.
  Positive integer admissibility of arbitrary infinite
  legal gap sequence: REFUTED by full Z2 code space
  and countability; the selected subset has the
  explicit stabilization condition. No proof of
  eventual Collatz landing.
- AR-05 DISCLOSED sharp nonzero real DU norm.
  No signed macroscopic real-current coercivity.
- AR-06 DISCLOSED closed actual mark-window budget
  and dual-frame clock feedback, exact log-volume
  bound and discounted signed-energy tail in chosen
  protocol. Unique physical acquisition policy or
  uniform unweighted per-address energy bound:
  REFUTED in this model by the fixed-point and
  arbitrarily large gap controls. No deduction
  of the DU/Einstein physical constitutive action.

Next falsifier: construct a source-selected
RELATIVE REAL stress action on the authenticated
joint-code graph, and determine whether the
unweighted persistent DU common mode has
additional cancellations under actual
chronological successor ordering and legal
Collatz reordering. The native active-phase
windows and unary prefix isometries now give
exact conditioned source cohorts; use these to
compare real folded payload correlations against
same-code coarse-grained controls, arbitrary-gap
even-birth families and false zero seeds.
Discounted recharge convergence and recoverable
graph addresses cannot be counted again as evidence
for real BBP normality or integer descent.
