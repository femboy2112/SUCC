# PRINCIPIA MENSURAE CONTINUAE
## Cardinal continuum address measurement, conditional spectral transport, and analytic source pinning

2026-12-27. Additive research child of
[PR #1158 PRINCIPIA SOLENOIDIS FIBONACCIANI](https://github.com/femboy2112/SUCC/pull/1158),
immutable head `2723ebf04b352b906e980fb95dce0251319c27f8`.
Dependencies: OM-S (shortened Oily-Macaroni), AO-1–3/5
(marked observation, native Gamma and paid Talisman), RP-02/04/05/07/08
(Pascal maximum and fixed-source safe interval), SF-05–08 (chronological
resonance versus formal winding). [Claims](CLAIMS.md) · [Code](continuum.py) ·
[Validation](VALIDATION.md) · [Receipt](receipt.json).

Leah's proposed reorientation: obtain analytical truths about actual
arithmetic objects, and read their Collatz addresses directly from the
continuum. Strong faithful construction: a positive cardinal interpolation
of a measure on **actual integers**, whose projective finite address laws
are compatible with the marked affine correspondence; then an analytic
moment detector of fixed positive surviving sources. Not a physical
measurement claim or a new proof of Collatz. A spectrum computed from a
finite set of paths is not an oracle for a missing path.

### MC-01 — The marked binary/ternary span and its refinement

Use the original shortened map T(x)=(3^b x+b)/2, b=x mod 2, on Z;
positive dynamics is its invariant subdomain N_{>0}. No root cut.
For a labelled word w=(b_0,...,b_{N-1}) set L=2^N, H=3^sum(b),
C_0=0, C_{i+1}=3^{b_i}C_i+b_i 2^i. Then

    L T_w(x)=H x+C
    r_w=(-H^{-1} C) mod L; 0<=r_w<L
    s_w=(H r_w+C)/L.

The source span is Z <- Z -> Z, with legs k -> r+L k and
k -> s+H k. Both are injective. It retains w, L,H,C,r,s,
all finite chronological prefixes, and a common source occurrence.
The target/source deck coordinates k are exactly the same.
An extension b has d=(b-s) mod 2 and

    k=2k'+d
    r'=r+L d, L'=2L
    s'=(3^b(s+H d)+b)/2, H'=3^b H
    C'=3^b C+b L.

Proof: induction from the identity span, partition its k into two
parities and use H odd. Each child ends in an integer and selects the
actual next bit. The r' permutations cover all residues mod 2L.
The affine formula proves cancellation and uniqueness of C and s.
Thus lawful word iff x belongs to r+L Z, not simply an integer endpoint
test without the branch history. The pullback of the target leg with
the next lawful source cylinder is exactly the displayed subset of k.
The universal comparison for composing successive spans is the unique
matching common middle integer. Associativity is the rebracketing of
marked triples; erasing words before pullback is not licensed.

The inverse system of binary words with prefix truncation is isomorphic
to the finite residue tower by these permutations, so its limit is
homeomorphic to Z_2. This classical parity conjugacy does not imply that
all inverse-limit words are positive integers. On the full signed integer
lattice each actual source gives one word; that image is dense, not closed.
On the adelic affine chart the slopes (H/L, L, 1/H) at R,2,3 multiply to 1;
the translation and deck marks cannot be reconstructed from these slopes.

For accelerated odd words a=(a_1,...,a_n), set V=sum a, P=2^V and
expand each a_i as (1,0,...,0), length a_i. The terminal NEXT bit must
be 1 (without performing it). RP's exact native deck U,W then supplies

    x=(2U+1)+2P k, y=(2W+1)+2H k,
    P y=H x+C, H=3^n, C=B+D, D-B=P-H.

So the shortened span with the extra terminal parity restriction has
source/target strides 2P,2H, *not* P,H. The bridge is implemented via
`Affine23.parity` and `deck` from the authentic carrier; an independent
OM `P_word` and literal `T` replay verify it. No alternate map fitted
to experimental sources.

### MC-02 — Cardinal continuum measure and finite spectral projectors

Let K(u)=sinc(pi u)^2 with the removable value 1 at zero, where here
sinc(pi u)=sin(pi u)/(pi u). For real t define a probability law on Z,

    mu_t({m})=K(t-m).

The sum is 1 by Parseval in L²([-1/2,1/2]), applied to the unit-norm
exponential exp(2pi i t v) and the integer Fourier basis. At t integer
this is the Dirac measure at t. At noninteger t every integer has
positive mass. This deliberately uses the full Z; conditioning on
positivity is possible but changes the unconditioned periodic formulas.
No negative or zero path is passed off as a positive source.

Define

    D_L(u)=|L^{-1} sum_{j=0}^{L-1} exp(2pi i j u/L)|²
         = sin²(pi u)/(L² sin²(pi u/L)).

At removable singularities use the continuous value. The elementary
identity K(Lv)=D_L(Lv) K(v), followed by Parseval, gives

    mu_t(w)=sum_k K(t-r-Lk)=D_L(t-r).

The full word measurement has Fourier coefficients at frequencies
j/L, |j|<L, exactly (L-|j|)/L² and origin phase -j r/L.
Thus refinement increases frequency resolution, not maximum bandwidth.
This is a constructed real character instrument, not a free historical
prime conductor or an algorithmic speedup; a direct menu of all words
has exponential size. For t on Z the selected chronological word is
unique at each depth. For any real t partition and total probability
give mu_t(w)=mu_t(w0)+mu_t(w1); direct identity
D_L(u)=D_{2L}(u)+D_{2L}(u-L) also follows by even/odd summation.

The finite compatible laws determine a unique probability on the word
limit (cylinder sigma algebra); existence here is already given by
pushforward of the countably atomic mu_t. Every unrealized 2-adic word
has decreasing preimage sets with empty intersection in Z, hence zero
mass; the entire noninteger-word complement has measure zero because
the pushforward is supported on the countable realized image. This is
stronger than just every ghost singleton having mass zero.
For fixed integer x, its complete address has mass K(t-x);
for |t-x|<=1/2 this is at least 1-pi²(t-x)²/3 by the elementary sin
bound. That is uniform in depth, not a claim of noiseless finite
precision identification.

### MC-03 — Conditional ping-pong, all carry, and two-mode rigidity

For any selected word of nonzero mass set u=(t-r)/L.
Conditioning, the exact law on the common deck k is K(u-k). Indeed
the real factor D_L(t-r) cancels by the product identity above.
The transported center is (Ht+C)/L=s+H u, and

    Pr(Y=s+H k | w)=K(u-k).

This is shape preservation in the marked quotient coordinate, not
translation of a free real probability density. The affine graph is
retained. The next branch selection has probability D_2(u-d)
=cos²(pi(u-d)/2), and the new coordinate is u'=(u-d)/2. Then
conditional shape repeats. Odd cylinder restrictions have the same
formula using strides 2P,2H and the canonical odd origins.
If t is an integer outside the rail probability is zero and the
conditional instrument is undefined; in particular an apparent
u=1/2 can be unattainable on a nonempty dyadic prefix.

For theta in [0,1) define the common-deck complex character readout

    Phi(u,theta)=sum_{k in Z} K(u-k) exp(2pi i theta k)
        =(1-theta) exp(2pi i theta u)
          +theta exp(2pi i (theta-1)u).

Proof without invoking a conditional convergence theorem: the Fourier
transform of K with exp(-2pi i xi t) convention is the triangular
function (1-|xi|)_+, by the autocorrelation of the unit interval
indicator. Multiply the left side by exp(-2pi i theta u); it is
continuous and 1-periodic (locally uniform absolute summation).
Its j-th Fourier coefficient after substituting v=u-k is exactly
(1-|theta+j|)_+. Only j=0,-1 survive. Uniqueness of continuous
periodic functions from their Fourier coefficients proves the formula,
including theta=0. It implies the exact visibility identity

    1-|Phi(u,theta)|²=4 theta(1-theta) sin²(pi u).

For a non-aliased character 0<theta<1, unit visibility iff u is
integral. This is an exact rigidity of the declared interpolation,
not of physical measurements or of arbitrary probability kernels.
Amplitude and phase are separate. For any rational frequencies
alpha,beta on the source/endpoint, the joint phase has base
alpha*r+beta*s and theta={alpha*L+beta*H}; both terms carry the base.
The annihilator of the common translation lattice Z(L,H) is exactly
alpha L+beta H in Z. In that case the joint read is a pure phase even
off-grid. It does not certify integrality: choose alpha=1/(2L),
beta=-1/(2H), u=1/3. Both individual moduli are 1/2 and the joint modulus
is 1. This admissible control refutes multiplication of marginal phase
coherences. For the empty span u=1/2 can even yield zero marginals
with a unit joint (frequency cancellation). The rail chart is the
common witness required by AO-1.

The two-mode identity itself refinements coherently:

    Phi(u,theta)=sum_{d=0,1} D_2(u-d) exp(2pi i theta d)
                              Phi((u-d)/2,{2 theta}).

Proof: split k into its two parity classes and use MC-02 again.
A zero-weight branch contributes zero without defining a forbidden
conditional observation. When reading a later endpoint one must
transport its frequency and base along its actual affine mark, not
multiply independent marginal distributions. This is a native
continuum version of the ping-pong law. It couples to the paired
Eisenstein/SF rank chart via the same unwrapped (V,n) and carry,
not by equating a real mixture with a finite Eisenstein winding.

### MC-04 — Honest Talisman admission, phase hiding, and quotient price

At the endpoint rail s+H k a ternary turn with beta=j/3^d has
theta={jH/3^d}. For shortened H=3^n (or 2*3^n for the accelerated
odd deck), a primitive j is aliased exactly at d<=n. For d>n the
phase contrast is nonzero and MC-03 yields the unit-visibility
criterion on the conditional law. In the odd case the unit factor 2
is kept. The base beta*s is also kept, not rounded away.

This is an exact arithmetic character calculation. To use an actual
paid native Talisman menu, call `first_birth(3,d)` and
`masked_family(epoch,((3,d),),operands)` from AO-3, checking the
original TL-01 zero-source historical conductor. These are simulations
of two paid integer mask turns per operand on the authentic BBP
history (not arbitrary new physical reads). The reported turn
(x mod 3^d)/3^d is exact for each supplied integer x. In the prefix
(1,0,1), H=9: depth 1 aliases all endpoint lifts; depth 3 resolves k
mod 3, using its actual born epoch. The quotient k can be read at
depth 1 only as a computed/supplied operand; obtaining k from the
raw endpoint requires the extra two ternary digits and knowing s.
No free binary character or free deep Talisman observation inferred.
This is the same ramification price as RP-07/SF-07. Arithmetic
evaluation of the infinite two-mode sum is not an infinite menu of
paid turns. Talisman phase modulo 1 never substitutes for unwrapped
carry C or full chronological rank.

### MC-05 — Computational Gamma and the address resolvent

Let I act on bounded functions f:Z->C by

    If(t)=sum_m f(m) K(t-m).

Every such sum extends to an entire function by normal convergence
on compact subsets of C: for large |m| each term is O_compact(m^-2).
On the real line I is positive and isometric for the sup norm,
since evaluation E at integers gives EI=identity and the kernel
is a partition of unity. The image with this norm is complete;
IE is a projection onto it on bounded continuous real functions.
This declared cardinal reconstruction is not the unique bounded
entire interpolation from integer values: sin(pi t) vanishes there.
Finite pinning alone is even weaker (I of a single unpinned
Kronecker delta is a counterexample).

On the Banach image define the chronological operator U=I (f->f o T) E.
It is positive, norm one, and U^j=I (f->f o T^j) E. On all integers
the diagram commutes exactly. The continuum formula, with full words,
is

    I(f o T^N)(t)
      =sum_w D_L(t-r_w) sum_k f(s_w+H_w k) K(u_w-k).

Boundedness justifies interchanging sums. This is the realized
pullback/pushforward of the marked spans in MC-01; conditional state
and raw history can be recovered by retaining the labels. This
operator is NOT generally f(T(t)) for any naive real extension T,
and a scalar mean is not a sufficient mark (AO-1). At noninteger t
the absolute first moment of mu_t already diverges, as K(t-m)
has an exact positive numerator times (t-m)^-2. In particular one
must NOT average unbounded affine integer states as though this
were a finite-energy probability. Keep their full exact marks or
truncate on a declared finite source interval.

For each bounded finite chronological lane f_i(m) with common cut
and source ensemble, linear interpolation commutes with native
AO-2 Gamma G_s(rho,L_-)=(1-rho L_-)^-s, because the convolution
contains finitely many entries. The inverse G_-s recovers each
dressed lane; for each word the implementation uses the actual
rational `gamma` on raw P,H,C,r,s and branch bits, with no lane
addition before inversion. On a fixed horizon these lanes are
bounded across words. Exact coefficients extend linearly over C;
the actual code retains rational inputs and an exact two-branch
mixture at t=1/2. The weighted mixture with labels erased is NOT
invertible into the individual histories. The uncut and root-cut
clocks and occurrence-graded Gamma in previous packets remain
distinct.

Write B(t)=I(b)(t)=sin²(pi t/2), where b is the parity bit. Then the
full chronological Cantor address is

    A(t)=(2/3) sum_{j>=0} 3^-j U^j B(t)
        =(2/3)(I_operator-U/3)^-1 B(t).

Absolute norm convergence and the resolvent identity give the
unique bounded solution in the cardinal image of
U A=3 A-2 B. This is the order-one binomial/Gamma resolvent of
the transported operator (same polynomial functional calculus,
NOT a claim the native BBP force clock has become the Collatz
clock). General shape (I_operator-q U)^-s with |q|<1 follows by
the same binomial convolution as AO-2. At integer x, A(x) has
ternary digits 2 b_0,2 b_1,... . It is the cardinal interpolation
of the bounded integer address scalar, hence entire; construction
uses only finite masks and a uniform geometric tail. A prefix of
length N occupies an interval of width 3^-N separated from other
prefix intervals by at least 3^-N. Recovering the first N bits
from an ideal measurement with error strictly below 3^-N/2 is
possible on the integer-address support. No arbitrary finite
precision access to the infinite chronological address.

The uncut trivial shortened ground cycle has A(1)=3/4, A(2)=1/4.
For hostile signed controls A(0)=0 (all zero word), A(-1)=1
(all one word). None of these four values pins the entire function
without a further dynamical specification. Prefix bits, scalar
address, full carry and phase can all coexist in the same joint
marked readout; one does not pay for another.

### MC-06 — A positive continuum detector of actual surviving sources

For any S subset Z let F_S=I(1_S). For real t, F_S lies in [0,1],
and F_S(m)=1_S(m) exactly. For t outside Z,

    F_S(t)=sin²(pi t)/pi² * sum_{x in S} 1/(x-t)².

The quotient pi² F_S(z)/sin²(pi z) is meromorphic with exactly double
poles at x in S, each principal part (z-x)^-2 and coefficient 1.
Indeed the other summands converge normally near any integer; an
integer outside S has a removable singularity. Thus an exact analytic
germ on an open interval identifies the support by continuation; finite
noisy samples do not automatically supply such a germ.

Consequently a zero at *any fixed noninteger real observation
point* is equivalent to S empty. For a decreasing sequence of
integer sets S_N, F_{S_N} decreases pointwise to F_intersection
and converges normally on compact complex subsets (dominate by
the summable compact tail of K). If f_N is instead merely
density-small this need not hold. In particular S_N=27+2^N Z has
Haar density 2^-N but F_{S_N}(t)=D_{2^N}(t-27) tends to K(t-27),
not to zero. At the actual source t=27 every reading remains 1.
This gives a concrete falsification of Haar-density -> fixed-source
extinction and explains why formal inverse-limit winding is not a
proof of actual survivor exclusion. More generally an individual
actual source always contributes its fixed cardinal atom to the
whole decreasing survival sequence.

The no-child-atom-left-behind principle is thus an exact analytic
target, not a density claim. No arbitrary compact finite source
bank is promoted to a universal statement.

### MC-07 — Exact analytic source pinning via reciprocal moments

Take any subset S of positive odd integers >=13. At t0=1/2 define
the positive Stieltjes moments

    W_p(S)=sum_{x in S} (2x-1)^(-p), p=2,3,... .
    W_2(S)=pi² F_S(1/2)/4.
    W_p(S)= [pi²/(2^p (p-1)!)] *
       (d/dt)^(p-2) [F_S(t)/sin²(pi t)] at t=1/2.

Termwise differentiation in a neighborhood avoiding the integer
grid is justified by normal convergence; (d/dt)^r (x-t)^-2
=(r+1)! (x-t)^(-2-r). This recovers actual integer moments
from a continuum analytic field, without forward replay in the
measurement decoder. If S is nonempty and M=min S, then

    (2M-1)^(-p) <= W_p(S)
         <= (2M-1)^(-p) + (2M-1)^(1-p)/(4(p-1)).

The upper bound is the first term plus integral of a decreasing
function along the odd progression of stride 2. Therefore

    lim_{p->infty} W_p(S)^(-1/p)=2M-1.

If S is empty all moments are zero; use +infinity for the
minimum reciprocal limit. Equivalently the positive compact
diagonal operator D_S on ell²(odd >=13) has diagonal entries
1_S(x)/(2x-1). W_p=Tr(D_S^p) and ||D_S||=1/(2M-1).
No stochastic phase assumption. The moment is an actual
spectral radius measurement of the smallest surviving atom.

More strongly, given only certified bounds l<=W_p<=h, for odd
m>=13 use

    h < (2m-5)^(-p)   (omit if m=13),
    l > (2m+3)^(-p) + (2m+3)^(1-p)/(4(p-1)).

Then no survivor <=m-2 could fit the upper bound, and if there
were no survivor <=m, the tail beginning at m+2 would violate
the lower bound. Thus M=m, certified without the decoder
accepting a candidate trajectory as input. An inadequate aperture
returns UNKNOWN, not empty. This is a genuine finite source
pinning theorem for the declared continuum observation.

There is even a uniform finite aperture if a seed cap B is declared.
When M<=B and integer p>=2B, write a=2M-1 and h0=a^-p.
The upper tail from M+2 relative to h0 is
(a/(a+4))^p [1+(a+4)/(4(p-1))] < 1/2:
Bernoulli gives (1+4/a)^p >= 1+4p/a >5, while the bracket
<=1+(a+4)/(4a)<3/2 (a>=25). Also W_p(S)<=5h0/4.
For M>13, the preceding possible atom has weight
(a-4)^-p >5h0 by the same inequality. Consequently any certified
interval containing W_p with width <= (2B-1)^-p/2 passes both
decoder inequalities at M (the lower tail bound is strict).
This gives an explicit finite precision budget for analytic
minimum extraction from a known positive-support class; it may
be expensive, and does not guarantee a survivor exists below B.
A synthetic large-seed holdout tests this worst-case aperture,
separate from the actual Pascal hierarchy.

### MC-08 — Pascal safe survivor field, exact zeta sums, outstanding gate

For x odd >=13, let S_N consist of the actual sources with all
first N accelerated endpoints >=x and every prefix maximum-carry
in its actual RP rank/terminal fiber. This is decreasing. The native
carry maximum displaces a source by (Mcarry-C)/H, a nonnegative
even integer with a positive smaller source if strict (RP-04).
Any least positive Collatz counterexample is odd >=13 (direct
finite replay of the smaller seeds), cannot descend below itself,
and cannot have a strict carry displacement: the smaller source
would have the same future and reach 1. To see positivity and
legality directly, a rival C' with the same rank and C' congruent
to C mod H satisfies 3^n | P y - C'. Its last letter a gives
2^a y=1 mod 3 by reduction of the carry recurrence modulo 3.
Hence y'=(2^a y-1)/3 is a positive odd integer, and cancelling
the last letter gives the analogous 3^(n-1) congruence. Induct
back to the seed x'=(P y-C')/H, a positive odd integer. If
C'>C then x'<x. This excludes the possibility that a negative
formal rival incorrectly certifies descent. Hence a least
counterexample lies in all S_N.
Conversely if Collatz holds, each x>=13 eventually drops below x.
Thus

    Collatz <=> intersection_N S_N empty
            <=> W_2(S_N) -> 0
            <=> F_{S_N}(1/2) -> 0
            <=> ||D_{S_N}|| -> 0
            <=> L_P(N) -> infinity.

