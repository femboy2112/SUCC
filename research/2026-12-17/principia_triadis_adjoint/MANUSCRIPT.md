# PRINCIPIA TRIADIS ADIUNCTAE
## Three-frame Gram rigidity, authenticated theta closure, and conserved observer flux

2026-12-17. Pinned remote parent 3e93efce9b06fd03ceb5d8179cef8b2bb653b6df,
tree a7238e517d6b89d809cfbfa5298953a0339293bb; draft PR #934.
Read-only donors [AR-01–08](../principia_rigiditatis_adjunctae/MANUSCRIPT.md),
[RR-01–08](../../2026-12-16/principia_routing_rigidity/MANUSCRIPT.md),
[RH handoff](../../../docs/RH_HANDOFF.md). Conductor one, real Gaussian
completion, authentic unweighted integers from unique prime factorization.
No nontrivial zero locations used. RH_PROVED by SUCC: NO.

Steelman: reciprocal reflection, conjugate observation, and their
adjoint closure should impose a genuinely conserved three-frame
compatibility on the completed amplitude. Observer motion and
activation should be two explicit flux terms, not unexplained energy
creation. We seek exact constraints on the completed amplitude, an
independent source-discrimination theorem, and a cofinal source
resolution; no identification of unitary matrix coefficient with
a determinant is permitted. We distinguish norm, generator energy,
and signed completed Weil form.

## TF-01. The three involutions on the actual completed amplitude (PROVED LOCAL)

Write z=s-1/2, M(z)=xi(1/2+z)/xi(1/2).
AR-05 gives the classical positive even theta kernel
    Phi(x)=sum_(n>=1) Phi_n(x),
    Phi_n(x)=(4 y²-6 y) exp(|x|/2-y),
    y=pi n² exp(2|x|).
Here each Phi_n>0, every exponential moment finite. Let
dnu=Phi(x)dx/xi(1/2), H=L²(nu), Omega=1, X the self-adjoint
multiplication by x on its natural domain. Then
    M(z)=<Omega|e^(zX)|Omega>, M(0)=1.
For complex z, the multiplication operator A_z=e^(zX)
is closed on {f:e^(Re z X) f in H}, with dense domain.
All exponential vectors used here lie in all these domains.

On the parameter z take Rz=-z, Cz=conj(z),
Jz=-conj(z). On H take unitary parity Rf(x)=f(-x),
antiunitary Cf=conj(f), J=RC. Their compositions satisfy
R²=C²=J²=I, RC=CR=J. On common domains (in particular on all exponential vectors
used below),
    R A_z R=A_-z,
    C A_z C=A_conj(z)=A_z*,
    J A_z J=A_-conj(z)=(A_z*)^-1.
Consequently the three distinct involutions close; the fixed
parameter locus of J is Re z=0. Precisely there A_z is unitary.
Indeed its multiplier's modulus is exp(Re z x); the carrier
has positive density on every real interval. Meanwhile
    M(-z)=M(z), M(conj(z))=conj(M(z)),
    M(-conj(z))=conj(M(z)).
Unlike A_z and AR's all-pass ratio, M is a matrix coefficient,
not an invertible representation. For t real,
    |M(it)|<=1,
with strict inequality for t!=0 since a nonconstant phase
exp(itx) cannot be a.e. constant for the positive continuous
carrier. M(it) may vanish. These are the exact inherited
unitary constraints, not a claim of an amplitude of modulus one.

## TF-02. Four states, three frame involutions, sharp Gram lens (PROVED LOCAL)

For z=sigma+it, define the normalized exponential states
    v_z=e^(zX/2) Omega/sqrt(M(sigma)).
Since M is real even on real arguments M(sigma)>0.
These transform by R,C,J exactly as their parameters. In general
    <v_z|v_w>=M((conj(z)+w)/2) /
                   sqrt(M(Re z) M(Re w)).
In particular let m=M(sigma), a=M(it) (real), b=M(sigma-it).
The four ordered states (v_z,v_-z,v_conj(z),v_-conj(z))
have unnormalized Gram matrix m G

        [m a b 1]
        [a m 1 b]
        [b* 1 m a]
        [1 b* a m].

