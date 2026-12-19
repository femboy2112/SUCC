# PRINCIPIA DYNAMICA CAUSALIS
## Pascal metric-volume dynamics, Hilbert historical matter and characteristic closure

2026-12-17. Additive child of EI #956,
c801c48d3583281a7370e68c69f8d0e3949787ea.
Depends on DU-TENSOR, EI-LOOP, TC-01/03 and EX-01.
The older inverse dilaton action DG-02 and vacuum obstructions
EX-02/04 are not modified. See CONSTANTS.md for the dimensionless
units, metric families and non-identification of physical constants.

**Verdict.** An actual Pascal count provides volume data and an
exact conservative volume recursion. Combining a declared circle
extrusion with the reconstructed historical Hilbert record provides
one common covariant metric-volume-matter action; its equations,
constraint propagation, charge law and local characteristic
existence are proved. The historical signed mixed stress fixes
the corner curvature in this model; the two diagonal sectors
fix null volume focusing. An immutable umbral Pascal volume is
provably incompatible with positive matter focusing. Backreacting
volume initialized by the actual counts solves the equations
locally. The equality of this dynamical metric to the earlier
reconstructed Oily Hessian, and a unique native selection of this
action or its coupling constants, remain OPEN. This distinction
is essential: an information-geometric inverse is not already
a gravitational field action.

## DY-01 — Authentic Pascal volume and the frozen-volume obstruction

At finite Pascal grade m with label j, the original extrusion
has multiplicity binom(m,j), while its normalized per-word
posterior cancels this factor (TC-01). Thus the measure of
identical independent sheets, or sum of identical per-sheet
actions, has exactly that positive factor, whereas the
retained posterior does not carry a third independent
coordinate. Put i=m-j and k=j, and let

    V_(i,k)=binom(i+k,i),  i,k nonnegative integers.

The two independent forward differences satisfy the exact
identity

    Delta_i Delta_k V_(i,k)=V_(i,k).                       (DY-PASCAL)

Indeed V_(i+1,k+1)=V_(i+1,k)+V_(i,k+1) by Pascal's
identity; subtract the two neighbors and restore V_(i,k).
Vandermonde gives V_(i,k)=sum_l binom(i,l)binom(k,l).
The Newton basis map binom(i,l)->u^l/l!, binom(k,l)->v^l/l!
intertwines the corresponding forward differences with
ordinary differentiation. Its exact analytic image is

    Phi_P(u,v)=sum_(l>=0) (uv)^l/(l!)²,
    (Phi_P)_uv=Phi_P.                                   (DY-UMBRAL)

The series converges with all derivatives on compact sets
by the factorial denominators. It is an umbral image of the
discrete recursion, NOT a pointwise analytic interpolation
of binomial values at integer u,v. It canonically maps this
chosen Newton basis, but that map is not a derived physical
coordinate transform. The discrete count fixes the unit
multiplicity. It does not canonically determine a circle
radius, fiber metric, or independent differentiable volume
field. TC-01's rank-two obstruction continues to apply.

We therefore test a declared volume extension, not a third
statistical degree forced by the posterior. The natural
corner volume data at a given actual grade are

    Phi_0=V_(i,k),
    p_u=Delta_i V_(i,k)=binom(i+k,i+1),
    p_v=Delta_k V_(i,k)=binom(i+k,i-1).                  (DY-DATA)

At out-of-range binomial indices take zero. We choose unit
null-coordinate steps for these first increments. For
interior grades i,k>0 both are positive. This is a
boundary/coordinate calibration; assigning these discrete
increments to continuum derivatives is a declared initial
data map. Neither binomial volume nor its umbral image
may be presumed to solve a metric equation before testing it.

## DY-02 — One action for the metric, volume and historical matter

(PROVED CONDITIONAL on the explicit warped product and matter
extension.) Let M be a smooth Lorentzian two-dimensional patch.
Declare a spacelike circular fiber of period ell>0 and
positive scalar radius Phi with

    G=g+Phi² dtheta².

Take a finite-dimensional real Hilbert space H_B spanned by
the actual folded features of a finite DU history. The
circle-invariant matter field X:M->H_B is a new dynamical
extension whose characteristic data will be fixed by that
history. No independent arbitrary stress tensor is inserted
into Einstein's equations. Define the three-dimensional
Einstein–Hilbert plus minimally coupled kinetic action

    I_3=(1/(2 kappa)) int sqrt(|G|)(R[G]-2 Lambda)
                      -(1/2) int sqrt(|G|) G^MN <X_M,X_N>.

