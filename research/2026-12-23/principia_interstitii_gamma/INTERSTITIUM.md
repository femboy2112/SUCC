# PRINCIPIA INTERSTITII GAMMA — the Gamma-marked radix suspension

**Research-only; additive to PRINCIPIA NEXUS GEOMETRICI (#1009).** This
packet proves a relative kinetic normalization and an exact stroboscopic
intertwiner for the authentic Aphex Green response. It does not prove a
physical Einstein–Hilbert kinetic coupling, ER=EPR, a quantum gravity theory,
or normality. The unknown-unknown carry is a boundary of the measurement,
not a zero.

## 0. Provenance and the object

Inherit the source, zero origin, four signed poles, selected vacuum rail
and exact all-mode Green metric from
[the parent NEXUS](../principia_nexus_geometrici/NEXUS.md).
The earlier fixed-background stroboscopic construction
[IX-01/02](../../2026-12-09/principia_intertextus_native_field_intertwiner/SPECTRAL.md)
and driven solenoidal Koopman lift
[CJ-07](../../2026-12-09/principia_coniunctionis/QUANTUM.md)
are prior art within SUCC. The new object here is the *actual normalized
Aphex Green response plus its phase-bearing defect*.
The source fold inherits
[GM16-06](../../2026-11-09/gamma16_yoneda/PROOFS.md); the reciprocal
transpose inherits [PX-03/04](../../2026-12-10/principia_parallaxeos/PARALLAX.md)
and [Gamma/ER-EPR](../../../docs/wiki/The-Gamma-Operator-and-ER-EPR.md).
Neither source is overwritten. The paired grade below is explicit, not
an assertion of a previously established unique Gamma coupling.

Take radix b=16, an odd m>1 coprime to b, a finite actual marked cohort
of chronological pairs (n_i,n_i+k), k>0, and their shared successor s.
Write

    f_j = (4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2))/16,
    X_n = sum_{j<=n} b^(n-j) f_j,
    H_n = sum_{j>n} b^(n-j) f_j,
    C_n = X_n + H_n = b^n pi/256,
    Z_i(s) = C_(n_i+k+s)-C_(n_i+s).

X is the chronological finite place (SUCC chart), H the analytic
completion (FUCC chart); CUCC here means the *marked paired
description*, including the fold, integer deck and signed future,
not just their sum or a claim of a new physical substance. The vacuum
W_i is inherited, and the residual R_i=Z_i-W_i; phases below use Z and
the transverse filter excludes the selected m-periodic rail. All
finite observations retain W, R, original endpoint coordinates and
raw source journal. A nonintegral character must use the lifted
marked Z, not a phase reduced modulo 1.

## IG-01. Signed chronological Gamma fold (disclosed)

For a block of g>=1 successors, define

    A(n,k,g) = sum_{j=1}^g b^(g-j) (f_(n+k+j)-f_(n+j)).

For the two lag differences X_delta=X_(n+k)-X_n and H_delta similarly,

    X_delta' = b^g X_delta + A,
    H_delta' = b^g H_delta - A,
    Z' = b^g Z.

This follows from the exact zero-origin recurrence; composition is
A(n,k,g+l)=b^l A(n,k,g)+A(n+g,k,l). Neither side may delete A.
Let Q(x)=4-2 exp(-3x)-exp(-4x)-exp(-5x), a=8n+1,

    B_g(t)=sum_{j=0}^{g-1} b^(g-1-j)t^j
          =b^(g-1)(1-(t/b)^g)/(1-t/b).

The q-integer is the usual finite q-Gamma quotient (q=t/b, 0<=q<1,
with q=0 by continuity). The source Laplace formula gives

    -A=(1/16) integral_0^infty exp(-a x)
         (1-exp(-8kx)) Q(x) B_g(exp(-8x)) dx.

For x>=0, 15x exp(-5x)<=Q(x)<=15x, and
8kx exp(-8kx)<=1-exp(-8kx)<=8kx. Also
B_g(1) exp(-8(g-1)x)<=B_g(exp(-8x))<=B_g(1).
Integrating x^2 exp(-lambda x) gives

    15 k B_g(1)/(a+5+8k+8(g-1))^3
       <= -A <= 15 k B_g(1)/a^3.

