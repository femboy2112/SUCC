# PRINCIPIA BERNOULLI–EULER — native Green coercivity

2026-12-23. Additive research-only child of PRINCIPIA EULERI
CYCLOTOMICA #998, exact head 81027d134e95e328308cff72cce801a7dd6b8324,
tree d4912857e2ce96573328a29a8dec13da2880c53b. No edits to main,
canonical ledgers, integration, consolidation or earlier research.

## 0. Hole contract and provenance

Goal: connect the original SUCC zeta(-1)/zeta(2) Green normalization
to Euler-cyclotomic folding on the literal BBP prime-clock source.
Obtain suppression of the folded sector irrespective of residual
dependence, identify the remaining coercivity target, audit actual
complete BBP phases and lag distributions using the entire Green
spectrum, not just a few harmonics. A full normality proof would need
a cofinal estimate of that residual sector; do not assume this.

Pinned dependencies:
- [EULER EC-01--05](../principia_euleri_cyclotomica/EULER.md), native
  paired endpoints, completed rational shells, authentic multi-prime
  CRT chart, exact lag folding modulus and residual interaction.
- [PTOLEMAICA PT-03--05](../principia_ptolemaica/PTOLEMAICA.md), native
  mixed character, growing-clock inequality and coverage.
- [COGITATIO CO-01--04](../principia_cogitationis/COGITATIO.md),
  declared source complement and complete signed carry.
- [RELATIO RL-01/02](../../2026-12-22/principia_relationis/RELATIO.md),
  normalized circle Green B2 and conditional energy.
- [CAMPUS CL-01/02](../../2026-12-22/principia_campi_latentis/CAMPUS.md),
  conditional virtual field and projection budget.
- [UMBRA UM-02--06](../../2026-12-22/principia_umbrae/UMBRA.md), literal
  signed atom generator, integer carry, exact rational shadows, native
  signed tail and certified floor routines. Imported unchanged through
  EULER, not a new independent source.
- [HP-05](../../2026-12-22/principia_horologii_polorum/HOROLOGIA.md),
  compact clock product-volume criterion. [CUCC](../../../docs/CUCC.md)
  common source and realized joint marks; [METHOD](../../../docs/METHOD.md).

Classical components: Bernoulli Fourier expansion, zeta functional
equation, finite character orthogonality, Jordan totient divisor identity
(proved here in needed form), Weyl criterion. No claim of priority for
classical objects. No unverified physical, statistical or network law.
Rivals: (A) folded-vacuum suppression holds for every coupled full phase;
(B) fixed low harmonics determine an entire Green budget; (C) CRT
product labels imply independent residual; (D) the signed Bernoulli
lag trace equals Green energy of the lag distribution; (E) suppressing
the folded sector solves cofinal normality. Use exact identities,
hostile coherent and distinct conditional interaction controls, native
rational interval receipts and an explicit conditional cofinal bound.

## BE-01. Original normalization and exact Bernoulli fold correction
[PROVED LOCAL / inherited classical identity]

Use e_h(x)=exp(2 pi i h x), circle T=R/Z, Haar lambda,
H=-(1/2) d²/dx² with zero mode removed. Then

    G(t)=B2({t})={t}²-{t}+1/6
        = sum_(h!=0) e_h(t)/(2 pi² h²),
    J(mu)=integral G(x-y) dmu(x)dmu(y)
         = sum_(h!=0) |muhat(h)|²/(2 pi² h²).

This is RL-01/CL-01: |phi(x)|²=1/6, J in [0,1/6],
J=0 iff Haar, J=1/6 iff a point mass. Functional equation at -1:
zeta(-1)=-zeta(2)/(2 pi²), hence Tr'(H^-1)=zeta(2)/pi²
=-2 zeta(-1)=1/6. zeta(-1) is analytically continued, NOT an
ordinary positive arithmetic sum or a convergent Euler product.
The Euler product at 2 converges absolutely.

EC-03 folded lag count for K>=2 and D>=1, K=qD+r, 0<=r<D:

    F(K,D)=(K²-DK+r(D-r))/(D K(K-1)),
    r(D-r)=D²(1/6-B2(r/D)).                            (1)

