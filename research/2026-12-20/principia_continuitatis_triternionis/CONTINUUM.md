# Operation, graded geometry and continuum: exact bridges

## 1. The typed arithmetic ladder (CT-01)

The proposed line, square, hypercube and cube describe coordinate
dimensions, not number fields as bounded Euclidean objects. N is
an additive monoid (discrete half-line); C has two real coordinates,
its Gaussian integer subring a square lattice; H has four real
coordinates, a full real quaternion coordinate lattice (not every
coordinate lattice is a division ring). The TRI-04 triternion group
G is R³ with the law

    (x,y,z)(a,b,c) = (x+a,y+b,z+c+(xb−ya)/2).

The center is Z(t)=(0,0,t), and put X(s)=(s,0,0), Y(t)=(0,t,0).
They are independent additive one-parameter subgroups. Then

    X(s+s')=X(s)X(s'), Y(t+t')=Y(t)Y(t'),
    [X(s),Y(t)] = Z(st), [g,h]=g h g^{-1} h^{-1}.

Proof: multiply the four group elements, or use TRI-04's exact
commutator. This is a commuting diagram: the map from two scalar
additions to two commuting-with-themselves clocks followed by
the group commutator is exactly the scalar product followed by Z.
For integers m,n, the same formula follows by repeated composition
since [X,Y] is central. Thus the smallest nontrivial class-two
composition of the two rails realizes multiplication from addition
as a genuinely relational observable, not a third arbitrary input.
It is distributive in both rail parameters because the commutator
is central and bilinear. With fixed nonzero s, the map t↦st is
invertible over R (over Z only on its image), and reading the
center of [X(s),Y(t)] recovers t by division by s.
At s=0 the output is always zero: no reconstruction or division.

More precisely in integer matrix coordinates c=z+xy/2, the integer
triternion lattice Γ has all x,y,c∈Z and

    (x,y,c)(a,b,d)=(x+a,y+b,c+d+xb).

The commutator of X(1),Y(1) is Z(1), central. Every element has a
unique word Y^y X^x Z^c. For any class-at-most-two group K and any
elements P,Q∈K, define a map Γ→K by
Y^y X^x Z^c ↦ Q^y P^x [P,Q]^c.
Centrality and P^x Q^b=Q^b P^x [P,Q]^(xb) prove multiplicativity;
uniqueness since X,Y generate Γ. Thus Γ is the free two-generator
class-two nilpotent group, i.e. the universal directed-composition
model retaining the first central commutator under that class bound.
This does not select it uniquely among arbitrary observer categories.
If the target group is abelian the central signal is killed.

In G, exp coordinates are global: g^s=(sx,sy,sz) is a one-parameter
subgroup through g, since the wedge between proportional vectors
vanishes. This is the unique continuous one-parameter subgroup
through g: repeated integer powers prove roots are unique, hence
agreement on rational s and continuity give the real extension.
The unit-group quotient law gives interval division as in TRI-04.
But exp iteration is NOT radial dilation:

    g^r=(rx,ry,rz),     δ_r(g)=(rx,ry,r² z).

For r>0, δ_r is a group automorphism by the bilinear law. For r=2
and z≠0 these differ. Nor is a power map g↦g^r generally a group
homomorphism: compare X(1),Y(1) at r=2. On positive scalar units the
usual exponential/log maps are bijections between the additive real
line and multiplicative positive reals; real powers of arbitrary
complex/quaternion elements are not branch-independent globally.
There is no theorem identifying all arithmetic operations with all
calculus operations on arbitrary domains.

## 2. The 3-coordinate cube with a dimension-4 measure law (CT-02)

Dilation δ_r multiplies ordinary measure dx dy dz by r⁴, since
its Jacobian is diag(r,r,r²). Lebesgue measure is also left/right
Haar measure: translations are triangular shears with determinant 1.
For the gauge ball defined by |x|,|y|≤r and |z|≤r² (or any fixed
measurable set dilated by δ_r), the measure is r⁴ times its unit
measure. Topological dimension is 3, homogeneous dimension is 4.

The same law arises in horizontal geometry. Left-invariant
differential operators on smooth functions are

    X=∂x−(y/2)∂z,       Y=∂y+(x/2)∂z,
    [X,Y]=∂z,           θ=dz+(y/2) dx−(x/2) dy.

