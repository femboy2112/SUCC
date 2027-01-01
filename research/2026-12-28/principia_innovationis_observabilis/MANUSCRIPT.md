# PRINCIPIA INNOVATIONIS OBSERVABILIS
## Native observable-carry orthogonality, causal prediction ledger and quadratic coercivity cut

2026-12-28 · OPERATION TALISMAN round 7 · research, not a proof of normality.
Parent CH / draft #1169: `4cde87c2b5e70af23279ca1a1c7fba2fa9785564`.
[Campaign](../../../docs/ascensio/OPERATION_TALISMAN.md) ·
[CH manuscript](../principia_conservationis_historiae/MANUSCRIPT.md) ·
[RL manuscript](../principia_rigiditatis_longitudinalis/MANUSCRIPT.md).

Leah's proposed observation loop: encounter unrecognized information,
reinterpret realized history, predict a new future distinction, measure
actual outcome minus prediction. The observable carry is a *signed
residual*, not a demand that the entire historical record disappear.
This round implements that loop in exact finite Hilbert geometry,
with a genuine forward prediction score, not a predictor fit on
its own future outcomes.

## Hole contract

**Pinned target (OPEN)** OT-08 on the original zero-seeded four-tap
BBP source, all sufficiently large X, prescribed full good-prime bank,
common overlap I_X, N=N_X, M=16^d, d=floor((2/5)log_16 X):
B_X/log M ->0. No new seed, resampling, omission of bad starts,
or change of aperture.

**Candidate cut:** fixed-source mean conditional squared prediction
bias Q_X ->0 (IO-02), or equivalently the forward prequential
Brier advantage of the declared prefix predictor ->0 (IO-05).
These are equivalent reformulations, not independent proofs
of the destination theorem. Novelty paid by the following
proved intermediate estimates: exact signed prime deletion
Ward form with o(1) error (including separate diagonal);
finite transcript quadratic gain budget via conditional
projection and information chain rule; raw/CH/MT carry
transport in the new norm (vanishing mean error); and
an exact deterministic causal regret bound o(1) on the
prescribed ladder. True-stream suffix monotonicity localizes
the remaining selected target. A concentrated same-force
wrong entry defeats inference from these controls alone.

Hypotheses: OT-07 and MT-01/02 (including all-lag bank
retention and entropy bridge); CH-01/02 actual mixed-radix
depth/time sewing; CH-04/05/05b direct-seam and projection
threshold bounds; MT-03 exact completion seam. All quantified
on the unchanged overlap, no independent phase samples.
Cheap falsifiers: collapse/uniform outcome control, changing
future outcome without changing earlier forecasts, late
digit-overlap mutation, explicit signed-graph negative control,
full-grid positive seam, historically admissible concentrated
wrong entry under all literal forces. Fresh finite scale
probes; no finite-to-infinite lift. Next lamp: a source-
dependent upper bound on the cumulative real observed gain
of this prefix predictor, or on the occupied-prefix normalized
Gram/character bias, not on an arbitrary predictor and not
on just the correction channels.

## IO-01 — observable-carry Hilbert geometry (PROVED)

Use uniform counting measure on the N immutable marks n in I.
This is not a law of random future BBP digits. All variables
are exact functions of the same marked source history.
Use K=16, u=(1/K,...,1/K), Y_j=e_(E_j), the one-hot next
raw digit from CH-01, W_j the realized j-prefix. A finite
view V is a partition of these marks; the orthogonal projection
P_V of vector-valued functions in counting L² is the conditional
cell average. Unwrapped J*0 numerator, primary residue,
complementary residue and full signed Gamma impulse remain
available in the parent tape; this projection does not
identify distinct marks in that tape.

For any probability forecast f measurable with respect to V,
the signed observable residual is Y-f. Its decomposition is

    Y-f = (Y-P_V Y) + (P_V Y-f),

with the cross term exactly zero in counted L², because
the first summand has sum zero on every V-fiber. For nested
views V ⊂ G (G refines V),

    E||Y-P_VY||²
      = E||Y-P_GY||² + E||P_GY-P_VY||².

Proof: each refinement difference is G-measurable, and
the G-residual has zero sum per cell. The second term
is the exact usable quadratic prediction gain in the
larger view, not the value of its remaining provenance.
A view may be predictively null for one observable/horizon
without being irrelevant to another. Prediction f must be
retained alongside the residual to reconstruct the observed
one-hot Y exactly. A scalar mean residual can hide category
errors; here we keep all 16 signed lanes.

