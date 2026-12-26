# PRINCIPIA PRAEVISIONIS CAUSALIS
## Future-facing conditional innovation, inverse Gamma aperture, and causal evidence capital

2026-12-25. Research-only successor to INTERFERENTIAE ROTORUM,
exact parent b84f4bdbad88af1f45212433d7b609eb4598d55f, draft PR
#1061. **Base-16 normality of π remains OPEN.** No canonical promotion.

### 0. Source passport and obstruction

Keep the authentic four signed BBP lanes, α=π/16, b=16, U_0=0,
U_(t+1)=b U_t+r(t+1), T_t=b^tα-U_t, x_t={b^tα}, u_t={U_t},
F_t=floor U_t, A_t=floor(b^tα), ε_t=A_t−F_t∈{0,1},
q_t=F_(t+1)−bF_t∈[0,b], z_t=q_t mod b,
a_t=A_(t+1)−b A_t. TA-05B/DC-01 imply
z_t=[a_t−ε_(t+1)]_b; q_t=b iff a falling correction edge occurs.
The signed r(t) is precisely the four-pole forcing, not a stochastic
sample. The critical 17-primary transducer supplies q exactly.
Every result below retains this full source journal (and all prior
CRT complement, integer lift, floor and terminal marks). The
receiver's *question* is a projection of that journal; no missing
carry is filled with independent draws.

