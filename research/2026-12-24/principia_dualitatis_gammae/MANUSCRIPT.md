# PRINCIPIA DUALITATIS GAMMAE
## Native finite–analytic Gamma transport, signed prime-birth jets and the selected aperture

Research-only child of [CANCELLATIONIS VOLVENTIS #1038](https://github.com/femboy2112/SUCC/pull/1038),
exact parent bf3b8e36754484c59d109e19c1c6606f184899fb, tree
1b5a8d7ee31dfa6add724621e1639a10b6f09e00.
Authentic AP source #1034 at 4374c901719ab8378125527739c5d16a0dd3c172,
and DG protected packets via CV's read-only #1035 at 3839429e4260b0a33558f48c88aa74e55fa53d93.
No changes to any source sign, origin, prime residue, canonical registry or historical defaults.

## 0. Object and prior ancestry

The user proposed a finite dual to the Gamma integral in the
native accumulated Gamma force and changing analytic order as
changing the observer's level in the knowledge volume. We
formalize this as an invertible finite observation family on
actual chronological prefixes, with an explicit quotient when
only the terminal observation is retained. The goal is
selected base-16 normality, not merely finite decoding or an
average over different observers.

The normalized Gamma coefficients and fractional shift calculus
are classical. SUCC has an important predecessor in
[GCT-02/03](../../2026-11-16/gamma_carry_tower/THEOREMS.md),
which uses a declared cyclic auxiliary successor and
(2I-R)^(-s). The actual time-dependent BBP update is distinct.
The [negative-orders dossier](../../2026-11-15/causal_negative_orders/TRANSLATION_NOTES.md)
also distinguishes analytic negative-order distributions from
literal negative elapsed time. These sources are read-only.
The novelty below is their finite **nilpotent chronological**
realization on AP's genuine signed force and deck, a
prime-birth finite-field order jet, fresh+old conductor merge,
and a bounded-order selected-aperture transport theorem.
The canonical [frontier](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md)
and [audit](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md)
continue to treat normality as OPEN; none of our results
promote flagship status.

## DLG-01 — Exact Mellin lift and the normalization boundary

Take b=16, and a finite word of literal AP force f_j,...,f_(j+t-1)
(t≥1). Write a_k=b^k f_(j+t-1-k), k=0,...,t-1, and
C_k(s)=(s)_k/k!, C_0=1. Define

    P_(j,t)(s,z)=Σ_(k<t) z^k f_(j+t-1-k) C_k(s),
    P_(j,t)(s)=P_(j,t)(s,b).

At fixed t these are polynomials in s,z of degree at most
t-1 in each. For Re s>0 the genuine finite Mellin lift is

    G_(j,t)(s,z)=∫_0^∞ u^(s-1) e^(-u)
                     Σ_(k<t) f_(j+t-1-k) (zu)^k/k! du
               =Γ(s) P_(j,t)(s,z).

Absolute convergence is immediate termwise for this finite
sum in the half plane. G extends meromorphically, not
entirely in general. P=G/Γ extends as a polynomial; at
s=-n, Res G=(-1)^n P(-n,z)/n!, with removable pole if
P(-n,z)=0. These negative values are not literal divergent
integrals or negative elapsed time. At s=1, z=b,

    P_(j,t)(1)=A_(j,t)=Σ_(r<t) b^(t-1-r) f_(j+r).

No approximation or source modification. A single number at
s=1 is insufficient to reconstruct the whole word; (1,0)
and (0,b), in chronological order, give the same A=b.
The entire normalized polynomial determines all coefficients;
projection to a single slice is not information-preserving.
The exponential weight is the universal integration kernel,
not a replacement for the literal f. Retain the complete
polynomial and source marks; the normalized lift is a
classical finite Gamma identity, not an inference of π normality.

## DLG-02 — Finite chronological order group, seed/deck intertwiners

On a finite vector x=(x_0,...,x_(t-1)), define R by
(Rx)_0=0, (Rx)_r=x_(r-1) for r>0. Thus R^t=0.
Let the normalized finite order operator be

    T_s=(I-bR)^(-s)=Σ_(k<t) C_k(s) b^k R^k.          (DLG-1)

This is the truncated binomial polynomial, valid for all
complex s. Vandermonde convolution of the C coefficients
gives T_s T_u=T_(s+u), T_0=I, T_s^(-1)=T_(-s).
One can prove convolution first for formal power series
(1-X)^(-s) and (1-X)^(-u), substitute X=bR, or compare
polynomials in s,u and check nonnegative integers.
Generator ∂_s T_s|_0=Σ_(1≤k<t) b^k R^k/k. In particular
T_1 is radix accumulation and T_(-1)=I-bR is the signed
finite difference. No topology or infinite elapsed time is
needed. The chronological prefix projections commute with
T_s at compatible sizes because each row uses only its past.
The last component on a length-t f-vector is P_(j,t)(s),
the whole vector consists of all terminal-prefix lifts.
T_s is unipotent (all eigenvalues one) on this finite
carrier; do not infer spectral damping from Gamma terminology.

This becomes a change-of-order map on the literal AP states,
not an auxiliary fabricated cyclic clock. In window j,...,j+t,
retain raw Omega, integer W and fractional gamma with Omega=W+gamma.
Signed AP recurrence (CV-01/02):

    Ω_(r+1)=bΩ_r-f_r,
    W_(r+1)=bW_r+w_r,
    γ_(r+1)=bγ_r-f_r-w_r.

Define the three length-(t+1) seed-augmented innovation vectors

    qΩ=(Ω_j,-f_j,...,-f_(j+t-1)),
    qW=(W_j,w_j,...,w_(j+t-1)),
    qγ=(γ_j,-f_j-w_j,...,-f_(j+t-1)-w_(j+t-1)).

Exactly qΩ=qW+qγ and XΩ=T_1 qΩ, XW=T_1 qW, Xγ=T_1 qγ.
At ANY order s,

    T_s XΩ=T_(s+1) qΩ=T_s XW+T_s Xγ,

with both other components similarly intertwined.
This is a commuting diagram with explicit maps and inverses.
No new floor is taken after linear transport: generally
T_s W is not the floor of T_s Ω. If one projects again,
the new floor carry must be retained; the diagram does not
silently identify those different maps. The seed is the
boundary term of T_(-1), not a vanishing vacuum; omitting it
destroys the raw-history reconstruction. Also each four-pole
signed lane transforms linearly by the same T_s; never
replace the signed vector by absolute values.

For the two-variable lift, s(P(s+1,z)-P(s,z))=z ∂_z P(s,z)
as a polynomial identity (no division at s=0). At any
positive integer m≥2 the exact inverse to the order-one
terminal at fixed z is

    P(1,z)=(m-1) ∫_0^1 (1-x)^(m-2) P(m,zx) dx.

Indeed the Beta moment of x^k equals k!(m-1)!/(m+k-1)!,
which cancels C_k(m). Averaging raw linear observations
is not averaging exp(2πih P), and this identity cannot
transfer character cancellation across a nonlinear phase.

## DLG-03 — Knowledge-volume filtration and its exact debt

At z=b, C_k(-n)=(-1)^k binom(n,k) for k≤n and zero for k>n.
Therefore for n=0,...,t-1,

    v_n=P(-n)=Σ_(k≤n) (-1)^k binom(n,k) a_k,
    a_n=Σ_(k≤n) (-1)^k binom(n,k) v_k.               (DLG-2)

The signed binomial matrix is an involution (apply
binom(n,k)binom(k,i)=binom(n,i)binom(n-i,k-i) and
(1-1)^(n-i)). The rank of the first ell levels
v_0,...,v_(ell-1) is EXACTLY ell; invert the triangular
restriction to recover the ell most recent force events.
The unresolved fibre is the freely varying older t-ell
coefficients in the declared abstract word space, not an
assertion that they can be changed in the actual BBP source.
Any missing source coefficient remains missing.

At s=1 pay the entire residual

    A = Σ_(k<ell) a_k + Σ_(ell≤k<t) a_k.

The older contribution is not zero and can be arbitrarily
large for abstract words. For native positive f, it is
nonnegative; after division by b^t it is bounded by
A/b^t≤ε_j (CV-01/04), not necessarily small at the target
phase resolution unless that bound is compared to the aperture.
Exact finite controls mutate only a hidden old coefficient,
leaving all previously exposed levels unchanged. The next
level and order one detect it. Thus this is a genuine
nested finite filtration with explicit unresolved dimension
and source carry. It is an interpretation of the user's
knowledge-volume level, not a physical or dimensional theorem.
The signed matrix inversion may be ill-conditioned under
approximate measurements: the row sum of absolute
coefficients is 2^n, so a uniform error η costs ≤2^n η in
a_n. Exact source computations are rational; no rounding is
licensed.

## DLG-04 — Authentic signed pole summation by parts

Use literal r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
and fixed nonzero m=b^K-1, K≥1. AP cut J=D_r grows by
e_r∈{0,1}. At each strict edge r with cut J,

    f_r=m b^(r-J)[r(J+1)-r(J+2)];

here r(·) denotes the literal four-lane pole function, and
the subscript r chronology denotes a tick. On plateaus f=0.
For clarity write tau(J) for the unique strict-edge tick
at cut J inside the chosen window. Its analytic weight is

    H_J(s)=m b^(j+t-1-J) C_(j+t-1-tau(J))(s).

Let J0=D_j, J1=D_(j+t); if J0=J1 the force word is all zero.
Otherwise the normalized order polynomial is exactly

    P(s)=Σ_(J=J0)^(J1-1) H_J(s)[r(J+1)-r(J+2)]
        = H_(J0) r(J0+1)
          + Σ_(n=J0+2)^J1 [H_(n-1)-H_(n-2)] r(n)
          - H_(J1-1) r(J1+1).                        (DLG-3)

This is signed telescoping with both endpoints, plateau
chronology retained in tau, and all four literal lane signs.
At s=1, every interior coefficient is
-(b-1)m b^(j+t-n), not zero. At real s≥1, C_k(s)
is nondecreasing in k, so H_(n-2)≥b H_(n-1)>0;
the interior coefficients are negative. This is an exact
signed pole cancellation/imbalance relation, not a bound on
a character of P. Dropping one endpoint, complement or
negative lane changes the arithmetic. Exact tests compute
the cut sum from literal pole weights separately from the
chronological word.

## DLG-05 — Fresh prime birth jets and exact signed cancellation IN ORDER

The following local claim is unconditional. Let p>max(5,t-1)
be a prime, p∤m. Suppose it occurs in exactly one literal
denominator up to reference row J1+1, that denominator has
valuation one at p, and its row n obeys J0+2≤n≤J1.
Write that literal lane term c/(d p), p∤d, c∈{4,-2,-1}.
This is an actual first pole birth, already absent from the
starting reference B_(J0), which includes r(J0+1). It
enters the chronological force first negatively at cut n-2
and then positively at cut n-1. Both strict ticks are in
the window; their actual chronological gap includes all
plateaus.

Set k_hi=j+t-1-tau(n-2), k_lo=j+t-1-tau(n-1),
k_hi>k_lo≥0, and β=m b^(j+t-n)c/d mod p, nonzero.
Multiplying by p then reducing modulo p, the coefficient
primaries of P are exactly

    a_(k_hi) -> -bβ,    a_(k_lo) -> β,
    all other a_k -> 0.

All C_k(s) are polynomials over F_p because p>t-1;
this condition is not dispensable for general p-adic order.
For integral s or rational s with p-integral denominator,

    [pP(s)]_p=β[C_(k_lo)(s)-b C_(k_hi)(s)].           (DLG-4)

At s=1 this is (1-b)β≠0. Thus fresh primaries are
not erased at the native chronological order. The starting
γ_j is p-integral, so the actual circle lag satisfies

    [p(γ_(j+t)-γ_j)]_p=(b-1)β.

Raw floors are integers and cannot change a p-primary
component. This is a new finite certificate in addition to
the old protected packet in CV-06, not an assumption of
random prime phases.

Here is exact signed cancellation at a higher order:
let D=k_hi≥1 and Δ be forward unit difference in the
normalized analytic variable s (the signed stencil, not a
new chronological force). Since Δ^h C_k(s)=binom(s+k-1,k-h)
for h≤k, and zero for h>k, the order jet

    J_p(s) = Δ^(D-1) [pP(s)]_p = A_p s+B_p mod p,

has slope A_p=-bβ≠0. The constant is
A_p(D-1)+β if k_lo=D-1, otherwise A_p(D-1).
It is an affine permutation of F_p. Therefore every nontrivial
additive character has *exactly* zero complete order average:

    1/p Σ_(s mod p) exp(2πi h J_p(s)/p)=0,   p∤h.     (DLG-5)

Proof: it permutes every residue once; sum roots of unity.
No numerical cancellation, change of literal CRT phases or
unproved polynomial sum estimate is used. We preserve the
full coefficient list and lower-order levels; the jet by
itself discards all degrees below D-1. If D=0 on a separate
boundary-only probe, no such nonconstant-jet claim holds.
At primes p≤t-1, factorial denominators obstruct the same
F_p polynomial argument; preserve those marks separately.

For a finite bank of these fresh primes let M=Π_p p and
form the typed CRT readout J(s)=Σ_p J_p(s)/p mod 1.
The jets may have DIFFERENT derivative orders for different
primes; do not replace them by a single high derivative,
which could kill some marks. J(s) has slope K/M with
K=Σ_p A_p M/p, gcd(K,M)=1; constant likewise has denominator
dividing M. All M residues are attained once as s mod M.
Hence its complete order-character average vanishes for
M∤h. This is an exact cancellation of the **same source's
prime-resolved analytic jets**, not a time-frequency average
over the native chronological lag. The distinction is
essential and tested in DLG-08.

## DLG-06 — Old + fresh packet merge; improved actual lag conductor

For the old packet of CV-06 / DG, p>5 with

    P1_old: p=1 mod4, 2(J1+1)<p≤8J0;
    P3_old: p=3 mod4, 8J1+6<3p, p≤4J0,

the unique hit lies in the starting source and no new
denominator from the window carries p. CV's exact
p-primary formula for the selected lag is
[(b-1)m b^j (b^t-1) rho_p]_p/p. The signed correction P(s)
is p-integral at every integer analytic order (integer
binomial coefficients) and also at p-integral rational s
if p>t-1; its jet cannot erase the protected old residue.
Some old primes may be lost if they divide the multiplier.
Their product divides |(b-1)m(b^t-1)|.

Add the fresh sets

    P1_new: p=1 mod4, max(8(J0+1),2(J1+1),5,t-1)<p≤8J1;
    P3_new: p=3 mod4, max(4(J0+1),(8J1+6)/3,5,t-1)<p≤4J1,

excluding divisors of m. For P1_new the literal pole p is
in row J0+2,...,J1, and no other multiple occurs up to
J1+1: 2p and 3p are not in the four residue lanes, and
4p exceeds the maximum denominator. For P3_new the
only hit is 2p; p is not in the lanes and 3p exceeds that
maximum. These are the DG packet inequalities translated
to the newly exposed interval. Each such fresh prime is
guaranteed by DLG-05 to survive the actual lag denominator.
The sets are disjoint from their old class, and the 1/3
classes are disjoint. Their product times the surviving old
product divides den(γ_(j+t)-γ_j), finite exact statement.
The probe also accepts other actual unique fresh pole hits
when the literal source audit certifies them; no PNT used
in finite verification.

**Macroscopic shell corollary (classical PNT-AP input):**
fix K. For j,j+t in [N,N+floor(N/2)), t≥1,
J0=j-O(log j), J1=j+t-O(log(j+t)), r=J1-J0=t+O(log N).
Thus J1≤(3/2)J0+O(log N). All thresholds and ranges lie
in fixed compact proportional intervals for large N
(except a possibly degenerate short interval). The
classical prime number theorem in arithmetic progressions
for modulus 4, as invoked in DG/CV, gives uniformly
theta(x;4,a)=x/2+o(N) on these ranges. Empty intervals
contribute zero; a formally negative length of O(log N)
is absorbed into o(N). Discarding finitely many primes
dividing m costs O_K(1).

    log old P1 = 3J0-r + o(N),
    log old P3 = (2/3)J0-(4/3)r + o(N),
    log new P1 = 4r + o(N),
    log new P3 = 2r + o(N).

In particular the fresh bank alone has log M≥6r-o(N)
for macroscopic t, and the aggregate of old+new costs
at most log|(b-1)m(b^t-1)|=t log b+O_K(1) in lost
old factors. Subtract only once, because disjoint old
primes have a product dividing that multiplier.
Consequently

    log den(γ_(j+t)-γ_j)
       ≥ (11/3)J0 + (11/3)r - t log b - o(N)
       = (11/3)j + (11/3-log b)t - o(N).              (DLG-6)

Since 11/3-log16>0, EVERY such distinct pair has denominator
at least exp((11/3-o(1))N) at this relative shell scale.
This improves CV-06's earlier conservative 1.1137N bound
by accounting for both residue classes and the new signed
births. There is no new prime-distribution theorem here:
this consequence inherits the standard PNT-AP and
the AP cut estimate. It contains no assertion of angular
near-spacing or normality. Enormous denominator does not
bound how many reduced fractions are near zero.

## DLG-07 — Bounded analytic levels preserve the selected aperture

This is a direct transfer on the SAME native signed data,
not an order ensemble. Use CV's I_N=[N,2N), L growing,
Q=b^L, raw word Z_(j,L)=W_(j+L)-QW_j, and
a_j=P_(j,L)(1)/Q≥0. Retain the exact terminal fraction and
both endpoints. For real order s (even separately chosen
at each j), define the deformed observable

    η_j(s)= Z_(j,L)/Q + P_(j,L)(s)/Q + γ_(j+L)/Q mod 1.

At s=1 this is precisely γ_j; η(s) is NOT a new source
trajectory or a physical observer unless separately justified.
For |s|≤M, M a fixed positive integer, |C_k(s)|≤C_k(M)
and C_k(M) nondecreasing in k. Because native f≥0,

    |P(s)-P(1)|/Q ≤ [C_(L-1)(M)+1] a_j
                  ≤ C_M (1+L)^(M-1) * 1024/N.       (DLG-7)

Last bound is the inherited CV-01/04 mature source error
a≤ε_j. It is uniform over s, j, even if s changes at each
observation. In signed nonpositive models one must replace
a by the sum of absolute weighted forcing and establish
its separate bound; no such replacement in the literal
signed lane data is performed.
At L=floor(theta log_b N), 0<theta<1, Q times the bound
in DLG-7 tends to zero. Thus the entire bounded analytic
order family lies within o(1/Q) of the native circle phase,
uniformly.

More directly let v_j=P(s_j)/Q, A=max v_j-min v_j. Then
η_j=Z_j/Q+v_j+γ_end/Q mod1, and Q A=o(1) uniformly here.
The same exact CV-7/8 argument applies including signed
v: equal z=Z mod Q implies a circle near-collision at
1/Q+A, and for a near pair at δ, z-difference mod Q lies
within Q(δ+A)+1. For empirical z collision Col(z), the
order-deformed near count obeys

    Col(z) ≤ C_near(η,1/Q+A),
    C_near(η,δ) ≤ min(Q,2ceil(Q(δ+A)+1)+1) Col(z).

Proof is the circle identity, then Cauchy–Schwarz for each
cyclic label shift as in CV-04, no seam-density hypothesis.
In particular for δ=2/Q and Q A=o(1), both sides differ
from Col(z) by a bounded factor. Hence a CV-9 style
near-collision bound for ANY such bounded-order
observable (including changing real levels) at that
mesoscopic scale transfers to the native observer and
vice versa, with unchanged subexponential class. Similarly
for any growing cofinal L with Q(1+L)^(M-1)/N→0.
This is a useful selected-aperture rigidity: bounded order
deformation cannot manufacture normality or persistent
locking at an otherwise equivalent resolution. The
hypothesis is the actual bound on the order deformation,
not merely analytic continuation of P.

There is a sharp categoric gap: DLG-5 sums analytic
order residues mod p, or mod the exponentially large M,
and takes derivative orders up to t-2 in a possibly
macroscopic window. DLG-7 controls bounded REAL order in
a logarithmic/cofinal aperture, not such a sweep. Even
within a finite field, a zero complete mean says nothing
about a particular selected s=1. No transport of the
order average to the native chronology has been proved.

## DLG-08 — Hostile exact-force rational lock, selection hole

Stronger than CV-07's approximate-force comparison on
each finite late window: it is possible to retain the
ENTIRE exact Mellin lift P(s,z), the same literal force word
at every step, all current genuine odd primaries and any
prescribed finite dyadic marks, and still lock all winding
emissions in that finite window by altering the seed.

Let native completed shadow α and ε_r=Ω_r-b^r α as in CV,
0<ε_r<1 on a sufficiently late finite window j,...,j+t.
Let M be LCM of its actual raw/force odd denominators.
Choose Q odd coprime to M arbitrarily large, q=u/Q with
u divisible by 2^A and q as close to -α as desired.
The grid spacing 2^A/Q tends to zero. On the finite
window set Ω'_r=Ω_r+b^r q.
For sufficient accuracy |α+q|< min_r(ε_r,1-ε_r)/b^(j+t),
so every Ω'_r∈(0,1), W'_r=w'_r=0. The original exact
affine force equality remains bΩ'_r-Ω'_(r+1)=f_r.
The difference is p-integral for all primes in M and
zero mod 2^A; every retained old primary is unchanged.
The complete f-coefficient polynomial and all its
analytic jets (even at unbounded order) are identical,
not merely close. New outside denominator support and
a different rational anchor are necessary; this is not
the authenticated zero-origin BBP carrier. The exact
finite implementation uses a certified common rational
interval for α, never a numerical π oracle, and applies
to genuine late plateau-containing holdouts.

This is a precise no-go for deriving selected cancellation
from the force-based analytic spectra plus arbitrary
finite old marks, UNIFORM over unrestricted rational
anchors. It does not contradict CV-05: a single fixed
rational anchor has the same asymptotic normality class.
Here q may vary with the finite window, its denominator
grows, and no coherent zero-origin sequence is claimed.
A same-force unrestricted REAL seed Ω'_0=Ω_0-α would
produce Ω'_r=ε_r for all r, a global lock, but it is
not an admissible rational literal origin. Full seed
augmentation in DLG-02 excludes this alias exactly.

Next verdict-changing theorem: prove a selected bound
for η at some admissible growing L, using the exact
seed-augmented order group, the actual prime births and
joint old/present signed source support, with explicit
finite aperture transfer DLG-7. Sufficient fixed-scale
test is CV-9. Equivalently (sufficient) bound a suitable
nonnegative Fejér-weighted chronological sum of
|N^(-1)Σ_j exp(2πih γ_j)|² by b^o(L) for harmonics
up to order b^L. Do not swap a Fejér chronological
variable for a complete analytic-order average. A
candidate transfer must distinguish the exact-force
wrong-seed controls, not merely force/jet equality.
No proof of this selected bound yet.

Carry ledger: literal four signed poles and both
telescoping endpoints, true plateau chronology, weighted
force coefficients, complete normalized polynomial and
meromorphic Γ factor, seed innovation, integer deck,
fractional phase, signed winding, cofinal future residual
(CV source bound, not reconstructed beyond authorized
aperture), all actual fresh/old primaries and lost factors,
prime-specific jet orders and lower-degree annihilated
components, exact deformed slit and terminal phase,
finite-resolution and hidden-support debt; missing
information never set to zero. No base changes to the
actual carrier, no alternate source family admitted.