All raw prefix maps in this construction are the
literal integer-address maps W_(j+1)=16 W_j+E_j of CH.
For interior n+j<=b, CH-02 transports the carried residue
to time n+j by subtracting the exact four-lane Gamma impulse,
with all integer winding and Talisman primary/complement
sewing paid. No altered dynamics is used to generate forecasts.
The observational partition lift commutes with forgetting
a child digit; the projection operators satisfy the nested
tower identities. They are not group homomorphisms on
integer prefixes.

## IO-02 — fixed-source positive quadratic bias (PROVED equivalence;
## selected exhaustion OPEN)

For W_j=w with c_w visits, let c_(we) be its next-digit
counts and p_w(e)=c_(we)/c_w. Set

    q_j = E||E[Y_j|W_j]-u||²
        = (1/N) sum_(occupied w) sum_e c_(we)^2/c_w - 1/K,
    0<=q_j<=b0, where b0=1-1/K=15/16.

Every outcome has ||Y_j-u||²=b0, so IO-01 gives exactly

    b0 = q_j + E||Y_j-E[Y_j|W_j]||².

This is a fixed budget with a predictive and an innovative
component, NOT a claim that normal sequences are
computationally unpredictable. The empirical cell means are
diagnostic hindsight objects, not forecasts available before
the event. A causal predictor is constructed in IO-05.

Equivalent positive Gram formulations (v_n=Y_j(n)-u):

    q_j = (1/N) sum_w ||sum_(n:W_j=w) v_n||²/c_w
        = (1/N) sum_(n,m:W_j(n)=W_j(m)) v_n·v_m/c_w.

All self-pairs retained. Discrete character orthogonality
also gives

    q_j = (1/(KN)) sum_(k=1)^(K-1) sum_w
             |sum_(n:W_j=w) exp(2 pi i k E_j(n)/K)|² / c_w.

Proof: sum of characters including k=0 is K at equal
digits and zero otherwise. This is a native positive
conditional-character form on the marked Gamma/Talisman
integer refinement, not the longitudinal pressure of TC
and not a claimed global positive Weil form. Its weight
1/c_w is essential, not an independently sampled phase
or unweighted pair count.

For any probability p on K symbols,

    (1/2)||p-u||² <= D_KL(p||u) <= K ||p-u||².

Lower: f(t)=t log t has second derivative >=1 on (0,1];
Taylor's remainder and probability mass cancellation
give the inequality, extended to zero by continuity.
This works for a general reference q on the common support
as well. Upper: log z<=z-1, including zero terms by limit.
No external inequality is needed.

Hence

    (1/2) sum_(j<d) q_j
     <= d log K - H(W_d)
     <= K sum_(j<d) q_j.

By the original OT/MT entropy bridge,

    Q_X := (1/d) sum_(j<d) q_j -> 0                   (IO-02*)

