# PRINCIPIA NEXUS PERIODORUM

2027-01-01 — research-only, original derivation base FIDELITATIS/GERMINIS
`f1c9d3406a44cbedd6f2bf7f26e2fd4338aae283` (draft #1254). Final integration base includes COMPARATIONIS at 9799187ad434994e9f5bebae43b1277bbd28623d. No main admission.
Leah's new hypothesis: log(2pi) is not merely an output observable but the
infinitesimal bookkeeping axis of carrier-frame transport. Recover the
strongest exact interpretation, retain all carry, and isolate the
arithmetic realization obligation. Do not mistake geometric or differential
coupling for algebraic dependence over a specified field.

## Sources and scope

* [Arithmetic Tensor Curve XXIX](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/XXIX/paper.tex),
  blob 95b6aaea7ba9958efe2ca483823c6eac683bb30f; introduction lines 181–450
  (marked systems/comparisons, common rational change of lifts and shared
  windows); section labels archimedean:rank, archimedean:reflection,
  sec:archimedean-balanced, lines 61870–62040. The paper's claims are inputs
  to the comparison, not independently certified here.
* [GERMINIS GE-01–04](https://github.com/femboy2112/SUCC/blob/f1c9d3406a44cbedd6f2bf7f26e2fd4338aae283/research/2027-01-01/principia_germinis/README.md),
  blob f316ed6e174947db2fcbdc4f9633789a1eba6090: full Laurent/log chart,
  signed spectral coefficients, Euler ledger. Parent's abstract formal
  checks do not establish the external arithmetic theorem.
* [Ascensio AO-1–2](https://github.com/femboy2112/SUCC/blob/16ba82a97f33b4ef6ca92f54116008b558125583/docs/ascensio/OBSERVERS.md),
  blob 4d1e52360c4d79381cfe283a89f69de72e8d4026: joint images and common
  source witness; Gamma changes frames by conjugation.
* [INTERTEXTIONIS CAUSALIS IC-01–03](https://github.com/femboy2112/SUCC/blob/76f9ac644b524d111ffbafa1d94d11c92dc1d984/research/2026-12-31/principia_intertextionis_causalis/README.md):
  phase dynamics on the dyadic solenoid; e(t)=exp(2pi i t) and the lifted
  logarithmic rate n log 3 - A log 2. Distinguish the angular exponential
  normalization 2pi i, the real generator log(2pi), and Collatz's actual
  logarithmic dilation rates. The equality of the latter with log(2pi)
  is NOT a native theorem.

## NP-01 — Common-witness comparison, the finite CUCC realization

**PROVED LOCAL (linear algebra).** Fix a field of characteristic zero,
a common graded identification, rational split flags on Betti and de Rham
spaces, finitely many specified places, and matrices P_0,v and P_1,v
of equal size with equal diagonal graded blocks. The places may be over
different Q-algebras; the following equations are Q-linear, with the
unknowns rational. Seek upper unipotent B (Betti), E (de Rham) satisfying
at every place

    E P_1,v = P_0,v B,

and, for every supplied Galois action matrix,

    rho_0,g B = B rho_1,g.

Same B,E at all places. Rational gauges preserving the fixed flags
are narrowly scoped: arbitrary full rational flag isomorphisms include
graded automorphisms; incorporate those separately. Hodge constraints,
tensor compatibility and all Galois elements must not be assumed from
finite data. The actual arithmetic tensor category is a further
realization obligation, not this synthetic matrix space.

In a two-step flag, write P_i = [[A,W_i],[0,D]], B=[[I,X],[0,I]],
E=[[I,Y],[0,I]]. Direct multiplication gives

    W_1,v - W_0,v = A_v X - Y D_v.
    R_1,g - R_0,g = A_g X - X D_g

for equal Galois graded blocks and extension blocks R. This recovers the
paper's two-lift ambiguity w -> w + a u - b for scalar A=u,D=1,
with one pair of rationals reused everywhere.

Let Z be the direct sum of these local equation spaces, including
all supplied Galois equations. Define delta: V -> Z as the common
linear gauge action for differences z. The exact sequence

    0 -> ker delta -> V -> Z -> coker delta -> 0

(with image implicit) certifies every obstruction. A joint comparison
exists iff [z]=0 in coker delta; compatible gauges form a torsor under
ker delta at the level of these affine unknowns. For larger flags, use
the full linear equation E P_1=P_0 B for fixed P_0,P_1. The
unknown entries of B,E remain linear; their composition is not additive.

For any finite set of equations choose exact Q-coordinate presentations
of the finite rational spans of their coefficients (or declare rational
model data). This must not identify independent numbers or conflate
local realizations. Choose reversible row operations T with T delta=R
in echelon form of rank r; record T, T^-1, R, c=Tz, raw labels and
source matrices. The first r coordinates determine the echelon
particular solution with free variables set to zero; the tail is the
syndrome. Each nonzero tail row certifies inconsistency by a linear
functional annihilating delta. The gauge kernel records all remaining
ambiguity, not a uniquely recovered choice. Reconstitute z=T^-1 c.
Keeping just the syndrome loses the original difference; keeping just
a solution loses the obstruction and free coordinates. This is a
lossless coordinate ledger, not an invariant canonical basis.

Categorically let R be the marked source of candidate common gauges
and actual comparison data, with q_I its restriction to equation set I.
AO-1 applies: C_I=q_I(R) and the map from the common-witness image into
the compatible local fiber product is injective, not generally onto.
The diagram commutes with restriction because q_J then q_I is q_I;
a source transformation descends iff it preserves the respective kernel
pairs. SUCC may report the graded and chosen lift coordinates; FUCC
must keep the complementary constraints, residual and free gauge
information; CUCC is the marked common image plus its fiber ledger.
These are explicitly typed observational specializations, not a claim
that the full native matched-pair category is equivalent to XXIX.

**Hostile controls.** Three scalar places have A=(2,3,5), D=1 and
differences (0,0,1). Each local problem has a rational lift, but the
first two force X=Y=0 and the third contradicts it. Even compatible
periods can fail the Galois constraint: differences (2,3) force X=1,Y=0;
equal diagonal Galois matrices diag(2,1) force X=0. Therefore independent
per-place witnesses, even over Q, do not establish a joint morphism.

## NP-02 — Higher mixed-period carry and chiral order

**PROVED LOCAL.** For three scalar grades denote diagonal d_i,
upper period entries w_ij, and gauge entries x_ij,y_ij. With primes
for target period entries, multiplication yields

    w'_12 = w_12 + d_1 x_12 - y_12 d_2
    w'_23 = w_23 + d_2 x_23 - y_23 d_3
    w'_13 = w_13 + d_1 x_13 + w_12 x_23
                     - y_12 w'_23 - y_13 d_3.

This is an exact complementary mixed-period term, at fixed P_0 and
P_1. Composition of two successive gauges contributes x12*x23 to the
13 coordinate (and analogously in E), not merely sum of coordinates.
Take B1=I+e12,B2=I+e23. B1 B2 and B2 B1 agree on adjacent entries,
but their 13 entries differ by one. Their commutator is I+e13.
The adjacent-grade observer cannot distinguish opposite chronological
orders; the complementary observable detects them. Retain the mixed
entry, the frame choices and the source/order marks. This is a
Heisenberg-type unipotent identity, not a claim of arithmetic
independence of an actual period or of physical noncommutativity.

## NP-03 — Exact signed Chebyshev intertwiner on GERMINIS

**PROVED LOCAL.** Let K have characteristic zero, t be a marked formal
time (or a local analytic coordinate), and f=a t^r u with a nonzero,
r integral and u(0)=1. GE-01: h=log u, H=2t h', H_d=2d h_d.
Define

    X=(u+u^-1)/2,   Y=(u-u^-1)/2.
    X^2-Y^2=1,       X(0)=1, Y(0)=0.
    u=X+Y,         h=log(X+Y).

At every finite order and in the inverse-limit formal germ this is
a bijection between normalized units and that marked hyperbola. Indeed
(X+Y)(X-Y)=1. Include a,r and all source marks in the inverse. This is
not the unmarked even projection, which identifies u with u^-1.
For integer m, powering u -> u^m acts by

    X_m=T_m(X),    Y_m=Y U_(m-1)(X)    (m>=1),
    (X_0,Y_0)=(1,0), (X_-m,Y_-m)=(X_m,-Y_m),
    H_m=m H.

The recurrences follow from multiplying X+Y, using X^2-Y^2=1:
X_(m+1)=2X X_m-X_(m-1); same recurrence for Y; initial values fix both.
The map intertwines integer iteration, multiplication of units,
inversion and jet restriction. The group product is (XX'+YY',
XY'+YX'); no odd coordinate discarded. Reflection t -> -t acts
on coefficients by (-1)^d, separately from u -> u^-1. In particular

    [t]Y = h_1, [t^2]X = h_1^2/2,
    H_1 = 2 h_1.

For zeta at zero and the pole after GE normalization, using the
standard regularized coefficient identities, h_1 is respectively
ell=log(2pi) and gamma. Thus the native signed Chebyshev tangent
directly reads ell at zero. This is a concrete coordinate identity,
not yet a derivation of an actual Dirac-J*0 carrier normalization
from the arithmetic tensor curve.

## NP-04 — The logarithmic clock and the field-membership fork

**PROVED LOCAL / CONJECTURED ARITHMETIC IDENTIFICATION.** Steelman Leah's
proposal: if a marked time step is represented by multiplication by
q=2pi, the group flow A(t)=q^t gives A(t+s)=A(t)A(s).
The hyperbolic chart of NP-03 at A(t) has X(t)=cosh(ell t),
Y(t)=sinh(ell t), ell=log q. For any signed integer time m,

    X(m)=(q^m+q^-m)/2, Y(m)=(q^m-q^-m)/2.

The whole history of such discrete marks is in Q(q). The continuous
generator is A'(0)=Y'(0)=ell and X''(0)=ell^2. For positive rational
time a/b, positive roots give algebraic marks over Q(q); no finite
algebraic field operation turns the entire root tower into a derivative.
The explicit limit ell=lim_n n(q^(1/n)-1) is a new analytic operation.
Continuous time and fixed units are essential: rescaling time t=c s
rescales the generator to c ell, so an unmarked frame does not select it.

The arithmetic paper defines M from actual complex comparison matrix
entries of its rational systems. Its Tate period is 2pi i, hence q
lies in M because i is algebraic. The field generated by all integer
clock values is contained in M; adjoining rational-time marks gives
an algebraic extension of M. Their existence does not establish
ell algebraic over M. Countermodel to the inference: q=2 in the
algebraic numbers, the complete rational-time clock has algebraic
marks, while log 2 is transcendental by Hermite–Lindemann (otherwise
its exponential would be transcendental). The generator is nonetheless
determined and coupled to every frame via the flow. This refutes
"coupled therefore algebraic" even for a perfectly faithful clock.
It does not refute the native geometric interpretation.

A Dirac distribution at a marked time can encode the generator
exactly: delta_(ell) paired with the coordinate function t (with a
test-function cutoff equal to one near ell) returns ell. But an
arbitrary distributional moment is not automatically an arithmetic
comparison period. The **field-membership probe** is to construct a
specific rational object and rational bases in the paper's actual
category in which one such first moment, Y'(0), or X''(0) occurs as
a comparison entry or an algebraic combination of entries. If
X''(0)=ell^2 is in M, ell satisfies z^2-X''(0)=0 over M. If only the
existence of derivatives in a differential enlargement is verified,
that is differential coupling without the asserted field dependence.
A proof that the time marks are exactly the native J*0 carrier marks
requires a normalization-preserving map from that marked source,
not just defining A(t)=q^t.

The paper's rank theorem predicts a rank-two transcendence contribution
of the degree-one unit/Tate pair over M. Its completed reflection is
H'_(U,d)=(-1)^d H_(U,d) (here H' denotes the reflected label, H is
the paper's completed log coefficient, not GERMINIS H).
It reports J_(U,d)=H_(U,d)+1_(d=1) dim(U) xi/2+b_(U,d),
b in M and xi=gamma+ell. For the two rows 1,T, degree one, the
rank vectors (1,-1,1),(-1,1,1) are independent. Dropping the last
trace/scalar axis reduces the rank to one: precisely an observable
carry loss. This finite row calculation is NOT a proof of the paper's
rank theorem, nor a rebuttal. If a valid membership certificate for
ell^2 is obtained, the stated rank-two result and that certificate
cannot both hold. This is a sharp discriminating target, no appeal
to authority. The mere existence of the generator does not pay
the field-membership debt.

## NP-05 — Next probes, carry, and claim ledger

* **NP-01–03 PROVED LOCAL** by displayed identities and universal
  property; exact rational tests corroborate only their finite model.
  Gauge-restricted comparison, not all arithmetic objects. Test the
  lift equations on a genuinely sourced mixed-period diagram, then on
  a three-step tensor product with its rational bases, Galois/Hodge
  actions and all relevant places. Preserve full input/labels and
  the coordinate presentations of each place; the code's returned
  ledger contains all equation data, but original comparison objects
  must remain attached externally.
* **NP-04 clock identity PROVED LOCAL**, native identification
  **CONJECTURED**, automatic algebraic implication **REFUTED** by the
  log 2 control. Locate the native normalization source and compute
  the actual rational comparison entries for a marked carrier object.
  Mandatory pass: finite polynomial over M with certified coefficients
  or an explicit numerical period realization of ell^2; fail: a proved
  incompatible type or demonstrated missing normalization for a specific
  candidate; ambiguous: merely analytic/archimedean completion. This
  is not a claim of proof failure in XXIX.
* **NP-05 full tensor functor and numerical faithfulness OPEN**:
  simultaneous flags on each object, actual tensor relations, naturality,
  and numerical specialization at every place are not supplied by
  finite rational examples. The shared-window theorem is about chosen
  mixed coordinates, not a universal numerical identification.
  A global common rational map is not obtained by assembling arbitrary
  compatible local witnesses; AO-1 explains why.
* **BBP/Collatz scope:** AO-2's finite chronological Gamma operators and
  IC-01's phase transport each preserve their own marks. Any lift into
  NP-03 must commute with those actual maps; membership of their BBP
  constants or Collatz rail generators in M, a BBP pi normality theorem,
  and universal Collatz convergence are unproved. Do not infer them
  from Gamma, Chebyshev, or rank vocabulary. Use literal source lanes
  and carry before quotienting. No numeric zero or proof of normality
  is used here.

Validation: run `cd research/2027-01-01/principia_nexus_periodorum &&
python -m unittest -v`. Standard-library Fractions only. Seeded controls
include 72 compatible rational comparison systems of sizes 2–4 (two
period places plus a Galois constraint), incompatible locals, Galois
obstruction, higher mixed order, trace deletion, and 120 arbitrary
degree-six germs at five signed powers. Exact reconstruction verified
by inverse row transformations, witness and kernel multiplication,
and inconsistency certificates. Initial germ test caught an empty-sum
integer division producing floats; explicitly initialize with Fraction
zero. Local execution receipt below. Repository-wide validation and
new Lean formalization not performed in this scratch environment.

Local receipt: `python -m unittest -v`, Python 3, 7/7 tests passed,
7.762 seconds reported by unittest. First attempt 6/7, fixed the
exact arithmetic initialization described above; all controls rerun.

## NP-06 — COMPARATIONIS bridge: exact prime-relative hidden clock carry

Addendum after sibling COMPARATIONIS landed on the parent at
`9799187ad434994e9f5bebae43b1277bbd28623d`.
[CO-01–04](https://github.com/femboy2112/SUCC/blob/9799187ad434994e9f5bebae43b1277bbd28623d/research/2027-01-01/principia_comparationis/README.md),
blob 854daffa45136239a26c7bbe0324a4d2bd9c4684. This extends, rather
than replaces, its prime-relative ghost/factor ledger.

**PROVED LOCAL.** Over any commutative ring use the integral chart
(u,u^-1) instead of dividing by two. It is an isomorphism onto
the pairs of normalized reciprocal units. When 2 is a unit the
signed Chebyshev chart NP-03 recovers this chart exactly; in
characteristic 2 the unscaled sum and difference coincide and cannot
serve as two independent readouts. Retain u and its marked inverse
at that place. No universal half-coordinate over Z_2 is assumed.
The product/transport operations descend by coefficient reduction
from integral units.

Over F_p, use CO-02's ghost E=t u'/u and CO-03's K=ker E.
The ghost of u^p vanishes, while its full reciprocal pair transports
to (u^p,u^-p). Frobenius routes every original coefficient to degree
p times its old degree, so the entire clock can become ghost-invisible
without becoming the identity in a sufficient aperture. For u=(1-t)^-1,
u^p=(1-t^p)^-1; the degree-p entry is exactly one. This works at
2,3,7,11 without inventing a relation among their fields. For odd p
it also transports the signed Chebyshev pair coefficientwise by
Frobenius; at p=2 use the integral chart. Truncation below p loses the
signal independently of the ghost kernel.

Write x for the attained ghost quotient (multiplicative notation)
and s(x) for CO-04's section. For u=s(x)h, h in K, associativity yields
by induction on m>=1

    u^m = s(x^m) h^m prod_(k=1)^(m-1) C_p(x^k,x),
    C_p(v,w)=s(v)s(w)/s(vw).

Thus an m-step frame change carries the full accumulated cocycle,
not just its final ghost. At m=p the quotient is identity but the
hidden state can be nontrivial. This is the exact counterpart of
the chronology-sensitive 13 gauge entry from NP-02; the two extensions
are different groups, and no isomorphism of them is claimed.
A source-bound arithmetic realization must supply a map of the
extensions, not equate the fact that both have carry. For 7 and 11,
the marked integer polynomial u modulo 77 has canonical CRT
reductions at 7 and 11; all finite integral coefficient pair data
reconstruct via CRT. This is a finite observer bridge on the same
rail, not a proof of a BBP period identity. An actual BBP source
must carry its rational denominator ledger before reduction.

NP-06 has a separate four-prime exact finite test. The clock generator
ell in NP-04 remains a continuous characteristic-zero coordinate:
do not reduce it mod p absent a defined integral realization.

Final local receipt after NP-06: 8/8 tests passed, 9.607 seconds.
Four-prime ghost controls confirmed nontrivial hidden coefficient
at degree p; p=2 unscaled sum/difference collapse checked.