Sources: inherit IR-01/02 (nested clipped-prefix projectors and
strictly prior keys), DC-01/04 (critical digits and carry list),
TA-05B (rare transitions, NOT rare active bits), TG-01 (critical
numerator). Recent sister work pinned separately:
- [GAMMAE COMPUTATIONALIS, GC-01/02/04](https://github.com/femboy2112/SUCC/tree/ef86a16cd33af2ef38854164ae42fe9308bcd4ed):
  signed reciprocal finite endpoint recurrence, age kernel anchored
  at q=1/b with positive shape semigroup and common-age tensor.
- [DISSIPATIONIS GAMMAE, DGm-01/02](https://github.com/femboy2112/SUCC/tree/d534ea4fdf29c4af5fabc46535804853d954f88e):
  signed residual port factorization; residual port agreement is not
  cancellation of the selected mean.
Use the former's explicitly defined kernel, deriving the needed
identities here; neither sister is silently merged or assumed to
prove normality. The age parameter is named ρ=1/b to distinguish
it from q_t. Γ below has two explicitly distinguished uses:
GC's chronological Gamma semigroup, and the ordinary Gamma
function in a counting identity (not a claim that the two operators
are identical).

IR-06 ruled out using a reconstructed past as a mixing test.
We need the target strictly beyond the end of the query's history.
The new instrument is a row-weighted, future-facing conditional
test with an **invertible** Gamma transport and a separate causal
evidence ledger. Main advance: one deep shell, one fixed positive
Gamma shape, and a sublinear evidence-capacity correction suffice;
there is no need to first bound every earlier depth or sum their
pair-weighted collision budgets. The actual selected arithmetic
estimate, not just its form, remains to be proved.

## PV-01. Native future deck and exact Gamma bridge [PROVED LOCAL]

Index the query by endpoint t, not start. Its j-symbol clipped
history is H_j(t)=(z_(t−j),...,z_(t−1)), t≥j. At clock t the
target z_t has NOT been revealed (it needs tick t+1). On a finite
consecutive endpoint bank I=[B,B+N), B≥j, let P_j be IR-01's
orthogonal conditional expectation on H_j. Coarser histories are
suffixes. Define the vector Y_t=e_(z_t)−uniform, with e_a the
a-th unit vector in R^b. ||Y_t||²=1−1/b≤1. Define

    D_j(I)=||P_j Y||²_(I)
          =Σ_C (|C|/N) Σ_a (p_C(a)−1/b)²,             (PV-1)
    b D_j = Σ_C (|C|/N) Σ_(k=1)^(b−1)|mean_C χ_k(z_t)|².

This is exactly finite Fourier orthogonality, but **row-weighted**,
not IR-7's pair weights. The signed centered vector retains all
nonconstant symbol modes. Full bank is a retrospective assessment,
not an online prediction. Y_t itself is held out until after query.

GC-02's native normalized future kernel at ρ=1/16 is

    k_s(l)=(1−ρ)^s (s)_l ρ^l/l!, l≥0;
    G_s Y_t=Σ_l k_s(l)Y_(t+l),  s>0,    G_0=I.

The binomial generating function proves G_sG_v=G_(s+v).
Absolute convergence on bounded histories and common-age transport
apply. **This is an evaluation target, not a feature**: all future
rows are assessed only after reveal; finite truncation at L ages
leaves an explicit vector of norm ≤Σ_(l≥L) k_s(l).
At integer s=1 the tail is ρ^L. One cannot train a predictor on
unrevealed smoothed future labels. Define D_j^s=||P_j G_sY||²_I.

The same kernel is not an arbitrary filter on the digit tape.
The exact raw rational remainder obeys

    u_(t+1)=b u_t+r(t+1)−q_t.

Solving backward on a literal L-tick interval gives

    u_t = ρ^L u_(t+L)
          + Σ_(l<L) ρ^(l+1)(q_(t+l)−r(t+l+1)).      (PV-2)

This has the native reciprocal weight, correct sign, and terminal
anchor. Since 0≤u<1, the infinite pure remainder terminal decays.
Thus (write m_t=1{q_t=b})

    G_1 z_t = (b−1)u_t + G_1 r(t+1) − b G_1 m_t.     (PV-3)

All three terms are required; in particular clipping the raw symbol
without the last one changes the relation. On finite intervals keep
the exact terminal in PV-2 and the omitted tail in G_1.
This connects the future digit deck to the actual rational
chronological geometry, not an independent age or artificial seed.
Using only the scalar PV-3 loses the remaining b−2 centered
symbol directions. Applying a character after averaging integers
also does NOT equal averaging character values. Use the full Y
or all primitive symbol characters for cancellation.

**Unconditional source cancellation of the explicit carry edge.**
At I_B=[B,2B) the projected error in PV-3 satisfies

    ||P_J[G_1 z−(b−1)u]||_(L¹(I_B))
          ≤ G_1 r(B+1) + b E_(I_B)[G_1 m]
          = O(1/log B).                              (PV-3b)

Indeed positivity and monotonicity give r(B+1)≤b T_B=O(B^-2).
Reindex each age l in the m average: replacing I_B by I_B+l
costs ≤min(l/B,1) in the mean of an indicator. Hence the latter
term is ≤ E_I m + ρ/[(1−ρ)B]. TA-05B gives E_I m=O(1/log B);
P_J contracts L¹ for every J≤B. This is a genuinely native
uniform conditional **edge** cancellation, without assuming the
active carry sparse, and remains true for any bounded test of
the query history with absolute value ≤1. The error is retained
in PV-3, not set to zero. It does not cancel the remaining
selected complementary mean (b−1)u, or the full vector Y.
In particular a first-moment payoff is too weak; e.g. equal mass
at digits 0 and 15 has mean 7.5 but not Haar symbol law.

## PV-02. Inverse Gamma aperture with finite boundary [PROVED LOCAL]

Let s>0 be fixed. For the shift on bounded future sequences,
the inverse filter is absolutely summable:

    d_s(l)=(1−ρ)^(-s)(−1)^l binom(s,l) ρ^l,
    Y_t=Σ_(l≥0)d_s(l) (G_sY)_(t+l).                   (PV-4)

Proof: multiply the two absolutely convergent binomial series.
This is an identity on vector-valued bounded sequences, **not**
independent smoothing of coupled ports. Inverse coefficients need
not be positive. In particular s=1 yields
Y_t=[G_1Y_t−ρ G_1Y_(t+1)]/(1−ρ).

Let 0≤k≤J≤B. For l≤J−k, H_k(t) is a function of
H_J(t+l): it is a contiguous earlier subword ending l ticks
before the latter endpoint. No claim is made for l>J−k. Reindex
t'=t+l, so the average bank is I+l. For any vector V with
||V||≤1, the identity

    ||E_I[V|H]||² =
        sup_(f(H), ||f||≤1) E_I[2<f,V>−||f||²]

follows by completing squares; all real inner products here.
Its integrand is bounded in absolute value by 3. Changing I to
I+l costs at most 6 min(l/N,1) in that supremum, since at most
min(l,N) rows are replaced at either end. Thus, conditioning
on the earlier subword, contraction of orthogonal projections and
the explicit finite seam give

    ||P_k (G_sY)_(t+l)||_I
       ≤ sqrt(D_J^s(I)+6 min(l/N,1)),  l≤J−k.

All no-contact, boundary and unresolved rows are included in I.
For l>J−k bound the norm by 1, without cyclically filling them.
By PV-4 and the triangle inequality,

    sqrt(D_k(I)) ≤
      Σ_(0≤l≤J−k)|d_s(l)| sqrt(D_J^s(I)+6 min(l/N,1))
      + Σ_(l>J−k)|d_s(l)|.                            (PV-5)

This is an inverse *conditional* aperture, not just inversion of
the raw tape. For s=1 and J≥k+1,

    sqrt(D_k) ≤
      [sqrt(D_J^1)+ρ sqrt(D_J^1+6/N)]/(1−ρ).          (PV-6)

Consequently a single deep Γ estimate D_J^s→0 for J→∞ implies
D_k→0 for every fixed k, as N→∞; dominated convergence uses the
summable coefficients at fixed s. Do not let s grow with N
without bounding the inverse coefficient norm and tail. For
s=1 the inverse uses only two adjacent future rows.
PV-5 remains true if the RHS uses rigorous truncation bounds
for D_J^s, including all omitted future target mass.

Important: Γ preserves constants. A constant-symbol tape has
D_J^s=1−1/b at every j,s even for perfect attention. On a periodic
de Bruijn cycle of order d, one-step conditional innovation at
depth d−1 is zero, but depth d gives a deterministic next symbol
and maximal defect. Thus both the future orientation and the
unbounded historical depth are essential. No Gaussian/physical
decorrelation claim inferred from the normalized kernel.

## PV-03. Single deepest shell gate and exact carry transfer [PROVED LOCAL]

Write W_k(I) for the empirical law of the k symbols ending at
t∈I (inclusive), and V_k=TV(W_k, uniform on b^k). By splitting
W_(k+1) into previous k symbols and current symbol, TV to
uniform-product with its empirical prefix is
(1/2)E_C||p_C−uniform||_1 ≤ (sqrt b/2)sqrt(D_k).
That prefix has law W_k(I−1), which differs from W_k(I) by
TV≤1/N. Thus V_1≤(sqrt b/2)sqrt(D_0) and inductively

    V_L ≤ (sqrt b/2) Σ_(k=0)^(L−1) sqrt(D_k)
                      +(L−1)/N.                      (PV-7)

Combining PV-6 and PV-7 gives for every 1≤L≤J,

    V_L ≤ (L sqrt b /[2(1−ρ)])
             [sqrt(D_J^1)+ρ sqrt(D_J^1+6/N)]
             +(L−1)/N.                               (PV-8)

Even without smoothing, monotonicity D_k≤D_J on the same
endpoint bank gives the corresponding simpler estimate. No
pair collision measure is substituted for the row measure.

Use literal shells I_B=[B,2B), B→∞ through ALL positive integers,
and J(B)≤B, J(B)→∞. If a fixed positive s satisfies

                     D_(J(B))^s(I_B) → 0,            (PV-G)

then PV-5/7 imply every fixed word has uniform limiting shell
frequency. This implies prefix frequencies: bisect [0,N) by
B=floor(N/2), using [B,2B) plus at most one discarded last row,
and recurse on [0,B). The O(log N) endpoints and finite early
part cost o(N); all remaining shell errors bounded by any
given δ for B large. The t<k origin rows cost O(k).
It would NOT suffice to prove the shell gate only on a sparse
subsequence of B without intervening-horizon control.

**Carry prevalence is paid, in both directions.** Let K≥1 be
fixed. For sufficiently large t, b^K T_t<1. If ε_t=1 then
x_t<T_t, hence the next K completed symbols are all zero.
If no ε transition occurs in (t,t+K], those K clipped symbols
are all b−1. Otherwise charge one of the transitions by TA-05B.
For any late I_B and fixed K,

    (1/B) #{t∈I_B: ε_t=1}
       ≤ freq_I_B(a_t...a_(t+K−1)=0^K),
    (1/B) #{t∈I_B: ε_t=1}
       ≤ freq_I_B(z_t...z_(t+K−1)=(b−1)^K)
                    + K O((B+K)/log(2+B+K))/B.       (PV-9)

The second term counts all eligible endpoints, not just a chosen
phase. Endpoint convention shifts fixed word frequencies by
O(K/B). Thus if either clipped OR completed alphabet is normal,
take B→∞ then K→∞ to get density-zero active carry.
By z=[a−ε_next]_b there are at most the translated active rows
digit differences, and any fixed L-word differs at at most L
times that rate (plus endpoint charge). Therefore their normality
is equivalent via an explicit density transfer; active carry
sparsity is a CONSEQUENCE of either normality, not an input.
This sharper prevalence implication does not replace DC-04 for
uncontrolled sources or growing word lists.

Conversely if π is normal, clipped z is normal by PV-9, every
fixed j and finite set of ages l sees uniform next symbol
conditional on H_j (count the whole intervening block). Hence
D_j^s(I_B)→0 for each fixed j, using truncation and bounded tail.
Choose J(B)→∞ sufficiently slowly by a diagonal argument,
even J(B)≤γ log_b B for any fixed γ>0. This proves PV-G is
equivalent to π normality in the **existential growing-depth**
sense at any fixed s≥0. Normality alone gives no rate at an
arbitrarily prescribed depth schedule. PV-G is a new gate, not
its proof. Shell cutoff, inverse norm, and active-carry phase
reveal are all explicit.

## PV-04. Strictly chronological predictive capital [PROVED LOCAL]

The full-bank P_J is an assessment. Here is a separate genuinely
causal instrument using only previously revealed next symbols.
At time t in I, form the query H_j(t) BEFORE revealing z_t.
For every context C, keep its previously seen histogram n_Ca
and total n_C. The normalized Dirichlet(1,...,1) predictor is

    p_t(a) = (1+n_Ca)/(b+n_C).

An empty row has p_t=uniform and is marked as empty; this prior
is an explicit coding reference, not a physical seed or new
arithmetic information. Update counts only after actual reveal.
No t+1 source state, future target, full row normalization or
target-dependent depth selection is used in the query.
For fixed j, exact finite evidence capital relative to the uniform
reference is K_I(j)=∏_(t∈I) b p_t(z_t). Write final counts N_Ca,
N_C=Σ_a N_Ca and r=#nonempty contexts. The product telescopes:

    K_I(j) = b^N ∏_C [ Γ(b)∏_a Γ(N_Ca+1)/Γ(N_C+b) ]
           = b^N / ∏_C [ binom(N_C+b−1,b−1)
                               multinomial(N_C; N_Ca) ].       (PV-10)

Proof: each successive observed symbol contributes one increasing
factor 1...N_Ca, and each denominator b...b+N_C−1.
Gamma here is the Euler factorial extension; no conflation with
GC's shape-order operator. This is exact on every tape, including
the authentic rotor. It is a pathwise likelihood ratio against a
coding reference, not probability that the digits are normal.

Let H_j^emp=Σ_C (N_C/N) H(p_C) and
A_j=log b−H_j^emp=Σ_C (N_C/N) KL(p_C||uniform).
For cell C the Dirichlet sequence likelihood is the average of
product likelihoods against the uniform simplex law (the integer
Beta integral equals PV-10). Thus it is no greater than the
empirical maximum exp(−N_C H(p_C)). Also
multinomial(N_C;N_Ca) ≤ exp(N_C H(p_C)) by the probability of
that count under p_C≤1. These give the precise capacity bracket

    N A_j − R_j ≤ log K_I(j) ≤ N A_j,
    R_j=Σ_C log binom(N_C+b−1,b−1)
           ≤ (b−1) r log(N+b).                      (PV-11)

No confidence assumption, stationarity or law of large numbers.
Pinsker's inequality and log v≤v−1 give

    (1/2)D_j ≤ A_j ≤ b D_j,

since ||p−u||_1≥||p−u||_2, upper bound by χ². For completeness,
the lower bound follows by grouping the coordinates p_a≥1/b
and using binary KL≥2(TV)² from its second derivative ≥4;
convexity/log-sum proves grouping cannot increase KL.
Consequently

    D_j ≤ 2 [log K_I(j)+R_j]/N,                     (PV-12)

where the numerator is nonnegative despite possibly negative
log capital. This is a quantitative causal future-innovation
bound in terms of **actual predictive gain** and explicit
capacity. For any schedule J(B)→∞ with b^J log B=o(B)
(because r≤b^J), an arithmetic upper bound

                      log K_(I_B)(J) ≤ o(B)           (PV-C)

would force D_J→0, then PV-7 and PV-9 close π normality.
Conversely normality yields such a slowly growing schedule.
When evidence is measured only at depths selected *after* reveal,
the identity still holds per depth, but a claim of ex ante
forecasting must charge the selection (or predeclare depth or
use a fixed mixture over candidate depths). For schedule chosen
only by B there is no lookahead. The unresolved estimate is to
bound actual capital, not to upper bound confidence on random
reference data. Under an iid uniform reference each one-step
capital multiplier has conditional mean 1, but that reference
calculation is NOT evidence about π.

The same instrument admits a fixed weighted ensemble of several
depths with prior weights w_j>0 summing to 1. Sum of their
capitals is exact mixture capital, with a strictly causal
prediction weighted by earlier capitals. A component K_j
satisfies log K_j≤log K_mix−log w_j, charging choice. This gives
a single capital bound that would simultaneously control all fixed
depths (e.g. w_j=2^(-j-1)), with their respective finite capacities.
This mixture is a sufficient simultaneous gate, not an assertion
that normality controls arbitrary high-complexity betting strategies.
A normal deterministic sequence can have exploitable information
outside the bounded-context class. Even a predictor that includes exact full rational state can
compute the next raw digit deterministically; granting it that
state for prediction would make a no-advantage claim impossible.
Retain state as proof witness; do NOT grant unrestricted
target-bearing causal queries. The finite observable sigma-field
and admissible predictor capacity are part of the theorem.

### Causal attention as a held-out score derivative

The positive prediction p_t is exactly the softmax of logits
log(1+n_Ca) in the historical context C. These logarithms summarize
the actual earlier matching counts; their normalization is not
an arithmetic equidistribution theorem. For any fixed logit
vector v_C, the per-label loss is log Σ_a exp(v_Ca)−v_C,z_t.
Its gradient is softmax(v_C)−e_(z_t); Hessian is
diag(p_C)−p_C p_C^T, PSD since its quadratic form is a variance.
At uniform logits, the conditional gradient mean is −P_J Y.
Its row-weighted squared norm is precisely PV-1, and uniform
Hessian on the zero-sum symbol subspace equals (1/b)I.
Thus the native conditional cancellation gate is the vanishing
of a **future-assessed score gradient**, in every increasingly
fine observable context, not the vanishing of the query/key
history derivative or of raw uncertainty. The network analogue
uses one-hot history match, causal masks and a normalized
count-value readout. General trained attention need not be such
a conditional projector; no architecture or learning claim
extends beyond this explicit statistical operator.

## PV-05. Gates, countercontrols, and the exact unresolved arithmetic [PROVED / OPEN]

The new gates are deliberately different from IR-6/7:
PV-G uses row-weighted conditional primitive energy at one deep
Gamma aperture. PV-C uses a single online entropy/evidence
ledger at that depth, with explicit regret correction. PV-C
is equivalent to unsmoothed D_J→0 under its capacity condition;
PV-G implies every FIXED D_k→0 and equivalence existentially,
but no claim that D_J^s and D_J are interchangeable at the
same growing depth. This limit qualification is important.
By PV-2/3 the age kernel is directly tied to authentic signed
forces and floor edges, and PV-5 makes discarding the inverse
or seam illegal. The primitive Fourier mode and primary-port
reference gap of IR-06 remains; rank/breadth alone does not
give either target. The predictor is a discriminator for a
missing cross-history arithmetic estimate, not its source.

Test controls:
- all-symbol lock: coherent history, maximum defect for every
  shape, causal capital grows exp(N log b−O(log N)).
- de Bruijn cycle: shallow perfect conditional cancellation
  but a deep deterministic lock; not normal. At depth two on one
  order-two cycle, every context is first contact, so capital is
  exactly 1 while the defect is 15/16; the capacity pays the entire
  hidden lock. This refutes dropping the regret term.
- hostile nonstationary tape: early counts cannot be replaced
  by final histograms in the chronological predictor.
- actual BBP: extract all raw digits via the exact critical
  numerator recurrence; independently reconstruct the native
  rational recurrence and verify finite PV-2, including a
  changed terminal mutation. Exact truncated Gamma vectors and
  conditional energies check PV-5/6 with quantified tails; causal
  factor products verify PV-10 separately from grouped counts.
  Finite shell receipts are diagnostics, not a universal proof.
- missing future labels: target evaluation must be delayed; a
  truncated target without its tail mark is not GC transport.

The next arithmetic lamp is **selected predictive capital
nonconcentration** under the genuine chronological prime jets,
or equivalently sufficient fixed-shape future Γ innovation.
A proof must upper bound capitals on the actual zero-origin
tape, not invoke the uniform comparison law. Retain signs,
CRT information, carry, seam, chronology and admissible receiver.
The old reference-only and force-only controls remain hostile
requirements. None of PV-01–04 resolves that estimate; no
normality, RH, Collatz, trained-model semantics or physical GR/QM
claim follows. The attention connection is an exact finite
conditional operator, and cap/entropy identities supply a
proper assessment of a held-out answer rather than a confidence
score. This is causal differentiation of observed history
tested against as-yet-unseen distinctions.
