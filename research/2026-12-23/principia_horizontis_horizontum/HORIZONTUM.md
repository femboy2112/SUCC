# PRINCIPIA HORIZONTIS HORIZONTUM
## Triangular horizon transport, square-clock two-rail rigidity and retained work

2026-12-23. Additive research on #1010 COHAERENTIAE TRANSVERSAE,
remote head b1dcf2165cdb9bc2bb9960fb2c6ed26ba77402bb, tree
f1f46c30963e3e752ffc9d25434ae8a9a209a15d.
Native near-window rigidity proved in a precise micro-transport sense;
cofinal coherent energy remains OPEN. No external RH proof or nontrivial
zero coordinates used. No merger of sibling branches, canonical-ledger
change, license, tag or release.

## 0. Hole contract and source passport

Question: does a moving finite observer's horizon of its own horizon
force the signed near-window cancellation left in TR-04?

Target: retain the actual Pascal prime-power measure, both boundary charges,
triangular cross term, square timing, finite cutoff, origin, and unobserved
future. Establish a native two-rail approximation to each square-clock
horizon step, with summable squared defect under every critical-plus
scale price, then separate the remaining coherent cross-step work from
a proved estimate. The weaker microscopic claim is not RH: a smooth
power mutation has the same subpolynomial step estimates and jump
quadratic variation but can introduce a forbidden cofinal energy mode.

Dependency: TP actual integer Pascal rows -> CO prime clock and completed
Mellin/pole transport -> AC signed adjacent aperture -> TR critical
reciprocal Haar Gram and cofinal local energy -> HH triangular edge
transport -> (OPEN) signed cumulative work control -> local energy.
No new poles or analytic continuation asserted here; the completion,
Gamma/pole accounting, fake-six and matched non-Euler controls remain
CO/TP/AC provenance. We do not identify the resulting Hilbert form with a
positive Weil form or actual physical stress.

Pinned sources:
- [TP-01/02](../principia_trianguli_pascaliani/PASCAL.md): literal Pascal
  cells, Kummer words, prefix GCD and birth tensor.
- [CO](../principia_completionis_ordinalis/COMPLETION.md): actual LCM
  history, pole and origin completion, PNT, hostile matched controls.
- [AC](../principia_aperturae_criticae/CRITICAE.md): adjacent aperture,
  Euler moment, square samples, sister Oily conductor and binary carry.
- [TR-01--06](../principia_cohaerentiae_transversae/TRANSVERSAE.md):
  actual centered source, balanced rounded pulses, rank-one cutoff,
  local block energy and smooth countermodel. Sister #966 and #1009
  provenance is pinned there; no new identity with BBP phase or EHHS.
