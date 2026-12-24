# PRINCIPIA RECIPROCITATIS GEOMETRICAE I–II

**2026-12-23, additive research only.** Two exact dependency cuts:
a signed native Mellin-generator identification theorem on the declared
Aphex suspension, and a protected marked cotangent action for the
unscaled Green work and normalized spectral release. Neither an absolute
physical clock nor an independently selected Einstein–Hilbert material
action follows. No normality, physical ER=EPR, or quantum gravity claim.

## 0. Source passport and hole contract

Parent INTERSTITII GAMMA (#1011), remote exact commit
`bbfd150ac182c6d4e77eb3a7a800361330d4e229`, tree
`a79fb6f51379400adf33fef3352208f11af268c9`;
[IG-01–05](../principia_interstitii_gamma/INTERSTITIUM.md) and
[NEXUS #1009](../principia_nexus_geometrici/NEXUS.md). Preserve original
zero, signed four poles, exact rational CRT/Z journal, both lag endpoints,
their integer decks, selected vacuum and future bounds. The parent
receipts are referred to by hash, not modified.

Sister [RIGORIS OBSCURI #952, DO-01](https://github.com/femboy2112/SUCC/blob/d5a482ec8b93cf94f0d2e9355a0da7776f29a079/research/2026-12-17/principia_rigoris_obscuri/MANUSCRIPT.md)
constructs the original Gamma(2) force measure and distinguishes
arithmetic redshift from physical clock. [Protected readout, SR-01–04](../../2026-12-09/principia_embedding/symplectic/PROTECTED_READOUT.md)
gives the finite-dimensional cotangent lift and its energy no-go.
[Three-sector gravity](../../2026-12-09/principia_embedding/gravity/THREE_SECTOR_GRAVITY.md)
provides the conditional continuum Ward identities, not a source-derived
metric action. [PHASIUM #978](https://github.com/femboy2112/SUCC/blob/0bee4fb3fedb575f7c22641a4748e009e5a122a4/research/2026-12-20/principia_phase_space/MANUSCRIPT.md)
is a separate nonlinear 2D dilaton model; [HM-03/08](../../2026-12-12/principia_quadraturae/HAAR_COVARIANT_MATTER.md)
is the separate declared Einstein–scalar realization. Do not identify
their states, stresses, or clocks by label alone.

**Two hole contracts.** I: on a common Hilbert space, does the full
operator family of authentic lag-clock averages identify a self-adjoint
suspension generator, including signed orientation? Weakest sufficient
form: one Borel-injective family with an explicit inversion on a dense
core, no absolute physical units. Refuter: a strobe-preserving alternative
with all identical operator probes. II: can original paired coordinates,
rowwise Gamma-gauged spectral memory, and two geometric-log readouts
participate in one symplectic action while the source configuration stays
autonomous? Weakest sufficient form: invertible marked configuration
map, one-form preservation, composition and nonzero reciprocal reactions.
Refuter: deletion of either correction preserves the one-form on a
nonzero tangent test. Both are strictly weaker than a physical common
Einstein–matter action, and are constructible without it. The physical
operational implementation, positive energy, and metric response remain
pathway/probe gaps. Tests use exact source poles, exact source charts,
algebraic mutations, and separate floating diagnostics.

## RG-01. Exact lag-Gamma(3) rate mixture (disclosed)

Write b=16, n>=0, lag k>=1, block g>=1 integers. Inherit

    f_j=(4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2))/16,
    A=sum_{j=1}^g b^(g-j)(f_(n+k+j)-f_(n+j)) < 0,
    a=8n+1, B_g(t)=sum_{j=0}^{g-1} b^(g-1-j)t^j.

Put Q(x)=sum_i w_i(1-e^(-d_i x)), with (d,w)=(3,2),(4,1),(5,1).
IG-01 gives

    -A=(1/16) integral e^(-a x)(1-e^(-8kx))Q(x)B_g(e^(-8x)) dx.

Use the two exact interval identities
1-e^(-d x)=x integral_0^d e^(-u x)du and similarly with 8k.
For each j=0,...,g-1 and lane i define c=8j+u+v,
u in [0,d_i], v in [0,8k], with constant weight w_i b^(g-1-j).
Their aggregate mass is Z0=120 k B_g(1). Normalize that marked measure
to probability nu(dc), retaining the latent rectangle labels even when
two c's agree. Its support is in [0,C], C=8(g-1)+5+8k.

Then the positive source Laplace integrand is exactly

    (Z0/16) x² e^(-a x) integral e^(-c x) nu(dc).

Integrate x>=0: -A=15 k B_g(1) E_nu[(a+c)^(-3)]. For a direct
independent literal-pole check the rectangle area integrated against
2/(a+c)^3 equals

    1/r - 1/(r+d_i) - 1/(r+8k) + 1/(r+d_i+8k),
    r=a+8j.

The normalized source density of X=a x is a mixture of Gamma(3,
rate 1+c/a) distributions with mixing law

    pi_a(dc)=(1+c/a)^(-3) nu(dc) / E_nu[(1+c/a)^(-3)].

This is an exact representation of a deterministic integral,
not an independent random physical source. No extra Gamma fit.
In particular E_pi[c] approaches the explicit mean

    mu=E_nu[c]=8 sum_j j b^(g-1-j)/B_g(1)+59/30+4k > 0.

The 59 is the literal second lane moment, 2*3²+4²+5²;
sum w_i d_i=15. The uniform rectangle mean u, with lane probability
proportional to w_i d_i, contributes 59/(2*15). The other interval
contributes 4k. Do not equate this shape-three measure with the
factorial paired grade or the earlier shape-two force measure.

## RG-02. Signed Mellin jet and explicit inversion (disclosed)

Define the authentic complex response of the rescaled time,
omega real,

    M_a(omega)=E[X^(i omega)]
      =G(omega) E_pi_a[(1+c/a)^(-i omega)],
    G(omega)=Gamma(3+i omega)/2.

The second equality follows by the positive-density integral and
change of variable by the rate. The Gamma factor is nonzero at every
real omega (the Euler product yields
|G|²=prod_{j>=3}(1+omega²/j²)^(-1)). It has even, strictly decreasing
magnitude for omega>0. The magnitude alone cannot distinguish signed
frequencies. Keep the phase and the marked correction.

For fixed k,g and a=8n+1 -> infinity,

    M_a(omega) -> G(omega),
    a(M_a(omega)-G(omega)) -> -i mu omega G(omega).

Here is a uniform error certificate. For a>=C, w(c)=(1+c/a)^(-3)
lies in [1/8,1], its spread <=3C/a; hence
|E_pi[c]-mu|<=24C²/a. Also
|a log(1+c/a)-c|<=C²/(2a), and for real t,
|exp(-i omega t)-1+i omega t|<=omega² t²/2.
Therefore

    |M_a-G| <= |G| |omega| C/a,

    |a(M_a-G)+i mu omega G|
       <= |G| C²/a [ (49/2)|omega| + omega²/2 ].

Because the product for |G| can already be bounded by the first
three factors j=3,4,5, the polynomially weighted right sides are
uniformly bounded in omega. Both convergence statements are uniform
in omega for fixed k,g. The signed frequency is recovered exactly as

    omega = (i/mu) lim_a a(M_a-G)/G.

This identifies the joint countable family, not necessarily one
fixed finite chart or a noisy fit, nor the phase of G alone.
The finite-rate correction pays the orientation debt even when the
leading complex response happens to be real. At high frequency G
can be arbitrarily small: inversion is not uniformly conditioned.
For a declared compact band |omega|<=L, min |G|>0 and the displayed
bound gives explicit finite-jet accuracy; no global finite precision
selection claimed.

Hostile alternatives: omega and omega+2 pi/log b have the same
radix-time strobe. Equal-magnitude tests at opposite signs cannot
separate them at a sign-symmetric strobe. The signed jet separates
any distinct real pair once the entire exact family is retained.
Replacing Q by 15x can match the leading power but not the authentic
59/30 coefficient: first jet falsifies that substitution at fixed
a-normalization. The positivity of mu is inherited from the actual
finite lane and lag weights, not a fitted orientation constant.

## RG-03. Unfolded Aphex generator and operator rigidity (disclosed)

Use IG-03's Hilbert K=ell²(u,d in Z) (primitive nonzero labels u,
m not dividing u, b not dividing u). Its shift (Ua)(u,d)=a(u,d+1)
and normalized preparation are inherited. IG-04:
K_susp=L²([0,1);K) and V_tF(r)=U^floor(r+t) F({r+t}).
Unfold by

    (L F)(u,y)=F({y})(u,floor(y)), y=d+r.

Partition into unit cells proves L is a unitary to the direct sum
over u of L²(R,dy), and the floor identity proves
L V_t L^(-1) f(y)=f(y+t) exactly for every real t.
Then x=b^y carries dy to dx/(x log b). This is the ordinary unitary
Mellin representation on the positive real time/scale line, not a
continuous affine automorphism of the rational solenoid.
With D=-i d/dy, V_t=exp(i t D), D/log b is the signed Mellin
frequency. It has spectrum R on this nontrivial suspension.

Construct the original-force clock *operator* on this same space,
as a bounded Bochner average,

    R_a(D)= integral V_(log_b X) d law_a(X)
          =M_a(D/log b).

The second identity follows from the spectral theorem or directly
by Fourier convolution after unfolding. It uses the exact lag
measure, not an unrelated frequency fit. It is an explicit chosen
operational use of the source's logarithmic clock variable: we do
not yet assert that nature, or a native local spacetime instrument,
implements this averaging. This is the exact remaining contact/
implementation boundary of the joint physical claim.

For ANY self-adjoint D on a common Hilbert space, suppose the
operator family R_a(D) for fixed k,g is available as full operators.
Let P=norm-lim R_a(D) and Qjet=norm-lim a(R_a(D)-P).
RG-02 and the bounded functional calculus prove

    P=G(D/log b), Qjet=-i mu (D/log b) P.

Thus P is injective with dense range (G nonzero, likewise its
conjugate), Qjet is bounded, and on ran P,

    D = (i log b/mu) Qjet P^(-1).

For an unbounded D read this as the restriction to ran P, followed
by closure. Every bounded-frequency spectral subspace lies in ran P
because 1/G is bounded on its compact range. Those subspaces form a
graph-norm core for D. Also ran P is in Dom(D) because omega G is
bounded. Therefore the displayed operator closure is exactly D.
In particular two self-adjoint generators with identical authentic
R_a operators on the same space are equal. The strobe equality
V_1=U alone allows D'=D+2 pi I; it does not identify D. The probe
family does, if its operator observations genuinely coincide.
Full operator equality is stronger than equality of one state's
scalar expectations; the latter need not identify the generator.
No unique physical implementation, finite-band stability at
arbitrary frequencies, absolute duration, or hbar follows.

**Positive-energy obstruction.** The unfolded translation generator
has two-sided unbounded spectrum. If interpreted literally as
H=-hbar D/tau for positive tau, it is not bounded below. A bounded
positive logarithm reproducing the integer strobe cannot reproduce
all R_a on this space. Taking |D| without its orientation and a
changed readout likewise cannot reproduce the signed probe family.
A positive-frequency physical representation with explicit paired
orientation, selected domain/constraints or different local stress
is a separate research target; no positive-energy claim by folding
signs. This is an exact refinement of the Hamiltonian ambiguity.

## RG-04. Source- and Gamma-marked configuration map (disclosed model)

Take a finite row cohort i, L rows, original chronological marks
n_i+s and lag k. Let q_i=(X_delta_i,H_delta_i) be the two lifted
real source coordinates; neither is reduced modulo one. For g
successors,

    f_i(q_i)=b^g q_i+(A_i,-A_i),
    A_i=A(n_i+s,k,g).

This is an invertible affine map on independent q_i, and it agrees
with the actual completed BBP lag on the source graph. Marks n_i+s
advance, not reset. Full raw source journal plus future estimates
remain attached. Infinite H is symbolic; any common finite
horizon omits a signed tail that transports exactly by b^g.
IG-02's reciprocal X/H phases survive at fractional q=h/b^g.
The source and its derivative are separate from port preparation.

For each row let v_i be a two-sided spectral memory vector, in a
realified complex Hilbert space (real and imaginary coordinates).
Write

    gamma_i(s)=(n_i+s)! (n_i+s+k)!,
    a_i=gamma_i(s) v_i,
    T_i=(gamma_i(s)/gamma_i(s+g)) U^g.

Set v_i'=T_i v_i. This is an isometric map of the row-weighted
fibers, using the actual two-endpoint marks from IG-02. It is
bounded with bounded inverse for each finite row cohort and
finite marks, not a universal unbounded Gamma operator
assertion. Each row has its own prepared normalized Green
amplitude on the source graph at s=0, with coefficient
e(h(X_delta+H_delta))/(sqrt(2) pi |h|) on integer h in the
transverse band, positive depths only; all negative ports initially
empty as preparation, not as actual fractional source measurements.
IG-03 proves the exact row transport. Average only after undoing
the Gamma gauge, with a_bar=mean_i a_i. This retains row coherence:
mean of squared row magnitudes is NOT squared mean magnitude.
Arbitrary independent v_i are allowed as configuration variables
for the canonical action; their special source-prepared graph is
invariant under the marked dynamics. That graph retains both X/H
and every prepared spectral phase, but not every fractional source
character below the preparation frontier. Raw source remains.

Define two observables, in the inherited first chart (m>1, m coprime to b):

    Z_i=X_delta_i+H_delta_i,
    W(q)=T_m(b^g Z)-T_m(Z),
    Drel(v)=||Pi_[0,g) a_bar||².

T_m is the all-mode calibrated transverse Green energy from NEXUS;
Pi projects onto depth d=0,...,g-1. Drel is nonnegative normalized
memory release, not a physical stress tensor. In the prepared graph

    Drel=b^(-2s) T_s-b^(-2(s+g)) T_(s+g),
    W=(b^(2g)-1)T_s-b^(2(s+g))Drel.

This is the exact unscaled signed work and normalized release,
with two separate observables. No weighted arbitrary identification
with physical energy yet.

Introduce two real declared geometric *log-strain coordinates*
z=(z_W,z_D); e.g. positive spatial lengths are
(exp(z_W),exp(z_D)) in a declared diagonal chart. Their update is

    z'=z+(W(q),Drel(v)).

Unit gains here are declared dimensionless conventions, not
derived Newton/matter constants. The two independent outputs
avoid silently equating signed work with positive release.
The constructed metric readout changes for nonzero W/Drel, but
does NOT assert curvature, an Einstein stress tensor, or full
spacetime covariance. This choice gives an auditable minimal
coupling on which to test the protected canonical action.

The block is invertible: undo q with affine inverse, v with inverse
shift and grade ratio, then subtract W,Drel to recover z. On any
open Green chamber the map and its inverse are smooth. Indeed
K_m(x)=B2({x})-m^(-2)B2({mx}) is piecewise affine, W is smooth
except at fold walls of Z_i-Z_j and b^g(Z_i-Z_j), i!=j; self
pairs constant. On actual distinct positive chronological pairs
Z_i-Z_j is a nonzero rational multiple of pi
(IG-01 completed BBP law), so no wall can be reached at those
exact endpoints. A finite enclosure may cross a wall; use gradient
boxes and refuse a unique derivative there. The actual archived
receipt chambers are certified by exact ranges.

Composition: W_(g+l)=W_g+W_l(f_g q) telescopes. Since U^g is a
bilateral shift, Drel_(g+l)=Drel_g+Drel_l(T_g v), by orthogonal
partition of depths [0,g+l) and correct Gamma gauge undoing.
Also A and the gamma factors telescope by IG-01/02. Thus the
two-output marked configuration maps form the exact block cocycle
on their compatible smooth chambers. Includes all signed carries;
no fractional/negative port substituted by zero for actual source.

## RG-05. Protected reciprocal canonical action (disclosed model)

At fixed clock marks and on a smooth chamber, introduce ordinary
canonical covectors p_q,p_v,p_z for all three configurations.
The real Hilbert row covectors may be identified with the dual in
raw coordinate gauges; the finite cohort weights are equivalent
norms. The generating function of type II is

    S_n(q,v,z;p_q',p_v',p_z') =
      sum_i <p_q_i', f_i(q_i)> +
      sum_i <p_v_i', T_i v_i> +
      p_z' dot [z+(W(q),Drel(v))].

The pairings are real. Differentiation in primed covectors gives
exactly RG-04; differentiation in initial configurations gives

    p_z'=p_z,
    p_q_i'=b^(-g) [p_q_i - p_zW grad_q_i W],
    p_v_i'=(T_i^*)^(-1)[p_v_i - p_zD grad_v_i Drel],
    grad_v_i Drel=(2 gamma_i(s)/L) Pi_[0,g) a_bar.

Here grad_q_i W has equal entries for X and H;
(T_i^*)^(-1)=gamma_i(s+g)/gamma_i(s) U^g in the
raw unweighted coordinate pairing. This is a canonical covector
lift, distinct from IG-02's phase-marked transpose. The two
mechanisms are compatible but not equal. The preserved canonical
one-form identity

    p_q' dq'+p_v' dv'+p_z' dz' = p_q dq+p_v dv+p_z dz

follows directly, with marks fixed during differentiations. By its
exterior derivative the map is symplectic, including cross terms,
and composes exactly as the configuration cocycle. No presumption
that geometry raises or lowers the true arithmetic values.
The canonical source *coordinate* is protected; its conjugate
covector receives real reaction. The same is true of the full
spectral coordinate. Their conjugate couplings depend on geometric
momenta. Deleting either reaction while keeping the forward shear
generically changes the one-form; exact rational calibrated
counterexamples included. For flat/null readout or vanishing
relevant p_z, a reaction can vanish, not every state has nonzero kick.

A one-step variational formulation uses
sum_n [S_n(Q_n,P_(n+1))-<P_(n+1),Q_(n+1)>] with fixed boundary
configurations Q=(q,v,z) and free interior variations. Variation
in P_(n+1) gives the protected marked configuration recurrence;
variation in Q_n gives the reciprocal covector update. The
boundary covectors account for the historical reaction. This is
a genuine *common discrete action* on the declared carrier and
geometric log readouts, not separate compatible recurrences.
The full action is constrained by given marks and g. Its conjugate
energy is not a positive physical Hamiltonian; source time is not
yet a dynamical relativistic clock. SR-04's unbounded-energy
obstruction remains and no Einstein equation follows from this
generating function. The old Ward identity becomes applicable
only when an explicit covariant matter/geometry action with
matching projected work and boundary flux is found.

## RG-06. Boundary, independent falsifiers and next cut

1. Exact finite literal pole formula vs independently integrated
   rectangle; exact first moment via binomial integration vs
   59/30 plus marked depth mean. Exact positive-power analogue of
   Mellin jet uses original pole moments, not sampled digits.
2. Same normalized Gamma leading term can coexist with different
   signed subleading response. Orientation-neutral/leading-only,
   whole strobe branch shifts and dropped rate marks are not a
   generator selector. Complete operator family gives the
   rigorous criterion; its physical observation is OPEN.
3. Canonical control has independent complex row amplitudes and
   full covectors; exact inverses, composition, independent
   central work differences and missing-reaction mutations.
   Synthetic rational port controls are not actual BBP phases.
4. The genuine parent charts supply signed rational centers,
   literal error bounds and 18 block-gradient certificates;
   unknown future is still represented by the original source
   journal and parent hashes. Separate common-horizon subcohort
   verifies actual fractional phase/deck mutation and tail
   covariance. Exact all-mode energy identities are analytic;
   finite receipts do not enumerate every harmonic.
5. Physical next cut: build a covariant positive-energy
   realization of the *same* signed Mellin observable family
   (including negative orientation and its probe domain), then
   derive the actual work/strain reaction from its own action.
   Compare distinct Hamiltonian logs at fixed radix and fixed
   physical units; if all actual source operator observations
   coincide they must agree by RG-03. On metric variation with
   fixed source coordinates, require predictions for clock,
   conjugate reaction and total Hilbert stress incl. driving
   and memory; check Ward/constraint propagation against
   QUADRATURAE and PHASIUM. Source-derived physical selection
   of log strains, positive matter and clock remains OPEN.