This equivalence is the new precise continuum obstruction; no
implication asserts its vanishing. Positive S_N are not fictional
residue classes. Each finite depth is a disjoint union of exactly
the following source intervals, using inherited FR chamber
55*i-34*V_i>0 for safe x>=13, native maximum filter `bucket`,
and all prefix inequalities (P_i-H_i)x<=C_i.
For completeness the FR rank window follows directly: for one
accelerated letter ending at y>=13, (y+1)/(x+1)=3(y+1)/(2^a y+2).
At a=1 the ratio is 3/2, and each further valuation multiplies
it by at most (y+1)/(2y+1)<=14/27. Thus
(y_i+1)/(x+1)<1 whenever 34 V_i>=55 i, using
(3/2)^34 (14/27)^21=558545864083284007/562220051373121536<1.
That contradicts safe endpoint y_i>=x. The finite enumeration
room is therefore rigorously bounded without an arbitrary
source cap. The cells have the form:

    x=a+d j, j=0,...,M-1 or j>=0 (infinite);
    d=2P, a=first lawful positive odd source.

The inherited safe interval solver implements all prefix inequalities
and maximum-carry heredity; no positivity of a formal real inverse
is substituted. Distinct accelerated words at common depth partition
the source by unique deterministic history. Refined intervals may
be empty, finite, or infinite. For each nonempty cell,

    W_p(cell)=(2d)^(-p) sum_{j=0}^{M-1} (j+(2a-1)/(2d))^(-p).