This follows by counting 2(K-d) ordered pairs for multiples d of
D; Euclidean division gives 2 folded pairs= D q(q-1)+2rq.
Thus the normalized chronological boundary correction is literally
the complement of the same Bernoulli polynomial. This identity
is exact finite counting, not a regularization of a divergent count.

## BE-02. Coupled orthogonal Green budget [PROVED LOCAL]

On ANY supplied joint law, take W Haar on a translated finite cyclic
grid omega+(1/m)Z/Z, R an arbitrarily coupled circle residual, and
Y=W+R mod 1. Define P as the artificial matched-marginal product
reference: law(W) tensor law(R), pushed to the sum. It is not a
second physical/source sample. For h multiple of m, e_h(W) is
constant, so Yhat(h)=e_h(omega) Rhat(h) equals the product
reference coefficient at all those harmonics. At nonmultiples
the reference coefficient is zero (root sum). Let

    T_m(Y)=sum_(h!=0, m not dividing h)
                                |Yhat(h)|²/(2 pi² h²).

Partition absolutely convergent nonnegative Fourier energy:

    J(Y)=m^-2 J(m_*R)+T_m(Y),                           (2)
    J(Y,P)=T_m(Y),                                     (3)
    J(Y)<=1/(6m²)+T_m(Y).

Here m_* is multiplication by m on the circle, J(Y,P) is the
Green squared distance between laws with no Haar ambiguity.
Indeed J(m_*Y)=J(m_*R) since mW is constant and energy ignores
constant rotation. These identities are a genuine orthogonal
decomposition, not triangle inequality or a model assumption.
For m=1, T=0 and no suppression is obtained. For fixed h bandwidth
H, omitted positive energy <=1/(pi² H); finite harmonics alone do
not certify J=0. Equation (2) has ALL harmonics, and the pairwise
Bernoulli calculation below evaluates them without truncation.
It separates the folded contribution from the unknown-unknown
transverse carry; zero T certifies sum-law agreement with matched
product, NOT independence of the original joint law.

Controls: m=15, R=constant: J=1/1350, T=0. R=W on this odd grid:
same result despite deterministic coupling. Independent product
with R in {1/7,3/7}: J=19/66150,T=0. R=-W: J=1/6,
folded=1/1350,T=112/675. On a native homogeneous W orbit the
last prescribed residual obeys the homogeneous recurrence too,
but is not an authentic alternate BBP source. It refutes any
unconditional L^-2 full coupled suppression claim.
Next discriminator: control T from the literal source.

## BE-03. Source-marked conditional Green variance and signed trace
[PROVED LOCAL]

For the actual EC-03 complete product grid of pairwise coprime
coordinate orders L_p, suppose the lag vacuum W has each coordinate
in a possibly smaller translated coset of order m_p dividing L_p.
The actual uniform chronology realizes those coordinate cosets;
there is no independence of R. Let S be a subset of prime axes,
m_S=product_(p in S) m_p, and P_S conditional averaging along
those axes with complement coordinates retained. The Hilbert
feature phi of R satisfies ||phi||²=1/6. Define

    V_S=E||phi(R)-P_S phi(R)||²
       =1/6-E J(Law(R|complement of S)).
                                                         (4)

For any h with m_S not dividing h, the vacuum character kills
P_S e_h(R) by conditional root orthogonality, since some axis
in S is nonfolded. Cauchy--Schwarz yields
|Yhat(h)|²<=||(I-P_S)e_h(R)||², and summation gives

    sum_(m_S not dividing h) weights |Yhat(h)|² <= V_S,
    J(Y)<=1/(6m_S²)+V_S.

Even when h divides m_S but not all m_p we simply bound those
folded-in-S modes by modulus <=1. The exact EC-04 ALL-active
interaction projection can improve this estimate for each chosen
mode; (4) is a simpler joint Green diagnostic. No assumption of
small V_S is justified by CRT, and for a nearly uniform residual
it can be large. SUCC forward clock marks, FUCC conditional
projection/adjoint, CUCC common joint source; no freely resampled
native histories. Conditional finite sums are an analyst's
reference projection, not physical observations. Scope is the
specific declared Green target, not all unknown information.

