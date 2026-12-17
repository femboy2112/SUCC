# PRINCIPIA FILORUM CAUSALIUM
## Carrier-neutral reciprocal rails, causal worldsheet metric, variational string and Virasoro sewing

2026-12-17. Pinned authenticated base 320a0b243f3d933601e4204925543ef9705530c7,
tree 188dc8ab7b508b3ddfd8d00bf5285ae0b16eb2f3, draft PR #934.
Read-only donors [CUCC contract](../../../docs/CUCC.md),
[Foundations](../../../docs/FOUNDATIONS.md),
[Geometry frontier](../../../docs/GEOMETRY_FRONTIER.md), especially
CT-07's adjoint swap J_V; [TF-01–07](../principia_triadis_adjoint/MANUSCRIPT.md)
and [AR-01–08](../principia_rigiditatis_adjunctae/MANUSCRIPT.md).
This is a carrier-independent research extension, NOT a replacement
of the arithmetic carrier or its positive Hilbert/Weil distinctions.
No physical string theory or RH proof is asserted.

Steelman: the primitive structure may be reciprocal causal rails
rather than a material filament. Remove the leading integer-carrier
specialization but preserve the actual SUCC/FUCC common mark,
reciprocal calibration, retained complement and CUCC joint legality.
Ask whether there is a natural Lorentzian compatibility geometry,
how its area and dynamics relate to string tension, and whether
the Virasoro constraints/algebra follow in a well-declared model.

Pass: a typed construction using the existing adjoint swap and
an independent causal-order/measure derivation; explicit metric,
curvature, finite sewing, conditional classical string action
and constraint algebra; discriminating obstructions showing
what cannot come from mere compatibility. Ultimate physical
pass would require independent choice of target, calibrated
tension, quantum gauge consistency, state spectrum and testable
carrier dynamics. Neither absence of N nor the prior PSD norm
supplies these alone.

## CRST-01. Abstract the actual native adjoint swap (PROVED LOCAL)

The CUCC contract is a realized joint image C=im(s,f); product
coordinates alone do not imply that every pair is legal. We
require a declared local compatible patch and independently
calibrated reciprocal frames. CT-07 in docs/GEOMETRY_FRONTIER.md
already uses the self-adjoint involutive swap
    J_V = [0 V*; V 0]
