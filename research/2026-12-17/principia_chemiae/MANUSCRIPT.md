# PRINCIPIA CHEMIAE
## Native completed-zeta fold, odd-denominator spin winding, and binding rigidity

2026-12-17. Additive child of MA #958 at
610216afb4136d1d37b2c1ced1a9220084527fc7.
Sources: GCF-01 (principia_campi_gaussiani), GY-03
(2026-11-03/inertial_gyro), DU (principia_dualitatis_causalis),
DY, MA-01–06. No zero-position inputs, fitted digits, or
replacement of the source by a guessed gamma density.

**Verdict.** The native theta comb and completed Mellin
sewing yield a positive, even, normalized log-scale
ground amplitude with an explicitly factored, compact-
resolvent Hamiltonian, given the declared flat log-scale
kinetic gauge. The literal BBP rotor has an odd-denominator
obstruction to order four, although its authenticated
carry sign is nontrivial. A single fold/seam is gauge
removable; an explicitly closed twist produces a positive
spectral cost with sharp asymptotic phase stiffness. An
opposite or paired spinor closes the central sign, not
necessarily the energetic cost. The constructed operator
does not have a Coulomb ionization continuum. Its kernel
does not select a unique kinetic coefficient, mass or
energy scale. Hydrogen, deuterium and helium are separate
physical comparators, not predicted identities of these
arithmetic states. This is a source-derived profile and
rigidity/no-go result in explicit models, not an atomic
theory or a proof of RH.

## CHM-01 — The authentic completed theta fold (PROVED)

Use the GCF-01 integer-square heat trace

    Theta(t)=sum_(n in Z) exp(-pi n² t),
    Theta(t)=t^(-1/2) Theta(1/t).

The completed zeta xi is defined in NIST DLMF 25.4,
https://dlmf.nist.gov/25.4 (classical reflection); GCF-01
derives the reciprocal Mellin split with its pole term.
For u>=0 set B(u)=exp(u/2)[Theta(exp(2u))-1] and
z=s-1/2. The split gives exactly

    xi(1/2+z)=1/2+(z²-1/4) int_0^infty B(u) cosh(zu) du.

Here the 1/2 is essential; dropping the pole term spoils
the completed kernel. The function exp(u/2)Theta(exp(2u))
is even by theta reciprocity. Hence B'(0)=-1/2.
Twice integrating by parts (superexponential decay at
infinity, zero sinh at zero) yields

    w(u)= (B''(u)-B(u)/4)/2,  u>=0,
    w(-u)=w(u),
    xi(1/2+z)=int_R w(u) exp(zu) du.                  (CHM-THETA)

The smooth evenness follows directly from applying
(d²/du²-1/4) to exp(u/2)Theta(exp(2u)); that operator
annihilates the subtracted exp(u/2). Direct differentiation
gives the exact positive sum for u>=0:

    a_n=pi n² exp(2u),
    w(u)=exp(u/2) sum_(n>=1) (4a_n²-6a_n) exp(-a_n).

Since a_n>=pi>3/2, all terms positive. The series and
termwise derivatives converge on compact u intervals;
at infinity every fixed-order derivative decays faster
than any exponential, by the Gaussian tail in n and
the exp(2u) in a_n. Equality for all complex z follows
by absolute locally uniform convergence. This derives the
classical theta density on the actual comb, not a new
zeta functional equation. No claim of signed Weil positivity.

M=xi(1/2)=int_R w>0. Then psi=sqrt(w/M) is positive,
even, norm one. The normalized half-line fold is
psi_f=sqrt(2) psi on u>=0. For real z the distinct tilted
log potential log(xi(1/2+z)/M) has derivative the tilted
mean of u and second derivative its variance, strictly
positive. Thus the real-z restoring force has opposite
signs on opposite sides, same inward orientation after
folding. The tilt coordinate z is NOT the log-scale u
nor a physical position or time; the variance potential
and the ground-amplitude Hamiltonian below are distinct
constructions. The BBP mark on GCF's same heat carrier
is signed and not self-dual; we do not substitute it for
the theta density or infer that the two readouts coincide.

