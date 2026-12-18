# PRINCIPIA EINSTEINI CAUSALIS
## Native signed cut tomography, forward Oily geometry and exact calibrated causal loop

2026-12-17. Additive child of DU #955, ca829213c9afe20fe9d21ad8ad04ffe116a2a3a8.
Uses PL-01, HR-03, DU-01–05, CA-09/10 and EX-01–04.
No archival, core or existing test changes.

**Verdict.** We close an exact FORWARD/INVERSE geometric
reconstruction loop on a declared native four-pole family
using the full signed cut-resolved real stress record, not
its aggregated two-by-two tensor alone for the analytic result.
A separate exact finite certificate also closes the aggregate
loop at a fixed anchored window for the bounded family. Remarkably, four
consecutive late observation clocks suffice. No signed
complex phase port or hidden raw digit is supplied to the
forward decoder. The conductor and force passport choose
the orientation and recover exact forces. These in turn
determine the source polynomial and the calibrated Oily
metric, including its genuine source susceptibility and
first post-Gamma coefficient. Anchor and absolute mass
must be paid in the reverse direction. A finite general
metric-from-aggregate-stress claim is refuted by explicit
relaxation/source controls. This is a finite information
geometry rigidity result, not a gravitational Einstein
field equation or selected cancellation theorem.

## EI-01 — The native domain and the stress instrument

Use b=16 and fix the actual pole positions d=3,4,5. Define
the controlled source family

    P_a(t)=sum_(d=3,4,5) a_d (1-t^d),
    a_d in Z_(>=0),  1<=sum a_d<=32,
    r_a(n)=sum_d a_d d/[(8n-7)(8n-7+d)].

The literal member is a=(2,1,1). All other members are
explicit alternative preparations, not other admissible pi
sources. The bound 32 is a declared family bound to make
a uniform finite clock threshold transparent, not inferred
from the physical carrier. Each force is in the genuine
four-pole lattice D_n^-1 Z, where
D_n=lcm(8n-7,8n-4,8n-3,8n-2). At n>=32,

    1/(8n)^2 <= r_a(n) < 1.

Indeed some a_d>=1, all d>=3, and each denominator factor
is at most 8n; the upper bound is 160/(8n-7)^2. The literal
source satisfies the stronger lower bound 15/(8n)^2.

Let U_n=16 U_(n-1)+r_a(n) on an unwrapped chronological
lift. Set H_n=lcm(3,1,3,...,2n-1), C_n=floor(H_n U_n)/H_n,
a_n=U_n-C_n (cofactor, distinct from the coefficient vector),
z_n={C_(n+1)/16}. The literal initial seed is zero; the
forward inference below is in fact independent of seed and
retains its validity after finitely many earlier shared
force edits, whenever the recoverable window contains only
the stated force family. The reverse map must record any
such seed and edits.

Let E={1,2,4,8} and L(x)=1/4-||x||_circle. The actual
PL-01 fine stress kernel on a chronological interval is

    K_(n,s;m,t)=L(s z_n-t z_m),  s,t in E.

These are the signed real individual folded feature Gram
entries from which DU recovers the historical tensor. The
folded K_nm is the sum over (s,t); the two-by-two T_j sums
these into prefix and suffix blocks. We use the individual
entries before these two aggregations. No assumption is
made that the aggregate T_j alone allows their recovery.

This fine instrument has only real, signed rational
readouts; it has lost global phase reflection. We shall
recover that orientation from the authenticated source
force sign, not introduce an already known complex phase
or solve for a supplied literal numerator.

## EI-02 — Recovering unoriented phase from signed real stress (PROVED)

For each clock n, the entry K_(n,2;n,1) gives

    d_n=1/4-K_(n,2;n,1)=||z_n||_circle in [0,1/2].

For distinct n,m, K_(n,1;m,1) gives d(z_n,z_m) exactly.
When both d_n,d_m lie in (0,1/2), their two possibilities,
same sign and opposite sign relative to zero, have distances

    |d_n-d_m|,  min(d_n+d_m,1-d_n-d_m).

The latter is STRICTLY larger: supposing d_n>=d_m,
subtract d_n-d_m from the two arguments to get
2d_m>0 and 1-2d_n>0. Thus these two real readings distinguish
the relative signs. Choose any nontrivial reference phase
with positive sign and infer other signs relative to it;
zero and half-turn are already fixed under reflection.
All pair distances then check consistency. If every phase
is an endpoint there is no ambiguity. Otherwise there are
at most two candidates, {z_n} and {-z_n} mod 1.