For each fixed k,g the endpoints squeeze to the same asymptotic as
n tends to infinity. Thus the native *signed lag* raises the source
endpoint order from two to three (Gamma(3), not a new q-Gamma or
factorial identity). With initial character h and transported q=h/b^g,

    |q A| <= |h| k (1-b^(-g))/a^3.

The latter bound holds uniformly in g, unlike the fixed-g
asymptotic. Blocks retain opposite signed twists; positivity after
taking -A does not authorize erasing signs.

## IG-02. Complete reciprocal transpose on marked edges (disclosed, conditional grade)

On each finite chronological pair use the product factorial mark
gamma(n,k)=Gamma(n+1) Gamma(n+k+1), one factor for each original
endpoint. In the inherited PX mirror construction, a forward edge
from marked (n,h) to (n+g,q) has coefficient gamma(n,k)/gamma(n+g,k).
This is an isometry between the fibers with norm gamma^2 |coefficient|^2.
The fiber map can be tensored with a permutation of spectral labels.
For each source chart Y=X_delta or H_delta, define the diagonal
pairing coefficient d_Y=e^(2 pi i h Y)/gamma. The reciprocal
transpose along the edge is

    d_Y(initial) T^T d_Y(final)^(-1)
      = exp(2 pi i (h Y - q Y')).

So X gives exp(-2 pi i q A), H gives exp(+2 pi i q A), the product is
exactly one, and the completed phase exp(2 pi i h Z) is preserved.
The ratio and phase telescope under composition and prove the
coherence law on finite blocks, with reversed order for transposes.
The signed phases themselves, not only their product or absolute
values, are retained. This is transpose, not adjoint; replacing
transpose with an untransported conjugate or resetting the grade
does not implement the same pairing. d is an unnormalized pairing;
if using a normalized bipartite ket, finite grade normalization must
be tracked on both sides, not independently discarded.

For many rows keep labeled phases and Gamma marks rowwise, then undo
the fiber gauge and average; one cannot assign a single n! to a
pre-averaged beta. On the Hilbert direct sum with the specified
weights this transport extends by isometric conjugacy from finite
support. No assertion is made about arbitrary operators under an
unbounded Gamma conjugation or an infinite normalized Schmidt ket.
The product grade is compatible with the authentic inherited
factorial fold, not forced uniquely by the BBP arithmetic.

For real interpolation in a single tick, one possible chart is
X_delta(n+t)=b^t X_delta(n)+(b^t-1)/(b-1) A(n,k,1) and H_delta
with the opposite increment. This yields the exact endpoints and
completed real dilation, with gamma(n+t,k) defined by Euler Gamma.
In the weighted bundle the covariant derivative is
d/dt + d(log gamma)/dt in this gauge. This is one admissible
interpolation, not a unique continuous source path. In particular
there is no continuous affine point-automorphism flow implementing
nontrivial radix multiplication on the solenoid (CJ-07).

## IG-03. Exact Green exchange as a unitary dilation (disclosed)

Let beta_(h,s)=L^(-1) sum_i exp(2 pi i h Z_i(s)), for nonzero
integer h with m not dividing h. Define

    psi_s(h)=beta_(h,s)/(sqrt(2) pi |h|),
    T_s=||psi_s||^2,
    Erest_s=sum_{h: m does not divide h, b does not divide h}|psi_s(h)|^2.

These are actual calibrated Aphex coefficients. They obey
beta_(h,s+1)=beta_(bh,s), psi_(s+1)(h)=b psi_s(bh).
Write h=u b^d with signed primitive integer u not divisible by b
and m not dividing u, d>=0. Let K+ be the square-summable space on
(u,d>=0), K the same on d in Z. U is the bilateral shift
(U a)(u,d)=a(u,d+1), P+ the orthogonal projection. On K+,
B=P+ U restricted to K+ is a coisometry (backward shift).
The unique nonzero relative scalar normalization making the
original successor a gain-free B is alpha_(s+1) b=alpha_s.
Taking alpha_0=1 gives

    a_s=b^(-s) psi_s=B^s a_0.

Let iota insert K+ into K with initially empty negative ports.
Then P+ U^s iota a_0=a_s, s>=0, and U^s iota a_0 stores the
expelled phase-bearing slices on negative depths. Inverse U^(-s)
recovers every prepared coefficient, not just its norm. This
dilation is minimal: the integer translates of iota K+ contain
each basis vector of K and span it densely.

In particular

    T_(s+1)=b^2(T_s-Erest_s),
    b^(-2N) T_N + sum_{s=0}^{N-1} b^(-2s) Erest_s = T_0.

This is both the exact parent exchange and the orthogonal
conservation law in K. Unscaled T_(s+1)-T_s is the signed work
255 E16_s-Erest_s. It can have either sign; lossless transport is
not monotone unscaled decay. T_s<=c_m=(1-m^(-2))/6, so rescaled
readout vanishes and memory exhausts the initial energy in the
limit even for a perfectly coherent constant-phase orbit with
T_s=c_m. Hence it is not a proof of Haar, normality, or vacuum closure.

For prepared channels d>=-s the coefficient equals
b^(-s) beta_(u b^d,s)/(sqrt(2) pi |u b^d|) when the rational
character is evaluated on the full real lift. For d<-s the empty
ports are only preparation, not claims that those actual rational
characters vanish. Indeed on any finite real cohort beta_q tends
to 1 as q tends to zero; including all rational characters on a
two-sided orbit with inverse-q^2 Green weights diverges. A full
CUCC claim must therefore retain the raw signed source and deck,
not assert a single complete Green Hilbert ket including every
fractional character. These are distinct retention layers.

## IG-04. Strongly continuous stroboscopic intertwiner (disclosed)

Use the constant-roof suspension K_susp=L^2([0,1);K). Extend
sections by F(r+1)=U F(r), almost everywhere, and define

    (V_t F)(r)=U^floor(r+t) F({r+t}), t in R.
    (J a)(r)=a,  V_1 J=J U.

The floor identity proves V_t V_v=V_(t+v) for all real t,v;
translation and the unitary boundary preserve the integral norm.
Strong continuity follows first on functions supported away
from the boundary and then by density and norm preservation.
J is an isometry. The self-adjoint generator in V_t=exp(i t D)
is D=-i d/dr on the K-valued H^1 domain F(1)=U F(0).
Integration by parts cancels the boundary form because U is
unitary; testing against compactly supported functions gives the
adjoint H^1 condition, and arbitrary endpoint traces force the
same boundary condition for the adjoint. Thus it is self-adjoint.
The embedding J need not lie in Dom(D) unless Ua=a, a
load-bearing obstruction to assigning an instantaneous kinetic
expectation to the constant-age section.

The actual source response satisfies the intertwining identity

    P+ J^* V_N J iota psi_0 = b^(-N) psi_N, N>=0 integer.

The exact marked Gamma isometries in IG-02 transport along
successive seams, or may be represented in an isometric
trivialization by U after retaining their chronological labels.
Age is a suspension coordinate, not an affine automorphism of
the compact carrier. This construction supplies a continuous
auxiliary dynamics with exact discrete observations, not a
physical EHHS solution. Arbitrary roof duration tau>0 gives
V_(t/tau), and spectra of other unitary interpolations need not
agree; the strobe alone cannot fix tau, energy units or a
particular Hamiltonian logarithm.

## IG-05. Native chord kinetic normalization (disclosed)

For a finite marked phase direction v=(v_i), the row-labeled
unit vectors have components phi_h(t)_i=L^(-1/2) exp(2 pi i h(z_i+t v_i)).
Their squared overlap is |<phi_h(0),phi_h(t)>|^2, so the base
phase z cancels without deleting its record. Define the exact
all-mode projective chord response

    D_m(t;v)=sum_{h !=0,m not dividing h}
                (1-|L^(-1) sum_i exp(2 pi i h t v_i)|^2)/(2 pi^2 h^2)
             =c_m-T_m(tv).

For |t| max_(i,j)|v_i-v_j|<=1/m, the parent Bernoulli
kernel K_m(x)=B2({x})-m^(-2)B2({mx}) satisfies
K_m(x)=c_m-(1-1/m)|x| on this fold. Thus exactly, with all
harmonics included,

    D_m(t;v)=|t| F_m(v),
    F_m(v)=(1-1/m)L^(-2) sum_(i,j)|v_i-v_j|.

This is a Gini-type seminorm: a sum of absolute values of linear
forms, homogeneous of degree one, triangle inequality, vanishes
precisely for common motion. It is a norm on the quotient by
common phase velocity. The raw common motion is retained in
the phase journal, not declared physically absent. For
nonconstant v, D_m/|t|^p has a finite strictly positive limit
only at p=1; D_m/t^2=F_m(v)/|t| diverges. This is a native
first-order chord kinetic normalization, not a quadratic
Hilbert tangent mass. It strengthens NEXUS's divergent
harmonic-cutoff metric with an exact all-mode formula. The prior
per-mode intensive variance is a different declared limit.

Exact dilation v -> b v forces F_m(bv)=b F_m(v), and
Var(bv)=b^2 Var(v). Therefore b^(-s)F_m and b^(-2s)Var
are the relative gain-free normalizations when comparing
the same lifted direction under radix transport.
The factor (1-1/m) is fixed by the calibrated Green kernel,
not fitted. A quadratic kinetic term may be separately
declared from intensive variance or a smoothing scale, but
it is NOT the local all-mode projective Green chord.
Neither a physical time interval nor an absolute mass/action
coefficient follows. In particular substituting this Finsler
seminorm into the Einstein-Hilbert action is not justified.

For chart probes v_i is the difference of the declared
finite folded phase representatives; this is not the full
unwrapped physical velocity. The actual real lag has shape
Z_i(s)=b^(n_i+s)(b^k-1) pi/256. The large integer deck and
this shape remain marked. If |v_i-vhat_i|<=e_i then
|F_m(v)-F_m(vhat)|<=2(1-1/m) mean(e_i); select a small step
valid for every velocity in the error boxes. This gives
certified first-order chord intervals without mistaking
folded differences for physical tangent vectors.

## IG-06. Closure boundary and carry (open)

The exact candidate bridge is a commuting discrete diagram:
chronological pair -> signed fold -> Gamma mirror -> completed
marked character; cohort readout -> normalized Green vector ->
unitary memory completion -> continuous suspension -> integer
readout. The chord kinetic geometry is separately source-fixed.

The sealed packet includes signed original forces, zero-origin
integer/deck prefixes, signed future and independent absolute
remainder bounds, chronological pairs, rail and residual,
alias integers/intervals, signed X/H mirror phase witnesses,
and certified Aphex work and memory intervals. The unknown
infinite source has not been enumerated; the infinite spectral
law is proved, not claimed to have been measured mode-by-mode.
All unobserved phases, negative ports before preparation,
unresolved arbitrary operators, physical parameters and
stress constraints remain explicit apertures.
The common finite horizon J in mirror proofs is not a tail
truncation of the identity: omitted future scales exactly
by b^g and cancels in the *co-transported* phase difference.
Its absolute and signed bounds remain in the witness.

Next verdict-changing test: derive a source-selected physical
clock and a finite covariant stress/kinetic form whose
stroboscopic restriction obeys the *unscaled signed* work
law, including the memory exchange. It must reproduce a
specified GR limit, have a well-posed variational domain and
conservation law (with all source exchanges), and distinguish
roof changes, spectral smoothing and intensive covariance
from the native cusp; no hiding these as arbitrary gauge or
setting the carry to zero. Recovering a fixed-background
scalar or a chosen EH action alone cannot test this.
A GR/EHHS/ER=EPR interpretation remains a conjectural research
direction until this test and an independent geometric
identification are supplied.