The first two symmetric/antisymmetric parity sectors diagonalize
the exchange matrix; the two residual Hermitian 2x2 blocks are
    [(m+a) (b+1); (b*+1) (m+a)],
    [(m-a) (b-1); (b*-1) (m-a)].
Hence the complete Gram spectrum is
    (m+a ± |b+1|)/m, (m-a ± |b-1|)/m.
In particular the completed spectral amplitude lies in the
intersection of two closed complex disks:

    |M(sigma+it)+1| <= M(sigma)+M(it),
    |M(sigma+it)-1| <= M(sigma)-M(it).             (1)

Proof uses no zeros, just the original positive theta measure
and its adjoints. For the authentic Phi and sigma*t !=0,
all inequalities are strict: the four distinct exponents
yield linearly independent analytic functions on the real
line. To see this, any linear combination zero nu-a.e.
vanishes identically by analyticity and positive support;
its first four derivatives at zero form an invertible
Vandermonde system. Thus G is positive definite. At sigma=0
or t=0 duplicated states may give equality. At fixed sigma
the Gram condition is exactly the two disks, not an assertion
that every point in the disks is attained by the true carrier.

A separate adjoint rigidity witness needs no zero information:
    <v_z|v_Jz> = 1/M(sigma),
    D_J(z)=1-|<v_z|v_Jz>|²=1-M(sigma)^-2.           (2)
Evenness gives M(sigma)=int cosh(sigma x)dnu >=
1+sigma² int x² dnu/2, strictly >1 for sigma!=0.
So the two states coincide exactly iff sigma=0.
This observer-level mismatch is phase-independent. It is
not the zero-divisor of xi.

If M(sigma+it)=0 with sigma*t!=0, (1) forces the strict
necessary condition
    |M(it)| < M(sigma)-1.                          (3)
In original xi variables,
    |xi(1/2+it)| < xi(1/2+sigma)-xi(1/2).
For |sigma|<=1/2 the right side is <=1/2-xi(1/2) by
real-axis monotonicity and the genuine pole normalization.
Thus off-axis zeros can occur only when the line-amplitude
is within a definite (quadratic as sigma->0) window.
For fixed t away from zeros this supplies a nonzero
horizontal zero-free neighborhood. It does not exclude zeros
near a small line-amplitude or at large |t|; absolute xi decays
there. No normalized Gamma-envelope bound is silently inferred.

For the triangle (z,-z,Jz) the product of the three marked
overlaps is a*b/m³ (with a,b as above); path reversal conjugates
it. For the square z,-z,Jz,Cz,z the product is
a²|b|²/m⁴, real nonnegative (when overlaps vanish the phase
is undefined). Thus the two oriented triangle phases compensate
in the completed square. This is a constraint on the overlap
holonomy, not additional positivity of the Weil form.

Crucible: take the even law with weights proportional to
delta_-1+(5/2)delta_0+delta_1. Its transform vanishes at
z=log 2+i*pi (since 2 cosh(z)=-5/2).
It obeys (1), (2), all three involutions, and unitary norm
conservation. Convolve with any centered nondegenerate Gaussian
to obtain a strictly positive smooth even density; its transform
is multiplied by a zero-free entire Gaussian factor, so the
off-axis zero persists and the strict Gram condition holds.
The assertion that frame Gram positivity alone forces RH is
REFUTED. This is a counterfeit symmetry carrier, not true xi.

## TF-03. Exact integer source rigidity of completed Gaussian closure (PROVED LOCAL)

This theorem addresses authenticity rather than zero location.
Let a_n (n in Z) be even complex coefficients, at most polynomial
growth, a_0=1. Define the even tempered integer comb
    mu_a=sum_(n in Z) a_n delta_n,
    theta_a(u)=<mu_a,exp(-pi u x²)>, u>0.
Fourier convention exp(-2pi i x y), extended by duality to
tempered distributions. Then

    theta_a(u)=u^-1/2 theta_a(1/u) for every u>0
             iff a_n=1 for every integer n.             (4)