This is a finite Hurwitz-zeta difference or an infinite Hurwitz-zeta
value; no zeta zeros are used. For exact computational quadrature
sum a finite number of terms then bound by elementary decreasing
integrals (all rational for integer p>=2). Round each rational cell
interval outward on a declared dyadic grid and add; this is a
rigorous finite interval on the **uncapped** survivor mass. With
Z_N(z)=sum_{x in S_N} z^(2x-1), 0<z<1, each cell has the exact
geometric generating function with ratio z^(2d), with a truncation
numerator for finite cells. Tonelli gives

    W_2(S_N)=int_0^1 (-log z) Z_N(z) dz/z
            =int_0^infty u Z_N(exp(-u)) du.

For integer p>=2 replace the log or u by its (p-1)-st power
divided by (p-1)!. This is classical Gamma integration,
distinct from the finite chronological Gamma in MC-05.

Chronological reserve: define losses E_i=W_p(S_{i-1})-W_p(S_i)
as nonnegative disjoint extinguished-source masses. Native
order-one rho=1 Gamma accumulates them on the marked finite
loss tape; inverse gamma recovers each loss. Their total cannot
exceed W_p(S_0), but proving equality for every source is
exactly the missing theorem, not a consequence of positivity
or finite budget. The spectral aperture W_2(S_N)<(2B-1)^-2
excludes every surviving seed <=B, hence excludes any least
counterexample there. MC-07 sharpens this using higher reciprocal
moments to isolate the actual smallest survivor.

**Next falsification opportunity.** Seek a bound on the actual
geometric sum Z_N(z) under the native Pascal/Gamma/Talisman
chronology that forces the positive reciprocal moment to vanish,
uniformly with control of the source-near region (not just Haar
densities or high-index tails). The tail is summably bounded;
all fixed-source obstructions have an exact nonzero atom.
A useful candidate must exclude the nested single-source
Haar control in MC-06 and retain the born-epoch carries in MC-04.
A recurrence for weighted loss that is strict for every remaining
source, with source-dependent total exhaustion rather than
merely finite cumulative loss, would pay the open SF-08/RP-08 debt.
Do not declare Collatz proved before that estimate exists.