- Classical Chebyshev/PNT and RH criterion: [DLMF 25.16](https://dlmf.nist.gov/25.16),
  zeta completion [25.4](https://dlmf.nist.gov/25.4). Only Chebyshev's
  elementary O(x) bound needed for HH-06. All other new formulas below
  follow from exact finite integration, elementary binomial counts and
  inequalities. No priority claim for generic Haar or bounded-variation
  facts. Repository status [RH_HANDOFF](../../../docs/RH_HANDOFF.md).

Preregistered controls: zero width => exactly zero; reverse triangle
orientation => failure; both signed cross signs occur, so no universal sign;
fake six changes marks, not geometry; true Pascal, sieve, independent LCM
clocks agree; rational endpoints and held-out later square windows;
finite cutoff corrected, not replaced by complete energy; hostile smooth
power persists even with exact jump quadratic variation. Pass means
finite identity or interval consistency, not a universal bound. Proofs
are below, not extrapolated numerical outputs. Next lamp is actual
signed inter-step work, not more checks of a geometric kernel.

## HH-01. Horizon cocycle and exact triangular contraction [PROVED]

Use TR's H = L²([1,infinity),x^-2 dx),
h_n(x)=1_(x>=n)-2 1_(x>=2n), K(n,m)=<h_n,h_m>.
The actual source dmu=sum_(n>=2) Lambda(n)delta_n - dx - delta_1,
R(x)=psi(x)-x on x>=1, zero before. All restrictions below use (L,U],
so the origin at 1 remains separately retained, not retested as a prime.
Write F_(L,U]=int_(L,U] h_n dmu(n) and F_B=F_(B,2B].
Finite bounded supports permit Bochner integration, and exact additivity
gives for B>=1, 0<=d<=B:

    F_(B+d)-F_B = F_(2B,2B+2d] - F_(B,B+d] = Evec - Avec. (1)

Even for larger displacement the oriented telescoping relation holds,
but we use d<=B for ordered, nonoverlapping source bands.

Let alpha and beta be pushbacks of the two signed measures onto (0,d],
alpha((0,t])=R(B+t)-R(B), beta((0,t])=R(2B+2t)-R(2B).
Use A(t),E(t) for these cumulative functions, A=A(d), E=E(d).
Neither is a positive probability. Their signed atom/linear parts are
the actual departing and entering Pascal history. For u,v in (0,d],

    K(B+u,2(B+v)) = (u-v)_+ / ((B+u)(B+v)).              (2)

In particular equal relative clocks have zero coupling, not maximum
coupling. Expand (2) as int_v^u dt/(B+t)^2 if v<u and zero otherwise.
Fubini for finite signed measures proves the exact one-dimensional
cross-horizon contraction:

    C=<Avec,Evec>
     = int_0^d [A-A(t)] E(t) dt/(B+t)^2.                 (3)

The prefix/suffix orientation is forced (departing suffix times entering
prefix); endpoint atoms on u=v have zero contribution. The triangle
does not determine the sign of C. Actual receipts contain both signs.
The signed mean/continuum subtraction is included in A(t),E(t).
Replacing either by unsigned prime counts destroys this exact relation.

## HH-02. Complete transport energy, endpoint and cutoff [PROVED]

On x in the seven successive intervals before B, [B,B+d),
[B+d,2B), [2B,2(B+d)), [2(B+d),4B), [4B,4(B+d)), after 4(B+d),
the response Delta=Evec-Avec is respectively
0, -A(x-B), -A, E(x/2-B)+2A(x/2-B)-A, A+E,
A+E-2E(x/4-B), A-E. Empty intervals are harmless.
Use t=x-B, x/2-B, x/4-B as appropriate and w(t)=(B+t)^-2.
Integrating the squares yields the fully positive completed energy

    ||Delta||² =
      int_0^d A(t)² w(t)dt
      + A² [1/(B+d)-1/(2B)]
      + (1/2) int_0^d (E(t)+2A(t)-A)² w(t)dt
      + (A+E)² [1/(2(B+d))-1/(4B)]
      + (1/4) int_0^d (A+E-2E(t))² w(t)dt
      + (A-E)²/[4(B+d)].                               (4)

No cancellation of endpoint debt is presumed. For X>=4(B+d),

    C_X=C-AE/X,  ||Delta||²_X=||Delta||²-(A-E)²/X.       (5)

At earlier cutoffs use the clipped piecewise functions, not (5).
This tail is the known completion of the finite selected source;
future prime labels remain unavailable and unassigned. The Gram
decomposition ||Delta||²=||Avec||²+||Evec||²-2C agrees with (4).

For 0<=d<=B/2 the two plateau coefficients and last tail show
||Delta||² >= (A²+E²)/(6B). Indeed the (A+E)² coefficient
is >=1/(12B), and the (A-E)² coefficient >=1/(6B).
Thus small within-step coherence cannot hide either boundary charge.

## HH-03. Pascal capacity, two-rail normal form and square scale [PROVED]

Let V=|alpha|((0,d]), W=|beta|((0,d]). Directly from (2) and signed
total variation,

    |C| <= d VW/B².                                    (6)

For a source bin (L,U] with integers l=floor L, k=floor U-l,
0<=k<=l, every prime-power row p^a in (l,l+k] contributes one
to v_p binom(l+k,k) in the Legendre carry sum: p^a>l>=k,
l+k<2p^a, so the corresponding floor difference is one.
Every other term nonnegative. Consequently the product of precisely
those actual Pascal marks divides binom(l+k,k), including repeated
prime bases at distinct powers. For actual mu,

    |mu|((L,U]) = log(L_(floor U)/L_(floor L)) + (U-L)
       <= log binom(l+k,k)+(U-L)
       <= k log(e(l+k)/k)+(U-L)                         (7)

for k>=1; k=0 gives U-L. This uses the integer Pascal row without
assuming a short-interval PNT. Note the continuum variation, no net-sign
bound masquerading as TV. The product divisibility is independently
checked in the receipts.

Set Z=-A h_B+E h_(2B). Exactly <h_B,h_(2B)>=0, so

    ||Z||²=A²/B+E²/(2B).

For B<=n<=2B, TR-01 gives
||h_n-h_B||²=3(1/B-1/n) <=3(n-B)/B².
For entering pulse h_(2(B+v)), the analogous norm is half as large.
Minkowski for finite signed Bochner integrals therefore proves

    ||Delta-Z||² <= 3d (V+W)²/B².                      (8)

This is a vector-norm rigidity theorem, not just a scalar identity.
The remainder is retained; no direction or sign is invented for it.
For scalar energy further use the exact pair Gram: on departing bands
K differs from 1/B by at most 3d/B²; on entering it differs from 1/(2B)
by at most 3d/(2B²); the cross term is bounded by (6). Hence

    abs(||Delta||² - A²/B - E²/(2B))
        <= 4d (V+W)²/B².                               (9)

At native consecutive squares B=j², d=2j+1 (j>=3)
(7) gives V+W=O(sqrt(B) log B); exact principal axes are orthogonal,
and all of (6),(8),(9) have upper bounds O(B^-1/2 log² B).
Also ||Z||²=O(log² B); local norm is therefore O(log² B).
For every eps>0 the scale-priced series over j>=3 of
B^-eps times each error or |C| is finite:
sum j^(-1-2eps) log² j < infinity. Over each dyadic block of j,
unpriced aggregate errors are O(log² j).
More generally d~B^theta, 0<theta<2/3, has
O(B^(3theta-2) log² B) triangular and two-rail defect; the signed
amplitudes themselves only have elementary TV bounds.

This discharges the native *within-strobe* transverse defects at
critical-plus prices. It does NOT pay the sum of the principal
boundary charges, nor the signed interactions across different strobes.
An unpriced global sum or passing from per-step error to path-state
convergence is not justified by (8).

## HH-04. Authentic rounded observer and discrete triangular carry [PROVED]

Use TR's b(n)=ceil(sqrt(n))², c(n)=b(2n), r_n=c(n)/b(n),
g_n=1_(x>=b(n))-r_n 1_(x>=c(n)),
h_n^grid=g_n+(r_n-2)1_(x>=c(n)).
This is chronological rounding, not assigning independent clocks.
For departing n=B+u and entering m=2(B+v), n<=m, TR-02 gives

    K_grid(n,m)=r_n (1/b(m)-1/c(n))_+.

This vanishes whenever v>=u, and can vanish on extra plateaus.
Fubini yields an exact discrete triangular contraction:

    int dx/x² [int_(c(n)>x) r_n dmu_depart(n)]
                 [int_(b(m)<=x) dmu_enter(m)].         (10)

The step-function integrands change only at actual square thresholds.
The raw grid cross equals (10) plus the three exact inner products
<g_A,d_E>+<d_A,g_E>+<d_A,d_E>, where d_* is the rounding carry
integral, all separately typed and evaluated by the probe.
Do not conflate the balanced and raw grid. For finite cutoff after
all rounded knots subtract the rank-one product of the actual
terminal amplitudes / X (TR-03); for earlier cutoff clip each step.
At a>1, TR-03's weighted rank-one distant term survives. We use a=1
only for (2)--(10); B^-eps is an explicit scale pricing, not a claim
that H_a kernels equal critical kernels.

At B=j² and d=2j+1, c(n)-b(m) when positive is O(d+sqrt B)
because b(z)-z <= 2sqrt z+1 and r_n=O(1).
Thus (10) is O((d+sqrt B)VW/B²), same O(B^-1/2 log²B).
The unbalanced h_n^grid differs from h_n by two supported threshold
strips, whose squared H norm is bounded using (u+v)²<=2u²+2v²:
2(1/n-1/b(n))+8(1/(2n)-1/c(n))=O(n^-3/2).
So the raw rounded increment differs from Delta in squared norm
O((V+W)²/B^(3/2)), also O(B^-1/2 log²B) at square strobes.
Each cross-kernel correction is O(B^-3/2) directly by integrating
the four indicators and shifting endpoints by O(sqrt B).
The raw rounded cross and scalar diagonal defect thus have the same
decaying step bounds. The balanced correction d_* has norm
<= const V/B (or W/B) from TR's |r_n-2|<=10/sqrt(n) and tail
norm <=1/sqrt(c(n)). The same scale-price convergence follows.
All these estimates include carry, rather than assert that rounded
and continuous pulses are identical.

## HH-05. Exact jump variation and binary coincidence [PROVED]

For B in a compact positive interval, F_B is an H-valued
bounded-variation path (finite signed measure with bounded pulse
norm). Its distributional horizon differential is

    dF_B = h_(2B) dR(2B) - h_B dR(B).                   (11)

Here dR(2B) is the pushback measure (atom mass Lambda(m) at m/2,
not twice that mass); dR(B) is actual departing source. The
continuous centering part has derivative h_B-2h_(2B) with squared
norm 3/B. On a jump site t, the vector is

    J_t = Lambda(2t) h_(2t) - Lambda(t) h_t,

with Lambda zero at nonintegers, and no origin jump for t>1.
The two integer labels can be prime powers simultaneously only when
t=2^k, k>=1: an even prime power must be a power of 2.
At these binary coincidences the vectors are exactly orthogonal.
No cancellation at the jump is postulated. All other coincident-free
sites have one lane only. For 1<B<C the mesh-to-zero quadratic
variation over (B,C] is

    QV(B,C)=sum_(B<n<=C) Lambda(n)^2/n
             +sum_(2B<m<=2C) Lambda(m)^2/m.              (12)

Proof: on compact intervals the continuum term is Lipschitz in H
and has zero quadratic variation; finitely many atom sites eventually
isolated by refining partitions; mixed atom/continuum terms vanish.
Right endpoint included, left excluded. This is deterministic
quadratic variation, NOT independent increments or a martingale.

For C=2B the two ranges concatenate, and Chebyshev psi(4B)=O(B)
gives QV(B,2B)=O(log B) from Lambda(n)^2<=Lambda(n) log(4B).
This is unconditional diagonal kinetic control of the actual marks.
It does not bound path-state energy. No physical clock unit, EHHS
stress or stochastic quadratic-variation identification is made.

## HH-06. The remaining horizon-of-horizons work [OPEN / REFUTED shortcuts]

Let B_j=j², Delta_j=F_(B_(j+1))-F_(B_j). Exact transport:
for finite J>j0,

    G(B_J)=G(B_j0)+sum_(j0<=j<J)
          [2<F_(B_j),Delta_j>+||Delta_j||²].              (13)

Equivalently expand finite sum into all cross-step pairs and initial
state. This is a signed work budget, not a collection of independent
energies. HH-03/04 bounds the within-step defect; HH-05 pays the
fine-mesh diagonal; neither furnishes a sign or adequate cumulative
control of the work terms. Even individually tiny increments can
build a coherent macroscopic trend.

Hostile control from TR-06: add R_mut(x)=x^gamma-1/(1-gamma)
for x>=1, zero beforehand, 1/2<gamma<1. It is o(x), preserves
the first signed aperture Euler moment because int R_mut dx/x²=0,
and has no atoms for x>1. Thus (12) is exactly unchanged by the
mutation. The added horizon boundary charges on a width d=o(B)
are O(d B^(gamma-1)); for d~sqrt B their principal H energy is
O(B^(2gamma-2)), vanishing. The triangular and two-rail estimates
still hold, the TV on these short windows is smaller than the
actual elementary Pascal capacity bound scale. Yet the macroscopic
block charge R_mut(2B)-R_mut(B)=(2^gamma-1)B^gamma yields
G_mut(B)>=(2^gamma-1)^2 B^(2gamma-1)/3 by TR-04. Therefore it
cannot satisfy the full local energy criterion for all prices.
At d~B^theta< B, its two-rail mass energy is of order
B^(2gamma+2theta-3); the near-square scale cannot expose this
smooth mode. For the sum of the actual and mutated sources, both
cannot have finite cofinal norm at a price where their difference
has divergent norm. This is a signed non-authentic perturbation,
not a claim about zeros of actual zeta. It demonstrates the
insufficiency of jump data, local triangle, first Euler moment,
PNT-sized error and micro-transport alone. It is not a mutation
preserving the literal integer Pascal row; source-specific information
must enter the next bound.

Weak sufficient next target: a signed inter-step work budget
implying the TR-04 scale-priced integral of G(B) remains finite
for every a>1. A pointwise subpower G(B) is sufficient but not
necessary; do not impose that stronger quantifier by default.
Potential probe: dyadic/cofinal blocked sums of the exact signed
A,E boundary rails against their accumulated response, with explicit
off-diagonal phase and reset charge; contrast the smooth mutation,
fake six and inherited non-Euler sources. Need an inequality using
the actual Pascal divisor-birth histories beyond their integer TV
and jump moments. No completed global coercivity or RH proof.

## HH-07. Square-horizon state criterion and finite priced work [PROVED]

The new microscale estimate also pays the interpolation debt for
the *state* observable of TR-04. For j>=3 and B in [j²,(j+1)²),
apply HH-03 with starting B0=j² and d=B-B0. Uniformly,
||F_B-F_(j²)||²=O(log² B) (the elementary endpoint mass bound
and (8); zero width exact). For a>1, both state histories considered
as H-valued functions of B, their difference belongs to
L²(B^-a dB;H) since int B^-a log² B dB converges. Thus
the continuous L_a of TR-04 is finite iff the exact square-horizon
state series is finite:

    sum_(j>=3) omega_(j,a) G(j²) < infinity,
    omega_(j,a)=int_(j²)^((j+1)²) B^-a dB
       =[j^(2-2a)-(j+1)^(2-2a)]/(a-1)
       ~ 2 j^(1-2a).                                   (14)

This is an unconditional interpolation reduction, not an assumption
of state convergence. By TR-04, all 1<a<2 is equivalent to RH.
It is a different square sampling from AC-05's pointwise T_2(j²);
here the states are completed source-block responses. The actual
marks through 2(j+1)² are needed for each corresponding full block.

Write w_k=G(B_(k+1))-G(B_k)=2<F_(B_k),Delta_k>+||Delta_k||².
Finite Abel/telescoping identity for start j0>=3 and end J>=j0:

    sum_(j0<=j<=J) omega_(j,a) G(B_j)
    = G(B_j0) [j0^(2-2a)-(J+1)^(2-2a)]/(a-1)
      + sum_(j0<=k<J) w_k
        [(k+1)^(2-2a)-(J+1)^(2-2a)]/(a-1).              (15)

The final-cutoff term belongs to the sum, not silently dropped.
HH-03 bounds the contribution of the scalar increment defect (9)
to (15) absolutely and uniformly in J for every a>1, because
the weights are at most (k+1)^(2-2a)/(a-1).
Therefore the unpaid signed work is
2<F_(B_k),Delta_k>+A_k²/B_k+E_k²/(2B_k), with the SAME finite
weights. In particular the defect does not require an additional
global cancellation hypothesis. The leading rails and long-memory
inner product remain cofinally coupled; no claim either has a
finite sum separately. This is the exact remaining dependency cut.
Direct weighted state receipt versus independent observation-axis
cross-work and finite priced sum at a=3/2 uses actual Pascal labels.
No extension from one tested price to all a except the proof.

Live sister cross-reading (read-only): INTERSTITII GAMMA head
bbfd150ac182c6d4e77eb3a7a800361330d4e229, tree
a79fb6f51379400adf33fef3352208f11af268c9,
[IG-01/02](https://github.com/femboy2112/SUCC/blob/bbfd150ac182c6d4e77eb3a7a800361330d4e229/research/2026-12-23/principia_interstitii_gamma/INTERSTITIUM.md).
Its signed Gamma fold and reciprocal transpose compose with exact
opposite source twists; its chosen weighted grade is explicitly not
a unique physical grade. Equation (1) is an additive arithmetic
restriction cocycle, (15) its signed work pricing, NOT that sister
radix phase intertwiner or kinetic normalization. Useful shared
discipline: transport the labeled carry through compositions, not
only its norm or final product. Neither branch's independent open
obligations discharged by the analogy. No sister merge or suite replay.