All units dimensionless, kappa>0, Lambda real. Compactly
supported variations, or appropriate boundary terms, are
understood. This action is a modeling choice: it is not
uniquely determined by the discrete observer action.
The quadratic matter form is selected because the actual
historical tensor is a positive Hilbert Gram and supplies
a derivative metric, rather than because it is known to be
a physical minimally coupled scalar.

EX-01 gives R[G]=R[g]-2 Box Phi/Phi and
sqrt(|G|)=Phi sqrt(|g|). X_theta=0 gives
G^MN <X_M,X_N>=g^ab <X_a,X_b>=K.
Divide both parts by the SAME fiber period ell. With the
explicit divergence -int sqrt(|g|) Box Phi/kappa dropped
only for these compactly supported bulk variations,

    I=(1/(2 kappa)) int sqrt(|g|) Phi(R-2 Lambda)
                         -(1/2) int sqrt(|g|) Phi K.     (DY-ACTION)

The same volume multiplies gravity and matter. Indeed it
comes from the common measure and is not a separately
fitted stress normalization. At constant Phi representing
a number of identical sheets, this scales both actions
by that multiplicity. This is the precise relation to
the discrete Pascal volume. An independent Phi is required
for dynamics; the discrete count itself is not a metric
variation.

Variation in g^ab, Phi, X gives, with K_ab=Re<X_a|X_b>,
K=g^ab K_ab, and T_ab=Phi(K_ab-g_ab K/2),

    E_ab := g_ab Box Phi - nabla_a nabla_b Phi
                               +Lambda Phi g_ab = kappa T_ab,
    R - 2 Lambda = kappa K,
    nabla_a (Phi nabla^a X)=0.                           (DY-EQ)

For the metric variation use Ric_ab=g_ab R/2 in two
dimensions; integrating by parts creates the two Hessian
terms. For the volume variation retain the matter K term;
dropping it would incorrectly force constant curvature.
For the Hilbert matter variation perform integration by
parts componentwise in a real orthonormal basis. T here
is the variational stress, NOT the raw DU Gram itself:
it is trace reversed in two dimensions and weighted by
Phi. The trace is zero, and the trace metric equation is

    Box Phi+2 Lambda Phi=0.                             (DY-TRACE)

Full three-dimensional check: the warped Ricci identities
give G^(3)_ab=Phi^-1(g_ab Box Phi-nabla_a nabla_b Phi),
G^(3)_theta,theta=-Phi² R[g]/2, and mixed zero. The
circle-invariant scalar source is K_ab-g_ab K/2 and the
theta,theta entry is -Phi² K/2. Thus DY-EQ is exactly the
complete Einstein–scalar system of THIS warped-product
model, including the transverse Einstein equation; the
scalar wave equation agrees with the 3D divergence.
This is not a proof of emergent physical spacetime or
of a unique coupling from arithmetic.

## DY-03 — Covariant Ward identity and historical charge transport

(PROVED.) Direct commutation of covariant derivatives gives

    nabla^a E_ab = -(R-2 Lambda) partial_b Phi/2.

The Hilbert wave operator gives

    nabla^a T_ab =
       Re< X_b | nabla_a(Phi nabla^a X) >
                                    -(K/2) partial_b Phi.

Thus the divergence of the metric equation is exactly
consistent with the volume and matter equations. It is not
legitimate to impose separately divergence-free T on the
base while ignoring work exchanged with the volume. The
full three-dimensional stress is conserved on shell;
on the base the paid exchange is the displayed source.

From T trace zero and DY-TRACE,

    nabla_a nabla_b Phi=-Lambda Phi g_ab-kappa T_ab.

Hence the scalar charge (DG-03 extended to sourced case)

    M=-Lambda Phi²-(nabla Phi)²

has exact transport

    nabla_a M=2 kappa T_ab nabla^b Phi.                  (DY-WORK)

This follows by differentiating and substituting the Hessian.
M is a dimensionless integration-charge convention;
its additive constant and relation to a calibrated physical
mass are not fixed here. In vacuum it is conserved. Under
sourced evolution its flux is entirely specified by the
historical matter and the volume direction. This is the
actual local energy-exchange identity of the new action, not
the assertion that a raw folded signed correlation is an
independently conserved scalar energy.

## DY-04 — The double-null field and constraint equations (PROVED)

Choose the orientation and sign convention

    g=-2 exp(2 sigma) du dv,

so g_uv=-exp(2 sigma). This is a declared Lorentzian
characteristic chart, not the earlier Oily affine chart.
Christoffels only Gamma^u_uu=2 sigma_u,
Gamma^v_vv=2 sigma_v are nonzero. Therefore
R=4 exp(-2 sigma) sigma_uv, Box Phi=-2 exp(-2 sigma) Phi_uv,
K=-2 exp(-2 sigma) Re<X_u|X_v>.
The three evolution equations are

    Phi_uv = Lambda exp(2 sigma) Phi,
    sigma_uv = (Lambda exp(2 sigma)-kappa Re<X_u|X_v>)/2,
    X_uv = -(Phi_u X_v+Phi_v X_u)/(2 Phi).                (DY-EVOL)