for a unitary clock transfer V. Drop the requirement that V act
on integer clocks: let H_S,H_F be any equal-dimensional real
Hilbert spaces (or realifications of complex ones) and V:H_S->H_F
a unitary/orthogonal correspondence calibrated on the common
mark. Use the original positive Hilbert direct-sum metric for
state norms and define a *different*, natural signed pairing
    B_V(w,w')=-Re <w,J_V w'>_(H_S+H_F).
Thus for w=(a,b), w'=(c,d),
    B_V(w,w')=-Re(<Va,d>+<Vc,b>).
Each separate rail is maximally isotropic:
    B_V((a,0),(a,0))=B_V((0,b),(0,b))=0.
The temporal matched and differential modes (a,Va)/sqrt(2)
and (a,-Va)/sqrt(2) have B_V squared norms -||a||²,+||a||²,
respectively. Indeed J_V²=I and these are its ±1 eigenspaces.
Real split signature is (d,d) if d=dim_R H_S. This is not
a (1,D-1) physical target unless precisely one pair is
selected (or another declared reduction to one time is made).
There is no contradiction with positive Hilbert norm:
B_V is an indefinite cross-pairing, NOT a Gram of physical states.

For active nonzero elementary rail tangents
    e_u=(a,0), e_v=(0,b), k=Re <Va,b>,
the restriction is
    gamma=[0 -k; -k 0], det gamma=-k².                   (1)
It is genuinely Lorentzian iff k!=0. For both rails to be
future-directed in the positive quadrant choose k>0. The
zero-information *self-pairing* of one rail is not a zero
state: a nonzero a can carry positive Hilbert norm.
If a,b have calibrated unit norm, the exact native mismatch
law is
    k=1-(1/2)||Va-b||².                                 (2)
So the future-oriented sheet is nondegenerate exactly when
the squared relative norm mismatch is <2, and degenerates
at 2. Perfect match gives k=1, the maximal paired area at
fixed unit calibration, not zero area. Independent unitary
changes U_S,U_F of endpoint frames send
V->U_F V U_S*, a->U_S a, b->U_F b; k is invariant.

**Activating the null-information geometry (PROVED LOCAL).**
Keep the original full unitary V, but make only the orthogonal
source projection P available, with matching target Q=V P V*.
The authenticated partial isometry V_P=V P gives
    J_(V_P)²=diag(P,Q).
On ran P + ran Q its eigenspaces are precisely
(a,±V a), as before; on ker P + ker Q it vanishes.
For finite dimensional fibers and rank(P)=r the real signed
form B_(V_P) has signature (r,r) and radical dimension
dim_R H_S+dim_R H_F-2r. For nested P_i<=P_j the
new paired subspace is orthogonal to the preceding one,
and the signed form extends by one hyperbolic plane per
new real matched basis direction. P=0 gives the all-radical
zero *pairing* on a potentially nonzero Hilbert carrier.
P of real rank one activates a 1+1 compatibility plane.
This is a precise model of a dormant virtual geometry:
the new paired area is realized by extending an authenticated
partial correspondence. No Hilbert norm, physical energy
or information is created from a zero vector. The
nonzero retained Hilbert state and complete V are explicit
extra data (compare TF-05/06). The model does not show
how a physical law selects P or its rank.

**Reciprocal gauge uniqueness.** On a pair of real rail lines
the re-calibration (a,b)->(lambda a,lambda^-1 b),
lambda>0, leaves the cross contraction invariant. Require
a symmetric bilinear form to be invariant under any one
such nontrivial reciprocal dilation lambda!=1. Writing its
matrix [A C; C B], invariance implies lambda² A=A,
lambda^-2 B=B, so A=B=0. Nondegeneracy forces C!=0,
and future orientation C<0. Thus (1) is the unique class
up to positive normalization. The two null directions and
the signature arise from reciprocal calibration, not from N.
For a general H_S and dual H_F, the basis-free split form
on E+E* is the same canonical cross evaluation (up to sign
and scale). This does not derive the choice to use B_V as
spacetime geometry; it proves its naturality once cross
evaluation/reciprocal invariance are posited as metric data.
Mere SUCC/FUCC reports or reflection swapping rails also
admit the positive ordinary Euclidean metric. Removing N
alone cannot force an indefinite signature.

## CRST-02. Independent causal-order + joint-area reconstruction (PROVED LOCAL)

Take a smooth realized product patch I x J of the two legal
observer histories, with coordinates u,v. No arithmetic
clock origin or number-theoretic state assumed; the order is
coordinatewise (both rail increments nonnegative) and the
boundary characteristic rays are the two elementary rails.
Supply a jointly calibrated positive C² area measure
    dmu=k(u,v) du dv, k>0.
This is density of the joint compatible patch, not a product
of unrelated marginal distributions. A local volume/area
measurement is required; order by itself has no scale.
The unique time-oriented Lorentzian metric whose future
causal cone is this quadrant and whose area measure is mu is
    ds²=-2 k(u,v) du dv.                               (3)
Proof: cone boundaries force g_uu=g_vv=0; future positivity
fixes g_uv<0. Area density sqrt(-det g)=|g_uv|, so g_uv=-k.
Conversely (3) gives precisely the ordered quadrant as its
future causal cone, and mu as area. Under independent increasing
reparameterizations u'=f(u),v'=g(v), k'=k/(f'g'), so this is
intrinsic to the pair of foliations and joint measure.

Finite grounding: the observed area of a causal diamond
[u,u+du] x [v,v+dv] is its joint measure (counting is optional,
not an ontology). Its local density is
    k(u,v)=lim mu(rectangle)/(du dv)
by continuity. Thus a measured joint area recovers the
missing conformal factor. A product patch with incompatible
missing pairs, a singular/delta joint law, or only a
diagonal realized support need not supply a two-dimensional
smooth Lorentzian manifold. The origin of a physical scale
or full product support remains a source question.

Rotate tau=(u+v)/2, sigma=(u-v)/2:
    ds²=2k(-d tau²+d sigma²).
One positive (differential) and one negative (joint) direction.
In this model CUCC is the jointly realized compatibility
and area, not a third spacetime coordinate. CRST-01 supplies
a candidate source for k if its cross contraction is the
actual calibrated area; that equality is a modeling
condition to be tested, not implied by report refinement.

## CRST-03. Native curvature and exact finite sewing (PROVED LOCAL)

Use Levi-Civita convention
R^rho_(sigma mu nu)=d_mu Gamma^rho_(nu sigma)
-d_nu Gamma^rho_(mu sigma)+quadratic terms.
For (3), only nonzero Christoffel symbols in the null chart are
    Gamma^u_uu=d_u log k, Gamma^v_vv=d_v log k.
Hence Ric_uv=-d_u d_v log k and scalar curvature
    R= (2/k) d_u d_v log k.                             (4)
As k>0 the two-dimensional metric is flat iff on the
connected rectangle k=f(u)g(v), f,g>0.
Proof: zero mixed log derivative implies additive log
factorization, converse immediate; new independent rail
coordinates integrating f and g give constant metric.
Pure single-rail recalibration curvature cancels.

For any finite sampled rectangle define
    C_cell=k(u_1,v_1)k(u_0,v_0)/
                       [k(u_1,v_0)k(u_0,v_1)].
It is invariant under k(u_i,v_j)->a_i b_j k(u_i,v_j)
for positive endpoint factors (including reciprocal
coordinate calibrations). By the fundamental theorem calculus,
    log C_cell = int_rect d_u d_v log k du dv
               = (1/2) int_rect R dmu.                 (5)
For a rectangle tiled by an arbitrary finite product grid,
the product of C_cell over all cells is the large corner
ratio exactly; internal edges telescope. Hence integrated
curvature is additive under sewing without choosing
an N clock. A nontrivial ratio is a concrete joint
curvature discriminator beyond marginal data. This is a
scalar curvature receipt, not a general nonabelian transport
holonomy or proof of physical gravity.

For unit calibrated rails (2) on an actual CRST-01/02
matched metric chart, put d=||Va-b||², k=1-d/2. Then
    R= -d_uv/k² - d_u d_v/(2 k³).                      (6)
Intrinsic curvature in this chart is therefore sourced by
mixed compatibility variation, not each marginal's change
alone. With fixed V, pure chiral a=a(u), b=b(v), complete
pointwise perfect matching V a(u)=b(v) on the product
patch forces both constant and k=1; a maximally locked
patch is flat, not evidence of all possible dynamics.
Curvature of the calibrated metric must be distinguished
from a Weyl-gauge auxiliary metric; a Weyl rescaling can
change its curvature unless area calibration fixes a
representative.

## CRST-04. Integrable pure rail embedding and finite characteristic law (PROVED LOCAL)

Fix the ambient split vector space of CRST-01 with V
constant in a transported common frame. Require a smooth
joint realization X(u,v) whose tangent maps are pure rails:
    X_u=(a(u,v),0), X_v=(0,b(u,v)).
Mixed derivative compatibility X_uv=X_vu implies
    (a_v,0)=(0,b_u), hence a_v=0 and b_u=0.
Thus locally X=(A(u),B(v)) up to constant, with
    X_uv=0, X_u²_B=X_v²_B=0, X_u.B X_v=-k.              (7)
Conversely any such additive chiral realization with k>0
is a nondegenerate null-coordinate sheet, satisfies (3),
and has the standard free wave equation
X_tautau-X_sigmasigma=4 X_uv=0. This is a derivation
from fixed complementary tangent subspaces and integrability,
not from report pairing alone. In variable rail frames
the covariant derivative/sewing law would need its
connection and curvature terms.

Finite characteristic form on any ordered rectangular
sampling grid:
    D_ij=X_(i+1,j+1)-X_(i+1,j)-X_(i,j+1)+X_ij=0.       (8)
This asserts the opposite pure rail increments match;
it is stronger than mere closure of a quadrilateral.
It equals the integral of X_uv over the cell for a
smooth realization. Given incoming data X_i0,X_0j with
shared corner, the unique solution is
    X_ij=X_i0+X_0j-X_00.
Proof by induction or double telescoping. If incoming
edge increments are null, every transported edge remains
null; check pairwise cross inner products for nondegeneracy.
Adding a cell extends the same realized joint support
with no choice of a global integer carrier. The exact
characteristic condition sews across arbitrary compatible
refinements, and curved conformal factor k need not be
constant.

Crucible: consider four corners in Minkowski R^(1,2),
X00=(0,0,0), X10=(1,1,0), X01=(1,0,1), X11=(2,0,0).
All four oriented forward edges are future null, the
two paths have equal endpoint, but
D=(0,-1,-1) !=0. It is not a pure free-rail parallelogram.
Thus causal closure plus nullness alone does NOT imply
free string evolution; the no-exchange/pure-rail condition
or a dynamics principle is necessary.

A finite action sanity check: bilinear patch interpolation
on a unit null-coordinate cell has integral
    int X_u.X_v du dv =
    [(X11-X00)²-(X10-X01)²]/4.
This follows by integrating the average horizontal and
vertical increments. Summing this conformal-gauge
cell action gives the centered mixed stencil
    X_NE-X_SE-X_NW+X_SW=0
at interior vertices. It has checkerboard/doubling
solutions X_ij=(-1)^i f_j not necessarily satisfying (8).
Do not equate a naive discrete stationary action with
exact characteristic sewing. (8) is the exact wave
characteristic rule, not a claim that all lattice extrema
satisfy it.

**Curved carrier-neutral native example.** On H_S=H_F=R²,
V=I, take unit frames a(u)=(cos u,sin u), b(v)=(cos v,sin v).
On |u-v|<pi/2 the cross-paired sheet is nondegenerate:
    k=cos(u-v), R=2/cos³(u-v).
The curvature by (4) is exactly 2/cos³(u-v), since
d_u d_v log cos(u-v)=sec²(u-v).
Integrating the two rails separately supplies the pure
split-space embedding X of (7); fixed null directions of
its tangent chart coexist with nonzero induced curvature.
This example uses smooth phase rotations, not N, and is
not a one-time target (the ambient split signature is
(2,2)). It also shows why flat embedding space does not
imply flat induced worldsheet.

## CRST-05. One-time null lift and finite embedding obstruction (PROVED LOCAL)

A split double H_S+H_F of rank d has d negative directions,
not generically a physical one-time target. To construct a
one-time target, supply a single null time pair L+L*
and a positive transverse real Euclidean W=R^r. The target
metric in light-cone coordinates is
    eta=-2 dX^+ dX^- + ||dY||².
It has dimension r+2 and exactly one timelike direction.
The null pair and transverse orthogonality are additional
target calibration; neither r nor a physical embedding is
selected by the original paired norm alone.

Given arbitrary transverse slope velocities a(u), b(v)
and positive light-cone components lambda(u), mu(v),
lift them to genuine future null target tangents
    E(u)=(lambda,||a||²/(2lambda),a),
    F(v)=(mu,||b||²/(2mu),b).
They are null by direct substitution. Their cross coupling
is exactly
    k=-eta(E,F)
     = (lambda mu/2)|| a/lambda-b/mu ||².               (9)
A nondegenerate worldsheet needs **distinct** future null
directions; if the normalized slopes coincide its area
vanishes. (9) is a different realization of joint geometry
from (2): native swap matching maximum and target null-ray
coincidence cannot be silently identified. Physical slope
calibration is a genuine missing arrow, not fixed by
identical notation. Formula is for the light-cone chart
with positive plus-components; the opposite exactly
minus-null ray lies outside this chart.

If E,F are continuous and chiral, integrate independently:
    X(u,v)=X_0+int E(u)du+int F(v)dv.
This solves (7) in the one-time target and induces (3)
with k>0 on the nonparallel patch. It produces a finite-
dimensional classical free string solution with the two
null constraints enforced by the rail lift, without N.
The full Virasoro gauge variations are treated separately.

**Finite target-dimension test.** For finite calibrated
samples define D_ij=2 k_ij/(lambda_i mu_j).
By (9), D_ij is a cross squared Euclidean distance
between transverse slopes x_i and y_j. Double-center
against the nominated anchors i0,j0:
    D_ij-D_i,j0-D_i0,j+D_i0,j0
      = -2 <x_i-x_i0,y_j-y_j0>.
Its rank is <=r. More precisely finite realizability in r
transverse dimensions is equivalent to existence of a
positive semidefinite Gram matrix G of m+n slope vectors
with rank <=r and
    G_ii+G_(m+j,m+j)-2G_(i,m+j)=D_ij.
Necessity direct; sufficiency factor G into Euclidean
vectors, then lift the slopes. Within-rail correlations
are auxiliary unknowns; rank bound alone need not suffice.
This is a concrete source/geometry discrimination problem,
not an arbitrary visual fit.

Any chiral additive flat-target embedding, even without
the light-cone chart, has cross matrix
    k_ij=-eta(E_i,F_j)
of rank <= target dimension. Hence not every lawful
two-rail metric can be a free string in a finite flat
target: k(u,v)=exp(u v) is smooth positive on a rectangle;
sample u_i=i h,v_j=j h (or distinct finite grids).
Its matrix has entries (exp(u_i h))^j and Vandermonde
rank as large as the square grid. Such grids of arbitrarily
large size fit in a fixed open rectangle by choosing h
small. This precludes a fixed finite target dimension
for the full metric. Removing N and supplying a causal
volume are insufficient to guarantee a physical string
embedding.

## CRST-06. Compatibility cost, unique area action, and tension (PROVED CONDITIONAL)

For unit calibrated swap rails on a fixed reference
coordinate measure du dv, equation (2) gives
    (T/2) int ||Va-b||² du dv
       = T int du dv - T int k du dv.                  (10)
Thus minimizing their mismatch is equivalent to minimizing
the negative Lorentzian area functional on that *fixed
calibration, constrained family*. It is equivalently
maximizing proper area k, not minimizing positive area.
This is a precise bridge from earlier relative-generator
shrinkwrapping to the sign convention of Lorentzian
string action. T is a declared positive calibration.
The reference term is constant only within the fixed
measure/unit calibration; this does not authorize
unrestricted variations or a target dynamics.

An independent variational uniqueness theorem: let X be
a smooth timelike immersion in a fixed flat Lorentzian
target (or specified curved target). Set
gamma_ab=eta(X_a,X_b). Assume a local first-derivative
action with no additional tensor fields, no curvature
terms, no explicit X/worldsheet coordinate dependence
(in flat target), and a Lagrangian density depending
only on gamma and invariant under orientation-preserving
reparameterization. In coordinates its density satisfies
    L(A^T gamma A)=det(A) L(gamma), det(A)>0.
The positive-determinant GL(2) group acts transitively
on Lorentzian symmetric 2x2 forms (a choice of orientation
can be adjusted by a Lorentzian reflection). Evaluating
at diag(-1,1) proves
    L(gamma)=-T sqrt(-det gamma).
Indeed det(A^T gamma A)=det(A)^2 det(gamma).
This is the Nambu–Goto form, unique up to the constant T
within these explicit first-order metric-only hypotheses.
Additional fields, dilaton/B-field, higher derivative,
topological boundary or curvature terms are excluded by
assumption, not refuted. On a null rail chart gamma (3),
it is exactly -T int k du dv. Equation (10) identifies
one origin of that area term from the native mismatch on
its restricted family.

**Tension not fixed by compatibility.** All T>0 have the
same classical stationary surfaces and constraints, while
the energy/momentum scale differs. In target temporal
gauge, a static straight string X=(tau,sigma,0) with physical
length L has S_NG=-T L Delta tau and canonical energy T L.
Thus the tension is energy per unit length T (c=1);
positive energy fixes sign, not magnitude. With hbar=c=1
alpha'=1/(2 pi T) is the standard convention. A measured
cost per invariant worldsheet area supplies T; absent
independent units/action calibration it cannot be deduced.
Multiplying S by any positive constant is a countermodel
to deriving its numerical value from rail compatibility.
Lorentzian stationary action need not be a global minimum.

Caution on strict pure-rail ansatz: with X=(A(u),B(v)) in
the constant split ambient, int k du dv equals the
bilinear contraction of the endpoint increments of A,B.
For fixed incoming chiral boundaries the area is already
fixed. Variation restricted to these embeddings cannot
select a nontrivial new equation of motion. Full string
variations must allow independent nearby timelike
embeddings and the metric/constraint variations below.

## CRST-07. Polyakov compatibility and classical Virasoro constraints (PROVED CONDITIONAL)

Given the metric-only action hypothesis of CRST-06,
introduce an independent time-oriented Lorentzian
worldsheet metric h of the same causal orientation and
the first-order equivalent Polyakov action
    S_P=-T/2 int sqrt(-h) h^ab gamma_ab d²sigma.         (11)
Vary h^ab independently (holding X fixed). The stress
constraint is
    mathcal T_ab=T[gamma_ab - (1/2) h_ab h^cd gamma_cd]=0.
For nondegenerate induced gamma with same conformal
orientation, this forces gamma=Omega² h, Omega²>0.
Conversely any such h solves the auxiliary metric
equation; inserting into (11) yields the area action of
CRST-06. In two dimensions the trace of mathcal T is
identically zero, yielding Weyl invariance of (11).

In conformal null chart h_uu=h_vv=0, h_uv<0,
    mathcal T_uu=T X_u²=0, mathcal T_vv=T X_v²=0,
    mathcal T_uv=0 identically.                       (12)
These are exactly the two null-rail conditions, i.e. the
classical Virasoro stress constraints. One can arrive at
them geometrically from the pure split rail model or
the standard one-time null lift, and dynamically from
an independent metric variation. Without the target/action
and null compatibility hypotheses nothing forces (12).
Vary X with metric fixed. In a flat target and conformal
gauge h=diag(-1,1) in (tau,sigma),
    X_tautau-X_sigmasigma=0, X=A(u)+B(v).
A curved target gives the wave-map equation with
connection, not the same flat additive solution.

**Sewing law.** On a conformal null rectangle
S_P=T int X_u.X_v du dv. Variation produces the mixed wave
equation and fluxes ±T X_v on u-boundaries and ±T X_u
on v-boundaries with outward orientation. If adjacent
patches have the same boundary trace and matched oriented
flux, their variational boundary contributions cancel
exactly. For a smooth trace on a characteristic edge
the tangential derivatives agree; a jump in the transverse
derivative can propagate along that characteristic.
For a noncharacteristic seam one must match both trace
and normal conjugate momentum flux explicitly. Free open
boundaries require vanishing normal flux or fixed trace,
and closed boundaries periodic sewing; these choices
are further boundary conditions. No claim that a typed
finite report alone supplies topology or string interactions.

**Integer labels re-emerge from sewing rather than being a carrier axiom.**
For a closed noncompact-target string on the universal cover,
X=A(u)+B(v), u=tau+sigma, v=tau-sigma; periodic spatial
sewing requires
    A(u+2pi)-A(u) = B(v)-B(v-2pi)
for all u,v. Both sides must be the same constant target
vector. Consequently A' and B' are 2pi-periodic and have
equal period integrals. Their Fourier modes are indexed
by integers because the physical boundary is a circle;
positive mode labels and Chebyshev phase recursion
cos(k theta)=T_k(cos theta) recover familiar arithmetic-
looking structure. This requires the chosen closed
topology and periodic sewing, not the arithmetic
carrier N as a dynamical primitive. Winding in a compact
target would modify the zero-mode sewing by the target
lattice. No derivation of all number theory from this
circle is asserted.

For closed cylinder sigma in R/(2pi Z), canonical momentum
P=T X_tau, canonical bracket {X^mu(sigma),P_nu(sigma')}
=delta^mu_nu delta(sigma-sigma'). Constraints equivalent to
    P.X'=0, P²+T² X'²=0.
Define J_±=P±T X' (raising/lowering target indices by eta).
Derive directly
    {J_±^mu(sigma),J_±^nu(sigma')}=
                  ±2T eta^mu nu d_sigma delta(sigma-sigma'),
    {J_+,J_-}=0.
With L_±[f]=int f J_±²/(4T), functional derivative and
periodic integration by parts give
    {L_±[f],L_±[g]}= ±L_±[f g'-f' g],
    {L_+[f],L_-[g]}=0.                                 (13)
Indeed the self-sector bracket is
±(1/2T) int f J.(g'J+g J')
=±(1/4T) int (fg'-f'g) J².
Thus two commuting classical Witt algebras (classical
Virasoro with zero central term) generate independent
rail reparameterizations. The sign labels orientation of
the two null frames. The constraint surface is first class
and closed: its Poisson brackets vanish on the constrained
surface. On a closed noncompact string, the integrated
constraint int P.X'=0 matches the two chiral translation
generators (classical level matching). Quantum winding and
target compactification require additional conditions.
This derivation uses the standard canonical symplectic
structure following from (11), not a derivation of physical
canonical quantization from the abstract CUCC quotient.

**Explicit one-time solution and operational tension calibration.**
The chiral-null construction recovers the familiar rotating
open classical string without any integer source. In
Minkowski R^(1,2) with metric diag(-1,1,1), choose scale L>0
and the two future null rail tangents
    E(u)=(L/2)(1,cos u,sin u),
    F(v)=(L/2)(1,-cos v,-sin v).
They give k=(L²/4)(1+cos(u-v)). Integrate with
u=tau+sigma, v=tau-sigma to obtain
    X^0=L tau,
    X^1=L sin(sigma) cos(tau),
    X^2=L sin(sigma) sin(tau),   -pi/2<=sigma<=pi/2.
The overall additive target constant is irrelevant.
Then X_tautau-X_sigmasigma=0 and explicitly
    X_tau²=-L² cos²(sigma),
    X_sigma²=+L² cos²(sigma),
    X_tau.X_sigma=0.
The induced metric is L² cos²(sigma)(-d tau²+d sigma²)
and its interior curvature is 2/(L² cos^4(sigma)) by
(4). Endpoint degeneracy is excluded from the smooth
metric patch; since X_sigma=0 at sigma=±pi/2, the
open-string Neumann variational condition holds there.
Target endpoint speed is luminal; the interior
Levi-Civita geometry is well-defined. This is a conditional standard
classical solution, not a proposed new physical object.

Compute the conserved target energy and angular momentum
from the canonical Polyakov momentum P=T X_tau:
    E = int P^0 d sigma = pi T L,
    J_12 = int (X^1 P^2-X^2 P^1) d sigma
         = T L² int sin²(sigma)d sigma = pi T L²/2.
Total spatial momentum vanishes by odd sin(sigma).
Hence the classical open-string Regge law
    J_12= E²/(2 pi T),   T=E²/(2 pi J_12).             (14)
This calibrates tension from independently measured energy
and angular momentum *if* the selected system obeys this
classical solution and physical units are fixed. It
does not determine T from the causal pairing or from N.
It demonstrates that the rail construction can reproduce
an honest one-time classical string example, while the
free parameters remain physical inputs. No angular
momentum measurements of a real string are asserted.

## CRST-08. Quantum obstruction, not a miracle derivation (CLASSICAL / CONDITIONAL)

The classical equation (13) has no central term. To quantize
the standard flat free bosonic string one additionally uses
oscillator commutators [alpha_m^mu,alpha_n^nu]
=m eta^mu nu delta_(m+n,0) in each chiral sector and
normal-ordered L_m=(1/2) sum_k :alpha_(m-k).alpha_k:.
The standard quantum algebra is
    [L_m,L_n]=(m-n)L_(m+n)+ D(m³-m)/12 delta_(m+n,0),
for D free target scalars. The central coefficient for
m>0 on the zero-momentum oscillator vacuum follows from
the double contractions in the two creation/annihilation
strings: (D/2) sum_(k=1)^(m-1) k(m-k) = D(m³-m)/12.
The two sectors are independent, with orientation absorbed
in their respective mode labels. The coefficient is
checked exactly in probe.py. It makes clear why a classical
first-class constraint cannot simply be promoted to a
quantum zero-stress operator with no anomaly.

In ordinary covariantly gauge-fixed flat bosonic string
the diffeomorphism/Weyl ghost system contributes c=-26.
Requiring vanishing total Weyl anomaly gives D=26 for
that specific free matter + ghost theory (classical
references below). This is NOT a prediction of the
SUCC contract, of reciprocal pairing, or of removing N;
different matter, supersymmetry, backgrounds and
quantization change the conditions. The standard closed
bosonic mass spectrum and intercept require normal-ordering,
physical-state conditions, gauge/BRST/no-ghost control and
target units; not derived natively here. A naive finite
oscillator cutoff also need not preserve the full Witt
bracket; the exact probe includes a truncation countercase.
Conformal anomaly cancellation is therefore a
verdict-changing next test for any proposed causal-rail
quantization, not evidence that a physical string theory
has already emerged.

## CRST-09. Claim boundaries and next discriminating probes

PROVED LOCAL: CRST-01 signed native swap, reciprocal gauge
rigidity, partial-pair activation from an all-radical pairing; CRST-02 causal order + calibrated joint area
uniquely fixes 1+1 metric; CRST-03 exact curvature sewing
and mixed overlap curvature; CRST-04 pure fixed-rail
integrability implies chiral wave equation and exact
characteristic finite sewing, closure/doubling controls;
CRST-05 one-time null lift plus cross-distance Gram and
finite-dimensional rank obstruction; CRST-06 mismatch area
in fixed calibration, metric-density uniqueness, tension
scale no-go (PROVED CONDITIONAL on variational hypotheses);
CRST-07 Polyakov metric equation, null constraints, classical
Witt algebra and seam flux (PROVED CONDITIONAL reconstruction
of classical string geometry); CRST-08 quantum central
obstruction (CLASSICAL under conventional quantization).
Tests in probe.py/receipt deliberately include finite
counterexamples. No N-based source needed for these models.

REFUTED: positive Hilbert Gram alone => Lorentzian;
arbitrary realized report support => worldsheet;
mere null curve endpoint compatibility => free rail dynamics;
every positive paired metric => finite-dimensional
flat-target free string; compatibility fixes numerical T;
finite truncation or classical gauge symmetry alone => full
quantum Virasoro consistency.

OPEN: independent physical calibration of the signed
cross pairing and area; which rank-one time pair is selected
from a full split space; target null embedding with observed
source geometry; dynamical choice of V and rail velocities
instead of fitting; native tension units/scale; quantum
representation, central anomaly and physical spectrum;
relationship to RH/BBP/Collatz is not asserted. The
carrier-neutral theory may contain other specializations
besides N; restricting to arithmetic is a separate model
choice, not a contradiction or a redefinition of the
existing canonical results.

Next concrete attack: take a genuinely independent
two-observer carrier sample with retained joint area,
measure the curvature cross ratios rather than fit k, and
run CRST-05's finite distance/rank test against a fixed
target dimension. Compare the inferred chiral embedding
with independently measured rail increments and seam
momenta. If it survives, derive the observer action cost
scale T and exact relative-generator transport before
passing to a quantum gauge algebra. No physical assertion
without these independent contacts.

## Classical sources and provenance

- D. Tong, *String Theory*, University of Cambridge,
  chapters 1–2 (classical string, actions, constraints),
  4 (CFT / Virasoro), 5 (ghosts, conformal anomaly):
  https://www.damtp.cam.ac.uk/user/dt281/string.html
  and https://davidtong.org/pdfs/teaching/string-theory/string5.pdf
- Prior SUCC documents linked in the preamble establish
  the original marked compatibility and unitary swap;
  the signed form, order/area reconstruction, finite
  compatibility tests, and explicitly conditional string
  reconstruction are the new model derivations.
- All displayed identities have explicit local proof.
  Finite tests are receipts, not physical experiments.