For any circle law eta, its SIGNED Bernoulli trace
B(eta)=integral B2(y) deta(y) is distinct from J(eta)
(which is nonnegative quadratic). Partition the signed Fourier
sum into multiples of m and their complement. Multiplication
identity is exact, either by root orthogonality or Fourier series:

    B(eta)=m^-2 integral B2(my) deta(y)+B_transverse.

For eta=law(W+R), the first term can be written using
m(omega+R), and is in [-1/(12m²),1/(6m²)], not necessarily
positive. By weighted Cauchy--Schwarz,

    |B_transverse| <= sqrt((1-m^-2) T_m(eta)/6),
    B(eta) <= 1/(6m²)+sqrt((1-m^-2) T_m(eta)/6).          (5)

This bound retains signed folding until the final one-sided
estimate; no equality between trace and Green energy. For a
uniform cyclic grid, signed B equals m^-2 B2(m omega), reproducing
both Bernoulli signs, while J=1/(6m²). Thus the signed trace
controls chronological feature inner products, and the positive
Green defect controls its nonfolded error. Next discriminator:
use exact signed native traces in finite-window energy without
discarding their cancellation.

## BE-04. Jordan–Euler average folded budget [PROVED LOCAL]

Use EC-03/04 native chart with h=1 for lag orbit geometry; do not
fix a single h for the subsequent ALL-mode Green sum. For lag
d>=1 the p-th phase-difference vacuum image of W_p has order
m_p=L_p/gcd(L_p,B^(Md)-1). EC-03 gives exactly
m_p=p^max(0,s_p-2 a_p-v_p(d)).
Thus with D=product_p p^max(0,s_p-2a_p) (the previous fold
modulus for h=1),

    m_d=D/gcd(D,d).

This is the FULL lag-vacuum coset size, not just whether a
particular tested mode folds. Any fixed harmonic is automatically
handled by (2) at m=m_d. This avoids mixing frequency-dependent
folding moduli with an all-mode Green average.

Define J2(n)=n² product_(p|n)(1-p^-2), J2(1)=1. On prime
powers J2(p^s)=p^(2s)-p^(2s-2); telescoping and multiplicativity
give sum_(a|n) J2(a)=n². Hence for K>=2, weighted lag average
over all unordered pairs is

    R(K,D)=(2/[K(K-1)]) sum_(d=1)^(K-1) (K-d)/m_d²
          = D^-2 sum_(a|D) J2(a) F(K,a)
          <= D^-2 sum_(a|D) J2(a)/a
          = D^-1 product_(p^s||D)(1+1/p-p^(-s-1))
          =: R2(D).                                    (6)

Use EC-03 F(K,a)<=1/a. Last equality geometric sum
1+(1-p^-2) sum_(j=1)^s p^j = p^s(1+1/p)-1/p.
All p in D odd, so 1+1/p<=sqrt(p) and R2(D)<=D^-1/2,
also R2(1)=1. Thus the AVERAGED folded ALL-mode ceiling
is <=R2(D)/6->0 for odd D->infinity, uniformly in K>=2.
This is an unconditional suppression for that folded spectral
sector whether residuals are dependent, uniform, deterministic
or maximally coherent. It is not a full-phase or normality
result. Exact example D=15,K=16: computed
receipt gives 0.010370370... (7/675); uniform R2(15)=0.0945185...
Use exact fraction receipt; no rounding to prove sign.

## BE-05. Green-window coercivity and a conditional normality route
[PROVED LOCAL / CONDITIONAL asymptotic]