The two remaining null metric equations are constraints

    C_u=Phi_uu-2 sigma_u Phi_u+kappa Phi ||X_u||²=0,
    C_v=Phi_vv-2 sigma_v Phi_v+kappa Phi ||X_v||²=0.      (DY-FOCUS)

Matter T_uu=Phi||X_u||², T_vv=Phi||X_v||² and T_uv=0.
The signed mixed Gram is NOT absent: it appears in the
volume equation (equivalently the sigma evolution).
All equations follow from the same variational action.

Constraint propagation is exact. For example differentiating
C_u in v and inserting DY-EVOL cancels the X_u norm
terms, leaving

    partial_v C_u =
     [Lambda exp(2 sigma)-2 sigma_uv-kappa Re<X_u|X_v>]
       Phi_u = 0.

Similarly partial_u C_v=0. Thus imposing the constraints
on their respective initial characteristics suffices
throughout the evolved rectangle. No separate fitted
Einstein source is required.

In this chart DY-WORK becomes

    M=-Lambda Phi²+2 exp(-2 sigma) Phi_u Phi_v,
    M_u=-2 kappa exp(-2 sigma) Phi Phi_v ||X_u||²,
    M_v=-2 kappa exp(-2 sigma) Phi Phi_u ||X_v||².        (DY-NULLWORK)

When the chosen volume gradients are positive these
are nonpositive in both forward null directions. This
is a local sign statement in the declared model; it is
not a proof of a dissipative semigroup or physical heat.

## DY-05 — Why the undeformed Pascal volume is NOT a solution

(PROVED obstruction.) Substitute the umbral image DY-UMBRAL
unchanged into DY-TRACE on an open positive quadrant
u,v>0. Then Phi_uv=Phi>0 and the first evolution equation
forces Lambda exp(2 sigma)=1. If Lambda<=0 there is no
solution; if Lambda>0, sigma is constant. With that sigma,
the u-null constraint requires

    Phi_uu=-kappa Phi ||X_u||² <=0.

But the series for Phi_P gives Phi_P,uu>0 at every positive v,
and similarly Phi_P,vv>0 at positive u. Contradiction.
This failure covers every positive Hilbert kinetic source
of DY-ACTION, including vacuum, for the particular unchanged
umbral volume. At its origin even the vanishing second
derivative cannot accommodate a nonzero null Gram entry
in the chosen gauge. Thus a positive undeformed Pascal
volume law cannot simply be transplanted as the entire
continuum solution. This is not an obstruction to every
possible interpolation or matter theory. It motivates actual
volume backreaction rather than a claim of false closure.

## DY-06 — Exact sourced local solution with native initial data

(PROVED LOCAL existence in the declared dynamical model.)
Choose any finite DU shell and cut j. Let |S>,|F> be its
actual normalized prefix and positive suffix feature records.
Their real Gram is exactly DU-TENSOR:

    a=<S|S>, b=<F|F>, d=Re<S|F>.
    a,b>=0, ab>=d².

The vectors exist in the real span of actual folded
Hilbert features, even in degenerate rank cases. They
need not be regarded as quantum physical field gradients
in advance. On the two intersecting null characteristics
declare local affine matter data

    X(u,0)=X0+u S, X(0,v)=X0+v F,
    sigma(u,0)=sigma(0,v)=0.

These are the minimal constant tangent lift of the actual
ordered cut (adding off-ray profiles would be a new datum).
Choose Phi0,p_u,p_v from DY-DATA. Solve the initial null
constraints as genuine ODEs:

    Phi(u,0) = Phi0 cos(omega_u u)
                        +p_u sin(omega_u u)/omega_u,
    omega_u²=kappa a,

and similarly Phi(0,v) with b,p_v. The limit at a zero
norm is Phi0+p_u u. No sign ambiguity: choose positive
square root or define this solution by its power series.
Both are positive in a sufficiently small neighborhood
of the common corner. This pays the characteristic
constraints from actual stress; the second derivatives
do NOT simply keep taking independent Pascal differences.

The evolution system now has a unique smooth positive-Phi
solution locally: put Y=(Phi,sigma,X) in the finite real
Hilbert span of S,F. Its equations Y_uv=F(Y,Y_u,Y_v)
have a smooth RHS where Phi>0. On a sufficiently small
rectangle use the integral map

    Y(u,v)=Y(u,0)+Y(0,v)-Y(0,0)+
                               int_0^u int_0^v F(Y,Y_u,Y_v).

