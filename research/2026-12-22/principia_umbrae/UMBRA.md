# PRINCIPIA UMBRAE — the ordered shadow-dual of the native wavefront

2026-12-22. Research-only child of PRINCIPIA INDUCTIONIS (#990),
head 3791e7ec48bfab79aaaea9999c7f65703b5c784c. No changes to main,
earlier donors, consolidation, or canonical ledgers. Base-16 pi
normality remains OPEN.

## 0. What the author's intuition demands

The wavefront activates new arithmetic forms in an actual order.
The shadow-dual walks each form to its analytic endpoint, retaining
its activation time, subsequent encounters, and signed interactions.
The remaining history is not independently generated randomness:
it is the jointly constrained complement to everything so completed.

The construction below realizes this **as an exact real-lifted
Green operator on the native source**, including the integer part
invisible in its forward phase representation. It gives a concrete
quantitative boundary between resolved future shadow and retained
historical carry. It does not infer mixing from the number of
vacuum labels or substitute a freely adjustable future for BBP.

Provenance:
- [HP-01–05, #985](../principia_horologii_polorum/HOROLOGIA.md):
  native exact-depth pole pulses, zero-seed recurrent periods,
  fresh ternary mesh, common chronological chart and unpaid seam.
- [SS-05/05b, #988](../principia_susceptibilitatis/SUSCEPTIBILITAS.md):
  exact 17² chronological current, optimal forced exchange fraction
  10/17³, actual single-birth compensation.
- [HZ-03/04, #989](../principia_horizontis/HORIZON.md):
  native tail kernel and finite-prefix/endpoint-jet counterfeit.
- [IN, #990](../principia_inductionis/INDUCTIO.md):
  observer induction, signed projection plane and metric.
  That observer model and the shadow transport below are distinct
  mathematical structures; no identification with physical EM.

Competing explanations: (A) completing each form erases the
remaining resonance; (B) analytic completion is exact conservative
transport and a signed coherent residual can survive; (C) the
circle history alone defines the analytic shadow; (D) the real
lift and chronological weights are necessary. UM-01–05 test these.
Native cofinal antiresonance is the next genuinely open discriminator.

## UM-01. The forward / backward splitting [DISCLOSED]

Use B=16, positive integer j, and literal four-lane source

    r(j)=4/(8j−7)−2/(8j−4)−1/(8j−3)−1/(8j−2),
    f_j=r(j)/16,
    x_0=0, x_n=B x_(n−1)+f_n.

Here x_n=U_n/16 is an unwrapped rational. To avoid a collision
with HZ's name y_n for its circle reduction, write

    K(t)=(1−t)/[(2−t²)((t−1)²+1)],
    alpha=integral K=pi/16,
    tau_n=(1/16) integral_0^1 t^(8n) K(t) dt,
    b_n=B^n*pi/256 mod 1.

HP/SS supply the BBP identity x_n+tau_n=B^n*pi/256.
For any real forcing a_j growing at most polynomially, define

    X_n[a]=sum_(1<=j<=n) B^(n−j) a_j,
    H_n[a]=sum_(j>n) B^(n−j) a_j,
    C_n[a]=X_n[a]+H_n[a]=B^n H_0[a].                 (1)

Then X_(n+1)=B X_n+a_(n+1), H_(n+1)=B H_n−a_(n+1).
The backward solution H is unique among subexponentially growing
solutions: a difference satisfies d_(n+1)=B d_n. This is NOT a
finite-time reverse computation. It is the future Green boundary
condition dual to the forward zero-origin condition.

Each marked event at j contributes B^(n−j)a_j, in the forward
sector if j<=n and otherwise in the shadow sector. At activation,
it passes between the sectors without changing C. Additivity
holds in the real lift, not just after reduction mod 1.

One can express this as triangular transport

    (X,H) -> (BX+a,BH−a),
    C -> BC.

The signed source exchange is transverse to the completed sum.
It resembles a coupled observer decomposition, but is not a
Lorentz transformation or Maxwell's equations. No physical speed,
metric or energy is implied. Nor does future completion cause
an earlier event: the exact calculation uses a specified whole
source. A partial observer has a family of admissible completions,
not access to the one true future by virtue of its projection.

Order is essential: two consecutive drives a,b yield B a+b,
whereas b,a yield B b+a. The difference is (B−1)(a−b).
For a=1/3,b=1/5 this is exactly 2 (visible in the real lift,
not in the circle); a=1/7,b=1/5 gives −6/7, visible even mod 1.
Simultaneous contributions
at one tick add without order ambiguity. Reordering a mathematically
convergent sum WITH its original weights is not changing chronology.

## UM-02. Every marked form, with signed hidden carry [DISCLOSED]

For each lane write the actual normalized force A/D, using the
unreduced denominators 16(8j−7),16(8j−4),16(8j−3),16(8j−2),
and numerators 4,−2,−1,−1. For each exact prime power q=p^s||D,

    a_(lane,p,s,j) = [A*(D/q)^(-1)]_q / q in [0,1),
    a_(lane,Z,j) = A/D − sum_(p^s||D) a_(lane,p,s,j).    (2)

The latter is an INTEGER by CRT: after multiplication by D, the
difference vanishes modulo every prime-power factor of D and hence
mod D. Include zero-valued events at their marked depth. Unreduced
powers retain the original source history; reducing the fraction
first would erase some marks. This is a declared canonical lift,
not a claim of canonical lifting in the abstract circle group.
For odd p this is exactly HP's marked reciprocal pulse.

Let the forms be (lane,p,s) and (lane,Z), with zeros at absent
ticks. Activation of a form is its first marked encounter, even
if its pulse is zero. All subsequent marked events are included.
Order the forms by first activation, with fixed ties by lane and
prime; the weights continue to use the actual event tick j.
This is an explicit realization of the author's shadow of the
whole activated wavefront, rather than a list of isolated births.

**Absolute sewing theorem.** At any fixed n, the all-form
completed sum converges absolutely and equals B^n*pi/256.
Indeed D<=128j, the number of primary marks across four lanes
is <=4 log2(128j), and sum_lanes |A/D|<1. Thus at tick j

    sum_all atoms |a_(...,j)| <= 8 log2(128j)+1.      (3)

The signed carry contributes at most the total primary mass plus
the absolute original force. Finitely many past atoms and a
geometrically discounted log j future give absolute convergence.
Consequently the completion of each entire form (1), summed in
activation order, equals the original real analytic completion.
There is no lost prime history, no independence and no rearrangement
of source times. Fubini for absolutely convergent series justifies
this exchange at **fixed n**, not uniform exchange at moving n.

A useful computable bound: retain all atoms through tick J>=n,
set A_J=8(7+bitlength(J+1))+1. Since for k>=1
log2(J+k)<=bitlength(J+1)+(k−1), the absolute omitted tail obeys

    sum_(j>J) B^(n−j) sum_atoms |a| 
        <= B^(n−J) [A_J/15+8/225].                   (4)

This also bounds any subset of unavailable future forms, including
ones first born after J. The two geometric sums are 1/15 and 1/225.
There is a much sharper **signed** remainder after taking *all*
forms: by the supplied kernel, D(t)>=(2−1)*1=1, so

    0 < tau_J <= 1/[16(8J+1)(8J+2)],
    0 < C_n[f]−sum_(j<=J) B^(n−j) f_j
      = B^(n−J) tau_J <= B^(n−J)/[16(8J+1)(8J+2)].    (5)

This is a rigorous two-sided window for the actual analytic
completion, without querying digits. For example, with J=n+H the
signed uncertainty is O(16^(-H)/(n+H+1)^2), while the absolute
all-component bound is O(16^(-H)log(n+H+2)). The difference is
precisely signed joint cancellation; it is not an independence
or stochastic vacuum claim. The bounds do not diminish a
previously untracked historical sum.

**Invisible integer shadow.** A mutation adding one integer
at future tick j changes no forward circle state at ANY tick:
after j its contribution is an integer, before j zero. But it
changes the analytic completion at j−1 by 1/16 mod 1. Thus a
circle-only history does NOT generally determine its shadow.
Even at arbitrarily fine forward primary resolution the integer
lifts must be retained. This mutation violates the native forcing
and is a control, not a rival BBP kernel. If two real lifts differ
by integers and both tend to zero, their difference is eventually
zero; the changed initial completed seed then differs by a
terminating radix rational. The native small forcing fixes that
ambiguity in the tail. The marked integers of (2) are mandatory,
not independent degrees of freedom.

## UM-03. Completing a recurrent form does not liquidate it [DISCLOSED]

Take a finite bank S of the odd exact-depth shells, including all
four lanes. For q=p^s, let a_j=sum_lanes a_(lane,p,s,j), with NO
reduction of this real sum. It is q²-periodic. HP-02 proves that
the zero-origin phase returns with T=ord_p(16)q². Therefore its
unwrapped X_T is an integer (not necessarily zero). The periodic
shadow is exactly

    H_0[a]=X_T/(B^T−1),
    H_n[a]=sum_(j=1)^T B^(T−j) a_(n+j)/(B^T−1),
    (B^T−1)H_0[a]=X_T in Z.                          (6)

For any n the completed phase C_n[a] mod 1 has period dividing T.
Its denominator divides B^T−1, *even though the original primary
pulse has a p-power denominator*. This is the completed recurrent
clock denominator, not the literal finite primary state modulus.
It need not have minimal period T. A rational periodic shadow
has been obtained with no infinite numerical simulation.

For the isolated, actually activated ternary pulse W_q of HP-03,
q=3^(2h), j0=(q+7)/8, w=[4*16^(-1)]_q/q:
its completed contribution is B^(n−j0) w. Before j0 it is entirely
shadow; at and after j0 it is entirely forward, reducing to W_q(n).
All other events of that shell are retained in the complement.
A completed finite bank including such a pulse has a rational seed
and an eventually periodic radix phase.

**No-go for finite completion as purification.** For *each fixed*
finite bank, denote its rational completed seed by beta. Remaining
completed seed = pi/256 − beta. Its base-16 normality is equivalent
to that of pi. Proof: any rational radix phase is eventually periodic.
A normal orbit for F:x->Bx mod 1 is equidistributed on each fixed
residue class mod M. To see this, take a joint weakly convergent
subsequence of the M residue empirical measures. Each limit is
F^M-invariant (end effects vanish); their average is Haar. Each component ν is dominated by M times Haar. For any nonzero
integer h, the functions e_h(F^(Mj)x), j>=0, are pairwise orthogonal
in Haar L². Their J-term average has norm J^(-1/2). Invariance of
ν makes its integral equal to the single Fourier coefficient of ν;
Cauchy–Schwarz with the bounded density gives modulus <=M/sqrt(J).
Let J tend to infinity: every nonzero coefficient vanishes. All
subsequential limits therefore equal Haar. Translating each residue
by its rational periodic offset preserves Haar. Reverse the
translation for the converse. Multiplying pi by B^-2 shifts only
finitely many digits. This proves the equivalence, not normality
of either seed. A moving bank is NOT covered by this fixed-bank
argument.

## UM-04. Native vacuum: resolution is not probability [DISCLOSED]

Use HP-03's actual common chart M=M_S, q=3^(2h) outside S,
g=gcd(q,B^M−1), L=q/g. For n=t+Mi>=j0, the fresh pulse in a
complete L-stride cohort has labels in one coset modulo g:
W_i=omega+j/L (mod 1), exactly once for each j. This is a
deterministic Haar measure on the sampled coset. In particular

    (1/L) sum_i e_h(W_i)=0 if L does not divide h,

where e_h(u)=exp(2*pi*i*h*u). The SS-05 fraction 10/17³ is a
different object: minimum forced chronological exchange under
one fixed native parity projection. It is neither a probability of
a prime encounter nor a distribution of pi's digits. The comparison
of vacuum and observer resolution is meaningful through L and
the projected current, not an identification of these two measures.

Take the bank's completed phase on the cohort, O^C, constant by
UM-03. Let R^C=C[f−a_selected−a_birth] mod 1. All unselected
past and future atoms, including the binary and integer carries,
remain there. In chronological i order,

    b_(t+Mi) = O^C + W_i + R^C_i mod 1,             (7)
    R^C_(i+1) = B^M R^C_i mod 1.

Write i(j) for the ACTUAL inverse vacuum order, not an arbitrary
time-reconstruction map. With G_h(j)=e_h(R^C_(i(j))), and
D_h(k)=L^(-1)sum_j G_h(j)e^(-2*pi*i*k*j/L), then

    (1/L)sum_i e_h(b_(t+Mi)) 
       = e_h(O^C+omega) D_h(-h mod L).              (8)

This is an exact selected-character reduction of the missing
antiresonance. Parseval sum_(k mod L)|D_h(k)|²=1. High vacuum
resolution alone does not force the single resonant coefficient
to be small. It just increases the number of possible modes.
Moreover the exact best constant-phase alignment energy is

    min_|u|=1 (1/L)sum_j |G_h(j)−u e^(-2*pi*i*h*j/L)|²
       = 2(1−|D_h(-h mod L)|).                     (9)

Expanding the square proves (9), including zero correlation.
Thus a near-maximal residual resonance is literally a mostly
coherent shadow counterwave, rather than noise. This does NOT
bound moderate nonzero Fourier mass from above.

The completed residual is homogeneous AS A CONSEQUENCE of the
native source; one must not freely choose its initial seed.
Hostile control on an abstract cohort: R^C_i=−W_i gives complete
cancellation and |D_h(-h)|=1, even though the vacuum marginal is
uniform. This control even obeys the chronological homogeneous
transition R^C_(i+1)=B^M R^C_i. R^C_i=W_i gives uniform total
coset for odd L since 2 is invertible. Controls use exact modular
histograms, not invented independent Monte Carlo samples.
They are not alternate authentic BBP histories.

The homogeneous chronology imposes a useful **joint spectral
transport constraint**: for nu the empirical law of (W_i,R^C_i)
over L consecutive stride steps, a=B^M,

    |nu_hat(k,l)−nu_hat(ak,al)| <= 2/L.             (10)

Use positive exponent Fourier convention on T². Telescoping
leaves only the first and last terms because both coordinates
advance under multiplication by a. The vacuum returns exactly,
so the defect is the single residual endpoint
e_k(W_0)[e_l(R^C_0)−e_l(R^C_L)]/L.
The coherent counterfeit satisfies (10) exactly. Thus even the
joint invariance of the shadow limit is not sufficient to exclude
resonant graph measures. Exact irrationality excludes literal
constant native completed orbit on two successive stride ticks
((a−1)b in Z would force pi rational), but gives no uniform
anti-resonance in a moving window. Approximate cancellations
remain admissible to this instrument.

## UM-05. The remaining history is a signed moving constraint [DISCLOSED]

Let H_sel denote the sum of real bounded backward shadows of
a selected bank and the isolated birth. For ANY finite bank,
even chosen dependently on the observation cutoff,

    H_R(n) = tau_n − H_sel(n).                      (11)

This is exact equality before taking residues. On a fixed chart
cohort after the birth, H_sel is periodic/constant; hence the
complement's future shadow tends to its negative, with explicit
uniform native error (5) at J=n. The historical complement must
not be dropped. For an arbitrary finite collection of times >=N,
the corresponding uncompleted and completed phase Fourier
averages differ by at most

    2*pi*|h|/[16(8N+1)(8N+2)].                     (12)

The proof is |e_h(x+tau)−e_h(x)|<=2*pi*|h| tau.
This bound is independent of the chosen bank or q, EVEN on a
moving chart, because all shadows are included before estimating.
The analogue for paired seams is at most 2 tau_N in circle
distance (in fact tau_N since both tails lie in [0,tau_N]).
In particular for the actual HP-04 / SS-05b matched chronology,
complete the two endpoints without changing the cofinal small
full-seam criterion. This narrows the unpaid arrow: there is
no uncontrolled *local future analytic uncertainty* in that
criterion; the historical residual resonance remains.

For the full cohort windows of a cofinal HP chart, (8) and (12)
give a second sufficient condition on the native source:
for each fixed nonzero h, the counting-weighted mean of
|D_h(-h mod L)| over the retained complete cohorts tends to zero.
Then by triangle inequality, negligibly discarded endpoints,
and Weyl's criterion, pi is base-16 normal. This condition is
stronger than needed (the complex cohort means can themselves
cancel). No such decay is proved here. In particular, the bound
on future uncertainty (5) does not imply decay of D_h. For fixed
M,q, normality would imply vanishing of the signed mean over
long residue subsequences, but cannot imply a small absolute
mean on every fixed finite-size block.

The user's remaining-history idea is now a constraint in two
coordinates: the joint shadow must lie on the ordered native
homogeneous history, with exact selected/complement exchange
(11) and fixed native seed, not a product of accessible phase
spaces. The unknown-unknown carry retains all the old unselected
events. An analytic continuation of the complete source determines
one endpoint; finite observations permit many compatible sources
(HZ-04), including nonnormal ones with the same finite prefix
and arbitrarily high endpoint jets. This is the difference between
an analytic boundary condition and a probabilistic assumption.

## UM-06. First certified native residual-character census [OBSERVED finite]

Rather than leave (8) as a purely symbolic prescription, use the
native source. Hold S={(3,1)}, M=lcm(16,9)=144, and choose the
three fresh depths q=81,729,6561 before running. Start each
cohort at its actual birth plus M. There is no selection based
on the resulting total phase. The largest depth is a larger
preselected regime, not an independent source or blind witness.

`cohort_probe.py` computes each x_n from the literal BBP rational
terms with modular integer powers: discard the INTEGER part of
each B^(n−j)A/D, then floor its fractional residue times 2^48.
The sum of the downward errors is <4n/2^48. Add the exact signed
tail bound (5) to enclose b_n on the circle. This is not an
evaluation of preexisting pi digits. The raw ordered n, W label,
coset index j, modular floor and rational error for every tick
are saved in COHORTS.json.

The selected old completed phase comes directly from (6), and
the fresh birth from the actual modular orbit. Subtract both to
obtain the full residual phase interval; add j/L to test the
resonant coefficient, preserving the sign. Check the independent
algebraic expression phase−old−omega for every sample.
To evaluate a character, use exact rational degree-24 Taylor
polynomials for sine and cosine on [-pi,pi]. The common error
bound is 4^25/25! plus 10^-15 for the rational pi approximation;
the latter is checked with the alternating Machin arctan bounds
(16 arctan(1/5)−4 arctan(1/239)=pi, from tangent addition and
the quadrant). The phase uncertainty contributes at most
7|h| times the rational phase error. The reported real and
imaginary boxes are rounded OUTWARD on a 10^-9 grid, and
squared modulus bounds follow by interval geometry. No float
is used in creating the boxes. Direct exact Fraction prefixes
at six small ticks, quadrant and constant/cancelling controls
calibrate the instrument.

Representative rounded magnitudes (not the exact box endpoints):

| Native q | L | First–last tick | h=1 | h=2 | h=3 |
|---:|---:|---:|---:|---:|---:|
| 81 | 3 | 155–443 | 0.318140 | 0.878555 | 0.234940 |
| 729 | 27 | 236–3980 | 0.155051 | 0.238434 | 0.131465 |
| 6561 | 243 | 965–35813 | 0.0364275 | 0.0617392 | 0.0971456 |

For h=1 the certified modulus lies in [0.3181395,0.3181399],
[0.1550514,0.1550515], [0.03642744,0.03642746] respectively
(these are widened decimal bounds from the exact squared boxes).
The exact coherent negative-control modulus is 1. h=3 at L=3
does not even satisfy the nondivisibility condition for a zero
vacuum character; no misleading comparison to a zero marginal
there. The large-depth signal is substantially smaller than
the hostile graph on all three tested modes. It is nonzero,
and neither these three observations nor their apparent decay
establish a rate. There are no independent sources here; all
samples come from the very same rational recurrence.

A next stronger observation must include multiple starts per
fixed q, growing h, changed old banks and full signed versus
absolute cofinal averages, with choices fixed before evaluation.
Do not fit a power law to these three cells or call the number
10/17³ a calibrated universal probability. In particular an
absolute cohort bound cannot be obtained by treating the
displayed modes or different q as independent.

## 6. Crucible and next discriminator

| Statement | Verdict | Receipt or scope |
|---|---|---|
| All forms admit ordered absolute real shadow sewing | DISCLOSED | UM-01/02 fixed n, exact CRT, bound (4) |
| Forward circle labels alone fix that shadow | REFUTED | integer-lift mutation, UM-02 |
| Each fixed recurrent shell closes with denominator dividing B^T−1 | DISCLOSED | HP-02 + (6), finite exact probes |
| Finite completed banks turn normality into automatic Haar | NOT ESTABLISHED | exact normality equivalence UM-03; no free seed |
| Uniform fine vacuum enforces total Haar | REFUTED | coherent homogeneous counterwave UM-04 |
| Analytic completion erases the cofinal unpaid seam | NOT ESTABLISHED | equality (11), bound (12) |
| Fixed chronological exchange fraction equals a universal vacuum probability | NOT ESTABLISHED | different measures SS-05 / UM-04 |
| Native finite antiresonance vs coherent graph | OBSERVED | UM-06 exact interval boxes, three preselected depths |
| Native shadow antiresonance / pi normality | OPEN | need authentic cofinal estimate of (8) or weaker signed cancellation |

Next: compute the *signed* residual character along hierarchical
actual birth cohorts, e.g. retain the full native residue by
using exact integer CRT at modest ticks and certified signed
tail (5), and compare to the coherent negative control with
identical vacuum orbit. Rotate the old bank and q independently
subject to native activation and chronology; report the complex
cohort means and absolute means separately, not a fitted score.
A candidate structural argument must yield bounds stable under
growing periods, retain every integer and primary carry, and
exclude the resonant homogeneous graph without granting arbitrary
phase-conditioned time reconstructions. A finite census, even
with a rigorous tail, cannot establish that cofinal bound.