The equality of operators follows by expansion; θ(X)=θ(Y)=0.
For a piecewise C¹ horizontal curve, θ(γ')=0, so

    z(T)−z(0)= (1/2)∫(x dy−y dx).

A closed planar loop changes z by its oriented area (Green's
formula); in particular the commutator rectangle has area st.
Integrating the mixed derivative therefore returns multiplication,
while localizing it by [X,Y] returns the central derivative.
For arbitrary piecewise curves this is the second-level signed
path integral, not the full path nor a general Stokes law for
unknown quantum dynamics. It matches TRI-04's piecewise-linear
signature exactly.

Equip horizontal curves with length ∫√(x'²+y'²). Under δ_r length
scales by r, and translations preserve length. A path of length
ℓ from identity has |x|,|y|≤ℓ and |z|≤ℓ²/2 by the integral formula.
Conversely move in a straight horizontal segment to (x,y,0), then
translate a square of oriented area z and side √|z|, reaching
(x,y,z) with length ≤√(x²+y²)+4√|z|. Hence horizontal metric balls
have finite positive volume and exact r⁴ volume scaling. This is
the standard Carnot/Heisenberg dimension phenomenon: three
coordinate axes, weights (1,1,2), homogeneous dimension four.
It is neither a four-dimensional smooth manifold nor a compression
bijection from a full four-dimensional quaternion ring.

**Discrete theorem (no continuum approximation):** δ_NΓ, N positive
integer, is a subgroup of Γ; in matrix coordinates its entries
are multiples of N,N,N². Its index is exactly N⁴. Representatives
for left cosets g δ_NΓ are

    0≤x<N, 0≤y<N, 0≤c<N² (all integer).

Indeed write x=a+Nq, y=b+Nr by unique Euclidean division. Then
choose d≡c−a Nr mod N² with 0≤d<N²; this gives the unique expression
(a,b,d)(Nq,Nr,N²s). Thus a weighted cubical cell contains N⁴ classes,
as opposed to an isotropic Euclidean 3-cube with N³ lattice sites.
For N≥2 this subgroup is not normal: X Y^N X^{-1}=Y^N Z^N
has central entry N not divisible by N². Cosets are a finite
index set, NOT a quotient group or finite division field.

## 3. Quaternion contraction (CT-03)

The unit quaternions SU(2) form a three-real-dimensional manifold
inside the four-dimensional quaternion algebra. Separating the
positive radial norm is exact: for q≠0, q=r u, r=||q||>0,
u=q/||q||∈SU(2). The quaternion conjugation identity
||p q||²=p q (p q)*=p q q* p*=||p||²||q||² proves
multiplicativity of the norm; positive real scalars commute with
all quaternions. Hence H^×≅R_{>0}×SU(2) as groups, or
(R,+)×SU(2) using log r. Division and radial powers on the scalar
factor are exact. If we want to preserve the full nonzero
quaternion, its norm must remain as a separate marked coordinate;
contracting the unit part does not magically recover that norm
from three coordinates or from homogeneous dimension. It yields
a local contraction of the full multiplicative group to
R_{>0}×G when the radial factor is retained independently.
The radial dilation of G is a different map from changing this
quaternion norm. Imaginary units
i,j,k obey ij=k, ji=−k, cyclically. For ε>0 take scaled basis

    X_ε=ε i/2,   Y_ε=ε j/2,   Z_ε=ε² k/2.

With the commutator bracket, the exact relations are

    [X_ε,Y_ε]=Z_ε,
    [Y_ε,Z_ε]=ε² X_ε,
    [Z_ε,X_ε]=ε² Y_ε.

At ε→0 the transverse reverse couplings vanish in the scaled basis,
while the oriented central interaction survives: this is the
classical contraction su(2)→the three-dimensional Heisenberg Lie
algebra. For ε>0 the map is invertible but singular at zero.

For p=(x,y,z) define the local quaternion chart
Q_ε(p)=exp(x X_ε+y Y_ε+z Z_ε). On each compact set of fixed p,q,
for sufficiently small ε take the unique log near quaternion 1.
Then, writing E_ε for the displayed scaled linear map,

    E_ε^{-1} log(Q_ε(p) Q_ε(q)) → p q (in G).

Proof: A=E_ε(p), B=E_ε(q) are O(ε). Expansion of exponential
and log through degree two gives
log(exp A exp B)=A+B+[A,B]/2+O(ε³), uniformly on compacts.
The leading center becomes ε²(z+c+(xb−ya)/2) k/2.
Terms reversing the coupling carry ε³ and larger in horizontal
coordinates. Division by weights ε,ε² gives the claimed limit.
In fact the error in all scaled coordinates is O(ε²):
quaternion conjugation by k changes i,j to −i,−j and preserves k;
this converts ε to −ε in the chart and commutes with local log.
The horizontal components are odd analytic functions of ε, the
central component even, so the next permitted orders are ε³ and
ε⁴ respectively. The real part of the real quaternion log of a
near-identity unit quaternion is zero. The signed central
coefficient has the exact orientation of the triternion product.

This is a contraction of the **unit group's local composition**,
not a three-dimensional quaternion division algebra, not a
global homomorphism, nor a way to invert the lost basis directions
at ε=0. SU(2) is compact whereas G is noncompact; they cannot be
topologically isomorphic groups. This classical correspondence
also does not imply that SUCC's physical carrier is SU(2).

## 4. Controlled contraction for the authentic growing history (CT-04)

Beyond a fixed finite-word contraction, use the true ordered
positive increments v_n=(x_n,y_n) from TRI-05/06, no added phases.
Write X_N=Σx_n, Y_N=Σy_n, B_N=(X_N+Y_N)/2 and X'=X_N/2. Let

    P_N(ε)=∏_{n=1}^N exp(ε(x_n i+y_n j)/2)

in chronological left-to-right multiplication. For ε real and
|ε| B_N≤1/8, its log is near identity. Define
K_N(ε)=2 coeff_k(log P_N(ε))/ε² (ε≠0).
Then a uniform absolute error bound is

    |K_N(ε)−A_N| ≤ C ε² X_N B_N³,

with an absolute constant C independent of the word and N.
Here A_N=half the sum of ordered determinants from TRI-04.
Proof (including constants' independence): use the complexified
quaternion algebra with coefficient ℓ¹ norm, submultiplicative
by the multiplication table. For complex w at |w|≤1/(4B_N),
let V_N(w)=exp(w Y_N j/2) (all x rails removed).
Then ||P_N−1||,||V_N−1||≤ e^{1/4}−1 = q<1.
Power expansion of exp U−exp V, or telescoping powers, gives
||exp U−exp V||≤||U−V|| exp(max(||U||,||V||)).
Telescoping the product using the bounds for all other factors
therefore gives ||P_N−V_N||≤ |w| X' exp(|w|B_N).
The log series is Lipschitz at this radius with constant
1/(1−q), by telescoping each power and summing its coefficients.
Hence the k component of log P_N, since log V_N=wY_N j/2,
is bounded on that circle by C_0 X'/B_N. Cauchy's coefficient
bound gives |a_l|≤C_0 X' B_N^{l−1}4^l. Conjugation by k shows
the k component is even in w, and expansion of the finite product
and log at w² gives a_2=A_N/2. Sum the series for l≥4 at
|w| B_N≤1/8, a geometric tail bounded by C_1 X' B_N³ |w|⁴.
Multiply by 2/ε². If B_N=0 the path is trivial; the actual
positive source has B_N>0. This is a proof in an ordinary
finite-dimensional complex Banach algebra, not an approximate
floating-point contraction.

For the authentic source TRI-06 gives X_N→X∞>0, Y_N∼b log N,
A_N∼L log N, L=bX∞/2>0. Consequently every schedule with
ε_N≠0 and ε_N log N→0 satisfies

    K_N(ε_N)/A_N → 1.

If ε_N²(log N)³→0, the absolute error tends to zero as well.
This preserves the growing central action under a quantitative
quaternion contraction; the limits are not interchanged
unconditionally. A fixed nonzero ε is outside the proved growing
aperture. The pure-y word, a rank-one mutation and all reversed
orders are useful sign/degeneracy controls; none of the expansion
establishes temporal Weyl cancellation.

## 5. Real-order deformation on the *actual* source (CT-05)

Use positive source kernels from the exact signed shear paper:

    H(t)=1/[(2−t²)(t²−2t+2)],
    S(t)=(1−t)H(t), D(t)=(1−t²+t³/2)H(t), 0≤t≤1.

The two moment rails are T_+(s)=∫ t^{8s} S(t)dt and
T_−(s)=∫ t^{8s} D(t)dt, for s≥0. For the forcing lanes we instead
use F_J(s)=∫ t^{8s}(16−t^8) K_J(t)dt, where K_+=S, K_−=D;
for integer s=n−1 these are the actual r_±(n).
The following proofs cover both, using h(t)=1 for tails or
h(t)=16−t^8 for forcing.

Put u=−8 log t>0 and
    w_J(u) = e^{−u/8} h(e^{−u/8}) K_J(e^{−u/8})/8.
Then
    F_J(s)=∫_0^∞ e^{−s u} w_J(u)du.

This is an exact source transport, not a fitted continuous curve.
The positive multiplication operator A f(u)=u f(u) on
L²((0,∞),du) (or the weighted source Hilbert domain) is
self-adjoint on its natural multiplication domain. The bounded
semigroup M_s=e^{−s A} obeys M_s M_t=M_{s+t}; at integers
it is exactly the repeated BBP moment tilt, not the expanding
16U+r(n) recurrence. Each M_s is strongly continuous at s=0
by dominated convergence; its inverse on its range is the
possibly unbounded e^{sA}. One must keep those domains distinct.
Writing |J⟩=√w_J in L²(du), the source report is
F_J(s)=⟨J|exp(−sA)|J⟩, and the signed order is the quadratic
form ⟨J|A^ρ exp(−sA)|J⟩ wherever finite. For negative orders
the quadratic-form domain need not be the operator domain;
use the integral, not an unjustified product of unbounded maps.

For real signed order ρ, define the spectral moment

    F_{J,ρ}(s)=∫_0^∞ u^ρ e^{−s u} w_J(u)du,

using the positive real branch. This extends differentiation and
integration jointly: for integer m≥0,
F_{J,m}=(-d/ds)^m F_J. For α>0, on its convergent domain, the
right-sided fractional integral

    I^α f(s)= (1/Γ(α)) ∫_0^∞ v^{α−1} f(s+v)dv

satisfies I^α F_{J,ρ}=F_{J,ρ−α} by gamma integration and Tonelli.
For α,β>0 whose total order stays in the domain, I^α I^β=I^{α+β}
on these positive spectral mixtures. This is exactly iteration →
continuous deformation; multiplicative spectral weights obey
u^ρ u^σ=u^{ρ+σ}. Differentiation is the real-order spectral action
D^α:F_{J,ρ}↦F_{J,ρ+α}, consistent with the usual right Weyl
operator (-d/ds)^m I^{m−α} for integer m>α wherever both sides
are well-defined; the multiplier definition does not require
that particular intermediate integral. I^α D^α F=F for α>0
on these rails, and D^α I^α F=F only when I^α F exists.
These inverse statements apply to the declared spectral class,
not arbitrary functions or arbitrary constants and boundary data.
Right fractional integration reads a continuum of the future
moment parameter s+v; it is a mathematical transform of the source,
not automatically an available causal instrument of a finite observer.

## 6. Exact fractional-order critical boundaries (CT-06)

At u→0 Taylor expansion of the known kernels gives

    w_+(u)=a u+O(u²),    w_−(u)=b+O(u),
    a=h(1)/64,           b=h(1)/16.

At u→∞ both weights decay O(e^{−u/8}); smoothness is enough here.
Thus for every s≥0, F_{+,ρ} is finite iff ρ>−2, and F_{−,ρ}
is finite iff ρ>−1. This follows by comparison to positive
multiples of u^{p−1+ρ}, p_+=2, p_−=1. In integral order α>0:

    contrast: 0≤α<1;   selected sum: 0≤α<2.
    common joint domain: 0≤α<1.

At α=1 the contrast integral truly diverges while the selected sum
has one more degree of integrability. At α=2 the sum diverges too.
For 1≤α<2 the finite selected reading is not a legal two-rail
common record. Renormalizing or throwing away the divergent rail
requires an explicit additional contract.

Pole law: for every fixed s≥0,
(p_J−α)F_{J,−α}(s)→a for J=+, b for J=− as α↑p_J.
Proof: split the integral at u=1 (or a small fixed cut);
subtract leading c u^{p−1}. Its contribution is c/(p−α)
up to a numerator tending to 1, and the remainder stays bounded.
With complex order ρ and u^ρ=exp(ρ log u), the same transform
is holomorphic for Re ρ>−p_J, by dominated convergence with
log factors on compact order subsets. The endpoint weight
e^{−su}w_J(u) is analytic near u=0; subtract its successive
Taylor coefficients times the leading power on a small interval.
This extends the order transform meromorphically to the complex
plane, with at most simple poles at ρ=−p_J−k (k≥0); the first
pole is genuine and its residue in ρ is c. Some later coefficients
may vanish. Analytic continuation beyond the raw finite domain
is not the original fractional-integral observation.

## 7. Fractional radial–angular transport of SUCC's two rails (CT-07)

For each fixed real order ρ>−p_J, substituting u=v/s and using
the endpoint expansion gives

    F_{J,ρ}(s) ~ c_J Γ(p_J+ρ) s^{−(p_J+ρ)}  as s→∞.

Proof: on u≤δ use w_J(u) bounded by a constant times u^{p−1};
after substitution use the integrable majorant e^{−v}v^{p−1+ρ}.
On u>δ the exponentially decaying e^{−su} dominates all powers
of s. Taylor remainder also yields O(1/s) relative error.
The Gamma factor comes from the integral of the limit. In the
common domain ρ>−1, define R_ρ(s)=F_{+,ρ}(s)/F_{−,ρ}(s).
Then

    s R_ρ(s) → (1+ρ)/4.
    −s² ∂_s R_ρ(s) → (1+ρ)/4.

The first statement is gamma recursion and a/b=1/4, for both
tail and forcing clocks. For the second, define the contrast
probability density proportional to u^ρ e^{−su} w_−(u).
The ratio R_ρ is expectation of
g(u)=S(e^{−u/8})/D(e^{−u/8}), strictly increasing in u
by SS-01. Differentiation under the integral gives

    ∂_s R_ρ = −Cov(g,u)<0,
    ∂_ρ R_ρ = Cov(g,log u)>0,
    ∂_ρ ∂_s log F_{−,ρ} = −Cov(u,log u)<0.

The strict signs follow from the two-independent-draw covariance
formula and positive density on (0,∞). All derivatives are
justified by the same compact-domain power/log/exponential
bounds; at s=0 right derivatives suffice. Thus changing fractional
order actually tilts the common radial measure and changes the
observed relational angle, not an arbitrary coordinate rescaling.
For the derivative limit, g(u)=u/4+O(u²) near 0, and the normalized
u moments satisfy s^k E[u^k]→Γ(1+ρ+k)/Γ(1+ρ). Therefore
Var(u)~(1+ρ)/s², while the covariance remainder is O(s^−3)
from the second/third moments and exponentially small tail. This
proves the second limit without differencing uncontrolled errors.
As a corollary s²(R_ρ(s)−R_ρ(s+1))→(1+ρ)/4 by integration
of the derivative. Strict time orientation holds for every
two distinct times at every common fractional order. For
ρ=−α the selected/contrast leading angle is (1−α)/(4s);
for derivative order β it is (1+β)/(4s).

The parent's **sharp global RAD-01 cone** also survives the
fractional order. Put Q_ρ(s)=F_{−,ρ}(s+1)/F_{−,ρ}(s)=E[e^(−u)],
and t=e^(−u/8). RAD-01 proves that g(u)+e^(−u)/4 is strictly
increasing in u and exceeds 1/4 for u>0 (the boundary value
at u=0). Reweighting the probability by e^(−u)/Q gives
ΔR=Cov(g,e^(−u))/Q, ΔQ=Var(e^(−u))/Q>0, hence

    R_ρ(s) > (1−Q_ρ(s))/4,
    R_ρ(s)−R_ρ(s+1) > (Q_ρ(s+1)−Q_ρ(s))/4 >0.

Only positive finite normalization and full support are required,
so the unbounded fractional multiplier near u=0 is harmless
within the declared common domain. Endpoint expansion yields
−ΔR/ΔQ→1/4 as s→∞ at fixed ρ: in this measure g=u/4+O(u²)
and e^(−u)=1−u+O(u²), so covariance and variance inherit the
same leading (1+ρ)/s². The cone constant does not change with
fractional order even though the leading angular coefficient does.

For each fixed s, as ρ↓−1 the contrast pole and finite sum give
R_ρ(s)→0. As ρ varies over a compact subset of (−1,∞) all these
operations preserve the actual pointwise source ratio and sharp
endpoint constants; no assertion is made uniform at the critical
boundary or for orders growing with s.

**Adversarial source.** Exactly the inherited fixed-depth normalized
polynomial compiler h_M from SS-05 replaces H in both rails by
h_M. Its pointwise ratio g, endpoint a,b, integrability thresholds,
first pole residues, all order/time covariance signs and angular
leading laws remain identical. The proof above applies to the
positive smooth radial modifier. Yet these compiler seeds are
rational and nonnormal at a suitable fixed integer character, by
SS-05. Thus the entire sign/threshold/asymptotic family is not
sufficient for selected Weyl cancellation. The *values* of the
fractional readings retain more than these invariants.

### Source-relative fractional defect (CT-09)

The parent RAD-02 normalized polynomial compiler has radial multiplier
k_M(t)=h_M(t)/H(t), strictly decreasing in t, k_M(1)=1 and

    k_M'(1)=−λ_M,
    λ_M=M(M+1)/[2^(M+1)(1−ρ_M)]>0.

Thus in the u variable the multiplier k_M(e^(−u/8)) is strictly
increasing from 1, with expansion 1+(λ_M/8)u+O(u²).
In every admissible order and time, the absolute source report
strictly separates the genuine source from each finite M:

    1 < F_{J,ρ}^M(s)/F_{J,ρ}(s) ≤ 1/(1−ρ_M).

This follows by integrating the positive weight and known pointwise
bounds, including strictness away from the endpoint.

In the contrast probability measure of §7, write k=k_M(e^(−u/8)).
Then R^M−R=Cov(g,k)/E k>0; the same increasing observable
g+e^(−u)/4 proves the exact cone R^M−R>(Q−Q^M)/4>0
for every common order and time by the covariance identity.
Weighting by k increases both E u and
E log u strictly (same covariance argument). Consequently

    ∂_s log(F^M/F) = −(E_M u−E u)<0,
    ∂_ρ log(F^M/F) = E_M log u−E log u>0.

These last two formulas hold separately on each rail's admissible
domain (using that rail's own density). Since the radial quotient
tends to 1 at infinity by the endpoint asymptotics, integrating
the first identity gives an exact complete radial history
log(F^M(s)/F(s))=∫_s^∞ (E_M u−E u)(t) dt.
For fixed M and common ρ, covariance asymptotics from §7 yield

    s²(R^M_ρ−R_ρ) → λ_M(1+ρ)/32,
    s²(E_M u−E u) → λ_M(1+ρ)/8   (contrast).

Indeed g=u/4+O(u²), k=1+λ_M u/8+O(u²);
the leading product covariance is λ_M Var(u)/32, while
Cov(u,k)=λ_M Var(u)/8. Higher moments give O(s^−3) remainders
and E k→1. This extends the native fixed-depth radial/angular
cone to real order. No uniformity in growing M or at critical ρ.

**One extra order of relative information.** Subtract the two
weights *before* taking the transform. The true positive difference
Δw_J=w_J(k−1) satisfies
Δw_J(u)~c_J λ_M u^p/8, where p=p_J. Therefore
ΔF_{J,ρ}=∫ u^ρ e^(−su) Δw_J du is finite iff ρ>−p−1,
one full additional order beyond each individual report.
At ρ=−p both individual transforms diverge, but the actual
difference kernel is integrable and nonzero. The first pole of
the **relative** transform is at ρ=−p−1 with residue c_J λ_M/8.
For fixed admissible ρ>−p, the same asymptotic lemma gives

    s (F^M/F−1) → λ_M(p+ρ)/8.

The relative observable uses both known kernels and explicit
subtraction at the integrand level; it is not an undefined
infinity minus infinity or a free extension of the joint domain.
This realizes the intuition of retaining source-relative coupling
information after the corresponding absolute integral has ceased
to exist. It cannot be used if one of the required kernels or
its source mark is unavailable.

**A finite error bound at the relative order.** This can be tested
without evaluating divergent individual integrals. For depth K
let T_K(u_0,v_0)=P(G_{u_0}+G_{v_0}≥K), where G_w is a
geometric failure count with P(G_w≥j)=w^j, 0≤w≤1/2.
Conditioning on G_{v_0} yields
T_K=v_0^K+Σ_{j=0}^{K−1}(1−v_0)v_0^j u_0^{K−j}.
Its derivative in u_0 is nonnegative and bounded above by
Σ_{j=0}^{K−1}(K−j)2^{−(K−1)}=K(K+1)/2^K;
the symmetric derivative has the same bound. The authentic
parameters u_0(t)=t−t²/2, v_0(t)=t²/2 satisfy
u_0',v_0'≥0 and u_0'+v_0'=1, while
k_K=(1−T_K)/(1−ρ_K). Hence |k_K'|≤2λ_K and
0≤k_K(t)−1≤2λ_K(1−t).
Using the parent bounds D≤1 and S≤1−t gives a computable integral
bound on F^K−F at orders ρ=−3/2 on contrast and ρ=−5/2 on sum:
multiply the positive kernel (1−t) or (1−t)² respectively by
2λ_K (and at most 16 for forcing). The difference of the degree-M
and degree-K polynomials is integrated first using its endpoint
vanishing; no divergent term is integrated by itself.
This supplies exact enclosing intervals for the genuine positive
relative readings in the otherwise forbidden raw-order regime.

## 8. Fractional-order tomography: a completeness boundary (CT-08)

Fix a single real s_0≥0. Let positive weights w,w' have finite
fractional transforms on a common open real interval I. If
the transforms agree at every ρ in I, then w=w' a.e.
Proof: choose ρ_0∈I and consider finite measures with density
u^{ρ_0} e^{−s_0 u}w(u)du and its primed counterpart. Push forward
under ℓ=log u to measures on R. Their moment generating functions
agree on an open real interval around zero and are holomorphic
in the entire vertical strip of allowed real offsets, by
exponential integrability and dominated convergence. Identity
theorem implies equality along the imaginary axis. Uniqueness of
Fourier transforms of finite Borel measures gives equality of the
pushed measures, hence of the original weights. This is ordinary
Mellin/Fourier uniqueness; no claim about efficient inversion,
stability or finite-observer access.

In our actual positive contrast rail, h(t)D(t)>0 on (0,1) so a
complete family of exact fractional readings at one s_0 determines
the contrast source radial factor, and the known ratio reconstructs
the sum rail. Normalized readings F_{−,ρ}(s_0)/F_{−,0}(s_0)
on an open interval instead determine only the normalized
measure; one scalar anchor gives the amplitude. A ratio with
both rails scaled identically is blind to that scale. The full
order transform is a source-specific completeness statement,
not a proof of normality.

A hostile finite-fiber theorem: for any finite set of admissible
time/order readings (on either or both rails), choose more
disjoint smooth compactly supported bump functions inside (0,1)
than there are constraints. Multiplying H(t) by 1+ε f(t), with
f a nonzero linear combination of these bumps in the kernel
of all specified linear integral constraints, preserves every
reading exactly for sufficiently small ε, and keeps positivity.
Disjoint supports ensure any nonzero vector yields a nonzero f.
Pointwise angle, endpoint all jets, and the leading constants
remain unchanged. One may include the prior accumulated log
coefficient L as one more linear constraint. These alternative
sources are not asserted to be nonnormal, but disprove sufficiency
of any fixed finite list of such reports for general source
identification. The full continuum requires an independently
specified source family and access; equality on a finite sample
does not invoke analytic identity.

## 9. Fractional **discrete** clock composition (CT-10)

The source's authentic integer moment shift U acting on reports
by (Uf)(s)=f(s+1) corresponds to multiplication by e^(−u).
For a mesh h>0 put U_h f(s)=f(s+h). Then B_h=I−U_h is the
positive spectral multiplier 1−e^(−hu). Integer powers of B_h
are ordinary signed finite differences. For 0<α<1,

    B_h^α F(s)=F(s)−Σ_{k≥1} a_k F(s+k h),
    a_k=(−1)^(k+1) binom(α,k)>0,  Σ_{k≥1}a_k=1.

Indeed the generalized binomial series for 0≤q<1 gives
(1−q)^α=1−Σ a_k q^k; monotone convergence as q↑1 gives
the sum identity. Since the source moment F is positive bounded
and decreasing, the series is absolutely convergent and termwise
integration yields the stated multiplier. For α>0 the inverse
fractional sum instead uses nonnegative coefficients

    B_h^(−α) F(s)=Σ_{k≥0} b_k F(s+k h),
    b_k=Γ(α+k)/(Γ(α)Γ(k+1)),

from the binomial expansion (1−q)^(−α)=Σ b_k q^k.
Tonelli applies even if infinite; since 1−e^(−hu)~hu near zero,
the exact domain is α<p_J, again sum has one additional order.
For admissible negative orders the multiplier identities provide
inversion on this spectral class, not for constants or unknown
boundary conditions. With h=1 these expressions use the true
integer clock alone (future source moments must still be known).
No arbitrary analytic interpolation is required to define them.

The powers genuinely converge to the continuum operators:
for α>0, (B_h/h)^α F(s)→F_{J,α}(s) as h↓0, since
0≤(1−e^(−hu))/h≤u and pointwise it tends to u.
For 0<α<p_J, (B_h/h)^(−α) F(s)→F_{J,−α}(s);
the inequality 1−e^(−v)≥v/(1+v) gives the dominating
bound (h/(1−e^(−hu)))^α≤(1+1/u)^α for 0<h≤1.
Both dominations are integrable by §6. For fixed h the signed
multiplier (1−e^(−hu))^ρ behaves like h^ρ u^ρ at the small-u
endpoint, so the time-ray asymptotics and sharp order thresholds
from §6–7 remain (the leading scalar h^ρ multiplies both rails).
For the angular ratio, the order derivative is now covariance with
log(1−e^(−hu)), also strictly increasing in u, hence positive
on the common domain. This is continuous deformation *of a lawful
discrete operator*, and gives an additional actual commuting
diagram between composition, finite differences, fractional
sums and differential/integral order.

For a reproducible half-order probe at h=1, a_1=1/2 and
a_(k+1)=a_k(k−1/2)/(k+1); b_0=1,
b_(k+1)=b_k(k+1/2)/(k+1). These are exact rational coefficients.
The derivative tail is bounded by the remaining coefficient mass
times the next decreasing source force. For the inverse tail,
b_k≤1/√(k+1) by induction (square the recursion inequality);
for k≥1 the actual forces obey x_(n+k)≤1/(4k²),
y_(n+k)≤2/k from the positive source integrals, n≥1.
Hence beyond K≥1 the respective weighted sum tails are
≤1/(6K^(3/2)) and ≤4/√K by integral comparison.
The probe uses K a perfect square so these bounds are rational.
This is an exact finite enclosure, not a fitted fractional exponent.

## 10. Verdict and provenance

Exact bridges established: additive clock composition ↔
commutator product, exponent/log ↔ real iteration, right
fractional integral ↔ source-generator powers, horizontal
integration ↔ central derivative, weighted coordinate cube ↔
fourth-power Haar volume and exact lattice index, SU(2) local
composition ↔ the causal triternion contraction with uniform
authentic growing-word control. The proposed three sequences
are therefore connected by *typed* commuting maps, not a single
universal equivalence.

Classical provenance for the group geometry: F. Ricci, "A contraction
of SU(2) to the Heisenberg group," Monatshefte für Mathematik 101
(1986), 211–225, https://doi.org/10.1007/BF01301660 ;
B. Cahen, "Contraction de SU(2) vers le groupe de Heisenberg et
calcul de Berezin" (2003),
https://ftp.gwdg.de/pub/misc/EMIS/journals/BAG/vol.44/no.2/27.html ;
P. Julg and E. van Erp (2018),
https://jolt.centre-mersenne.org/articles/10.5802/jolt.996/ .
For Heisenberg dilation and homogeneous dimension see
https://doi.org/10.1515/ans-2021-2123 .
For a modern formulation of Weyl integrals and derivatives see
https://doi.org/10.1007/s00605-024-02041-2 .
The paper supplies its own elementary proofs and positive spectral
domains, not a claim of new classical group theory.

The source moment, orientation and two-lane signs are taken
from pinned parent SS-00–02 (including the prior sign erratum),
the radial counterfeits from SS-05/RAD, and the actual chronological
area from TRI-04–08. No inference from the new representation
to the unresolved temporal zero atom or a native CUCC *-metric.
Next test: transport actual marked carry records through the
weighted source-generator family; seek a source-sensitive signed
innovation inequality in a fixed-character aperture that excludes
rational prefix-matching controls. Source completeness and
spectral decay are different arrows.