Proof. Gaussian Fourier transformation turns the assumed identity
into <mu_a-Fourier(mu_a),exp(-pi u x²)>=0 for every u>0.
Write D=mu_a-Fourier(mu_a). It is even tempered.
Differentiate at u=1 k times for k>=0 in the Schwartz topology
to get <D,x^(2k)exp(-pi x²)>=0. These functions span the even
scaled Hermite functions algebraically, since the even Hermite
polynomials have nonzero top coefficient and triangular degree.
The Hermite expansion of every even Schwartz function converges
in the Schwartz topology (classical theorem, references below).
Hence D annihilates every even Schwartz test and, by parity,
every odd one. D=0. The Fourier transform of an integer-supported
comb is 1-periodic as a distribution: translation by 1 multiplies
the original comb by exp(±2pi i n)=1. Therefore mu_a itself
is 1-periodic. Testing with compact bumps centered at each
integer gives a_(n+1)=a_n, so all equal a_0=1. Conversely,
the unit comb obeys Fourier self-duality by Poisson summation.
This argument needs neither positivity nor Euler multiplicativity
of the alternative coefficients. Hypotheses (integer lattice,
the Gaussian at conductor one, evenness, growth, exact reciprocity,
constant mode) are all load-bearing. For example an odd coefficient
perturbation is invisible to Gaussian tests if evenness is dropped.

This is a restricted classical converse-type argument, not a
priority claim for a general converse theorem. It gives an
independent source authentication from the complete theta
reciprocity. In AR-01 notation local unitary loops admit fake
primitives; under (4) the authentic global Dirichlet weights
are unique in the stated integer class. The Euler prime bank
is recovered from these weights by unique factorization / the
AR-04 primitive inversion within its class.

**Scalar reflection to theta closure, with analytic hypotheses.**
For polynomially bounded a_n define for Re s=c sufficiently large
    Lambda_a(s)=pi^-s/2 Gamma(s/2) sum_(n>=1)a_n n^-s.
Suppose it extends meromorphically with only simple poles
at 0,1 of residues -1,+1, satisfies Lambda_a(s)=Lambda_a(1-s),
and has uniform O((1+|Im s|)^-2) decay in the closed strip
1-c<=Re s<=c for large |Im s|. Mellin inversion gives
    theta_a(u)-1=(1/2pi i) integral_(c) Lambda_a(s) u^-s/2 ds.
The contour shift to 1-c has residues u^-1/2-1. Reflection
moving the remaining integral back to c gives
u^-1/2(theta_a(1/u)-1). Hence (4) follows. In particular
a_n=1. This is a source uniqueness statement under typed
completion conditions, not a proof from bare scalar reflection
or bare unitarity. Authentic Lambda satisfies these classical
analytic hypotheses (Gamma vertical decay, zeta polynomial
growth in a fixed strip). A symmetric arbitrary spectral factor
need not have a Dirichlet series in this class, correct poles,
or vertical estimates. No conclusion about zero-line rigidity
follows simply from uniqueness of source.

**Distributional authentication probes.** For a smooth bump
chi supported in (-1/2,1/2), chi(0)=1, let chi_n(x)=chi(x-n).
Since Fourier(mu_a) is periodic,
    a_(n+1)-a_n=<D,chi_(n+1)-chi_n>.
The even part of the test suffices. Hermite expansion expresses
that pairing as the limit of finite linear combinations of
derivatives of the scalar theta defect at u=1. Thus all jet
orders form a separating family in this source class, and
integer weights are locally authenticated by bounding this
pairing by less than one. No uniform finite-jet modulus or
finite truncation error over arbitrary coefficient families
is claimed. The required distribution topology is explicit.

## TF-04. Source-sensitive one-sided mutation stress (PROVED LOCAL)

Let actual unit weights be perturbed by real even delta_n of
polynomial growth, delta_0=0. Define the modular closure defect
    E_a(u)=theta_a(u)-u^-1/2 theta_a(1/u)
          =2 sum_(n>=1) delta_n K_u(n),
    K_u(n)=exp(-pi n² u)-u^-1/2 exp(-pi n²/u).
For 0<u<1 and n>=1 this kernel is strictly positive.
Indeed put u=e^-v with v>0:
    log(first term/second term)=2 pi n² sinh(v)-v/2>0.
Thus any nonzero one-sided weight addition (or subtraction)
is detectable with exact sign for every 0<u<1. Moreover,
for a specific defect at n>=2, the adapted aperture u=n^-2
gives for delta>=0
    E_a(n^-2) >= 2 delta_n (e^-pi - n e^(-pi n^4))
               >= delta_n e^-pi.                         (5)
