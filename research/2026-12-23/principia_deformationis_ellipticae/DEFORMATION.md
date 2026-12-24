# PRINCIPIA DEFORMATIONIS ELLIPTICAE — native successor residual and connection rigidity

2026-12-23. Research-only additive child of
[TORI ARITHMETICI #1004](https://github.com/femboy2112/SUCC/pull/1004),
head 558ba8237eb77bd99a0107dad7683ffa51833294,
tree 8b470819aaf7b588f73c228530e7f063a0cdf619.
Explicit maintainer push authorization; no merge, release, previous
donor or canonical-ledger changes.

## 0. Steelman, source objects and selection boundary

The author's intuition: square plus mixed sheet equals cubic, so
the successor coupling is visible in a finite reduction but the
deformation residual carries the analytic geometry. Target: derive
transport from the original curve, not a fitted elliptic modulus,
and retain the complete unknown-unknown carry.

Three distinct notions of connection must not be conflated:
1. the native invariant differential and its relative transport on
   a fixed elliptic curve, with a folded successor projection;
2. the Gauss–Manin connection on the two-dimensional de Rham
   cohomology of the actual deformation family;
3. a Chern connection on a polarized elliptic line bundle giving
   the finite Weyl coupling. Its uniqueness needs a specified
   holomorphic line bundle, not merely a fixed curvature or a
   finite torsion commutator.

The first two are derived exactly from the undeleted residual.
The third has a canonical *conditional* realization once the
marked identity and clock-order polarization are specified, not
a theorem that the actual BBP source uniquely forces this
polarization. The family here is the explicit algebraic comparison
curve from TA-06, NOT the earlier independently constructed
rectangular modulus exp(log x). Keep these carriers and
connection categories distinct.

Predecessor source map:
- [TA-01–07](../principia_tori_arithmetici/TORI.md): common-source
  marked chronology, calibrated phase lift, rational-diagonal deck
  carry, global comparison curve, explicit unknown complements.
- [MOBILIUM FM-01–05](../principia_formarum_mobilium/MOBILIUM.md):
  invariant rail persists in covariant higher differentials; no
  general asymptotic source cancellation theorem.
- [EXTRUSIO](../principia_extrusionis/EXTRUSIO.md),
  [IETUS](../principia_bernoulli_jet/IETUS.md): signed native
  path and prime-resolved jet/source aperture.
- [UMBRA UM-01–02](../../2026-12-22/principia_umbrae/UMBRA.md),
  [native integer BBP engine](../../../observational_succ/integer_bbp_carrier.py):
  exact four unreduced signed poles, all marked CRT/real integer
  components, native literal carry and ordered analytic tail.
- [ELLIPTICA SPECTRALIS](../../2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md):
  original marked Gaussian CM lifts; not replaced by this family.
- [CUCC](../../../docs/CUCC.md), [METHOD](../../../docs/METHOD.md):
  common-source histories, observed vs completed reports, explicit
  unresolved domain, countermodels and claim boundaries.
- Classical inputs: Andrew Snowden, [Elliptic curves](https://public.websites.umich.edu/asnowden/teaching/2013/679/L02.html),
  analytic uniformization; Cremona, Fisher, O'Neil, Simon, Stoll,
  [Explicit n-descent on elliptic curves I: Algebra, §1.6](https://arxiv.org/pdf/math/0606580),
  theta group and Weil commutator; [Wehler, Riemann surfaces, §10](https://www.mathematik.uni-muenchen.de/~wehler/20190530_RiemannSurfacesScript.pdf)
  for line bundles and Hermitian curvature. Gauss–Manin matrix and
  period recurrence below are derived, not quoted from these sources.

Rivals: only the first derivative determines the full source;
the slope chooses a unique lift; disappearing finite residual
means zero analytic defect; the singular clock is globally the
smooth curve; cohomological transport forces a unitary line
connection without polarization; a period ODE proves selected BBP
decay. All these stronger readings have explicit receipts against
them or a typed open arrow. No claim of physical curvature,
factoring complexity, RH, pi normality or Collatz convergence.

## DE-01. Exact invariant differential from the residual [PROVED LOCAL]

Work in characteristic zero. Write the actual family

    E_x: y²+zy=z³+x,     x != 0,-1/432.

Its discriminant is -x(1+432x) and c4=1 (TA-06).
In the chart z!=0 set

    t=y/z,  rho=t/(t+1),  A=t(t+1),  eps=x/z³.

The authentic relation is A=z(1+eps)=z+x/z².
On each smooth fiber the canonical Weierstrass differential is

    omega=dz/(2y+z),

continued at exceptional points by the equation; it is regular
nonzero on the entire smooth elliptic curve, including infinity.
Its normalization is the original invariant differential of this
Weierstrass model, not a fit to observed phases. The dual invariant
vector field D is characterized by omega(D)=1, and in affine
coordinates

    D z=2y+z,    D y=3z²-y.

The derivative is tangent to the actual curve (differentiate the
polynomial); it continues at ramification of the affine z chart.
Then direct quotient differentiation gives

    D t=z-2x/z²,      D eps=-3eps(2t+1).

On the punctured chart rho nonzero and finite,

    d log rho = [(1-2eps)/(1+eps)] omega.                 (1)

In particular at x=0 on the smooth locus of the nodal curve,
omega=d log rho (TA-06). This is the precise relative connection
between the finite successor skeleton and the elliptic analytic
differential: the deformation modifies the observable velocity
rather than killing the invariant tangent rail. It is a
relation of differential forms, not by itself a connection on
a degree-x unitary line bundle.

The total-space differential, on the additional chart 2t+1 !=0,
is
    d log rho = g omega_chart
        + dx/[z³(1+eps)(2t+1)],  g=(1-2eps)/(1+eps).
Here omega_chart=dz/[z(2t+1)] and its restriction to each fiber
is omega. The dx term cannot be discarded while varying x.
Changing slope chart is a lawful transformation, not an
unrecorded perturbation of the source.

As a global meromorphic identity the multiplier in (1) is
g=(z³-2x)/(z³+x), valid by continuation. It tends to 1 at
infinity and equals -2 at z=0; the slope t is unavailable at
z=0. The divisor of rho has simple zeros at y=0,z³=-x and
simple poles at y=-z,z³=-x (three each for nonzero x).
The logarithmic differential has corresponding residues +1,-1,
not an everywhere regular replacement for omega. Its zeros
occur at z³=2x, two points for each such z on the smooth
family; exceptional coincidences occur only at excluded singular
parameters. Its divisor is determined by these poles/zeros;
normalizing its ratio to omega at infinity fixes the constant
among meromorphic 1-forms with the SAME divisor. The divisor/
normalization condition is explicit: without it, other meromorphic
forms are possible. Exponentiated integral of dlog rho on closed
loops is 1; it cannot alone produce the nontrivial Weyl
commutator. This refutes the identification of the logarithmic
derivative with the parent's degree-x curvature.

## DE-02. Two-jet residual tomography; the rail survives a fold [PROVED LOCAL]

Define J1=D log rho and J2=D J1 on the regular chart. Equation
(1) and D eps above give

    J1=(1-2eps)/(1+eps),
    J2=9eps(2t+1)/(1+eps)²
       =(1-J1)(J1+2)(2t+1).                              (2)

These are invariant derivatives in the canonical Weierstrass
time, not derivatives in an arbitrary rescaled clock. They
recover the whole point, including the deformation parameter
if previously unknown:

    eps=(1-J1)/(J1+2),
    t=1/2 * [J2/((1-J1)(J1+2))-1],
    z=t(t+1)/(1+eps), y=tz, x=eps z³.                    (3)

Assume z!=0,z³+x!=0 and smooth x!=0,-1/432; these ensure
J1!=1,-2 and denominators nonzero. Conversely reconstruction
plus chart and polynomial validation is an exact inverse on
attained jet pairs. No identifiability outside the declared
marked differential normalization. The first jet alone sees
eps and nothing else; points (x,z,y)=(27,3,6) and (216,6,18)
have eps=1, same first jet, different second jet.
When x=0 both jets collapse to (1,0) away from deleted node;
finite reduction can erase the full deformation.

The fold eps=1/2 has J1=0 yet J2=2(2t+1)!=0 on the smooth
positive-real branch. For instance x=32,z=4,y=8 gives
(J1,J2)=(0,10), and the reflected point y=-12 gives (0,-10).
Thus the source rail is present in higher derivatives exactly
as hypothesized in FM, even when the slope velocity vanishes.
No physical vacuum inference.

Under y->-y-z, t->-t-1, rho->rho^-1, omega->-omega; with
the same invariant differential normalization on the target,
J1 is unchanged and J2 reverses. This is the exact chirally
oriented higher-order observable.

For any genuine prime p and a Q_p point in the chart with
v_p(eps)>0,
    v_p(1-J1)=v_p(eps)+v_p(3),
    v_p(J1+2)=v_p(3),
    v_p(J2)=v_p(eps)+2v_p(3)+v_p(2t+1)
when J2!=0 (zero has infinite valuation). Thus the same
first-jet residual transports prime depth, including the
extra order at 3; forming (1-J1)/(J1+2) removes the artifact
only with the complete signed/valuation lift. The general
depth formula for 1-J1 subtracts v_p(1+eps); no approximation
is claimed when eps is not p-adically small. For z a p-adic
unit, v_p(x)=v_p(eps); elsewhere retain 3v_p(z).
Finite residue readouts at bad places see (1,0) only where
the chart and integrality conditions hold; at p=2 the unit
affine chart may be empty. Do not infer a genuine prime
from a finite character or divide by 2 or 3 in those residue
fields without retaining the characteristic-zero carry.

## DE-03. Actual successor lift is three-sheeted [PROVED LOCAL]

For real x>0 and actual successive t=m in N_0, do not fit
the observer's radial coordinate. Instead solve the exact
source-selected cubic

    P(z)=z³-Az²+x=0,   A=m(m+1).

Its discriminant is x(4A³-27x). On z>0 the function
A(z)=z+x/z² has minimum at z_f=(2x)^(1/3), with value
A_f=3z_f/2. For A>A_f the cubic has one negative root and
two positive: 0<z_-<2A/3<z_+<A. P'(z)=z(3z-2A) gives
unique roots in the signed brackets and exact bisection
certificates. At equality the positives coincide at 2A/3
with multiplicity two; below threshold only the negative
root is real, the other two are conjugate nonreal roots.
The negative root always exists uniquely (monotone from
- infinity to P(0)=x>0).

All three are part of the completion of the slope fiber:
y=tz. They are not three independent source samples. If
a physical/finite observer has access only to real
positive radial states, exclusions (and the fold) are
explicit, not set to zero. On the nonreal pair the exact
cubic and negative algebraic root determine the remaining
quadratic z²+(r-A)z+r(r-A); preserve it as unresolved
relative to a real aperture instead of fabricating a real path.

This gives three distinct analytic endpoint lifts of the
same rho=t/(t+1)->1 for t->+infinity:
- large positive root z_+~A, y=t z_+ -> infinity, i.e. O;
- small positive root z_-~sqrt(x/A), y->+sqrt(x);
- negative root z_neg~-sqrt(x/A), y->-sqrt(x).
Proof: divide cubic by A³ to bound the large root, for small
and negative use z²(A-z)=x, with z/A->0 (follows from
the intervals and x/A³->0), and t/sqrt(A)->1.
The last two endpoints have z=0 and rho=1 but are distinct
smooth points of E_x. Identity, phase and analytic completion
are not interchangeable. A single phase value cannot decide
which history was completed.

On the large branch the deformation is positive but controlled:
    x/A² < A-z_+ < 9x/(4A²),
    0<eps<27x/(8A³)<1/2.
The invariant differential along the actual increasing t is
    omega = dt/[z(1-2eps)]
          = (1+eps)/(1-2eps) dt/A.
Hence
    omega-dlog rho = 3eps/(1-2eps) dt/A.                 (4)

The excess density is positive, strictly decreasing with t since
A,z increase and eps decreases on this sheet. For any
successor interval [m,m+1] on it, evaluating the density at
the two endpoints bounds its entire integral. Exact bisection
gives rational enclosures for both densities (protocol in probe.py).
This is a genuine source-relative integral bound, not the
previous declared rectangular phase connection.

For M with A(M)^3>=27x/2 (uniform for t>=M) eps<1/4, and
    0< integral_M^infty (omega-dlog rho)
        <= 81x/(28M^7).
Indeed eps<27x/(8A³) and 1/(1-2eps)<2 bound density
by 81x/(4A^4)<=81x/(4t^8).
For fixed x>0 as M->infinity, z_+/A->1, eps~x/t^6, so the
density is asymptotic to 3x/t^8 and (by integration of
two-sided uniform tail comparison)
    integral_M^infty (omega-dlog rho) ~ 3x/(7 M^7).       (5)
This is true asymptotic deformation rigidity of the actual
successor comparison branch, not factoring, not BBP harmonic
decay and not estimates uniform in arbitrary varying x.
Near the fold the apparent pullback divergence is the slope's
coordinate singularity; omega itself remains regular.

The tested native BBP transfer attaches these branch fibers to
the actual zero-origin successor tick n. A second, separate
report uses t=1+X_n, with X_n=U_n/16 from the parent's
integer engine; it is not a unit successor. Both keep the
same full raw four-pole marks, integer numerator/conductor,
literal carry, CRT atoms and Z atoms plus source-tail cutoff
and parent signed/absolute remainder bounds. The native
receipt contains chronological offsets, nonreal/fold branch
controls and no pi digits. Unknown future and erased marks
cannot be reconstructed merely by knowing an analytic branch.

## DE-04. Exact native Gauss–Manin connection [PROVED / CLASSICAL FRAMEWORK]

Complete the square w=2y+z:
    w²=f(z,x)=4z³+z²+4x.
Choose de Rham basis omega=dz/w and eta=z dz/w. The latter
is of the second kind (one double pole at O with zero residue),
and forms independent de Rham classes on the smooth elliptic
family. This is the standard two-class Weierstrass basis;
equivalently an exact rational differential cancelling the
pole of eta would require a function with a sole simple pole
at O, impossible by genus-one Riemann–Roch. Neither basis form
is an arbitrary target-normality fit.

Partial differentiation in the deformation parameter at fixed z
gives -2 dz/w³ and -2z dz/w³. Reduction modulo vertical exact
forms using
    d_z(P/w)=(P' f - P f'/2) dz/w³
produces the following two certificate identities, with
d=1+432x:

    a=-72/d, b=1/(x d),
    P0=[-24x-(288x+1)z-4z²]/(2x d),
    c=12/d, e=72/d,
    P1=(2-12z-144z²)/d,

    -2   = (a+bz) f + P0' f - P0 f'/2,
    -2 z = (c+ez) f + P1' f - P1 f'/2.                 (6)

These are polynomial identities after clearing denominators,
checked coefficient-by-coefficient by the standalone sparse
polynomial probe and independently by rational evaluations.
Consequently on cohomology, and for periods along any locally
transported closed cycle gamma, we have

    d/dx (U,V)^T = G(x) (U,V)^T,
    G(x)=1/(1+432x) [[-72, 1/x],[12,72]],                (7)
    U=integral_gamma omega, V=integral_gamma eta.

The cycle must be locally Gauss–Manin transported; periods along
an arbitrarily moving open path include endpoints. The discarded
terms d_z(P/w) integrate to zero on legitimate closed cycles,
but their primitives at endpoints are RETAINED for marked open
paths. This is exactly the difference between observational
path-action completion and cohomological integration.
Trace G=0, preserving the period-pair determinant under
deformation. The connection has explicit residue matrices
    R_0=[[0,1],[0,0]],
    R_(-1/432)=[[-1/6,-1],[1/36,1/6]],
both nonzero nilpotent. The latter singular deformation is
outside the positive composite domain but cannot be silently
deleted from the complex analytic family.

Eliminating V using V=(U'+72 U/d) x d gives

    x(1+432x) U''+(1+864x) U'+60 U=0.                  (8)

This is the exact Picard–Fuchs equation of the declared family.
Its hypergeometric coordinate v=-432x yields
v(1-v)U_vv+(1-2v)U_v-5U/36=0, parameters (1/6,5/6;1).
No external fitting of coefficients, factorization or numerical
periods used.

## DE-05. Singular clock period and remaining logarithmic history [PROVED LOCAL]

The normalized analytic cycle period near x=0 is determined
by C(0)=1 and (8):
    C(x)=sum_(k>=0) c_k x^k,
    c_(k+1)=-(432k(k+1)+60)c_k/(k+1)²,
    c_k=(-1)^k (6k)!/[(3k)!(2k)!k!].                   (9)
The last identity follows by adjacent factorial quotient;
radius 1/432 by the coefficient ratio. It is not a convergent
series at positive integer x. A continuation along the positive
real deformation path needs the actual differential equation,
period marking and analytic error control.

Independent recovery of this particular period: choose a
small fixed circle 0<|z|=R<1/4 and small |x| with
|4x/z²|<1-4R. The chosen sheet w=z sqrt(1+4z+4x/z²)
is single-valued along the circle by the convergent binomial
series. Its normalized integral (2 pi i)^-1 int omega is
the constant Laurent coefficient of
(1+4z+4x/z²)^(-1/2). At x^k the coefficient is
4^(3k) choose(-1/2,k) choose(-1/2-k,2k), exactly (9).
Thus this is a geometric marked cycle near the node, not just
a formal solution of an unrelated equation. Three exact
coefficient routes agree in the receipt.

The second cohomological period is not zero. On a punctured
neighborhood reduction of order gives an independent solution
    C(x) integral dx/[x(1+432x) C(x)^2].
The integrand is 1/x plus analytic near 0, hence a logarithmic
mode C(x) log x + analytic (with branch, additive multiple of
C and orientation explicitly retained). The Wronskian is a
nonzero constant times 1/[x(1+432x)]. A finite saturated
clock period by itself does not determine the complete period
lattice; dropping the logarithmic companion removes the
elliptic completion. Analytic monodromy of the log coordinate
adds 2 pi i C after a positive circuit at 0. No claim that
this log cycle is the source BBP shadow, only an exact
companion in this declared elliptic family.

### DE-05b. One common finite period clock at every supported prime [PROVED LOCAL]

The coefficient in (9) is an integer multinomial
(-1)^k binom(6k;3k,2k,k). In particular for any integer x>=2
and each genuine p|x the formal regular period series converges
in Z_p to a unit congruent to 1 mod p. If
    C_K(x)=sum_(0<=k<K) c_k x^k,
then v_p(C(x)-C_K(x))>=K v_p(x), by integrality and
the non-Archimedean triangle inequality. The same *integer*
polynomial prefix gives every supported prime's approximation
simultaneously: C_(K+1)=C_K mod x^K. Thus the finite clock
    L_K = C_K(x) mod x^K,   0<=L_K<x^K,
is computable from x and K alone, without its factorization;
retaining the signed terms and quotient Q_K where
C_K=L_K+x^K Q_K is the complete finite arithmetic carry.
CRT identifies its inverse limit with the family of complete
local regular solutions over primes dividing x; no independently
selected prime prefixes. The formal x-adic logarithmic sheet
does NOT follow from this unit solution: keep the companion
and the chosen log branch separately. The local unit is an
evaluation of the formal normalized Gauss–Manin solution, not
a claim of a p-adic closed-cycle integral absent such a
construction. At the real place x>=2 the same Taylor series
diverges, so continuation must use (7) or (8), not sum
incompatible infinite series. This is an exact source-derived
adelic compatibility of the regular-mode coefficient journal,
not full archimedean/local period identification, factor
discovery, BBP cancellation, or reconstruction of a p-adic
logarithmic solution by its finite residue alone.

## DE-06. Actual algebraic carrier supports a calibrated phase connection
[PROVED CONDITIONAL / CLASSICAL INPUT]

Distinguish continuous deformation x from discrete clock
order N>=2. A degree cannot vary continuously in a smooth
family; keep N fixed during Gauss–Manin transport and set N=x
only at an integer composite specialization if desired.
On the actual smooth E_x(C), let O be the marked identity,
and choose the natural origin polarization L_N=O_E(N O).
This explicitly incorporates the finite clock order and
its zero. Do not assume the BBP source forces this choice.

The invariant differential from DE-01 yields the global
positive translation-invariant area form
    Omega=(i/2) omega wedge conjugate(omega) / A_x,
    A_x=integral_E (i/2) omega wedge conjugate(omega)>0.
Given the fixed holomorphic bundle L_N there exists a
Hermitian metric (unique up to positive scalar) whose Chern
curvature is
    F=-2 pi i N Omega,                                   (10)
with c1=iF/(2 pi). Proof: comparing any initial metric with
this target curvature yields a real zero-mean density; solve
the Poisson equation on the compact torus, then rescale the
metric by the exponential of that solution (sign fixed by
the Chern convention). Uniqueness follows from harmonicity
of the log ratio and compactness. Constant rescaling does
not change the Chern connection. This shows conditional
connection selection on the actual algebraic E_x, without
equating its complex modulus to the previous rectangular model.

In a local rho-coordinate away from the fold and divisor,
(1) implies the exact curvature density

    F=-2 pi i N/A_x * |(1+eps)/(1-2eps)|²
                 (i/2) dlog rho wedge dconj(log rho).   (11)

This is the native residual deformation of the area element.
At the fold the apparent coefficient divergence is canceled
by the vanishing of the observable differential: use (10)
in the regular invariant chart. Do not assert that evaluating
(11) at a deleted chart with zero denominator defines a
physical singularity.

Choose periods omega_1,omega_2 forming an oriented basis
with Im(conj(omega_1)*omega_2)>0, and normalized real
period coordinates (s,u) in which Omega=ds wedge du.
A rectangle of N-torsion edge displacements a/N,b/N
has holonomy exp(-int F)=exp(2 pi i ab/N) with that
orientation and chosen ordering. Equivalently, by the
classical theta group construction for O_E(N O) the
commutator of lifted N-torsion translations is the Weil
pairing, nondegenerate over C. The finite clock's
Weyl relation is thereby realized on the actual algebraic
comparison curve, after choosing the marked symplectic basis.
The actual integer successor t=m is NOT a fixed torsion
translation; it follows the curved DE-03 path. A comparison
between those two readouts requires the common source journal.

Obstruction to unconditional selection: on the same smooth
topological line bundle, adding a flat connection 2 pi i
(alpha ds+beta du) keeps curvature and all contractible
rectangle holonomies, changes marked cycle holonomies
unless alpha,beta integral. A line-bundle degree N+kN² has
the same calibrated N-torsion rectangle phase for each k
but different integrated curvature. Thus differential,
local residual and finite commutator alone do NOT select a
unique topological connection or polarization. The fixed
holomorphic bundle and invariant curvature condition repair
the ambiguity; their native selection by the entire BBP
source remains OPEN. Gauss–Manin (7), the invariant
differential, and (10) have different domains and cannot be
silently equated.

## DE-07. Retained carry, validity and next discriminator [PROVED LOCAL]

Record original source ID and orientation; integer or rational
t, all algebraic sheets with multiplicities and branch
availability; actual z,y if known, or root interval and exact
algebraic polynomial; residual eps, both invariant jets where
defined, excluded chart marks, all prime valuations and real
winding (as in TA). Keep the marked homology basis, period
normalization, independent logarithmic solution, endpoint
primitive terms P0/w,P1/w for open paths, and future
carry journal from the unmodified source. Record chosen
polarization N and connection data explicitly; they are not
an inference from already selected geometry. On BBP use the
authentic parent raw markers and certified uncomputed tails,
not an independently fabricated prime history. The receipt
retains the complete finite declared journal and its
complement, NOT omniscience about unknown sources.

No information is inferred outside that declared closure:
missing branches remain algebraic fibers, unavailable chart
directions remain unavailable, the analytic continuation
beyond certified radius remains an ODE problem, and new
source laws or contexts are unknown unknowns. A finite
observer may not know their enumeration or law. Comparing
histories requires the same marked source, not separately
sampled marginals.

Next discriminators: derive a *source-selected* period basis,
polarization and noncontractible holonomies using actual
extruded signed path data, test them against coherent
flat-shift and altered-degree counterfeits; obtain a quantitative
native comparison between the deformed elliptic connection
and the exact FM selected conductor residual on actual
cofinal BBP charts. Evaluate the actual integer-x period
transport with rigorous global connection error bounds,
including the logarithmic rail; the local power series
alone cannot do that. Factor finding, physical interpretation
and the asymptotic selected cancellation remain OPEN.