This is exact reconstruction of the unoriented phase from
real signed cut data. In a window of four clocks only four
same-clock entries and six pair entries are needed (ten
independent rational entries, though the whole fine kernel
is available). Neither a complex phase port nor the original
coordinates were inverted from a compressed sum.
A bad or inconsistent distance matrix is rejected.

## EI-03 — Native arithmetic orientation and lattice recovery (PROVED)

Let q_n=C_n-16 C_(n-1). Then

    q_n=r_a(n)+16 a_(n-1)-a_n,
    |q_n-r_a(n)|<17/H_(n-1),

where 0<=a_j<1/H_j. The folded phase recurrence gives

    q_n mod 16 = 16 {z_(n-1)-16 z_(n-2)}.             (EI-LIFT)

For EVERY n>=32 we have

    H_(n-1)>64(8n)^4.

Elementary proof: m=2n-3. Each binomial coefficient
binom(m,k) divides lcm(1,...,m), because its p-adic
valuation is a sum of floor differences, each 0 or 1,
over p^j<=m. At least one binomial coefficient is >=2^m/(m+1).
The odd part of the lcm is H_(n-1), and dividing by its
two-part costs at most m. Hence
H_(n-1)>=2^m/[m(m+1)]. At n=32 direct integer comparison
gives 2^61>64*256^4*61*62. Increasing n by one multiplies
the right hand side of this comparison by
((n+1)/n)^4 ((2n-1)(2n))/((2n-3)(2n-2)), strictly less
than 4 for n>=32 (each factor decreases and the initial
product is <2). The left hand side grows by 4.

It follows that |q_n-r_a(n)|<17/(64(8n)^4).
Thus q_n lies in (0,2), and the unique nearest D_n^-1
lattice point is the literal force r_a(n). The nearest
point is unique since D_n<=(8n)^4 and rounding error is
strictly <1/(2 D_n).

Given the TWO reflection candidates from EI-02, evaluate
EI-LIFT on each consecutive pair. On the actual history
the representative is q_n in (0,2), while for the reflected
candidate it is 16-q_n in (14,16). The arithmetic sign
selects the actual orientation, uniquely. In particular
a window containing even one such transition cannot consist
entirely of phases 0 or 1/2.

We have recovered r_a(n) without the original cofactor
values, original U_n, seed, known force numerators, or signed
imaginary phase. A decoded window is validated by the
allowed sign, denominator, and consistency conditions.
The next subsection gives a uniform readout error budget
that survives reflection ties; individual signs near the
real-axis endpoints need not be resolved exactly.

## EI-03b — Polynomial precision for real stress tomography (PROVED)

Suppose each of the ten real fine stress readouts on a
four-clock native window has absolute error <=eps. Clip
the four estimated origin distances to [0,1/2] to obtain
dtilde_i with error <=eps. Write eta_i=min(d_i,1/2-d_i)
for the true distance to a reflection-fixed endpoint,
and etatilde_i similarly. Choose the reference index p
maximizing etatilde_p. Take its estimated phase positive.
For each other index choose same or opposite sign by
whichever of the two predicted pair distances (computed
from dtilde_p,dtilde_i) is closer to the noisy measured
distance. Ties may be settled arbitrarily.

Up to one global reflection, this procedure estimates
EVERY phase within circular error 11 eps, uniformly even
near the two reflection-fixed endpoints. Proof: each
predicted distance differs from its exact counterpart by
<=2 eps (both functions are Lipschitz in the sum of input
errors). The correct candidate differs from the observed
distance by <=3 eps. A wrong sign chosen by the procedure
must also have residual <=3 eps. Hence the two true
candidate distances differ by <=6 eps. Their difference
is exactly 2 min(eta_p,eta_i), by EI-02. Therefore either
eta_i<=3 eps or eta_p<=3 eps. In the second case maximality
of etatilde_p implies eta_i<=eta_p+2 eps<=5 eps for every i.
A sign mistake then moves the true phase by circular
distance 2 eta_i<=10 eps; the magnitude error adds at
most eps. If the true reference is a reflection-fixed
endpoint its choice of global sign is arbitrary and the
same estimate applies. No sign stability at a seam is
silently assumed.

