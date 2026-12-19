# PRINCIPIA CONTACTUS CUCC — precision transport, finite causal life and the source-contact firewall

2026-12-15. OBJECTIVITATIS VII, parent 4ee4057631269648cc43ff6f711b167fbaf042d7
(draft PR #933), Main XXXI 58fc90ef24ef75d0dd070b023979db06a1524b5d.
Continuation of [RESIDUI](ATTRACTOR.md), [RAMIFICATIONIS](RENORMALIZATION.md),
[MATERIALIS](MATERIAL.md), [EHHS](EHHS.md), [VARIATIONAL](VARIATIONAL.md),
and [the original selected carry criterion](../../../docs/principia/PROOF_SPINE.md).

The desired arrow is authentic rooted arithmetic -> sublinear
renormalized phase stress. Work orthogonally to the preceding
scalar attractor: determine exactly how much rooted, odd-rail-
preserving source perturbation can affect the selected phase
geometry, construct a source-adjacent bounded-stress comparison
law, and quantify why transfer back to exact pole contact is
not free. This round pays an independent finite reference
reservoir and a sharp finite causal support mechanism, but
does not establish the reservoir at the literal selected zero
origin.

## Hole contract and preregistered tests

Fix B, d=B (unless stated otherwise); use literal r_n and U_0=0.
Let S_B be OB-44/46's equal-scale primitive Green tower, computed
on the exact rational raw windows I_j=[B+j,2B+j), 0<=j<B.
The positive tail makes completed tower error O(B^-1).
Wanted an independently constructed comparand with S_B=o(B),
same root and odd-primary tape, and total dyadic precision
cost o(B), or a law on actual arithmetic readouts with a
subextensive information transfer bound protecting the selected
phase vector. For weaker R1 it suffices that a comparator has
positive middle-half fraction and the affected-return density
goes to zero. Status OPEN for the actual source. The existence
of such a comparator with vanishing phase-tower density would
imply normality, not make it automatically easier. The new
independent work is the exact support/precision estimates,
explicit bounded-height comparison law, exact covariance and
concentration, and distributed small-action lock.

Known failures: OB-36 sheet conjugacy; OB-40--43 reciprocal
attractor and stable Hessian; OB-48--49 single exponentially
high denominator injected lock. This round explicitly tests
whether bounding individual rational heights can repair that
failure at the level of a class allowing many small edits.
Reject it if polynomial-height distributed edits lock the
shell with small nominal action. Exact source authentication
has its own discrete gap (OB-49); none of these mutants
satisfies all exact pole assertions.

Probe domains fixed before running: a multi-edit cancellation
fixture with four signed dyadic taps and odd mutation 1/3;
single front with four reveal depths for 3 radix digits;
three adjacent one-digit active blocks with 4096 independent
grid choices; distributed lock at B=16,32,64,97,128,257,
with exact primitive energy on all B raw windows, rational
distance bounds, height/action, root/odd-bank checks. B=257
is a new extrapolation regime, not a blinded holdout. A
smaller repeated window covariance with overlapping supports
must agree with exact counts. After deriving return-lifetime
extension, also check it on the mixed-edit fixture and a
nonzero integer edit. Unknown authentic phase asymptotics
are never inputs to the reference construction. No inference
from empirical finite pass to universal selected conclusion.

## OB-50 — dyadic edit lifetime and extensive precision budget [PROVED LOCAL]

Let a rational comparison tape V satisfy V_0=U_0=0 and
V_n=b V_(n-1)+r_n+e_n, b=16. Suppose the odd-primary
components of V_n and U_n coincide at every clock. In Q/Z
the difference D_n=V_n-U_n has zero odd-primary components
iff its reduced denominator is a power of 2. Thus all e_n
are dyadic as differences D_n-b D_(n-1), and conversely
dyadic e_n from the exact root preserve every odd-primary
component. This criterion includes integer edits.

For a dyadic edit e_m define its radix precision lifetime

    ell_m = min {l>=0 : b^l e_m is an integer}
          = ceil(v_2(den e_m)/4).

For e_m=0 or integer, ell_m=0. Unrolling the rooted
recurrence gives

    D_n=sum_(m<=n) b^(n-m)e_m.

The contribution of the edit to the circle phase can be
nonzero only at clocks I_m=[m,m+ell_m). Hence the support
of phase changes is contained in U=union_m I_m, and on a
finite causal cone the number of potentially altered clock
records obeys

    |U|<=P_rec=sum_m ell_m.

The right-hand side is an additive precision-stage budget,
not a Kolmogorov description length or physical energy.
Overlapping contributions can cancel; no lower bound on
the number of affected clocks from P_rec alone. The bound
also applies to unions restricted to the observation cone.

For the primitive Green Hilbert point vector chi(x)=Q psi(x)
of OB-44, let sigma²=||chi(x)||²=(1-b^-2)/6=85/512.
Indeed its kernel is

    K_prim(t)=K(t)-b^-2 K(bt),

by the primitive Fourier projection. On the d windows define
the direct-sum vector

    Psi(U)=oplus_(j<d) (1/B) sum_(n in I_j) chi(U_n mod1).

Its squared norm equals S_raw of OB-46. If A is the set of
actually changed phase records and a_j=|A intersect I_j|,
then by the triangle inequality in each orthogonal component,

    ||Psi(V)-Psi(U)|| <= (2 sigma/B) sqrt(sum_j a_j²)
                       <= (2 sigma sqrt(d)/B) P_rec.

For d=B the normalized tower norm difference divided by
sqrt(B) is at most 2 sigma P_rec/B. In particular if a
comparator has S_raw=o(B) and P_rec=o(B), the literal
selected source also has S_raw=o(B), hence normality by
OB-45/46. This is an exact finite stability/transfer
estimate independent of phase offsets, with an explicit
candidate construction requirement on the comparand.

Conversely if one such history has S_raw>=epsilon B and the
other S_raw=o(B), their retained-odd-bank perturbations
require P_rec>= [sqrt(epsilon)/(2 sigma)-o(1)] B.
This establishes extensive arithmetic precision coordination
to change between the low-stress and persistent-bias sectors
while preserving the odd-prime rail history and zero root.
It does NOT say which sector the literal source occupies;
if it is biased, correcting it costs precision just as
creating bias from a low-stress history does.

If every edited tape value has rational denominator <=C
n^a and the original tap denominator <=(8n)^4, every
dyadic error in a cone n<=3B has ell_m=O(log B)
with constants depending on C,a. Thus a stress-sector
change requires Omega(B/log B) distinct nonzero tap edits.
This is an aggregated hard-contact obstruction not
captured by one huge denominator. A fixed number of such
edits cannot buy the change. The integer-only alias for the
circle remains a warning: this support estimate is not a
claim about unwrapped integer history.

## OB-51 — exact precision front for a rooted local intervention [PROVED LOCAL MODEL]

At a single clock m choose integer K large enough that

    b^-K <= (r_m-r_(m+1))/2.

Given L>=1, use k uniformly in {0,...,b^L-1},
and subtract e=k/b^(K+L) from the actual tap r_m.
All other taps are literally unchanged. This is a rooted
source-adjacent reference, NOT the literal source. All taps
remain strictly positive and decreasing because e is less
than half the forward gap; before m the exact chronology is
retained, and every odd-primary residue is unchanged.
Its reciprocal tail T'_n is T_n for n>=m; for n<m
it differs by -b^(n-m)e. All positive bounded apertures
from OB-40 therefore remain true, since every new tap
is positive and at most the original. Nominal material
mismatch action is w_(m-1)e²/2 <=3b^-2K/2.

Condition on the first q radix digits of k being zero,
0<=q<=L. Equivalently k is uniform over
0,...,b^(L-q)-1. Define the precision front and extinction
clock

    f_q=m+K+q,   g=m+K+L.

For clocks n>=m the raw phase changes by
-b^(n-m) k/b^(K+L) mod 1. The front partitions the
clock register:

* n<m: exactly original;
* m<=n<f_q: phase displacement at most b^(n-f_q);
* f_q<=n<g: full uniform dyadic grid on the circle
  at spacing b^(-(g-n)), translated by actual raw phase;
* n>=g: displacement is integer, so exactly original.

At q=L the grid is the single authentic source.
Every equality is in the circle readout; unwrapped
history retains the edit even after extinction. The
front thus describes a finite causal aperture effect,
not erased complete memory.

For each active clock n the mean primitive point vector
vanishes exactly by Fourier projection on a grid divisible
by b. For distinct active clocks n<l, their phase
difference over k is uniformly spread on a translated
mesh of size b^(-(g-n)), since b^(l-n)-1 is coprime to b.
The averaged primitive pair kernel is zero. Consequently

    E chi_n=0,   E <chi_n,chi_l>_J=sigma² delta_(nl)

on the active interval (same finite edit, no independence
of clocks). Covariance of these virtual readout vectors
is an exact result on the characterized reference ensemble,
not a physical noise assumption.

## OB-52 — reciprocal transport to the reference stress [PROVED LOCAL]

Let A_q=[f_q,g), and for a window I_j let a_j=|A_q
intersect I_j|. Define the authentic outside vector
Z_j=(1/B) sum_(n in I_j outside A_q) chi(U_n), and
Z=oplus_j Z_j. Replace all prefront vectors by their
authentic values and leave active random vectors intact.
This yields the ideal finite-window tower Y, with exact
mean Z and

    E ||Y||²=||Z||²+sigma²/B² sum_j a_j.

For n before the front the exact point distance bound
OB-14 is ||psi(x+delta)-psi(x)||<=sqrt(2 |delta|) for
circular displacement bounded by |delta|, and Q is an
orthogonal projection. Sum the prefront decay along a
window: sum_(l>=1) sqrt(2)b^-l/2 = sqrt(2)/(sqrt(b)-1)
= sqrt(2)/3. After extinction there is no error. Thus
the actual perturbed direct sum Psi_k and ideal Y obey
pointwise ||Psi_k-Y||<=sqrt(2d)/(3B), uniformly in
depth, L and q. By Minkowski in the reference L² space,

    |sqrt(E S_k) -
       sqrt(||Z||²+sigma²/B² sum_j a_j)|
       <= sqrt(2d)/(3B).
    ||E Psi_k-Z|| <= sqrt(2d)/(3B).

This is a concrete source-conditioned phase-stress
intertwiner for the *allowed reference intervention*.
The outside part is exactly the retained authentic
phase vector in the ideal, and active part is exactly
decorrelated. Does not identify the reference with the
authentic source; it tells precisely how protection
of the selected field fails: its active projection
is missing from the reference mean up to the explicit
front error.

For m=B, d=B, L>=2B, K=O(log B), all clocks except the
prefront prefix lie in the active interval at q=0.
If K<B, the number of prefront elements of window j
is (K-j)_+. Hence ||Z||² <=sigma² K(K+1)(2K+1)/(6B²)
and sum a_j=B²-K(K+1)/2. The reference E S_k ->sigma²
including the finite front error. In contrast if K+L=o(B)
the entire phase alteration budget is o(B), and by OB-50
the phase-stress density cannot change substantially.

More generally q zero-prefix digits move the front
one clock per digit; if q=o(B) and L>=2B, then
||Z||²/B=O((K+q)^3/B³)=o(1) and E S_k/B->0. The
information price of that conditioning is q log b nats.
If the selected S_raw>=epsilon B, an extensive number
of precision reveals is necessary before a conditional
mean stress of the same order can be obtained in this
long activation reference. This is a precise limiting
cost of observer refinement and a noncommuting
finite-aperture/full-authentication limit. It does not
bound the final all-zero leaf.

## OB-53 — a polynomial-height, hard-root comparison with exact reservoir [PROVED LOCAL MODEL]

Can one spread the randomization over many local
junctions so that every altered tap is of polynomial
height, no enormous single denominator? Yes.

For the proof use sufficiently large integer B and set

    L=floor(log_b(B²)),
    K=min{k>=0:b^-k <=15/[64(3B+1)^3]},
    P=ceil((2B-1)/L),
    f_t=B+t L, m_t=f_t-K,  t=0,...,P-1.

In particular K=3 log_b B+O(1), L=2 log_b B+O(1),
m_0>=2, and m_(P-1)<=3B. At each m_t subtract
k_t/b^(K+L), independent k_t uniform in {0,...,b^L-1}.
The active intervals [f_t,f_t+L) tile a range that
covers the full tower cone [B,3B-1). Interventions
can overlap in their prefront apertures; that is allowed.

All taps remain positive and strictly decreasing.
For x>=2 the positive literal pole split and its
derivative give

    -r'(x) >=15/(32 x³).

Indeed each term 1/[(8x-7)(8x-7+a)] has negative
derivative of magnitude
8[(8x-7)^-2(8x-7+a)^-1+
  (8x-7)^-1(8x-7+a)^-2] >=16/(8x)^3;
the coefficients of the three terms sum to 15.
Integrate over [m,m+1] to get
r_m-r_(m+1)>=15/[32(m+1)^3]. Each edit
is less than half this gap. Even adjacent edits
preserve monotonicity, since subtracting e_m and
adding back any e_(m+1)>=0 cannot reduce the
difference below r_m-r_(m+1)-e_m. The same positive
tail argument as OB-51 gives a stable reciprocal
completion within the authentic bounds; nominal work

    S_tail <=(3/2) P b^-2K=O(B^-5/log B).

Exact root and all earlier taps through B-K-1 are
unchanged, every odd-primary clock residue is unchanged,
and every tap after the last edit returns to the literal
law. Each modified tap has denominator <=(8m_t)^4
b^(K+L)=O(B^9), a fixed polynomial exponent. No unknown
digit positions enter the intervention schedule.

For any two distinct clocks n<l in the covered cone,
condition on all edits except the one whose active
block contains n. If l is in the same block, its
difference grid is exactly the primitive-orthogonal
grid of OB-51. If l is in a later block, the edit
at the earlier clock has extinguished at l, giving
the same vanishing mean. This yields exact joint
covariance despite all overlapping prefront shifts:

    E chi_n=0, E <chi_n,chi_l>=sigma² delta_(nl).

For any real clock weights g_n, the expected squared
norm of sum g_n chi_n is sigma² sum g_n². For full
overlapping windows of B clocks the stress-noise
Gram is

    E <Psi_j,Psi_k> = sigma² (B-|j-k|)_+/B²,
    E S_raw= sigma² d/B.

The adjacent-window stress increment is
(chi_(B+j+B)-chi_(B+j))/B. On increments inside
the fully covered d=B windows its exact expected
Gram is (2 sigma²/B²) delta_(jk): the two end-clock
sets of distinct increments are disjoint. Thus the
stress itself has the triangular overlap covariance,
while its difference has white reference covariance.
This is an explicit finite stress/noise ledger in
both variables. A bound on differences alone still
cannot bound the coherent DC mode of a selected
trajectory; a separate boundary value is necessary.

In particular d=B gives the exact bounded reservoir
85/512. This is a source-adjacent reference with
strictly positive monotone polynomial-height rational
taps, exact early root/prefix and odd rails, and small
nominal mismatch, much closer to the actual constraints
than a uniformly perturbed initial origin. It does
not produce a normality theorem at the literal source;
averaging changes the dyadic lane of the source
logically, not just our ignorance of a fixed exact
source. All modified tails stay between zero and the genuine
positive tail, so OB-46 also gives the completed/raw
S error O(B^-1) uniformly in the reference. The
selected mean phase vector of this reference is zero, so protecting a nonzero selected
mean is a distinct coupling requirement.

## OB-54 — EHHS stress concentration on the bounded-height reference [PROVED LOCAL reference]

The product register in OB-53 contains exactly D=PL
independent uniform radix digits, 2B-1<=D<2B-1+L<=3B.
For one digit at position h (1-based) of k_t/b^L,
the phase displacement is zero before the injection
and after its integer-alias clock m_t+K+h; before
that latter clock it is bounded by (b-1)b^-l,
where l is its distance from the alias clock.
For the sum of B primitive point vectors the
triangle and point-vector distance bound therefore
give influence at most

    C=sqrt(2(b-1)) sum_(l>=1)b^-l/2
      =sqrt(2(b-1))/(sqrt(b)-1), C²=10/3.

This is the genuine finite-life perturbation bound,
independent of the other digits or offsets. On
the tower norm F=||Psi||, a single digit change
has sensitivity <=C sqrt(d)/B. For d=B the sum
of squared sensitivities is <=D C²/B<=10.
The bounded-difference exponential argument from
OB-17 gives

    Pr(F-EF>=t)<=exp(-t²/5).

Because E F²=sigma² exactly, EF<=sigma. Put
Z=(F-EF)_+. Then S_raw<=2sigma²+2Z², and
Pr(Z²>t)<=exp(-t/5). Integrating the tail yields

    E exp(S_raw/20)<=2 exp(sigma²/10).

For ANY probability law Q on the same finite
rooted edit register, the entropy-to-work inequality
is therefore

    E_Q S_raw <=20[D(Q||P_ref)+log 2+sigma²/10].

This supplies exponential rarity of extensive stress
even in the positive monotone polynomial-height
comparison class, with no artificial independence of
the actual BBP chronologies. It is a genuine
information/stress lemma on the declared reference,
not a transfer to zero edits or a physics theorem.

## OB-55 — distributed polynomial-height lock [PROVED LOCAL countermodel]

The same reference class also contains almost maximally
biased shell histories. No high denominator at a single
tap is needed. Choose k_t deterministically by

    k_t=floor(b^L {U_(f_t)})

using only the actual raw rational clock observation at
the respective front. All earlier edits have integer
contribution at clock f_t, since their active blocks
are complete. Temporarily ignore later edits; at clock
n=f_t+i, 0<=i<L, the phase after current editing has
a signed lift bounded between zero and

    b^(i-L)+ b^i C_B,

where C_B=(8B+1)^-2. Proof: at f_t the fractional
residue after its edit lies in [0,b^-L); the intervening
literal forcing contributes <=b^i r_(f_t+1)/(b-1)
<=b^i C_B by positivity and monotonicity.
Later edits that have begun by n have total absolute
fractional shift bounded by

    sum_(s>t) b^(n-f_s)
       <= b^(i-L)/(1-b^-L).

The complete signed lift of that phase consequently
has absolute bound

    b^(i-L)[1+1/(1-b^-L)] + b^i C_B.

This does not require independent later edits or
knowing any digits of pi. It just uses exact arithmetic
clock values, the signed pole recurrence, and the
finite lifetime of the dyadic edit.

Summing over i=0,...,L-1, the bound per block is at
most [1+(1-b^-L)^-1 + b^L C_B]/(b-1), uniformly O(1)
since b^L<=B². A length-B window intersects at most
B/L+2 blocks. Its mean circular distance to zero is
O(1/L+1/B) ->0 uniformly throughout the tower cone.

The Lipschitz Green kernel therefore yields
J(mu_raw,j)>=1/6-2 mean distance, and J<=1/6; since
J(T_*mu_raw,j)<=1/6,

    sigma²-o(1)<=p_raw,j<=sigma²,
    S_raw/B -> sigma².

This is a rigorous distributed phase lock on all
expanding tower shells in the *shell-dependent comparison
family*. Every denominator is polynomially bounded,
only O(B/log B) taps are modified, all odd-primary
records are exact, the root and the first B-K-1
literal taps are unchanged, and the stable reciprocal
tail obeys the genuine upper bounds. Nominal work
tends to zero at O(B^-5/log B). This refutes the
shortcut that bounds on local heights, even when
combined with vanishing action, large literal prefix,
retained odd rails and fixed tail asymptotics, would
enforce small selected phase stress. OB-49 remains
valid: these work values are not necessarily below
its much smaller discrete exact-contact threshold.
This family violates the actual literal pole law at
the edited taps and is not a single permanently
biased arithmetic source, much less a counterexample
to normality of pi.

Precision budget is >=Omega(B) for changing between
these biased sources and low-stress rooted reference
members by OB-50, and <=P(K+L)=O(B) relative to
the literal tape. In particular a polynomial bound
per junction does not preclude extensive coordination
when many junctions are manipulated.

## OB-56 — hard source contact obstructs easy entropy transfer [PROVED LOCAL]

In the reference of OB-53, literal tap contact is the
singleton all-zero digit configuration, of mass b^-D.
Any law supported exactly on literal contact has
relative entropy D log b, which is Theta(B).
A small nominal action does not reduce this cost.

Even approximate contact is quantitatively expensive.
If a law Q puts probability p_t on the t-th edit
being exactly zero, subadditivity of Shannon entropy
and the binary split into zero and nonzero choices
give (entropy in nats)

    H(Q) <= sum_t [h_2(p_t)+(1-p_t)L log b],
    D(Q||P_ref) >= L log b sum_t p_t - P log 2.

Therefore subextensive KL, D(Q||P_ref)=o(B), forces
sum_t p_t=o(P): almost all editable junctions must
be nonzero in expected fraction. The bound P=O(B/log B)
is essential; all these edited clocks are sparse
relative to the whole shell but carry extensive
precision. Equivalently support on at most s nonzero
edits has reference mass <=2^P b^(-L(P-s)); if
s=o(P), the minimal KL remains extensive. These are
not claims about the bit complexity of computing pi.

**The complementary 2-adic gate.** The literal source itself has
odd reduced denominators, since its two even-denominator terms
combine as

    r_n=4/(8n-7)-1/(8n-3)-(3n-1)/[(2n-1)(4n-1)].

Thus U_n is 2-integral (as a rational) for every n.
A rational history retaining all genuine odd-primary
records AND 2-integrality at all clocks has differences
D_n both dyadic and 2-integral, hence integral. Its phase
readout is IDENTICAL at every clock. If additionally
the additive tap defect has magnitude <1, then
e_n=D_n-bD_(n-1) is an integer of magnitude <1,
hence zero (with the exact zero root the unwrapped
history also coincides). Conversely any nonintegral
dyadic edit in OB-51/53 leaves the strict 2-integral
tap lattice, even if its real magnitude is extremely
small. In particular adding this hard complementary
place constraint to the positive bounded-height reference
excludes every nonzero choice. Its entropy cost remains
D log b. A general uniform bound v_2(e_n)>=-h and
|e_n|<2^-h similarly forces zero for a dyadic edit.
The lost contact is not an arbitrary soft stiffness:
it is precisely the 2-primary compatibility that the
full observer must retain in addition to all odd
places. This proves source/phase authentication, not
statistical equidistribution of the authenticated
phase.

Moreover for any enlarged hidden-mark reference whose
marginal on the edit register is P_ref, the chain rule
for relative entropy gives D(Q_full||P_full)>=
D(Q_edit||P_ref), so retaining or randomizing additional
unobserved coordinates cannot lower the exact-source
contact cost. No general no-go for source-preserving
readout comparisons; only for the class with this
marginal and exact edit contact.

Thus OB-54 supplies a real reservoir for a bounded-
height root-preserving ensemble, but simply
conditioning it to satisfy source contact cannot
pay the proposed subextensive transfer. The complete
objective observer retains the exact taps, not only
this reference distribution. The source selection
problem has moved to the actual phase interference
of those taps, or to a reference operating on
readouts of a SINGLE fully authentic source rather
than source mutations. Any such reference must pay
field protection independently; a global random
translation annihilates the mean by symmetry but
leaves Green stress unchanged in each window,
so cannot pay the mean-field arrow alone.

A useful surviving sufficient statement is OB-50:
construct a low-stress (possibly deterministic)
comparator with shared odd rail data but only
o(B) aggregate dyadic precision stages. The explicit
reference and lock above both require Theta(B)
total digital aperture to effect a stress-sector
change when the other sector is known. They do
not solve the comparand existence problem. Another
round reusing these source-adjacent typicality
arguments would repeat the same obstruction.

## OB-57 — coarse R1 transport with integer-division safety [PROVED LOCAL conditional]

The raw two-step return in the proof spine is
Y_n=(U_(n+2)-U_n)/b. For a single dyadic edit e_m
of lifetime ell_m, a return difference is zero if
n<m-2. For n>=m+ell_m+1 both individual
unwrapped differences b^(n-m)e_m and
b^(n+2-m)e_m are integer multiples of b,
so their difference divided by b is an integer.
Hence affected returns modulo one lie in
[m-2,m+ell_m], at most ell_m+3 clocks.
Unlike the circle-phase criterion, integer edits
may matter locally here because of the division by b.

For a family of nonzero dyadic edits the union bound
gives an affected return count at most
sum_(m:e_m!=0)(ell_m+3). This is a direct
distribution-free estimate (no boundary smoothness
needed) for the change in any indicator of return
phase, including the middle-half marker. If a
comparator independently supplies a positive lower
middle-half fraction on length-B shells and this
extended precision budget is o(B), the authentic
selected R1 gate follows. This is a weaker target
than full Green-tower comparand construction.
It preserves the genuine division in the two-step
return; simply working modulo one on each endpoint
would not justify the result.

## OB-58 — exact rooted carry representation of the phase reservoir [PROVED LOCAL; selected bound OPEN]

Pay the kinematic coupling back to the actual P/Q carry
instrument of the [proof spine](../../../docs/principia/PROOF_SPINE.md).
For the genuine cofactor register v_n=k_n/H_n of its
section 1, the exact circle difference for n<l is

    R_(n,l)/H_l=(v_l-v_n) mod1,
    R_(n,l)=[(b^(l-n)-1)(H_l/H_n) k_n
             + sum_(t=n+1)^l b^(l-t)(H_l/H_t)c_t]_(H_l).

Here c_t are the authenticated affine integer carries,
not independent inputs. Our computation uses the literal
r and the equivalent gamma chart since their only
unwrapped difference is the integer first-clock correction.
Set d=B, n,l in [B,3B-2], and write the exact causal
overlap multiplicity

    w_B(n,l)=max(0,min(B-1,min(n,l)-B)
                   -max(0,max(n,l)-(2B-1))+1).

This counts the number of length-B windows containing
both clocks. In particular sum_(n,l) w_B(n,l)=B³.
For reverse pairs use the negative oriented difference.

The primitive Green kernel K_prim(t)=K(t)-b^-2 K(bt)
is continuous and piecewise affine between the b evenly
spaced radix knots: the two quadratic second derivatives
cancel there. Its interpolation ordinates are exactly

    z_a=K_prim(a/b)=(a/b)²-a/b+(1-b^-2)/6,
    sum_(a=0)^(b-1) z_a=0.

Hence, with periodic tents,

    K_prim(t)=sum_(a=0)^(b-1) z_a (1-b||t-a/b||)_+.

Proof: the tents form the periodic piecewise-linear
nodal basis (value one at their own radix knot and zero
at the other knots). The sum of ordinates vanishes by
summing the displayed quadratic or Bernoulli multiplication.
Consequently define actual signed cofactor overlap counts

    G_a(B)=sum_(n,l) w_B(n,l)
                  (1-b||R_(n,l)/H_l-a/b||)_+,

interpreting reversed orientation and diagonal naturally.
The EXACT primitive tower stress on the cofactor cloud is

    S_v=B^-2 sum_(a=0)^(b-1) z_a G_a(B).

This is the native selected integer-carry representation
of the renormalized Green phase stress. It recovers the
full primitive kernel, not just the first harmonic.
The raw phase tower satisfies
|S_raw-S_v|<=2(1+1/b)B/H_B: |a_n|<1/H_n<=1/H_B and
K_prim is Lipschitz <=1+1/b. The completed tower has
the additional explicit O(B^-1) bound of OB-46.
Thus the cofactor stress and the phase stress have the
same asymptotic budget, without any assumed continuum
metric or stochastic replacement of k_n.

A sharper scalar signed arithmetic target follows from
the fixed-width tentative collision of the proof spine.
For every cloud mu,

    A_1(mu)=sum_(h: b not divides h) sinc²(pi h/b)|hat mu(h)|².

Its weights are 2b² sin²(pi h/b) times those of the
primitive Green energy. For b-nondivisible h the factor
is between 2b² sin²(pi/b) and 2b²; concavity of sine
on [0,pi/2] gives sin(pi/b)>=2/b. Therefore

    8 ||Q(mu-m)||_J² <= A_1(mu) <=2b² ||Q(mu-m)||_J².

For the actual tower this sums to

    8 S_v <= b G_0(B)/B² - B <= 2b² S_v.

This provides a single triangularly weighted source-side
carry target: G_0(B)<= B³/b+o(B³). It is equivalent
to vanishing normalized stress on d=B, and by OB-45/46
equivalent to normality of the selected orbit. The
equivalence is explicitly NOT progress toward a bound
by itself. What is newly paid is the exact kinematic
bridge from the renormalized phase reservoir to the
native cofactor carry pair instrument; the weights
come from actual temporal overlap, not a probabilistic
assumption. One can estimate the overlap-averaged
signed sum rather than certify each window separately.
A genuinely new selected estimate would bound its
off-diagonal carry interference independently of the
stress itself.

If a fixed far-pair block mask is used over the whole
cone, at most (2D+1) M_B clocks per row are excluded
when block separation must exceed D and M_B is the
largest block length there. For each window, omitted
ordered pairs <=B(2D+1)M_B; |K_1|<=b-1, so the error
in the tower A_1/B is <=(b-1)(2D+1)M_B/B.
This is a finite counting bound, agreeing with the
proof spine's omitted-near-pair mechanism. Use a
mask with this expression tending to zero if deriving
an asymptotic far-carry target. No new prime-gap theorem
or far-sum bound asserted here.

The probe uses genuine rational U_n, H_n, integer
c_n,k_n, checks the difference by direct and affine
reconstruction, evaluates the nodal sum, exact overlap
weight, the scalar inequality, and independent raw
and cofactor Green tower sums at B=8,16,31,67.
No sample-based normality inference.

## Ledger and next lamp

| ID | Status | Scope / next falsifier |
|---|---|---|
| OB-50 | PROVED LOCAL | odd-primary preservation, exact dyadic lifespan and aggregate precision transfer |
| OB-51 | PROVED LOCAL MODEL | hard-root single-edit reference, precision front and alias extinction |
| OB-52 | PROVED LOCAL | exact active covariance and bounded prefront error; selected mean protection remains open |
| OB-53 | PROVED LOCAL MODEL | bounded-height sparse-edit positive monotone reference, exact reservoir/noise kernel |
| OB-54 | PROVED LOCAL reference | extensive-stress concentration and entropy-work bound in that finite class |
| OB-55 | PROVED LOCAL countermodel / REFUTED shortcut | polynomial-height distributed small-action lock; literal pole law not obeyed |
| OB-56 | PROVED LOCAL | exact and sparse-contact KL firewall; source-specific interference remains open |
| OB-57 | PROVED LOCAL conditional | return-phase contact transport, comparator with positive R1 fraction open |
| OB-58 | PROVED LOCAL kinematic bridge | exact weighted cofactor phase-stress identity and one-digit tent comparison; signed selected bound OPEN |

Result: the conjugate missing arrows are narrower.
We have a rigorously controlled reference reservoir
even when preserving root, odd-bank, positive
reciprocal geometry, finite exact prefix and local
polynomial height. We have proved the extensive
precision-stage cost to change phase-stress sector
and the extensive entropy cost to impose literal
pole contact in that reference. We have simultaneously
refuted a plausible stronger shortcut: small nominal
action plus bounded local height is not enough,
even combined with the above conditions.

The remaining independent edge must couple the
literal cofactor/carry **interference** to the
selected stress or produce a protected source-
preserving comparand meeting OB-50 (or the weaker
OB-57). An explicit next lamp is to derive an
estimate on the actual overlap-weighted signed
primitive carry contributions at fixed one-digit width (or coarse R1 return gate)
from the complementary P/Q chart, rather than
randomizing the source that selects them. This
connects directly to the repository's existing
TARGET PS / R1 proof spine. These reference
theorems are not evidence of a native physical
metric or real quantum noise. Pi normality,
TARGET PS, R1/R0, RH and Collatz remain OPEN.