On a complete actual CRT cohort of L consecutive stride-M ticks,
t=0,...,L-1, let phi_t=phi(b_(n0+Mt)) be the full authentic
Green feature, norm sqrt(1/6). Conditional on the specified
source, use actual future endpoints for K>=2 shifts. Set
g_t=(1/K) sum_(j<K) phi_(t+j). The difference between the
cohort average of phi and of g has norm <=sqrt(1/6)(K-1)/L,
by counting at most j entries of each end for shift j, including
authentic continuation beyond cohort. Jensen gives

    sqrt(J(mu_C)) <= b + sqrt(A),
    b=sqrt(1/6)(K-1)/L,
    A=1/(6K)+(2/K²) sum_(i<j)
                E_t B2(b_(n0+M(t+j))-b_(n0+M(t+i))).   (7)

A is exactly mean ||g_t||² from Hilbert Gram expansion, hence >=0.
This is a new direct SIGNED all-mode window bound, not triangle
summing absolute individual harmonics. Every paired phase in
(7) is evaluated via EC-01 fixed-h endpoint transport at the
kernel level; all signs retained. Native old completed shell
contribution cancels on stride; full lag residual includes all
unselected atoms, signed Z carry and analytic shadow.

For the particular shifted cohort and pair i,j, d=j-i, let
eta_(ij) be the actual lag distribution with its uniform vacuum
coset of order m_d as in BE-04; define
Tbar=2/[K(K-1)] sum_(i<j) T_(m_d)(eta_(ij)).
Apply (5) then Jensen to the square root of nonnegative T terms
and (6) to all folded terms. This proves

    sqrt(J(mu_C)) <= b + sqrt[
       1/(6K) + (1-1/K)(R2(D)/6+sqrt(Tbar/6))].          (8)

This uses no statistical independence, valid for any coupled
residual on the authentic complete chart. The stricter
finite bound may use exact R(K,D), exact per-pair signed traces
or actual T and (1-m_d^-2) factors; cube-root/fourth-root losses
are the cost of the coarse Cauchy--Schwarz bound, not measured
asymptotic rates. Since all energy units fixed, this implies
a coercive converse for the actual averaged residual:

    Tbar >= 6 [ max(0, (
        max(0,sqrt(J(mu_C))-b)^2-1/(6K))/(1-1/K)
                                      - R2(D)/6) ]².    (9)

In particular along any sequence of such charts with
(K-1)/L->0, K->infinity, D->infinity and liminf J(mu_C)>=j0>0,
liminf Tbar>=6 j0². A persistent analytic Green defect FORCES
persistent transverse residual coupling at the lag level.
Conversely small Tbar together with those three limits suffices
for cohort Green decay. This is coercivity of the remaining
sector, not proof of its decay. Coherent countermodel saturates
the structural obstruction even at arbitrarily large D.

If a disjoint family of these cohorts covers first N actual
native ticks except a fraction delta_N, use triangle inequality
on feature means:
sqrt(J(mu_N)) <= delta_N/sqrt(6)+sum_C (L_C/N) sqrt(J(mu_C)).
Thus counting-weighted means of (K_C-1)/L_C, 1/K_C, R2(D_C),
Tbar_C all tending to zero with delta_N->0 imply J(mu_N)->0
(by Jensen for square/fourth roots). The bounded Green series
then implies every nonzero Weyl coefficient vanishes, hence
normality. Equivalently a nonvanishing full defect under all
other hypotheses forces nonvanishing weighted transverse carry.
Coverage and the authentic residual estimate remain OPEN. No
uniform assumption of small unscaled analytic tail in growing
frequency; kernel Lipschitz endpoint budget below uses complete
phase target and charges actual endpoint precision. No inference
of source mixing from source charts.

## BE-06. Rational full-spectrum receipt [TESTED MODEL]