## CHM-02 — Exact factored ground state in the flat log metric (PROVED)

Declare the kinetic gauge L²(R,du), with unit coefficient.
Define b=psi'/psi, Q=d/du-b, and the closed positive
quadratic form given by closure of int|Qf|², f in C_c^infty.
The corresponding self-adjoint Friedrichs operator is

    H_xi=Q* Q=-d²/du²+psi''/psi.

The choice of flat log kinetic metric (and unit coefficient)
is a modeling choice not fixed by the Mellin identity.
The Hamiltonian is selected uniquely only within real
scalar flat second-order Schrödinger operators with
this smooth positive zero-ground state: V=psi''/psi.
An arbitrary common energy offset is still free.

Since psi and its first derivative are square-integrable,
cutting off psi at increasing radius shows Q psi=0 in
the closed form (Q(eta psi)=eta' psi). Any zero mode
has Qf=0 weakly, hence f=c psi on the connected line.
Thus there is a unique normalized scalar ground ray at
energy zero. Evenness gives b(0)=0 and folding onto the
even sector uses Neumann at zero. Odd sector is Dirichlet.

For u->+infty put a=pi exp(2u). Separating n=1,

    w(u)=4 pi² exp(9u/2-a)
                 [1-3/(2a)+O(poly(a) exp(-3a))].

For derivatives of this bracket up to order two, the
n>=2 relative remainder and its derivatives are bounded
by fixed polynomials in a times exp(-3a). Indeed each
d/du contributes polynomial in a n²; after extracting
exp(-3a), sum over n>=2 against exp(-(n²-4)a), uniformly
bounded for a>=pi, including the n=2 term. The leading
rational correction has derivatives O(a^-1). Thus

    b=9/4-a+O(a^-1), b'=-2a+O(a^-1),
    V=b²+b'=a²+O(a).

By reflection V->+infty on both ends, and V is smooth
bounded below. This gives compact resolvent: the form
norm plus a sufficiently large constant bounds H¹ on
each compact interval, and since V tends to infinity,
uniformly small L² tails outside large intervals.
Rellich plus this tail bound yields compact form embedding.
Consequently the scalar zero eigenvalue is isolated,
all higher spectrum is discrete, and the first positive
gap is strictly positive. Half-line even/odd sectors also
have compact resolvent. This is an actual stable
dimensionless bound profile (confinement in the declared
model), not a numerical guess. On odd half-line zero
is absent because psi(0)>0.

It differs decisively from a hydrogenic ionization
Hamiltonian, not just numerically. A shift or scaling
of H_xi still has purely discrete spectrum. In a radial
Coulomb H_C=-d²/dr²-2/(a0 r) on (0,infty) with the
regular s-wave boundary and kinetic units, u_0=r exp(-r/a0)
and E0=-1/a0². Its shifted effective potential tends
to the finite constant 1/a0², and one may construct
Weyl sequences supported farther and farther out at
any k²+1/a0² using smooth long plane-wave windows:
the derivative errors vanish and 1/r tends to zero.
Thus an essential ionization continuum exists, in
contrast to the compact-resolvent H_xi. No unitary
identification of these two declared operators can
remove this spectral discrepancy. A wavefunction
or coordinate resemblance is not a Coulomb derivation.

## CHM-03 — Ground-density nonselection (PROVED)

A particularly strong hostile control keeps the SAME
source psi fixed. On test functions define

    q_a[f]=int_R a(u) |Qf|² du

with smooth positive even a. Such a local weighted
first-order form is closable (distributional local
derivative, a bounded below on compacts), and the
Friedrichs form has psi as a zero state for bounded a
by the cutoff argument. The scalar zero ray stays unique.

Take a(u)=exp(-8 sqrt(1+u²)). On intervals I_n=[n,n+delta_n]
with delta_n=exp(-2n), the log w variation is bounded
uniformly by CHM-02, so the weight w is comparable to w(n)
by fixed factors. Let f_n=psi g_n where g_n is a fixed
smooth bump rescaled to I_n, normalized in ordinary L².
Then q_a[f_n]/||f_n||² <= C sup_(I_n) a / delta_n²
<= C exp(-4n). Distinct supports are disjoint;
the unit vectors are orthogonal, and their form inner
products vanish. For any epsilon>0 infinitely many
orthogonal combinations in their span obey q_a <=
epsilon ||f||². The spectral subspace below 2epsilon
must be infinite-dimensional by the elementary min-max
projection contradiction. Thus 0 is an accumulation
of spectrum, with no positive isolation gap. The same
exact density and reflection can give a gapless kinetic
extension or the confining one in CHM-02. This demonstrates
nonselection of binding scale/gap by the source density
alone, not a no-go for all genuinely source-selected metrics.

## CHM-04 — The exact BBP spinor obstruction (PROVED)

Retain the literal zero-seeded BBP chronology:

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
    U_0=0, U_n=16 U_(n-1)+r(n).

The two even-denominator terms combine:

    2/(8n-4)+1/(8n-2)
       =(3n-1)/[(2n-1)(4n-1)].

Hence r(n) lies in Z localized at all odd denominators,
as does U_n by induction. Same holds h U_n for integer h.
GY-03's source rotor Q_h(U)=exp(pi k h U), k²=-1,
is represented faithfully by hU modulo 2 in Q/2Z.
Since hU has odd denominator, its order divides twice
an odd integer (for hU=a/b in lowest terms it is
2b/gcd(a,2b)). It can NEVER have order divisible by 4.
In particular Q_h(U_n)²=-I is impossible for every
integer h and n under literal zero-seeded chronology.
The fixed order-four exchange matrix used in the chat
is not an authentic BBP rotor; it needs new spin data
or a different lift. No nonabelian torque is derived.

Let m_n=floor U_n, f_n=U_n-m_n. The authentic lost central
sign in the projection mod 1 is

    eta_n(h)=(-1)^(h m_n),
    Q_h(U_n)=eta_n(h) Q_h(f_n).

It is recovered directly from the local carry
c_n=floor(16 f_(n-1)+r(n)), since m_n=16m_(n-1)+c_n.
Thus eta_n=(-1)^(h c_n) at every step. DU's reconstructed
transcript and direct four-pole recurrence are compared
exactly in the receipt. Both parities occur at h=1:
U_1=47/15, m_1=3, eta_1=-1; other depths in receipt.
For h even eta is +1. This records the relative monodromy
of the unwrapped and reduced phase comparisons, not an
independently authenticated noncontractible path in a real
atomic geometry. Neither the sign of a local carry nor the
full rotor automatically specifies a physical Wilson loop.
Changing frame without retaining a marked carry is not
evidence of a physical twist.

## CHM-05 — Single seam: exact twist-removal theorem

(PROVED on the doubled line.) Write the line as two
half-lines and glue at 0 by constant unitary T (it may
be the actual rotor, central eta, or an independently
chosen order-four spinor). For the scalar potential V
times I_r, choose the natural transmission domain:

    f(0+)=T f(0-), f'(0+)=T f'(0-)

with derivative along the SAME signed coordinate.
In outward directions the derivative condition acquires
the expected minus sign. The unitary multiplying the
positive ray by T* and the negative by I removes both
conditions. It conjugates the operator to H_xi tensor I_r.
The ground state is exactly psi(u)v on u<0 and
psi(u)Tv on u>0 for any constant unit vector v.
Thus twisted seam ground states exist, with unchanged
ground density and spectrum, even when T=-I.

A different proposed twist which acts as an order-four
matrix times reflection squares to -I on kets; it has
no nonzero invariant ket (eigenvalues ±i), though the
density may be invariant. That statement is not a
spin-statistics theorem. A single removable seam cannot
create a binding energy or select atoms; scalar data
cannot see the arbitrary unitary frame rotation. A
physically meaningful closed twist requires an additional
cycle/marked holonomy not removable by this conjugation.

## CHM-06 — Closed reflected twist and winding stiffness

(PROVED CONDITIONAL on explicitly introduced period L>0
and holonomy.) Wrap the same theta density, not a fitted
shape:

    w_L(u)=sum_(j in Z) w(u+jL).

The sum converges locally smoothly, is positive, even,
L-periodic, and int_0^L w_L=M (partition of R).
Set psi_L=sqrt(w_L/M) and R_L=int_0^L 1/w_L.
Define the same factorization with psi_L, quasi-periodic
domain f(L)=e^(i theta) f(0) and matching derivative
for the operator. Equivalently write f=psi_L g. The
Rayleigh quotient is

    lambda(g)=int_0^L w_L |g'|² / int_0^L w_L |g|²,
    g(L)=e^(i theta)g(0).

This compact interval form has discrete spectrum; positive
ground eigenvalue unless holonomy is 1. It models an
explicit closed winding with actual BBP phase as the
boundary label (either Q_h(U_n) in its complex 1D
eigenspace, or the recovered central sign eta_n).
The topology/period and its source-to-coordinate map
are DECLARED, not derived. A local BBP carry does not
force its realization as this ring.

Let theta in [-pi,pi], after removing whole phase turns.
Extend g quasi-periodically. For every x, the fundamental
theorem and weighted Cauchy–Schwarz over [x,x+L] yield

    |e^(i theta)-1|² |g(x)|²
         <= R_L int_0^L w_L |g'|².

Multiply by w_L(x), integrate, divide by the norm.
For the upper bound let r(x)=int_0^x 1/w_L and choose
g(x)=exp(i theta r(x)/R_L), a form-domain test of constant
modulus. This proves

    4 sin²(theta/2)/(M R_L) <= lambda_0(theta)
                          <= theta²/(M R_L).       (CHM-GAP)

At central winding eta=-1:

    4/(M R_L) <= lambda_0(pi) <= pi²/(M R_L).

For theta=0, lambda_0=0 with f=psi_L. Small theta
squeezes to lambda_0(theta)/theta² -> 1/(M R_L).
This is an exact dimensionless phase stiffness of the
weighted cycle. It is not physical fine structure alpha.
The constant-modulus trial retains the same density
for either winding; the phase changes stress/energy even
when density does not. At nontrivial holonomy the
factorized zero-mode equation has no solution: the
ground is lifted, NOT automatically more bound.

A complete spectral specification of the twisted ground:
the weighted equation -(w_L g')'=lambda w_L g has
first-order variables (g,w_L g'), trace-zero transfer
generator [[0,1/w_L],[-lambda w_L,0]]. The full-cycle
transfer matrix P(lambda) has determinant 1 by Liouville;
the quasi-periodic eigenvalues are exactly real lambda
with tr P(lambda)=2 cos(theta). Its fundamental solution
is entire in lambda by the convergent matrix Volterra
series on the compact interval. At lambda=0,
P=[[1,R_L],[0,1]]. First variation (integrate the
zero-energy triangular propagators on the two sides of
[[0,0],[-w_L,0]]) has trace -M R_L. This also gives the
same small-winding stiffness; lowest branch fixed by
CHM-GAP and local inversion. For central -1 one may
fold the period [-L/2,L/2] again into even and odd
subspaces, giving Neumann–Dirichlet and Dirichlet–Neumann
conditions on [0,L/2]. The least of their two lowest
eigenvalues is the twisted ground. Each is a regular
Sturm–Liouville problem, solved uniquely up to amplitude
in its sector by the indicated boundary values. Explicit
Volterra initial solutions:
  g_N(x)=1-lambda int_0^x dt/w_L(t) int_0^t w_L(s)g_N(s)ds,
  g_D(x)=r(x)-lambda int_0^x dt/w_L(t) int_0^t w_L(s)g_D(s)ds.
The ND root satisfies g_N(L/2)=0; DN satisfies
1-lambda int_0^(L/2) w_L(s)g_D(s)ds=0. This is a
constructive exact spectral condition, not an elementary
closed form or a claim that an isotope has this spectrum.

Cauchy–Schwarz also gives M R_L>=L², so uniformly for
ALL angular labels lambda_0(theta)<=pi²/L². In the
decompactifying limit the winding energy shift vanishes;
a finite cycle or another source-sensitive boundary is
required for a persistent cost. The compact circle has
no ionization continuum. Its ground winding penalty does
not set a negative binding energy relative to a physical
escape channel.

## CHM-07 — Hydrogen, deuterium, and paired helium control

Physical reference: NIST atomic data for hydrogen
https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1_a.htm
and helium
https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable1_a.htm .
Hydrogen and deuterium have one electron, same nuclear
charge but distinct nuclear masses. At nonrelativistic
Coulomb level the reduced mass mu=m_e M_n/(m_e+M_n)
gives a0=hbar²/(mu g_C) and E0=-mu g_C²/(2hbar²), for
g_C=e²/(4pi epsilon0). Thus same charge but changed
nuclear mass must give a linked radius/energy change,
including ionization continuum. A sign changing with
BBP n or h is not a nuclear mass or isotope label.
CHM-02–06 supply neither nuclide's actual charge,
reduced mass, binding/ionization nor Coulomb spectrum.

User's helium hypothesis gives a sharp alternative
(PROVED CONDITIONAL on a two-mode spin extension).
On a spin-doublet one-particle space a scalar central
holonomy eta acts as eta I_2, and the determinant
(wedge²) action is eta²=1, independent of carry parity.
For the full Spin(2) rotor with opposite complex
eigenphases, det Q_h=1 as well. This pairing must actually
be authenticated: eta_n eta_m for distinct chronological
cuts need not be +1 (h=1, n=1, m=2 gives -1 in the receipt).
Two arbitrary unpaired source lifts do not automatically close. Two independent
fermions in a doubly-degenerate lowest spatial orbital
produce a single normalized exterior closed-shell state:
    |shell>= (|phi,+> wedge |phi,->),
or in first quantization a symmetric spatial factor
times antisymmetric spin singlet. For the scalar
central-winding Hamiltonian with a declared twofold
internal degeneracy and no interactions, its additive
energy is 2 lambda_0(theta) (min-max Pauli filling, two
orthogonal spin states). In a spatially degenerate
lowest level this is a chosen ground shell, not the
unique entire two-particle ground eigenspace. Even
when total holonomy eta²=1, for eta=-1 the independent
particle energy is strictly positive, at least 8/(M R_L).
Simultaneous transport has neutral determinant, while
individual loops still have nontrivial sign. A different
model constraining the two coordinates to move together
with total holonomy 1 could have zero winding penalty,
but such locking/interaction is not supplied by sewing.
Exact counterexample to 'paired sign cancellation
automatically cancels energy'. One-particle Q and
two-particle wedge action are distinguished, not mixed.

Physical neutral helium indeed has 1s² singlet ground
configuration and a different nuclear charge and
electron-electron repulsion; this construction is only
a free closed-shell analog. Four signed BBP pole
coefficients are not four nucleons, and a common
spectral heat carrier does not justify their physical
identification. A source-dependent pair-locking
Hamiltonian, charge, nuclear multiplicity and escape
channel are the verdict-changing probes.

## Claim ledger / next lamp

DISCLOSED: CHM-01 authentic theta transform, CHM-04 exact
odd-denominator source obstruction; CHM-02–03,05–06
ground/kinetic/seam/cycle spectral statements under their
specified model gauges; CHM-07 exact conditional paired
holonomy/energy contrast. REFUTED in specified domains:
order-four authentic literal integer-h BBP rotor; single
seam changes energy; folded flat xi spectrum equals
physical Coulomb spectrum; density alone forces a
positive isolation gap; determinant neutrality forces
zero independent winding energy. OPEN: source choice
of kinetic metric and closed cycle, native spin-statistics,
shared gauge action and quantum stress, Coulomb
interaction/ionization continuum, charge and mass,
physical hydrogen/deuterium/helium, alpha, RH, Collatz,
and pi normality. No verified physical prediction.

To attack binding further, derive a common source-selected
metric including a genuine channel for liberated charge.
Retain both source winding and open-channel spectral data,
derive a nontrivial invariant closing path or two-particle
interaction rather than choosing it, and discriminate
closed-shell and one-electron candidates using held-out
ionization and isotope relations without fitting them.
