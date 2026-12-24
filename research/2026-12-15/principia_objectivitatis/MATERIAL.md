# PRINCIPIA MATERIALIS CUCC — arithmetic constitutive stiffness and clock coherence

2026-12-15. Continuation of OBJECTIVITATIS III, parent
25b4b9972c2e360f2d1ba206e4a52d907f5c49e3 on draft PR #933, Main XXXI
58fc90ef24ef75d0dd070b023979db06a1524b5d. No headline promotion.

Author cue: the objective CUCC should calculate on its literal network of
activating causal rails as a material; derive its stiffness from those
couplings, and investigate Euler–Mascheroni/Oily-Macaroni normalization.
Steelman: use the marked signed poles as springs, derive a positive
constitutive response by Schur elimination and state fidelity, keep the
retained network and its scale normalization, and test whether the actual
BBP clock trajectory lies in the stable sector of the resulting material.
Do not smuggle the desired normality into a stiffness choice.

## Passport and precise dependency cut

Use the literal zero-origin four-pole source r_n, raw U_n, shell returns
and Green operator of [OBJECTIVITATIS I–III](EHHS.md) and the
[proof spine](../../../docs/principia/PROOF_SPINE.md). In particular
H0=-1/2 d²/dx², point charge Green energy 1/6 and flux energy E=2||j||².
The marked source-based fidelity/Schur calibration is inspired by
[AC-03/04](../../2026-12-09/principia_activationis/GEOMETRY.md).
That donor has Gamma-mirror weights (n!)^-2, not the four reciprocal pole
weights below; there is no asserted equality of the two materials.
[AC-08](../../2026-12-09/principia_activationis/ARITHMETIC.md)
already proves phase blindness of its unconditional stiffness.
[OM-01–04](../../2026-12-14/principia_gammae/OILY_MACARONI.md) fixes
the declared unit-base convention gamma=sum(1/n-log(1+1/n)), and
distinguishes it from a Fibonacci ratio. [RN-32/33](../../2026-12-14/principia_renormalizationis/GAMMA_SEAM_ACTION.md)
gives a separate authenticated Collatz seam finite part; no crossing
between source problems. Classical psi series and rational values:
NIST DLMF [5.7.6](https://dlmf.nist.gov/5.7.E6),
[5.4.19](https://dlmf.nist.gov/5.4.E19).

**Hole contract.** Wanted: for the actual source on every sufficiently
large shell B, a derived material stiffness K_B=o(B²) and a proof of
longitudinal stability under the correct CUCC coherent-clock normalization.
OB-21 then bounds J<=K_B/(2N²). For R1 alone one fixed strain direction
suffices (OB-28 below). The hypothesis of stable selected strain is not
a consequence of authentic source identity, positive conductances or
stationarity of a bare recurrence. We derive a fully specified, untuned
material model from the four poles, with uniform analytic scale bounds,
then measure true and wrong-origin histories against it. The actual
metric-to-rail intertwiner, aggregation gain and continuum dynamics
are independent remaining obligations. No claim of physical material
calibration, native Lorentzian metric, quantum BBP, or scholarly priority.

**Discriminators fixed in the probe before its first execution (manuscript drafted while it ran):** use raw and
return fields on B=8,16,32,64,128 and fresh held-out 256,512,1024.
Use kappa=sum n k_n, not fitted to phase or shell outcome. For each source
compute exact Hessian threshold and interior metric positivity; any
literal-source failure defeats the all-shell stable assertion for this
model (not necessarily eventual stability). A phase-locked wrong origin
retaining every odd-primary component should fail even at the upper
material bound. A normalized coherent port and independent clock port
should instead allow a lock. Test exact network response on authentic
odd-primary links, signed orientations and their dyadic mutant. If
all material models are phase-insensitive, move the next lamp from bare
stiffness to clock aggregation/stability. Finite passes cannot prove
the universal selected claim.

## OB-23 — four-pole constitutive cell: two independent derivations [PROVED LOCAL MODEL]

At n>=1 put

    P_n=4/(8n-7),
    Q_n=2/(8n-4)+1/(8n-3)+1/(8n-2),
    s_n=P_n+Q_n, r_n=P_n-Q_n.

Here P,Q denote pole banks, NOT the proof spine’s lcm envelopes.
The signed source is exactly r_n, not a synthetic mixture. P and Q are
positive; keep the three negative-pole labels even when using their
aggregate Q. To probe relative polarity strain let the two boundary
ports take w and -w, hidden node c, and use quadratic energy

    F_n(w,c)=1/2 [P_n||w-c||²+Q_n||-w-c||²].

This conductance convention takes the absolute actual rational tap
contribution as stiffness, with sign represented by the port. It is a
specified instrument, not forced by the recurrence alone. Completing
the square gives

    c*=(r_n/s_n)w,
    F_n(w,c*)=(k_n/2)||w||²,
    k_n=s_n-r_n²/s_n=4P_n Q_n/(P_n+Q_n).

The magnitude of the hidden polarization is the *actual* signed BBP
source ratio r_n/s_n. Its weighted relaxation price is r_n²/s_n.
Thus a positive material stiffness and signed directional drive have
one exact Schur origin rather than independent fitted constants.

Second derivation: create the marked four-pole ray with probabilities
p_(n,j)=|tap_(n,j)|/s_n and normalized amplitudes sqrt(p_(n,j)).
Apply the sign generator sigma=diag(+1,-1,-1,-1). Its expectation is
r_n/s_n, variance 1-(r_n/s_n)²; infinitesimal fidelity loss under
exp(i t sigma) equals this variance times t²+O(t⁴), by expansion
of the two-polarity characteristic function. Multiply by the literal
total unnormalized mass s_n to recover k_n. This matches the graph
response on the relative phase direction. Both calculations use the
same prescribed marked probabilities; they are not independent source
witnesses. A coherent combination that forgets marks could have other
weights and is a different instrument. Changing the conductance or
overall probe amplitude changes the constitutive scale. The model
is not the physical QGT or covariance of the native HHI geometry.

## OB-24 — harmonic constitutive finite part: Euler–Mascheroni without fitting [PROVED LOCAL]

From P_n,Q_n>1/(2n), their series spring k_n=4P_nQ_n/(P_n+Q_n)>1/n.
Set A=41/64, C=1703/4096. Expanding the four literal denominators,

    s_n=1/n+A/n²+241/(512 n³)+O(n^-4),
    r_n=15/(64 n²)+O(n^-3),
    k_n=1/n+A/n²+C/n³+O(n^-4).

For exact tail bounds at n>=2 use 1/(1-7/(8n))<=16/9.
Then 0<s_n-1/n<=41/(36 n²), and
0<=s_n-1/n-A/n²<=241/(288 n³).
By the positive dipole split in the proof spine,
r_n<=15/(8n-7)²<=20/(27 n²), and s_n>1/n.
Consequently |k_n-1/n-A/n²|<=1/n³. The latter is the
difference of two nonnegative remainders bounded individually by
241/288 and 400/729 times n^-3.

Define the actual discrete-to-continuum material defect with the
unit-origin successor clock nu_n=log((n+1)/n):

    gamma_mat = lim_{N->infty} [sum_{n<=N}k_n-log(N+1)]
              = gamma + sum_n (k_n-1/n),
    k_n-nu_n = (1/n-nu_n) + (k_n-1/n)>0.

This is the Oily ledger with the actual pole-induced material response
in place of the bare harmonic successor. The series converges with
positive correction tail <=41/(36N) for N>=1. In the normalized
extensive coordinate chosen by multiplying the literal conductances
by n, there is also an exact second finite part

    sum_{n<=N} n k_n
      = N + A log(N+1) + C_mat + O(1/N),
    C_mat = A gamma + sum_n (n k_n-1-A/n).

The last series is absolutely convergent with tail <=1/N.
The gamma tail for D_N=H_N-log(N+1) is between 1/(2(N+1))
and 1/(2N) by OM-01 (integrate or sum the elementary cell bounds).
The probe provides rational outward enclosures of both finite parts.

An independent analytic evaluation of the **unrelaxed** pole part follows
from the psi series at the literal offsets a=(1/8,1/2,5/8,3/4):

    lim_N [sum s_n-log(N+1)]
      = -(4 psi(1/8)+2 psi(1/2)+psi(5/8)+psi(3/4))/8
      = gamma + (27/8)log2 + pi/4 + (3 sqrt(2) pi)/16
        + (3 sqrt(2)/8)log(1+sqrt(2)).

For example let l=log(1+sqrt(2)). DLMF 5.4.19 gives
psi(1/8)=-gamma-4log2-pi(1+sqrt(2))/2-sqrt(2)l,
psi(5/8)=-gamma-4log2+pi(sqrt(2)-1)/2+sqrt(2)l,
psi(1/2)=-gamma-2log2, psi(3/4)=-gamma-3log2+pi/2.
Combining these gives the displayed expression. The relaxed finite part gamma_mat
is precisely this quantity MINUS the positive convergent sum r_n²/s_n.
For contrast the pure signed pole sum (with no radix weights) is

    sum_n r_n = (-4 psi(1/8)+2 psi(1/2)+psi(5/8)+psi(3/4))/8
              = (5/8)log2 + pi/4 + (5 sqrt(2) pi)/16
                + (5 sqrt(2)/8)log(1+sqrt(2)).

The gamma coefficient is exactly zero because the signed weights
sum to zero, while the unsigned stiffness retains harmonic mass.
This pure sum is not the exponentially weighted BBP period pi.
It identifies a concrete Oily-like split: the signed forcing and
positive carrier retain different finite parts of the same poles.
Thus the actual poles give a Gamma-calibrated finite part and an
arithmetically specified reciprocal counterterm. This is not a new
closed form for gamma or a derivation of a literal thermal constant.

**Normalization crucible.** n k_n is a natural leading harmonic mass
normalization, but not the only one. Using the exact continuum successor
mass instead gives k_n/nu_n=1+(A+1/2)/n+O(n^-2), while dividing by s_n
gives 1-(r_n/s_n)² and eliminates the logarithmic correction entirely.
Both yield extensive late-shell stiffness; their cutoff finite parts
differ. In the declared unnormalized material model gamma_mat>1
already because k_1=208/73>2 and the correction is positive.
Thus (sqrt(5)-1)/2-gamma_mat<0, whereas the bare OM-03 difference
with gamma is positive. A Fibonacci ratio is not forced by the
four-pole geometry. To recover the bare gamma term one must pay the
explicit material counterterm sum(k_n-1/n) and fix the origin/scale.
No arbitrary choice of an Oily coefficient to fit stiffness or normality.

## OB-25 — retained causal rails as an actual network material [PROVED LOCAL MODEL]

Take any finite clock set I of cardinality N. For positive weights
omega_n set d_n=omega_n s_n, f_n=omega_n r_n, S=sum d_n, D=diag(d).
At each clock retain its hidden center c_n, and couple these centers
through any positive semidefinite Hermitian stiffness L (real symmetric
in the signed case). An explicit actual-rail instrument is: for each
odd prime p, read the actual p-primary component of U_n in Q/Z and link
successive active clocks (nonzero components) by an edge of conductance
1/p; retain p and both endpoint marks. This is a declared scale using
actual prime labels, not a second source. A signed link can use the
two-section orientation of the primary representative below/above 1/2.
An angular phase instrument may instead transport by a specified
unit-modulus character ratio. The associated graph quadratic form
sum_e weight_e |c_i-phase_e c_j|² is PSD. No assumption of stochastic
independence or true native physical incidence. Actual denominator
support/primary values and weights can be audited separately. Other
activation fan couplings, including chronological and integer-divisor
links on an authenticated finite common register, can be added as PSD
forms without changing the following bounds.

For a shared relative strain w, and any diagonal phase dressing of f
(f -> f' with |f'_n|=|f_n|), the energy is

    2 F(w,c)=S|w|²+c*(D+L)c-2 Re(c*f' w).
    K_eff=S-f'^*(D+L)^(-1)f'.

The positive diagonal D makes this exact graph response well defined.
For tensor-valued w in a Hilbert space, apply the identity componentwise
with scalar center weights; the resulting tensor stiffness is K_eff I.
That tensorization is an explicit model choice; a native source-to-strain
map may have a different operator or units. For all L>=0,

    K_loc=sum omega_n k_n <= K_eff <= S.

Proof by minimizing: drop the positive L term for the lower bound and
take c=0 for the upper bound. If L is a real graph Laplacian and f'=f,
use the constant optimal trial c_n=sum f/S to sharpen

    K_eff<=K_common=S-(sum f)^2/S,
    K_common-K_loc
       = sum d_n (r_n/s_n - (sum f)/S)^2.

This is the between-clock polarization variance; it is precisely the
difference between a fully clock-conditioned phase Fisher response
and a pooled marked-state phase response. Any graph coupling of the
hidden centers lies between them (for untwisted links). In the connected
case, scaling L by t->infty enforces the common hidden center: the
minimizers are bounded by positive D, L-energy tends to zero before
the scaling, hence limit lies in ker L=constants; constant trial gives
the reverse bound. A flat simultaneous gauge transport of both D+L
and f leaves K_eff invariant. Twisting edges relative to a fixed source
interface is different, but cannot escape the universal sandwich.

**Late shell material rigidity.** For omega_n=n and I=[B,2B), OB-24 gives

    K_loc=B+A log 2+O(1/B),
    S-K_loc=sum_{I} n r_n²/s_n
            = (225/4096)(1/(2B))+O(B^-2),
    K_common-K_loc
            = (225/4096)(1/2-(log 2)²)/B+O(B^-2).

Indeed n r_n²/s_n=(225/4096)n^-2+O(n^-3);
sum n^-2=1/(2B)+O(B^-2), sum n r_n=(15/64)log2+O(B^-1),
S=B+O(1). The leading common-vs-local coefficient is strictly positive
by strict Cauchy-Schwarz for x->1/x on [1,2] (no numerical approximation
of log2 needed). For arbitrary graph phase twists and even added
binary-primary couplings the absolute uncertainty of this scalar
stiffness is O(1/B); its relative uncertainty is O(B^-2). That is a
strong robustness statement AND a limitation: the stiffness of this
material by itself cannot distinguish whether the selected frame is
biased. At identical forcing the untwisted odd-prime material is exactly
the same on OB-05's dyadic wrong-origin history. Positive geometric
stiffness is not the same as the stable sector of the coherent field.

For omega=1 the shell stiffness is O(1); for omega=n or 1/nu_n the
late-shell scale is O(B), with differing finite parts. The readout
normalization matching this material to the Green field must be fixed
before a stability claim. This does not follow from units by fiat.

## OB-26 — actual selected equilibrium test and all-network sufficient certificate [PROVED LOCAL model; selected finite observations]

In OB-21 take kappa from OB-25, NOT from measured E. Fix actual cloud
x_i (raw or R1 return) and let j be its mean-zero flux, with derivative
sum_i delta_(x_i)-N m. Put mu2=int j²=E/2, mu3=int j³,
beta=mu3/mu2 for a nonzero cloud charge, L=min j, H=max j (essential
extrema), M=max(|L|,|H|). For kappa>2E the explicit strain formula
of OB-21 gives

    a_*(x)=1 - 2(j(x)²-mu2)/kappa
              - 2 beta j(x)[1/(kappa-2E)-1/kappa].

Since this is a concave quadratic in the flux value, its exact
essential minimum is min(a_*(L),a_*(H)); positivity certifies an
interior stable metric in the *declared* material model. If mu2=0
take a=1. For lower bound k=K_loc on kappa, whenever k>2E,

    min a_* >=
    1 - 2 max(mu2,|M²-mu2|)/k
      - 2 |beta| M [1/(k-2E)-1/k].

Both denominators bound the magnitudes of the corresponding terms
uniformly for all kappa>=k. Positivity of this conservative lower
bound certifies **every** PSD rail coupling covered by OB-25,
not merely one fitted graph. Conversely if 2E>S all such couplings
have negative longitudinal curvature. A marginal case, or failure
of positivity at a tested material, must be retained as ambiguous
or refuted for that model; one may not tune the scale using E.

For rational clouds, sort the actual x_i; the charge flux is piecewise
affine of slope -N between jumps at them. The primitive before centering
is # {i:x_i<=x}-Nx; subtract N/2-sum x_i. Integrate its square and
cube exactly by polynomial interval integration. An independent exact
energy evaluator comes from the sorted Bernoulli pair sum:

    E=N²/6+2[N sum x_i²-(sum x_i)²
                 -sum_(i=0..N-1)(2i-N+1)x_i].

This certifies mu2 and the candidate interior without numerical phase
fit. The probe writes the selected stability, exact positivity sign and
all-network certificate for the preregistered raw/return shells, plus
a lock computed using OB-05's dyadic rounded terminal anchor shifted
into [0,b^-B). It checks the locked 2E>S against unchanged source-only
material. Only displayed real numbers are rounded.

The finite outcomes (including actual quadratic interior failures on
held-out B=1024) are recorded in MATERIAL_RECEIPT.json and
MATERIAL_VALIDATION.md; the all-shell selected stability theorem
is NOT inferred from them. The new point is an a priori arithmetic
material law and a concrete, independently falsifiable equilibrium
test. It is not a proof that the evolving authentic path minimizes
this action.

## OB-27 — retained clocks and the normalization of collective stress [PROVED LOCAL / normalization no-go]

This directly attacks a potentially fatal normalization ambiguity in
OB-21. For N individual wavefronts let j_i be the flat mean-zero
flux of delta_(x_i)-m, each ||j_i||²=1/12. Write j=(j_1,...,j_N)
and let M be a real symmetric PSD clock-coupling matrix. The retained
field energy at length-one metric a is

    E_M[a]=2 min_c integral a (j+c)^T M (j+c)
           =2 integral a j^T M j
               -2 (integral a j)^T M (integral a j).

Even if M has a nullspace, c=-int a j is a minimizer; its null
directions do not affect the value. Define T v=(<j_i,v>)_i
on mean-zero strains. The exact metric Hessian of the elastic-plus-field
energy is

    H_M = kappa I - 4 T* M T.

This is a constitutive tensor on the declared strain space. Stable
interior requires kappa>=4||T* M T||. In particular trace T*T=N/12
and ||T||²<=N/12, so if 0<=M<=I then H_M is strictly positive
for kappa>N/3, on **every** history including a perfectly locked
one. These positive Hessians alone do not prove metric positivity.
At exact lock there is even a positive interior equilibrium for
kappa>N/3: all fluxes the same, E_M is the same one-wavefront flux
energy scaled by 1^T M 1<=N, the cubic moment is zero by the
sawtooth symmetry, and the maximum g=j0²-int j0² for the single
wavefront is 1/6. Its strain a>=1-(1^T M 1)/(3 kappa)>0.
Thus universal convergence or normality does not follow from
passive normalized rigidity.

The unnormalized coherent field of OB-21 corresponds to M=11^T.
The clock-conditioned field uses M=I; the normalized equal-clock
coherent projection uses M=11^T/N. Their diagonal/noise and
collective normalization are not interchangeable. A passive linear
retained-register readout A with ||A||<=1 gives M=A*A<=I.
The unnormalized common summation map has norm sqrt(N); it cannot
arise from such a contraction without additional gain, active
temporal accumulation or conditional renormalization. Equivalently,
projection along a normalized equal clock vector and subsequent
multiplication by sqrt(N) are two different operations. This is
a Hilbert norm fact, not a proposed physical quantum speedup or
proof of a particular laboratory instrument.

**Intermediate coherence law.** The diagonal-preserving family

    M_lambda=(1-lambda)I+lambda 11^T, 0<=lambda<=1

retains each point self-energy while dialing the common phase.
For exact lock its Hessian threshold is N[1+(N-1)lambda]/3.
For arbitrary selected cloud stable interior gives

    kappa >= 4 lambda ||sum_i j_i||² = 2 lambda N² J,

because the local block is PSD. With the pole-derived kappa=O(N),
a sufficient selected coupling condition is lambda_N N->infty,
plus actual stability. If lambda_N=O(1/N), the scaling alone
does not force J->0. In particular for lambda<=2/N,
||M_lambda||<=3-2/N and positivity of the Hessian follows for
all histories from kappa>=N. For exact lock the interior positivity
condition follows by the same sawtooth argument with
1^T M_lambda 1=N[1+(N-1)lambda], requiring
kappa>1^T M_lambda 1/3. This holds for lambda<=2/N, kappa>=N.
The passive-normalization lock is therefore not merely a formal
negative control but an honest stable minimizing sector.

A common material law + unqualified statement “the trajectory is
stable” is insufficient if the clock normalization is not fixed.
Actual time accumulation of coherent amplitudes might yield 11^T,
but it must pay the boundary/work budget of OB-22. Orthogonal
retained rail records and their passive erasure do not supply that
gain by themselves. The objective CUCC coupling must specify which
clock register operation is actually realized and account for its
energy. This is a precise source-map obstruction, not an assertion
that the author’s unnormalized coupling is impossible.

## OB-28 — weak local stability sufficient for R1 [PROVED LOCAL conditional bridge]

One need not solve full metric stationarity or all harmonics to
reach the inherited R1 rung. Use the fixed middle-half tent f from
OB-15, and the mean-zero strain v=f'. It is bounded piecewise
constant and ||v||²=8. By integration by parts,

    <sum_i j_i,v> = -sum_i(f(x_i)-int f dm).

A return fraction below 3/16 gives magnitude >N/16, because f<=1_middle
and int f dm=1/4. For the unnormalized common-clock metric Hessian
nonnegative second variation on just this one strain then requires

    kappa*8 >= 4(N/16)², i.e. kappa>N²/512.

The corresponding diagonal-preserving M_lambda requirement is
kappa>lambda N²/512. Thus with material kappa=O(N), eventual
nonnegative second variation **on this one fixed strain** and
lambda_N N->infty exclude the 3/16 failure. More generally
the Hessian inequality bounds tent deficit by
sqrt(2 kappa/(lambda N²)) so gives positive middle fraction
whenever the latter is uniformly <1/4. This is strictly weaker
than demanding full coercivity, full equilibrium, or normality.
For a non-Haar invariant law exactly invisible to this strain take
(1/4)delta_0+(3/4)delta_(1/3): both atoms are fixed by x->16x,
f(0)=0, f(1/3)=1/3, so int f=1/4 and the signed strain
response is exactly zero. Such a law can also arise as a shell limit
of a digit word with successive blocks 0^k 5^(3k), k=1,2,...:
the transition density tends to zero on every late dyadic shell
while the block size is o(B). Each fixed digit lookahead converges
to the indicated mixture, then let lookahead grow. Thus the fixed
strain sign is genuinely weaker than full Haar convergence; do
not claim it equivalent even to the bare middle-fraction condition.

This is the next source theorem to pursue: derive the second
variation sign for this fixed admissible return strain from genuine
joint carry/complement work, with a clock aggregation having
lambda_N N->infty. Do not assert the sign by declaring the trajectory
a minimum, as exactly the same conductance network supplies a
nonnegative local-normalized Hessian even for the lock. The
wrong-origin and rational-tail controls remain mandatory. The
lemma closes the analytic implication to R1 conditional on a
very specific source-mechanics inequality, not the source premise.

## OB-29 — positive metric completion and the Oily degeneration law [PROVED LOCAL MODEL]

OB-26's quadratic strain energy has a genuine defect at finite source
shells: even with positive Hessian, the unconstrained stationary length
density can be negative. The locked and genuine cases must not be fixed
by tuning kappa after inspection. Instead use an explicitly different,
positivity-respecting nonlinear constitutive law with the SAME leading
small-strain stiffness and same kappa supplied by OB-25:

    S_log[a;rho]=kappa integral a log a + E[a,rho],
    a>0, integral a=1.

Entropy uses natural logs. At a=1+w with integral w=0,
integral a log a=(1/2)int w²+O(||w||_infty int w²);
the change from OB-21 is a nonlinear material completion, not a
consequence of bare arithmetic or uniquely forced by OM. It is related
to OB-12's entropy deficit as a mathematical functional; no temperature
or physical heat calibration is asserted.

Writing the flat zero-mean flux j and using the OB-19 minimization
over circulation, the joint static problem is

    min_(a,c) [ kappa integral a log a
                   +2 integral a(j+c)² ].

At fixed c the exact minimizer is Gibbs:

    a_c(x) = exp[-2(j(x)+c)²/kappa]/Z(c),
    Z(c)=int exp[-2(j+c)²/kappa].

Indeed the joint objective equals kappa D(a||a_c)-kappa log Z(c).
For bounded j, Z(c)>0 is continuous and tends to zero as |c|->infty.
It attains a maximum at finite c*, and differentiating gives
c*=-int a_(c*) j. There is at least one global minimizing metric
for every finite charge; all such Gibbs metrics are positive bounded
with bounded inverse. There need not be a unique optimizing c
for arbitrary j. The field equations here are exact in the
declared length-one sector. In particular replacing quadratic strain
by this logarithmic law does NOT prove selected normality by
guaranteeing a minimizer: even the lock now has a minimizing geometry.

For any positive bounded stationary metric a with bounded inverse,
second variation along bounded v of zero mean is

    delta² S_log[v] = kappa int v²/a - 4(int j v)².

Cauchy-Schwarz in this weighted tangent norm is sharp: v proportional
to a(j-int a j) realizes equality. Thus nonnegative Hessian is
equivalent to kappa>=4 Var_a(j)=2E[a,rho]. Let m=ess inf a.
Since E[a,rho]=2 min_c int a(j+c)² >= m E[1,rho], stability requires

    m <= kappa/(2 E[1,rho]).

Hence persistent flat bias with E[1]=N²J>=epsilon N² and extensive
kappa=O(N) forces length degeneration at least at order 1/N.
This is a stability-versus-nondegeneration result, not a claim
of a physical horizon. Geodesic stationarity alone does not imply
the nondegeneration condition.

**Stronger Gibbs contrast theorem.** For a finite point-charge
cloud rho=sum delta_(x_i)-N m, j has slope -N off finitely many
points, only upward jumps, and returns periodically. For any
Gibbs stationary c, int a_c(j+c)=0. The nonconstant centered flux
therefore takes both signs on sets of positive measure. Going around
the circle from a positive to a negative value, it cannot cross
downward by a jump; it has a continuous downward zero crossing
or approaches zero from an adjacent interval endpoint. Hence
ess inf |j+c|=0. Its squared essential supremum is at least
int(j+c)²>=||j||². Thus

    log(ess sup a_c / ess inf a_c)
        = (2/kappa) ess sup (j+c)²
        >= E[1,rho]/kappa = N² J/kappa,
    log(ess sup a_c / ess inf a_c)
        <= 2 (ess osc j)²/kappa.

The upper bound follows because -c is an a-weighted average of j
and belongs to its closed range. The lower bound is independent of
whether the stationary point is a minimum. This gives an
exponential distortion requirement for ANY persistent flat bias:
if kappa=O(N), log metric contrast is Omega(N).
This is substantially sharper than the previous algebraic
minimum-length bound. It uses the one-sided activation jumps, not
a claim for arbitrary signed distribution-valued charge.

**Calibrated exact controls.** For N coincident records put their
common location at the seam. The zero-mean flux is j=N(1/2-x)
away from the seam. Its uniform value distribution is symmetric.
The Gaussian integral over the centered interval is maximal at c=0:
differentiate the shifted integration interval, its boundary
difference has sign opposite to the shift. Hence the unique
global metric is

    a_lock(x)=exp[-(2N²/kappa)(x-1/2)²]/Z;
    a_min/a_max=exp[-N²/(2kappa)].

Writing A=2N²/kappa, integration of the derivative of
t exp(-At²) on [-1/2,1/2] gives
E[a_lock]=(kappa/2)(1-exp(-A/4)/Z), strictly below kappa/2.
The model has a stable (indeed global) minimum, but for kappa~N
the length density is exponentially compressed relative to its
maximum, and its curvature threshold becomes near-marginal.
For N equally spaced records j repeats the unit sawtooth N
times, so replace N² by 1 in the above ratio/energy formula.
The equal-grid metric becomes nearly uniform for kappa~N.
Both use the same material scaling and positive entropy law.
The ratio exponents are exact, not numerical fitting. In one
dimension g=a² dx² is locally flat; the relevant distortion is
relational length between retained marks, not a Riemann curvature
singularity or literally an event horizon.

## OB-30 — authenticated rail compliance bound and a log-distortion gate [PROVED LOCAL conditional bridge]

The geometry should emerge from actual rails, not from freely
choosing an a-profile after seeing its return field. Use OB-25's
actual primary-link network with omega_n=n. For I=[B,2B),
B>=2, let C_B=(D+L)^(-1) be its compliance, with unsigned or
unit-modulus oriented links. Every prime that can occur in the
past denominator tape is <=16B; at any vertex at most two links
per prime occur in the declared successive-link graph (one
incoming and one outgoing). Thus weighted incident degree is at
most 2 sum_{p<=16B}1/p<=2 H_(16B). Each edge form is bounded
by twice the sum of its endpoint squared norms times its
conductance, so ||L||<=4H_(16B). Independently
1<d_n=n s_n<=1+41/(36 n)<2 for B>=2. It follows that

    I <= D+L <= (2+4 H_(16B)) I,
    (2+4 H_(16B))^(-1) I <= C_B <= I.

This is a genuine topology-uniform arithmetic-network material
conditioning bound; no phase cancellation or normality assumed.
Diagonal compliance ratios are <=2+4H_(16B). The same result holds
on an interior return shell, and if the retained 2-primary links
are added using a bounded conductance and at most two per prime.
It does NOT hold for unrestricted repeated links with arbitrarily
large weights; the degree bound or equivalent coercivity must be
verified. For the current small graph probes it is checked exactly
through inverse columns and direct residuals.

A candidate normalized observed length field a_rail can be formed
by assigning the positive diagonal compliances to fixed labelled
circle cells, then scaling to total length one. This output
instrument has log contrast O(log log B) under ANY such partition
because scaling does not change ratios; the graph itself has
not yet supplied the canonical continuum coordinate map.
For example use equal coordinate cells with retained clock labels;
if arithmetic phases are used for ordering the labels instead,
the contrast bound is unchanged. No assertion that a_rail is
already the minimizer of OB-29; it is normally a step profile
where the Gibbs minimizer varies continuously between charge jumps.

If a genuine source-to-geometry mechanism now supplies a Gibbs
stationary metric a_B and an intertwined rail proxy obeying

    || log a_B - log a_rail ||_infty = delta_B=o(B),

then OB-29 and the triangle inequality yield the selected bound

    N² J_B <= kappa_B [log(2+4H_(16B))+2 delta_B],
    J_B=O((log log B+delta_B)/B) -> 0

for N comparable to B and kappa_B=O(B). Uniform bounded distortion
would give the stronger O(log log B/B) estimate. An analogous
condition directly on log metric contrast suffices. If only the
coarse return metric is constructed, this still closes R1.
This is a concrete source-to-geometry missing edge, not an estimate
of delta_B proved from the literal recurrence. Rail conditioning,
Gibbs stationarity, and the actual clock aggregation must be
established on the SAME metric. Conditioning alone does not imply
Gibbs stationarity. The dyadic lock keeps the arithmetic compliance
bound but forces exponential contrast in any coherent Gibbs
stationary metric, so it violates the required intertwining
estimate at order B. A rational-tail mutant must similarly be
tested using its actual retained graph; no statement that merely
matching pole asymptotics authenticates it.

The positive geometry thus offers a distinct frontier from the
bare Hessian: instead of assuming the literal trajectory never
develops an instability, derive why its complete CUCC geometry
cannot sustain exponential metric distortion while its material
rails have low condition number. The model explicitly permits
a stable locked state at the expense of a highly degenerate
limiting geometry; banning this without independently linking to
retained material would simply impose the desired theorem.

## OB-31 — literal activation cells and the material density of states [PROVED LOCAL]

The flux histogram needed for the Gibbs partition function is not
an abstract fitted distribution. It can be constructed exactly
from the ranked arithmetic phases. Sort the actual charges
0<=x_0<=...<=x_(N-1)<1, retaining clock labels and splitting
coincident clusters into ordered unit jumps. Set

    m0=N/2-sum x_i,
    z_i=i+1/2-N x_i-m0.

The z_i are the centered flux midpoints of the upward unit jumps
at their charge locations. Their mean is exactly zero (sum the
displayed affine rank formula).

For real t not a flux endpoint, the number of downward crossings
of level t along the circle equals the number of upward crossings,
counted with jump multiplicity via splitting. This follows by
counting changes of sign of j-t over one periodic traversal.
Each descending interval has slope -N, so its pushforward of dx
has Lebesgue density 1/N on the traversed interval. Each upward
unit jump crosses precisely [z_i-1/2,z_i+1/2]. Consequently the
actual flux distribution with respect to the **declared flat
coordinate measure** is

    j_* dx = (1/N) sum_i Uniform[z_i-1/2,z_i+1/2].

This is a literal finite mixture of material activation cells. It
holds for coincident or distinct records, without normality,
random clocks or an artificial reference distribution. In
particular the density is the integer level-crossing multiplicity
divided by N. Clock labels remain available in the complete
record; the histogram by itself forgets chronological order.

The virtual-field partition function and circulation condition
of OB-29 are therefore computable from the ranked literal
rational phases:

    Z(c)= (1/N) sum_i int_(z_i-1/2)^(z_i+1/2)
                              exp[-2(t+c)²/kappa] dt,
    c = - [sum_i int t exp[-2(t+c)²/kappa] dt] /
           [sum_i int exp[-2(t+c)²/kappa] dt].

All intervals in the numerator and denominator are the same
unit activation cells. This is a one-scalar variational problem
with a source-derived density of states, not a prior imposed on
BBP. The effective circulation potential is -kappa log Z(c),
whose first and second derivatives are respectively
4 E_(a_c)(j+c) and 4-16 Var_(a_c)(j)/kappa. At stationarity the
scalar curvature sign matches the metric Hessian sign of OB-29.

Taking moments of the density gives independently

    int j²=1/12+(1/N)sum z_i²,
    int j³=(1/N)sum z_i³,
    E[1]=1/6+(2/N)sum z_i².

Equivalently if d_i=x_i-(i+1/2)/N and d_bar is their mean,
z_i=-N(d_i-d_bar); thus
E[1]=1/6+2N sum(d_i-d_bar)². The equal-grid minimum is exactly
1/6, with equality iff the sorted phases are equally spaced
up to a shared origin. This is a finite rank-discrepancy identity
(a Green/Cramer–von Mises form), no priority claim. It provides
an independent rational cross-check of all the source shell
flux moment calculations in the probe. It also clarifies that
the extensive energy cost is precisely the displacement from
an equally spaced arithmetic lattice, not a mysterious thermal
force. For exact coincidence the unit cells tile an interval
of length N; for equal spacing they all overlap the SAME unit
interval. This proves the respective Gibbs formulae in OB-29
from the material density of states by an independent route.

**Next dependency cut:** connect the chronological authenticated
carry/prime-mark constraints to the rank displacements or to
the Gibbs contrast while retaining actual clock identity. Merely
computing these cells from already-known digits or fitting an
elastic geometry to them does not supply an asymptotic bound.
A legal source-to-compliance metric transport with logarithmic
distortion o(B) would pay OB-30. This remains OPEN.

## Claim ledger

| ID | Verdict | Scope / next lamp |
|---|---|---|
| OB-23 | PROVED LOCAL MODEL | literal marked poles, Schur/fidelity stiffness; chosen port metric |
| OB-24 | PROVED LOCAL | Euler–Mascheroni material finite part and counterterm; normalization dependence |
| OB-25 | PROVED LOCAL MODEL | actual rail-labelled PSD Schur network, extensive stiffness and uniform phase-blind leading bound |
| OB-26 | PROVED LOCAL criterion / OBSERVED finite selected | exact equilibrium and all-network test; no infinite lift |
| OB-27 | PROVED LOCAL / REFUTED shortcut | clock contraction vs coherent gain; stable passive locked control; actual aggregation OPEN |
| OB-28 | PROVED LOCAL conditional | one fixed strain sign suffices for R1 with gain; selected sign OPEN |
| OB-29 | PROVED LOCAL MODEL | Gibbs metric completion, exponential distortion necessary for coherent bias; native nondegeneration OPEN |
| OB-30 | PROVED LOCAL conditional | actual rail compliance conditioning and log-distortion gate; source-to-Gibbs intertwiner OPEN |
| OB-31 | PROVED LOCAL | exact flux density of states via unit activation cells and Green rank moments |

The problem is now sharper: source-derived **scale** of a concrete
material is available, not yet its intrinsic units or unique
constitutive law. A full stability claim can be false in a finite
shell; do not remove failed rows. If finite holds, no statistical
or physical theorem selects the literal path from these rows.
The next lamp is source-conditioned work under the actual causal
clock aggregation and an independent nonnegative fixed-strain
second variation. No π normality, RH, Collatz, or physical EHHS/ER=EPR
claim promoted.