The last inequality follows from
exp(pi(n^4-1))>=1+pi(n^4-1)>2n. A deletion has the
opposite signed bound. This is a uniform amplitude bound
for an adaptive scale and nonnegative source difference,
not for mixed signed perturbations.

Controls:
- Insert a lossless primitive q=6 (AR-04). Forward
  Dirichlet coefficient at n counts the number of 6^j|n;
  all increments nonnegative and delta_6=1. At u=1/36,
  E>=e^-pi, despite local scattering unitarity.
- Delete prime p=5: a_n=1 if 5 does not divide n else 0.
  Delta_5=-1, all changes nonpositive; E(1/25)<=-e^-pi.
- Match pure 5- and 7-power coefficients but replace their
  denominator (1-5^-s)(1-7^-s) by 1-5^-s-7^-s.
  At n=5^j 7^k m with gcd(m,35)=1 the coefficient
  is binomial(j+k,j), hence >=1 and delta_35=1. AR-04
  shows the two-variable all-pass form is still unitary
  on the torus; E(1/1225)>=e^-pi distinguishes it globally.
These modifications are not alternative authentic completed
xi functions. They specifically test why arithmetic source
legality is load-bearing beyond a loop's local symmetry.
For mixed-sign weights, (4) is the exact separating theorem;
(5) may fail by cancellation.

## TF-05. Closed observer balance, motion versus activation (PROVED LOCAL)