Unlike a finite Fourier cutoff, exact empirical Green energy is
computed from all pairs of observed phases: sort mod-1 rational
centers y_i, use B2(y_j-y_i) for sorted i<j and B2(0) on
diagonal. Two running prefix moments compute sum of differences
and squared differences in O(L log L) sorting and O(L) sum.
Independent direct pairwise oracle checked. Because B2 is
1-Lipschitz in circle distance, certified true-error radii eps_i
yield |J_true-J_centers|<=2 mean eps_i. The folded energy after
dilation m has error <=2 mean eps_i/m; transverse interval is
difference of outward J and folded bounds intersected with
[0,(1-m^-2)/6]. Signed trace error <=mean eps_i, folded signed
trace error <=mean eps_i/m. All these are exact rational interval
computations including Haar/point-mass caps. Actual endpoint
approximation errors inherited from UMBRA: modular floors and
signed analytic-tail enclosure; lag error is summed endpoint
radii. No use of preexisting pi digits. All raw chronological
floor/error/label marks recorded and exact generator and
unobserved signed CRT/real integer carry kept symbolically in
pinned UMBRA. Integer lifts are NOT recovered from circle data.
Summary decimals/integers outward scaled; full exact rational
receipt preserved in compressed shards.

Native main cohorts reprise EC-05 source charts and add a
predeclared disjoint-start holdout at M=16, q=27,25 with offset
45, L=45. All pair windows in the probe use complete actual
cohorts, true continuation, and exact coset histogram check,
not independent marginal synthesis. Actual phase Green budgets,
rounded display only:

| M | L | first tick | actual J | folded J | transverse J | L^-2 ceiling |
|---:|---:|---:|---:|---:|---:|---:|
|16|225|220|0.000626459|0.000000005194|0.000626454|0.00000329218|
|144|75|348|0.002513862|0.000000288124|0.002513574|0.0000296296|
|16|45|774|0.003419493|0.000000851821|0.003418642|0.0000823045|

All actual intervals exclude independent-vacuum ceiling in
the sense J>1/(6L²), and all are well below coherent maximum
1/6. This is certified finite suppression relative to the
maximum AND certified obstruction to an L^-2 full-source
bound with constant 1/6 at these apertures. Three finite points
cannot determine the asymptotic rate or a universal constant.
For comparison only, iid uniform L-sample expectation is
1/(6L), from vanishing off-diagonal expected Bernoulli kernel;
these deterministic shared-source cohorts are not iid samples.

22 authentic lag pairs total (K=4,4,5), complete lag Green
budgets and signed traces. Every nonfolded m>1 pair has
positive transverse lower bound; folded m=1 pairs exactly
zero transverse, since no nonfolded harmonics. Direct Gram
expansion matches signed sum exactly on approximate centers.
Window upper bounds (7) and per-pair version of (8) certified
with rational upward square-root brackets; actual J enclosed
far more sharply by direct all-mode evaluation. Conditional
axis Green variance costs in main chart are about 0.1505
and 0.1618, so the sufficient residual-insensitivity estimate
is not small despite much smaller actual defect. That is a
diagnostic that the signed/selected mode structure matters,
not a disproof of normality or of every other coercivity route.
Synthetic controls include product, coherent and reinforce
couplings, Jordan identity, prefix-sum oracle, empty law,
endpoint interval, independent native offset holdout and
conditional-cost null. No independently sampled actual source.

## BE-07. Ledger and next verdict-changing probe

PROVED LOCAL: BE-01 classical/inherited normalization and
folding correction; BE-02 exact all-mode orthogonal Green
decomposition for arbitrary coupled grid; BE-03 conditional
Green-cost bound and signed trace separation; BE-04 uniform
Jordan–Euler bound on averaged folded sector; BE-05 direct
signed Gram and coercive converse. PROVED CONDITIONAL:
cofinal coverage + averaged transverse decay criterion.
TESTED MODEL BE-06: direct rational full-spectrum estimates
on declared finite native charts; all controls and raw receipts.
REFUTED: arbitrary coupling inherits pure L^-2 ceiling
(coherent graph and finite native certificates), marginal
grid alone implies small residual cost, signed trace is
nonnegative quadratic Green energy. OPEN: native cofinal
control of averaged transverse Green defect Tbar or signed
Bernoulli lag trace, source-valid cohort coverage, base-16
pi normality, any universal asymptotic suppression constant.
No RH/Collatz/physical claim. The next lamp is controlling
the complete source-derived mixed residual's nonfolded
Green sector under growing chronological charts; this is
now a scalar all-mode target plus its retained source
provenance, not an erased unknown-unknown carry.