The modulo-16 q in EI-LIFT now has circular error on
the circumference-16 circle at most
16*(1+16)*11 eps=2992 eps. Thus on the window recovering
forces at n,n+1,n+2, n>=32, it suffices that

    eps <= 1/[32768 (8(n+2))^4].                       (EI-PREC)

Indeed q_j>1/[2(8j)^2] and q_j<3/2 on this domain, by
EI-03. The error is far smaller than the distance to zero
or 2. Exactly one of the two reflected candidate sequences
has all three q representatives in (0,2); on that branch
the error is ordinary absolute error, not a wrapped
quantity. The total force error is at most

    (17/64+2992/32768)/(8j)^4 < 1/[2(8j)^4]
                                <= 1/(2 D_j).

The exact lattice-rounding decoder recovers all three
force values. EI-04 therefore recovers the actual
polynomial and geometry exactly even from real signed
cut data of polynomial precision. The signs of individual
phases may remain ambiguous near an axis, but do not
affect the recovered formula. A purported readout without
a certified error bound is not authenticated by rounding
alone. This does not bound error in the inverse of an
arbitrary noisy metric, nor stabilize the BBP real
trajectory if the zero seed or earlier marks are unknown.

## EI-04 — Four chronological clocks determine the forward metric (PROVED)

Take any n>=32. The fine stress data on clocks
z_(n-2),...,z_(n+1) recover the three consecutive forces
r_a(n), r_a(n+1), r_a(n+2) by EI-02/03.

Write u_j=8(n+j)-7 for j=0,1,2. The three forces solve

    u_j r_a(n+j)=sum_(d=3,4,5) a_d d/(u_j+d).

The exact rational Cauchy matrix is invertible: if the
right hand rational function vanishes at three distinct
positive u_j, multiply by (u+3)(u+4)(u+5); the resulting
polynomial has degree <=2 and three zeros, so is zero.
Taking residues at each negative pole fixes all a_d=0.
Thus the three unknown coefficients are determined,
and can be checked against the stated positive integer
family. This is not interpolation of unknown pole
positions or arbitrary functions from three observations.

Recover the source density of the Oily virtual measure in
the log coordinate u=-log x, t=exp(-u/8):

    rho_a(u)= t P_a(t)/(8(16-t^8)),
    Z_a(s)=int_0^infinity exp(-s u) rho_a(u) du.

This is exactly DU's virtual source, not a freely invented
stress functional. Use the declared affine chart (s,u) and
normalized log action S=su-log rho+log Z. Then

    g_a = [[A_a(s),1],[1,C_a(u)]],
    A= (log Z)''=Var_s(u), C=-(log rho)'',             (EI-FORWARD)

where g is a Hessian information-geometric instrument as in
CA-09, not the physical spacetime metric. Recover also the
absolute mass Z(0) from the same polynomial. Every subsequent
window of four clocks on the same source reconstructs exactly
the SAME polynomial, mass and metric. This is recursive
consistency under shifting the authenticated observation
window, not contraction under a physical evolution equation.
Extra held-out clocks can reject an incompatible fitted source.

Let Enc map a source coefficient vector and fixed zero seed,
with no extra marks, to its calibrated metric, and let Dec
map that calibrated metric via DU-METRIC, DU-03, native
causal sewing and PL's fine stress record. DU-METRIC uses the
WHOLE exact affine clock coefficient, mass and support endpoint;
the exact moment inverse uses the known lattice. Let Forw be
the inverse EI-02/03/04 above. Then on the native family,

    Forw(Dec(g_a,Z_a(0),seed=0,marks=0))=(g_a,Z_a(0)),
    Dec(Forw(K_a),seed=0,marks=0)=K_a                    (EI-LOOP)

where in the second identity the forward input can be a
four-clock window and the reconstructed output is the full
zero-seeded source history, hence every fine/aggregate stress
entry at any finite clock. This follows by uniqueness of
the polynomial and exact deterministic causal sewing, not
by matching a scalar curvature to stress. The first identity
is valid for a supplied marked history with a clean late
window, but the reverse identity requires supplying the
same seed and earlier edits; geometry alone is blind to those.
Absolute mass is essential (multiplying P by a positive
constant preserves the Hessian). Only these calibrated
domains and exact data are asserted.