is equivalent to OT-08. Note that a full chronology key
(n itself, or MT's sufficiently resolving bank locator)
makes every empirical digit predictable. It is false that
normality implies failure of arbitrary algorithms to predict
the fixed number; a BBP digit algorithm is not disallowed
by normality. The conditioning here is precisely the
observed prefix at the prescribed growing scale, not
an unrestricted accessible view.

## IO-03 — native prime subtraction Ward identity (PROVED)

Let lambda_p=log p/W, W=sum_p log p, and
a_(nm)=sum_p lambda_p 1_(L_p does not divide m-n) for
n!=m, but a_(nn)=1 (the self-restored MT charge).
Use the original marked chronology, same c_w denominator
as the positive q_j. Let

    Z_j=(1/N) sum_(n,m: W_j(n)=W_j(m))
                       a_(nm) v_n·v_m/c_w,
    D_j=b0 (# occupied prefixes)/N,
    P_j=(1/N) sum_w (1/c_w) sum_p lambda_p sum_l
                ||sum_(n:W_j=w, n mod L_p=l) v_n||².

P_j is a nonnegative prime-resolved within-fiber energy.
Because 1−a_(nm)=sum_p lambda_p 1_(same port clock)
off the diagonal, with explicit restored self-pairs,

    Z_j = q_j - P_j + D_j.                            (IO-03)

MT-01 gives max_(n!=m in I)(1-a_(nm))<=epsilon_X,
epsilon_X log N=o(1). The diagonal contribution to P_j
is D_j. Since |v_n·v_m|<=b0 and
sum_w c_w(c_w-1)/c_w<=N,

    0<=P_j<=D_j+b0 epsilon_X,
    -b0 epsilon_X<=Z_j-q_j<=D_j.

For j<d, D_j<=b0 M/N=o(1).
This is uniform arithmetic exhaustion of the prime
deletion/self-restoration correction to the conditional
quadratic form. All weighted prime clock channels and their
shared dependencies are retained. One can therefore use
the original prime-pair charge in this signed identity,
with vanishing error, without assuming its matrix is PSD.

**Guard:** Z_j is not automatically a positive Gram form.
Consider the actual one-port p=257, order 4, its common
N=96 starts, one prefix cell, targets n mod4 (an artificial
target assignment, not BBP digits). Then q=3/16 and the
cross-port kernel pairs all distinct residues with inner
product -1/16, deletes same-residue distinct marks, and
retains diagonal. The exact signed form is negative.
The code computes this both by prime subfiber squares and
by direct ordered pair sums. Positivity belongs to q_j,
not to the bare graph with deleted edges.

## IO-04 — predictive-memory gain and carry-frame transport (PROVED)

For any additional FINITE transcript T on the same starts,
let q_j(T) be the conditional quadratic energy given
(W_j,T). IO-01 gives

    g_j(T)=q_j(T)-q_j=E||p_(W_j,T)-p_(W_j)||²>=0.

Applying the strong convexity lower bound of IO-02 to
each conditional law (zero-probability parent symbols
are absent in every child), followed by the chain rule,

    g_j(T) <= 2 I(T;E_j|W_j),
    sum_(j<d) g_j(T) <= 2 I(T;W_d) <= 2 H(T).       (IO-04)

This is a **whole-ladder** budget, not d times a bound on a
single register. It applies to one stable transcript with
nested prefix observations. At each depth one may instead
reveal a function of (W_j,T); its gain is bounded by the
full gain above. It does not apply to arbitrary newly
chosen registers or to a separate predictor fitted after
each outcome. A short transcript can remain provenance,
yet change predictions when it is relevant. The exact
quadratic gain measures the relevant part.

Now suppose two d-word arrays U,V on the same N starts
are related by a coordinatewise digit permutation fixed
by a transcript T. For each T, the prefix and next-digit
partitions are isomorphic and the target uniform vector
is invariant under the digit permutation. Thus

    q_j^U(T)=q_j^V(T),
    q_j^U-q_j^V=g_j^V(T)-g_j^U(T).

In particular, both the signed total and the stronger
sum of absolute differences obey

    sum_(j<d)|q_j^U-q_j^V|
      <= 4 H(T),
    |sum_(j<d)(q_j^U-q_j^V)| <= 2 H(T).              (IO-04b)

(The second inequality uses both gains nonnegative.)
This is exact carry-frame sewing of the positive quadratic
observable; it is not an independence argument and does
not delete T. All three previously proved carry budgets
apply with the unchanged d and original start set:

(a) CH-05 raw W_d vs fully carried successive readout A^d,
    T=direct one-mark primary correction. Digit translations
    paid by T; H(T)=O(log log X/log X)=o(1).
(b) CH-05b raw W_d vs fixed-start lower complementary
    projection P_d, T=first changed depth (threshold);
    H(T)=o(1), all following digits translate mod16
    through the paid suffix carry.
(c) MT-03 raw vs exact completed d-word (j=0,...,d),
    T=completion threshold, H(T)<=log(d+1)=o(d).
    Full unwrapped completion carry and endpoint retained.
    No claim of sparse upper-end seam; a lock can concentrate it.

Consequences: (a),(b) pay **o(1) cumulative** quadratic
frame error (even sum of absolute level differences),
not merely o(1) after division by d. (c) pays O(log d)
cumulative error, hence o(1) normalized. This upgrades the
precursor entropy comparison to the new quadratic norm.
It also demonstrates that even observing the entire carry
threshold register cannot supply extensive predictive
gain across the ladder. Combining these with IO-03 pays
the known correction channels without discarding them.
It DOES NOT exhaust predictive bias stored in actual C_j:
all coordinate views rely on the same fully carried
historical state, including previous primary overflows
(CH-07 delayed-storage control).

## IO-05 — chronological Brier ledger and exact deterministic regret
## (PROVED new bound, equivalent selected gate)

To assess prediction without looking at the outcome, use
the exact COMPLETED digit stream, not a raw shift presumed
consistent. By MT-03 the completed d-words are certified
from ONE integer endpoint, including all starts and the
unwrapped tail correction. For each fixed context depth j,
order starts n increasingly. Predict E_j(n) at the point
just before the (n+j)-th fractional hexadecimal digit reveal (with the same
index origin as W_j). The context W_j(n) is the actual
previous j observed digits. Earlier starts n'<n at this
same j revealed their targets earlier, so their counts
are available. The context and all forecasts are measurable
in this reveal order; overlapping words are not independent
samples and no assumption of independence is used.

Initialize every new context with u. At its kth visit,
k>=2, predict the empirical mean of exactly its k-1
previous one-hot outcomes. Score squared loss ell_k
before updating. Let mu_k be its mean after k and
S_k=sum_(i<=k)||Y_i-mu_k||² be the hindsight sum of squares.
The exact parallel-axis/Welford identity is

    S_k=S_(k-1)+(k-1)/k * ell_k,    k>=2,
    S_1=0, ell_1=b0.

Proof: write old deviations around mu_(k-1), whose sum
is zero; the shift of mean is (Y_k-mu_(k-1))/k, so
old deviation energy adds (k-1)||shift||² and the new
deviation contributes (k-1)^2||shift||². This adds
(k-1)/k times the pre-update squared loss. Summing gives

    sum_(k<=c) ell_k = S_c + Reg_c,
    Reg_c = b0 + sum_(k=2)^c ell_k/k,
    0<=Reg_c<=b0+2(H_c-1),                           (IO-05)

since the squared distance between a one-hot outcome and
any simplex vector is <=2. H_c is the harmonic number
(as in RL-05); its appearance is the finite learning
cost, not an assumption about digit statistics.

Sum over each occupied prefix at level j. The hindsight
loss S_j=N(b0-q_j^completed) exactly, because IO-01.
Define the measured causal advantage over uniform:

    G_j=b0 - (1/N) sum_(all starts in order) ell_(n,j).

It can be negative; it is not clipped. Then

    G_j=q_j^completed-Reg_j/N,
    0<=Reg_j<=2(1+log N) #occupied_j.

Sum for j=0,...,d-1, with #occupied_j<=16^j and no
excluded warm-up starts:

    0 <= (1/d) sum_j(q_j^completed-G_j)
       <= 2(1+log N)(M-1)/(15 N d)
       = O(M/N) -> 0.                                (IO-05*)

This is a new deterministic fixed-source learning
expenditure bound at the prescribed aperture. No
training/testing split is reused to estimate a fitted
future predictor: the prediction is made before each
subsequent target reveal. The exact empirical evaluation
of q_j is a separate hindsight identity. Finite
predictions are not sample evidence for an infinite
bound; IO-05* is a mathematical relation for each tape.

Consequently IO-02*, via IO-04b completion, is equivalent
to the operational fixed-source statement

    (1/d) sum_(j<d) G_j -> 0.                         (IO-05**)

This measures a specific explicit causal predictor's
ability to exploit repeated arithmetic addresses, not
all possible predictors. The total mean has liminf>=0
as learning expenditure vanishes, but the required upper
bound remains unpaid. An unrestricted model using clock n,
a full arithmetic digit algorithm, or a lookahead oracle
does not test normality. The prefix forecaster is the
declared model; no results from those leaking classes enter
its ledger. Mutation of a future outcome cannot alter any
earlier forecast; test explicitly.

Remark: the exact forward-loss identity is related to the
same harmonic cost as RL-05 but is independently derived
via squared-distance conservation. It supplies a concrete
causal quantity on which to seek a global arithmetic
estimate rather than simply assuming a high empirical
entropy. Even for arbitrary finite sequences (no source
assumptions), this elementary regret identity holds.

## IO-06 — squared bias and true-stream resolution (PROVED)

Use completed words (actual consecutive digit addresses).
Compare j<k<d. The last j digits of the k-prefix with
target E_k(n) correspond exactly to the j-prefix/target
at n+k-j. For common interior marks these coincide;
shifted observations across the two endpoints differ in
at most k-j of N samples (or trivial bound if k-j>=N).
No endpoints are removed from the objective. The two
empirical joint laws thus have total variation <=(k-j)/N.

For any joint law of context and outcome, q=b0−min_f E
Brier loss with f a simplex-valued context predictor.
Since squared loss is in [0,2], perturbing the law by TV
t changes the minimum by at most 2t (compare each f,
then take infima). The full k-prefix refines its
j-suffix, so IO-01 implies the deterministic one-sided bound

    q_k^completed >= q_j^completed-2(k-j)/N.

Thus average exhaustion is equivalent to q_(floor(theta*d))
^completed ->0 for every fixed theta in (0,1).
Forward implication: all later levels have q at least
q_j-o(1), and comprise a positive fraction. Converse:
bound earlier q by q_j+o(1), use q<=b0 for final
1-theta fraction, then take theta up to 1. This is the
quadratic analogue of MT's depth localization, not a proof
at any such depth. No shortcut via fixed small context,
one shallow theta, or assumed pointwise monotonicity of
raw BBP words. Completed-to-raw transfer only claimed
for the paid cumulative norm.

## IO-07 — discriminatory controls and direct lower bound (PROVED)

For any d-word z with mass alpha=c_z/N, write
a_j=mass of its length-j prefix, a_0=1,a_d=alpha.
Its continuation symbol has probability a_(j+1)/a_j
inside that prefix. The contribution of this parent
fiber to q_j is at least

    a_j [(a_(j+1)/a_j)^2 - 1/K]
      >= b0 a_j - 2(a_j-a_(j+1)).

Sum the nonnegative other contributions and telescope:

    Q >= max(0,b0 alpha - 2(1-alpha)/d).              (IO-07)

This explicit squared-bias lower bound requires no
entropy estimate, and pays the retained actual marks.
The RE historically legal same-literal-force wrong-entry
lock at the prescribed aperture has alpha>=4/11+o(1).
Consequently liminf Q >= b0*4/11 >0 on this family.
All CH direct-seam exhaustion and IO-03/04/05 estimates
hold for that comparison; the causal predictor retains
positive advantage asymptotically there as well (completion
and regret differences vanish). Thus zero direct-carry
gain, zero transverse stress, frame sewing and small
learning expenditure do NOT imply exhaustion of selected
quadratic bias. The lock changes entry with X, not a
single authentic fixed origin; it is NOT a counterexample
to pi normality.

Additional controls:
- uniform one-cell balanced outcomes q=0 but initially
  negative online advantage (nonzero learning cost);
  single collapsed symbol q=b0, finite positive online
  advantage approaches b0. Chronology mark fitted as target
  identifier makes q=b0 irrespective of marginal law,
  exposing leakage rather than proving predictive novelty.
- one-prime artificial signed negative graph in IO-03.
  Exact direct pair sum and primary subfiber factorization
  are separate implementations of its arithmetic identity.
- CH full-grid actual-bank positive seam verifies seam
  translation and predictor gain even when T is nonzero;
  not a historically certified entry. Authentic and
  historical lock also transported through exact MT completion,
  with original winding and all carry retained.
- +Q row change keeps bank but violates two literal Gamma
  equations; completed-word certification rejects it.
  Nonrefinement, a falsely declared seam transcript,
  and broken true-stream word overlap are rejected.
- Fresh finite probe scales use integer calibration weights,
  conservative bank and explicitly off-schedule deeper
  aperture. No independent samples or asymptotic findings.

## Verdict / next lamp

**Genuine paid sub-obligations:** prime correction to the positive
quadratic form; quantitative whole-ladder gain budget for a
conserved transcript and its exact application to CH/MT carry
transports; forward empirical predictor's vanishing learning
regret; quantitative local-to-depth bound and explicit hot-word
lower bound. Exact positive form, rank-preserving marked
partitions and operational prequential reformulation clarify
the selected obstruction.

**Still OPEN:** IO-02*/IO-05** / CH-05** / RL-05* / OT-08.
Need a uniform source-origin-dependent upper estimate on
normalized occupied-prefix bias, equivalently the signed
cumulative gain of the declared causal predictor, not merely
on its learning expenditure. Candidate next discrimination:
a genuinely arithmetic estimate that constrains the transfer
of conditional character energy between nested occupied
prefixes over the original full chronology. It must survive
the same-force high-bias lock and use the actual global origin
nontrivially. The bank correction, transcript gain, and
learning-expenditure bounds alone hold on wrong histories too;
do not combine them into a fictitious fixed-source closure.
No claim of physical GR/QM, random-number generation,
algorithmic randomness, or pi normality.

Claim ledger:
- Disclosed: IO-01–07 identities/inequalities; genuine o(1)
  correction bounds in IO-03–05 and appropriate mean norm.
- Refuted: unsigned-PSD claim for prime-deleted pair graph;
  seam exhaustion/low regret/local rigidity imply normality;
  unrestricted clock-aware prediction equivalent to prefix bias.
- Observed: finite arithmetic and prediction receipt,
  descriptive entropy only, exact rational power/score values.
- OPEN: original selected quadratic/charge exhaustion.