Let X=X* on H, psi(t)=exp(itX)psi_0 with ||psi_0||=1
and psi_0 in D(X). Let P(t)=P(t)*=P(t)^2 be a norm-C^1
orthogonal observer projection, Q=I-P. Assume P(t) maps
D(X) into itself when using the split formula.
Define accessible weight p(t)=||P(t)psi(t)||² and retained
complement q(t)=||Q(t)psi(t)||². Then

    p+q=1,
    p'= <psi,P' psi> + i<psi,[P,X]psi>
       = 2 Re <P psi,(P'+iX) Q psi>,     q'=-p'.        (6)

The first term is changing aperture/activation, the second
is motion through the carrier. Projection differentiation
gives P P' P=Q P' Q=0. The inner products use first argument
conjugate-linear; the displayed sign is for exp(+itX).
The two terms measure redistribution of one conserved norm.
In particular |<psi,P'psi>|<=2||P'|| sqrt(pq).
If the off-block PXQ is bounded, the motion term is bounded
by 2||PXQ|| sqrt(pq); otherwise use the actual state-specific
matrix element. Neither term is an external source from
nothing. For physical energy one needs a positive generator
or declared energy observable, not merely this norm.

**Native quadratic mixed interference.** At t=0 suppose
P psi_0=psi_0. For small t:
    Q(t)psi(t)=t(i Q X psi_0-P' psi_0)+o(t),
    q(t)=t²||i Q X psi_0-P' psi_0||²+o(t²).             (7)
Thus first-order flux vanishes, and the squared residual
contains the signed mixed covariance
    -2 Re <i Q X psi_0,P' psi_0>.
Pure motion and pure activation need not add incoherently.
If P(t)=e^(itK)P e^(-itK) for self-adjoint K (assume
differentiable action on psi_0 and norm-C^1 projection),
P'psi_0=i Q K psi_0 and the residual becomes
    q(t)=t²||Q(X-K)psi_0||²+o(t²).                     (8)
The observer-relative off-diagonal generator mismatch
is the exact second-order shrinkwrap/flux coefficient.
It vanishes iff Q X psi_0=Q K psi_0. It is not an
unconditional dynamics theorem selecting K; taking K=X
makes it vanish for any chosen state. A native K must be
fixed by the actual observer/carrier constraints before using
(8), not varied to fit an outcome.

For one fixed projection P and any unitary U, let
A=PUP on ran P, L=QUP. Then
    A*A+L*L=I_(ran P).
Thus the projected amplitude is contractive; equality on
a vector means the return has no complement. The full closed
state is never lost. For P=|Omega><Omega| and U=e^(itX),
    1-|M(it)|²=||Q e^(itX)Omega||².
At the origin the coefficient in (7) is Var_nu(X),
since K=0 and the even carrier has zero mean. This is the
exact completed amplitude's retained-information channel.
A zero on the line means all norm is in the complementary
sector, not a zero total state and not creation of energy.
The complementary channel has no additional hidden phase
in the norm identity; its state must be retained for feedback.

**Discrete wavefront:** For unitary U_j and projections
P_j with Q_j=I-P_j, keep both channels:
    v_(j+1)=P_(j+1) U_j (v_j+w_j),
    w_(j+1)=Q_(j+1) U_j (v_j+w_j).
Then ||v_(j+1)||²+||w_(j+1)||²=||v_j||²+||w_j||².
The cross term 2 Re <P_(j+1)U_j v_j,P_(j+1)U_j w_j>
is canceled exactly by the complementary cross term because
U_j is unitary and v_j perpendicular w_j. If instead one
discards w_j at every step, the compressed recursion
v_(j+1)=P_(j+1)U_j v_j has a telescoping leakage sum
    ||v_m||²+sum_(j<m)||Q_(j+1)U_j v_j||²=||v_0||².
It is a different dynamics (measurement/compression). An
inverse second unitary can recover leaked amplitude if the
full complement is retained, but not if it is discarded.

Energy distinction: with stationary generator X the
expectation of X and the positive quadratic energy ||X psi||²
are preserved for psi_0 in D(X). X is not nonnegative, so
the latter is an explicitly chosen observable (not claimed
physical Hamiltonian). For projections preserving D(X),
    ||X psi||²=||X P psi||²+||X Q psi||²
                  +2 Re <X P psi,X Q psi>.
Only when P commutes with X is this partition additive.
A changing frame may reallocate norm and energy, but no
conservation law here creates energy/information from the
zero vector. "Virtual field" can be modeled as the retained
complement or nonzero dormant state; identifying it with a
physical vacuum or momentum requires independent dynamics.

## TF-06. Authentic Gaussian channel wavefront, finite tail (PROVED LOCAL)

To retain the integer source address, lift TF-01 to
    H_lift = direct_sum_(n>=1) L²(R,Phi_n dx),
    Omega_lift=(1,1,...)/sqrt(xi(1/2)),
with the same X on every channel. The norm is one and
M(z)=<Omega_lift,e^(zX)Omega_lift>. Unique factorization
authenticates each label n; it is NOT a sum of separately
completed finite Euler products. The lifted representation
has the normalized full kernel and the analytic domain of TF-01.

Let P_N keep exactly the labels whose largest prime factor
is <=N (n=1 is the always-present unit channel). Then
P_N increases strongly to I, commutes with X, R,C,J, and
its complement keeps every not-yet-activated address.
For z=it the partial unnormalized amplitude is M_N(it)=
<Omega_lift,P_N e^(itX) Omega_lift>. Define
    pi_N=||P_N Omega_lift||².
Upon a prime activation p the exact new norm and amplitude are
    Delta pi_p=sum_(lpf(n)=p) int Phi_n/xi(1/2),
    Delta M_p(it)=sum_(lpf(n)=p) int Phi_n e^(itx)/xi(1/2).
Hence |Delta M_p(it)|<=Delta pi_p and
sum_p Delta pi_p=1-pi_unit. This is a source-resolved
subextensive (indeed summable) norm budget for the authentic
Gaussian amplitude chart, not for the signed prime-delay
Weil distribution. A wavefront does not pull norm from a
zero-information vector: its new mass was in the full
retained complement. Strong convergence includes all integer
addresses, not an arbitrary chosen finite sample.

**Uniform absolute strip tail.** Set A=pi n². Since Phi_n
positive,
    int_R Phi_n(x) exp(|x|/2) dx
      = A^-1/2 int_A^infty (4y-6)y^(1/2)e^-y dy
      = 4 A e^-A.                                      (9)
The last equality is the integral of
-d/dy(4 y^(3/2)e^-y). Thus for |Re z|<=1/2 and arbitrary
Im z, the omitted amplitude after prime bank N has bound
    |M(z)-M_N(z)| <=
     4 pi (N+1)² exp(-pi (N+1)²) /
       [xi(1/2)(1-4 exp(-pi (2N+3)))].                 (10)
Indeed all n<=N are included; ratio of successive upper
terms <=4 exp(-pi(2N+3)) for n>=N+1. This also bounds
the retained norm q_N at z=0. For fixed N it is absolute,
not relative to M at large t or near zeros. Extremely
small theta omissions can matter where xi is smaller still.
No finite prime channel bank decides the zero locus.

**Retained positive generator-energy ledger.** For the
declared nonphysical energy observable X², projection P_N
commutes with X; the energy split is exactly additive,
    ||X Omega_lift||²=||X P_N Omega_lift||²+
                         ||X Q_N Omega_lift||².
Each prime adds a nonnegative energy
sum_(lpf(n)=p) int x² Phi_n(x)dx/xi(1/2).
In fact for any integer k>=1,
    |x|^(2k) <= (4k/e)^(2k) exp(|x|/2),
by maximizing |x|^(2k) exp(-|x|/2) at |x|=4k.
Multiplying (10) by (4k/e)^(2k) therefore bounds the
omitted X^(2k) moment (for k=1 the energy tail is <=16/e²
times the norm-tail bound). The full unitary phase motion
preserves each of these moments, and activation reassigns
them to the accessible bank without changing their total.
The weights come from the authentic theta amplitude; X²
is a chosen positive generator-square, not a demonstrated
physical Hamiltonian or the signed Weil stress.

The Gaussian channel activation and AR-03's prime-power
shift activation are genuinely different charts: the former
weights integer-labelled Gaussian density, while the latter
has signed Mangoldt weights at log(p^k). Both were derived
from the same authentic source, but no equality of positive
Gaussian norm and signed Weil quadratic form has been
proved. A useful next gate is a source-faithful transport
from the former's retained-channel covariance to the latter's
cofinal signed stress, with all Gamma and pole terms.

## TF-07. Verdict and next falsification

DISCLOSED/PROVED LOCAL: TF-01 three-frame representation and
contractive amplitude; TF-02 exact Gram lens, fixed-locus state
defect, off-axis necessary bound, compensated square phases;
TF-03 source uniqueness under Gaussian closure and conditional
scalar converse with stated poles/growth; TF-04 source-sensitive
one-sided mutant bounds; TF-05 conserved motion/activation mixed
covariance and exact full/compressed separation; TF-06 authentic
integer-labelled positive wavefront with uniform absolute strip
tail. The classical theta/Hermite/Mellin inputs are explicitly
identified; no general priority claim. Crucible: even positive
unitary carrier with off-axis zero, fake composite and matched
non-Euler pure coefficients, source mutation and deletion,
co-moving cancellation, retained-vs-discarded channel recovery.
REFUTED: unitary matrix coefficient => all zeros on axis;
bare norm conservation => positive signed Weil form; emergence
of nonzero norm from the zero vector under closed unitary evolution.
UNVERIFIED/OPEN: authentic cofinal sign of the full Weil form,
native self-adjoint determinant with the xi divisor, physical
spacetime/energy law and any BBP-to-Weil identification.

Next discriminating probe: transport a nontrivial joint
AR-03 prime-delay autocorrelation through the TF-06 channel
lift, keeping cross terms and Gamma/pole boundary. A candidate
must reproduce both actual mixed prime-delay signs and fake-six
defects while preserving the completed signed form. Success is
a new source-sensitive lower bound surviving prime activations,
not another generic Gram positivity or phase ratio.

## Sources

- Previous AR manuscript for the genuine theta kernel and
  completed zeta identities; NIST DLMF §25.4
  https://dlmf.nist.gov/25.4.
- Classical scaled Hermite basis of Schwartz space: *Wick and Anti-Wick Characterizations of Linear
  Operators on Spaces of Power Series Expansions*, §2,
  https://link.springer.com/article/10.1007/s00041-022-09944-4.
  Only the standard Hermite expansion theorem is used.
- Fourier Gaussian and Poisson summation (classical):
  https://www.koji-imamura.org/en/resources/notes/macwilliams-11.
- The Gaussian Mellin/contour inversion in TF-03 is proved with
  its explicit analytic hypotheses. All finite tests and
  numerical observations are recorded in probe.json and
  VALIDATION.md; numerical agreement is not a proof certificate.