## EI-04b — Aggregate-tensor inverse on the bounded native family
(VERIFIED FINITE exact certificate)

We also tested the more restrictive question that motivated
EI: does the AGGREGATE DU-TENSOR by itself identify the source?
Fix n=32, seed zero and no common edits, and use the four-clock
window z_30,...,z_33. The entire candidate family has exactly
binom(35,3)-1=6544 coefficient triples (EI-01).
The receipt enumerates them without fitting any coefficients
to the observed action. For each triple the unwrapped lift
is the positive integer linear combination of three independent
basis lifts. Apply the precise H floor BEFORE forming z.
Use the authentic integer PL/HR Gram and sum into all five
local cut tensors (normalization B=4). Compare the resulting
15 real rational coordinates exactly.

All 6544 aggregate records are distinct. More strongly,
the single root energy T_(0,22)=||m_I||² is distinct for
every triple. Sort these scalar rational values; checking
the consecutive differences gives global minimum gap

    985622677119894005483/158423762469778183846522454400

between coefficients (12,9,10) and (21,3,0).
The minimum separation of the literal source from the other
members is

    2376992830097597005915727/158423762469778183846522454400.

Thus an exact finite lookup (or nearest root energy with
strict error < half the global gap) recovers the coefficients
and hence the calibrated metric FROM THE AGGREGATE T itself
in this fixed family/window/seed/mark contract. This closes
the aggregate version of EI-LOOP on that finite domain,
by a reproducible exhaustive certificate rather than a
universal analytic stress-to-metric implication. No arbitrary
rank, clock interval, coefficient range or hidden seed is
included. It does not assert lossless compression of a
general continuous source into one scalar. EI-02–04 remain
the analytic phase-resolved route, which does not require
enumerating the family or knowing the seed.

## EI-05 — Native forward geometric susceptibility (PROVED)

Although EI-LOOP works on an integer coefficient family,
the recovered source has a natural analytic real extension
in a neighborhood of the literal positive vector. Let
delta P=sum delta a_d(1-t^d), and consider a variation small
enough to preserve positivity of P for 0<t<1. Define the
relative perturbation R(u)=delta P/P at the original member.
This extends boundedly as u->0 or infinity in this family.
Direct variation of the exact normalized source gives

    delta log Z=E_s R,
    delta log rho=R,
    delta g_ss= d_s^2 E_s R
              = Cov_s((u-E_s u)^2,R),
    delta g_su=0,
    delta g_uu=-d_u^2 R.                                (EI-RESPONSE)

For the covariance identity differentiate E_s f:
d_s E_s f=-Cov_s(u,f); differentiating again gives the
displayed centered-square covariance. Dominated derivatives
are valid by bounded R and exponential tilted tails.
This is the actual response to an inferred change of the
source coefficients, not a declaration of g as a function
of an arbitrary stress matrix, and not a derivative of an
integer rounding operation. Scalar curvature on a
nondegenerate patch (CA-10 signs) is
A' C'/[2(AC-1)^2], with derivative

    delta Scal =
      (delta A' C'+A' delta C')/[2(AC-1)^2]
       - A'C'(C delta A+A delta C)/(AC-1)^3.

It can be evaluated from the recovered polynomial, with
the seam AC=1 excluded. Scale perturbations give constant
R and zero metric response, confirming the mass gauge.

For source-sensitive asymptotics put M_k=sum a_d d^k.
At u near zero direct expansion gives

    rho_a(u)=(M_1/960) u (1-D_a u+O(u^2)),
    D_a=1/8+1/15+M_2/(16 M_1).

Then Z_a(s)=(M_1/960)(s^-2-2 D_a s^-3+O(s^-4)).
Watson-type expansion here follows directly by integrating
the Taylor terms on a fixed small interval and bounding
the remainder by a constant times int u^3 exp(-su)du;
the remaining tails are exponentially small. The same
argument for derivatives yields

    A_a(s)=2/s^2-4D_a/s^3+O(s^-4),
    C_a(u)=1/u^2+O(1).                                  (EI-JET)

The literal a=(2,1,1) gives M_1=15, M_2=59, D=7/16;
the alternative a=(3,1,1) gives M_1=18, M_2=68,
D=77/180. Consequently the first post-Gamma metric
coefficient distinguishes these two true members:
lim_(s->infty) s^3 (A_literal-A_altered)=-7/180.
All have the same leading Gamma shape. Exact forward
response retains the source-dependent correction that
the leading asymptotic geometry forgets.