In a closed C^1 ball around the sum of the boundary profiles,
choose the rectangle so Phi>=Phi0/2. The RHS and its local
Lipschitz constant in (Y,Y_u,Y_v) are bounded; the integral
map and its first derivatives have norm and difference
bounds with factors delta² and delta for side lengths <=delta.
For sufficiently small delta the map preserves the ball
and is a strict contraction. Its fixed point is C^1 with
continuous mixed derivative; differentiating the integral
equations using the smooth characteristic profiles gives
continuous higher pure and mixed derivatives (for the pure
derivatives the differentiated equation is a linear
Volterra integral equation with bounded coefficients; iteration
on smaller rectangles or the Gronwall estimate supplies the
unique derivative; repeat for higher orders). Thus the
local solution is smooth. The constraints propagate by
DY-04. It solves ALL equations of the common action, not
just the scalar or traced Einstein equation. The proof
is local in the chosen null gauge and prescribes initial
data, not global conditions or a unique metric on all
arithmetic histories.

In particular we obtain an exact source-sensitive corner jet:

    Phi_uv(0,0)=Lambda Phi0,
    Phi_uu(0,0)=-kappa Phi0 a,
    Phi_vv(0,0)=-kappa Phi0 b,
    sigma_uv(0,0)=(Lambda-kappa d)/2,
    R(0,0)=2 Lambda-2 kappa d,
    X_uv(0,0)=-(p_u F+p_v S)/(2 Phi0).                  (DY-JET)

The two diagonal historical stresses focus the volume on
opposite characteristics; the signed cross stress produces
the scalar curvature response. This directly identifies
the needed third stress component in the transverse
Einstein equation. In a corner with p_u,p_v>0 the
historical charge decreases initially by DY-NULLWORK.
A finite Taylor coefficient receipt is supplementary to
the local existence proof, not a globally convergent
numerical evolution.

For the receipt choose the actual Pascal grade (i,k)=(2,2)
so Phi0=6 and p_u=p_v=4. Choose Lambda=1 (unit
double-null Pascal trace calibration at the corner) and
kappa=1 (dimensionless relative action normalization).
Neither is an inferred physical constant. The source
actually decoded by DU/EI determines a,b,d; no component
is fitted to a target curvature. Different cut or source
history gives a different predicted curvature and focusing.

## DY-07 — Comparison to the Oily reconstructed metric and boundary

The characteristic solution metric is a NEW field on the
declared null domain. EI-LOOP recovers the OLD exact Oily
affine statistical Hessian from its source, blind to seed
when forcing is the same. No native intertwiner identifying
the null coordinate characteristic and Oily (s,u) chart
has been proved. They cannot simply be declared identical.

More concretely, for two histories with the same source
but different homogeneous seed, the reconstructed Oily
metric and absolute mass are identical, while DU's
cut tensor may differ. At an identical declared corner
identification, common Phi0,Lambda,kappa and normalization
sigma0=0, DY-JET then gives different scalar curvature
if the mixed stress differs. A single seed-blind Oily metric
at that same point cannot realize both. The receipts use
the genuine literal force with changed moving seed and
an earlier legal common mark for this discrimination.
Neither mutant is the literal source. This does not
exclude a selected identification for the actual source,
different point maps, or richer stress-sensitive geometry.

Another precise obstruction: the real historical cut
Gram gives only characteristic first derivatives. It
does not fix higher boundary profiles, the bulk gauge,
the relative scalar/curvature coefficient kappa or the
cosmological lambda. DY-06 selects affine initial matter
data and null gauge explicitly. Reweighting either term
of the action or choosing a different embedding changes
the curvature response without altering the arithmetic
input. Therefore no proof of a unique native dynamics
or absolute physical constants follows from closure.
A stronger result must derive the metric-volume extension,
the coordinate transport and these couplings from a
source-sensitive variational principle, instead of
postselecting the Oily metric or using it to fit a potential.

**Ledger:** PROVED discrete Pascal mixed difference and
umbral response; PROVED CONDITIONAL reduced/common action,
all sourced equations and Ward identity, characteristic
constraint propagation, local existence initialized by
actual historical stress, scalar curvature and null-volume
response, and charge law. PROVED obstruction for rigid
umbral volume, plus seed-blind metric mismatch under the
specified common identification. OPEN: independently
forced physical action/coupling, native Oily-to-dynamical
metric equality, global solution, literal macroscopic
stress decay, ER=EPR, pi normality. No Einstein or
semiclassical gravity claim beyond this precise
circle-invariant classical field model.