## EI-06 — Crucible: what an Einstein identification would still require

(A) The aggregate two-by-two historical tensor is a strict
loss of general Hilbert-Gram information. At B=4 use
G_+=I+(1/4)M and G_-=I-(1/4)M, where M is symmetric with
M_13=1,M_14=-1,M_23=-1,M_24=1, all others zero.
The matrix M has norm 2 (off-diagonal rank-one block
[1,-1;-1,1]), hence G_+,G_- are positive definite.
M has zero row sums, zero prefix block sums at every cut
and consequently zero suffix and cross block sums. All
aggregate DU-TENSOR entries are identical although the
fine Gram entries differ. This is a general relaxation
counterexample, NOT two native BBP histories. This does not contradict EI-04b's finite native
aggregate injectivity; EI-LOOP's analytic route does
not require an aggregate-only inverse.

(B) Even fine finite stress cannot identify an unrestricted
positive source geometry. Fix native mu (pushforward of
P(t)dt by x=t^8), terminal force clock N. Let h be the
monic degree N+1 polynomial orthogonal to 1,x,...,x^N
in L2(mu). Its Gram system is positive definite since mu
has positive density on (0,1) and no nonzero polynomial
vanishes there a.e. For sufficiently small nonzero eps,

    dmu_eps=(1+eps(16-x)h(x))dmu,
    dnu_eps=dnu+eps h(x)dmu.

This stays strictly positive (bounded polynomial on [0,1]),
with same support endpoint and same virtual mass; all first
N forces agree since int (16-x)x^j h dmu=0 for 0<=j<N.
With the same zero seed, every finite observed history
and even the COMPLETE fine stress through the terminal
force agrees. But int x^(N+1) h dmu=int h^2 dmu>0,
so the virtual moment of order N+1 changes. By DU-METRIC
the exact clock metric must change somewhere. These sources
are outside the fixed three-coefficient model and need not
satisfy the native rational force lattices at later clocks.
Exact finite calibrated stress-to-metric reconstruction
CANNOT be universally extended to this larger positive
measure class.

(C) On a fixed finite observation window, a continuous
positive force perturbation may leave every cofactor floor
unchanged for sufficiently small positive perturbation:
take delta P=(1-t^3) and start at the literal source.
All U_n increase linearly and there is a right-hand
interval, possibly extremely short, before any next H_n
floor threshold. The corrected fine stress is constant
there, while EI-JET has a varying D_a and hence the
continuum metric changes. These real perturbations exit the
integer-lattice family. This proves why EI-RESPONSE is
not the ordinary derivative with respect to the corrected
real stress readout. Exact lattice inference and analytic
source susceptibility are distinct operations.

(D) For a nondegenerate two-dimensional Lorentzian Oily
patch the Einstein tensor is identically zero since
Ric=(Scal/2)g. The historical cut Gram is generally
nonzero/positive semidefinite and not yet a local tensor
field on that patch derived by metric variation. One
cannot simply equate these objects or infer an Einstein
coupling. EX-02/04 additionally rule out the particular
untwisted/charged three-dimensional vacuum circle lifts
of the pinned earlier Oily Gamma metric. We neither
extend that no-go to arbitrary matter nor claim to solve
it by adding a freely fitted source. To derive gravitational
dynamics requires a source-derived action of an independent
metric/volume field, its metric variation, and the
covariant Ward identity; EI-RESPONSE on an affine statistical
source is not that variation.

**Ledger:** PROVED LOCAL EI-02/03/04, exact forward
four-clock reconstruction and EI-LOOP on its calibrated
native family; PROVED LOCAL EI-05 source susceptibility
and first geometry correction; PROVED obstruction EI-06
with exact finite controls. PROVED LOCAL EI-03b
polynomial-precision real-cut recovery.
VERIFIED FINITE EI-04b aggregate inverse on the bounded
zero-seed fixed-window native family. OPEN: aggregate-only
inverse outside that finite certificate, noisy metric inversion,
metric/volume variational
field equation, selected signed macroscopic cancellation,
physical ER=EPR and pi normality. The next discriminating
task is deriving a common local action for the independently
reconstructed metric and causal stress, rather than treating
a successful invertible encoding as a gravitational law.
