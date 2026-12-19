# PRINCIPIA RANGI ADELICI — native rank matrix rigidity

2026-12-17. Additive child of [VA #949](../principia_vacui_adelici/MANUSCRIPT.md)
at a2b464e5a802aee5f251b83b9b9c6bd07e1f6049. Depends on PL #948,
PA #947, IP #946, TR and LC. No modification to imported or core
material. **Literal selected cancellation OPEN.**

**Steelman.** The observer lives in the carrier: the causal
history, null, arithmetic anchor and measured ranks should be
represented on the same authenticated chart. We derive exact
rank matrix elements with the anchor included, a uniform temporal
bound even for every individual high-order matrix element, and
decay of rank and historical action in an additive common-null
ensemble (distinct from raw Galois labels). The residual is the
coherent selected quadratic form at the actual origin. An exact
null-preserving hostile family retaining the anchor refutes
deducing that form's decay from small matrix elements alone.

## AR-01 — A shared carrier, exact null, and anchored rank chart

(PROVED LOCAL.) Recall [LC-01–04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md):
for the original zero-seeded P and Q, shared force additions
in g_n^-1 Z, g_n=lcm(3,2n-1), leave their exact difference
unchanged. Their accumulated difference belongs to H_n^-1 Z,
H_n=lcm(g_1,...,g_n). Use literal P U_n, its rounded
C_n=floor(H_n U_n)/H_n, a_n=U_n-C_n, x_n={U_n},
v_n={C_n}, and PA's z_n={C_(n+1)/16}. The canonical a_n
and source correction c_n are kept throughout.

For the fixed shell I_B=[B,2B) choose the genuine first common
prime birth bank

    P_B = {p prime: B<p<=2B-1, p>=5},
    M=Π_(p in P_B) p, t_p=(p+1)/2.

These births occur before or at B. M|H_B, gcd(M,16)=1 and
log M=(1+o(1))B by classical PNT. This bank is entirely
different from the raw large P-only pole bank of PL/VA-04.
For p in P_B make a common change j_p/p at clock t_p
with 0<=j_p<p, holding all other force marks fixed.
These additions belong to the true instantaneous common
denominator lattices. Choose their residues by CRT for y mod M:

    j_p = [y(16^(B-t_p) M/p)^(-1)]_p.

Then the common difference at every n>=B modulo one is

    16^(n-B)y/M.

The exact unwrapped P-Q null is unchanged at all clocks.
Every earlier H_n anchor a_n is unchanged as well: at a
time bearing a difference, each contributing p has already
entered H_n. Thus the real phase chart on this genuine common
carrier is, for theta=x,v or z,

    theta_n(y) = {theta_n+16^(n-B)y/M}.                    (AR-CHART)

For z this uses the exact rounded C_(n+1) expression divided
by 16, not an approximation to its digit label. These are
common-null histories embedded in the same actual source
geometry, with shared anchor. They are allowed before the
literal small-positive-force gate. At y=0 every j_p=0; any
other y has some j_p>=1, so rP(t_p)+j_p/p exceeds 1/g_(t_p).
LC-03 excludes it from the literal source. There is no second
independent randomly sampled observer or noise assertion.

Work on the finite counting Hilbert space of y labels,
with normalized Fourier kets

    |chi_j> = M^-1/2 Σ_y e(j y/M)|y>.

For rank cutoff tau in [0,1], define the multiplication operator

    R_n(tau)|y> = (1[theta_n(y)<tau]-tau)|y>.

Use half-open intervals, ties retained, and allow arbitrary
cutoff tau_n per clock in the matrix bounds below. This
operator and the actual state |y=0> come from the same
carrier chart; the state is not replaced by its vacuum.
Haar over the label bank is only a reference measure.

## AR-02 — Exact real-rank matrix elements, temporal rigidity

(PROVED LOCAL, pointwise matrix-element bound.) Write

    j_n=floor(M theta_n), alpha_n=theta_n-j_n/M,
    N_n=clamp(ceil(M(tau_n-alpha_n)),0,M),
    q_n=16^(n-B) mod M.

Then theta_n(y)=alpha_n+[j_n+q_n y]_M/M, with
0<=alpha_n<1/M. Rank selection is simply the first N_n
ordered grid cells. This is the actual canonical anchor
(in x chart including a_n), not a replacement by an
independent random phase. For r=v-u mod M and
h_n=r q_n^-1 mod M, substitute the exact affine grid
coordinate in the matrix element:

    <chi_u|R_n(tau_n)|chi_v>
       = e(-h_n j_n/M) (1/M) Σ_(k=0)^(N_n-1) e(h_n k/M)
                      -tau_n 1_(u=v).                    (AR-MAT)

For r=0 its absolute value is <=1/M by counting grid
cells. For r!=0, let H(h) be the nonzero centered integer
representative mod the odd M. The finite geometric sum
and sin(pi |H|/M)>=2|H|/M yield

    |<chi_u|R_n|chi_v>| <= 1/(2|H(h_n)|).

### High-relative-conductor time estimate

Choose K=16^L with L the largest nonnegative integer
satisfying K(K+1)<M. For sufficiently large B, L>=1;
L=(1+o(1))B/(2 log16). Partition I_B into consecutive
blocks of length <=L, count J=ceil(B/L)=O(1).
For small finite M with L=0 the trivial norm bound suffices.

For each r!=0, take any two clocks n<m in one block
where |H(h_n)|,|H(h_m)|<=K. The native power transport
implies H(h_n)=16^(m-n) H(h_m) mod M.
The absolute difference of the lifts is <=(1+K)K<M,
so it is ZERO as an integer. The small-representative
hits in that block therefore have strictly decreasing
magnitudes in steps of factor at least 16, hence

    Σ_(small hits) 1/|H(h_n)| <= 16/15.

Large representatives each contribute <=1/K. Sum
AR-MAT by the triangle inequality to get the uniform
time-averaged real-rank bound

    |<chi_u|mean_n R_n|chi_v>|
      <= (8/15) J/B+1/(2K)       (u!=v),                 (AR-OFF)
      <= 1/M                    (u=v).

This holds for EVERY character pair, arbitrary actual
anchor sequence and time-varying cutoffs. It is a
pointwise matrix-element inequality on the genuine
null-conditioned common carrier, not a sample over label
pairs. The nonzero modes need not be independent in time.
The O(B^-1) rate follows from the no-wrap integer lift,
not a statistical assumption about the selected digits.

The CRT tensor identifies any ordinary nonzero character
r with a bank of prime charges. In particular its character
is nontrivial at p exactly when p does not divide r.
A real harmonic h with 0<|h|<min P_B induces the label
difference q_n h mod M, nontrivial at EVERY bank prime.
This supplies an exact coupling between low geometric
harmonics and full-order arithmetic interactions. High
arithmetic order does not imply high real frequency.

For any normalized character state with support size s,
expectation of mean R has absolute value at most
1/M+((8/15)J/B+1/(2K))s by Cauchy. Thus every o(B)-sparse
character state obeys the rank limit. More generally use
the l1 norm squared of its character amplitudes instead
of s. The literal |0> is a uniform coherent superposition
of all M characters and does not satisfy that sufficient
condition. Section AR-06 refutes substituting it.

## AR-03 — Exact rank correlation and null-compatible low interactions

(PROVED LOCAL.) The same AR-CHART gives a fully explicit
pair rank count, including real anchor and multiplicative
order. For n<m let A=q_m q_n^-1=16^(m-n) mod M and
c=j_m-A j_n. Among the first N_n rank cells, the child
position is [Ak+c]_M. The exact overlap count is

    count_(n,m)=F(N_n,M,A,c)-F(N_n,M,A,c-N_m),
    F(N,M,A,c)=Σ_(0<=k<N) floor((Ak+c)/M).                 (AR-COUNT)

This follows from the identity 1_[z]_M<R =
floor(z/M)-floor((z-R)/M). Euclidean floor-sum descent
evaluates F without iterating M labels, including signed
c. First remove the integer quotients of A,c, then for
0<=A,c<M use y=A N+c. If y<M the remaining sum is zero;
otherwise transpose the lattice staircase to reduce to
F(floor(y/M), A, M, y mod M). The implementation repeats
with the peeled contributions. The tests compare against
direct enumeration independently for all small signed
inputs, anchored pair counts and shell second moments.
This computes real-rank covariances on the same causal
carrier, with no new observation of independently sampled
phase points.

### Full uniform rank RMS estimate

For any n<m in a block of AR-02, set b=16^(m-n)<=K
and let theta_m(y)={b theta_n(y)+zeta}, where zeta is the
actual accumulated affine increment. In continuous Haar
on the parent circle, the b inverse cells each have
length 1/b and a target interval of length tau_m occupies
a fraction tau_m in each. Intersect with the parent rank
interval; only two partial cells contribute to the
centered correlation, bounded in magnitude by 2/b.

On the M-grid with actual shift alpha_n, an interval
count differs from its continuous mass by <=1/M.
The intersection of a parent interval with the b
preimage intervals has at most 2b components. Including
the two marginal centering terms, the discrete signed
correlation is bounded by

    |E_y R_n R_m| <= 2/b+(2b+2)/M.

The diagonal is <=1. For a block of length ell,
summing by temporal lag gives

    E_y |Σ_block R_n|² <= (19/15)ell+4 ell²(K+1)/M.

For the entire shell Minkowski and Cauchy give

    ||mean_n R_n||_(L²(y)) <= sqrt(19 J/(15B))
                                   +2 sqrt((K+1)/M).     (AR-RMS)

This holds uniformly in all cutoffs and actual anchors,
including on circular translated rank arcs. The mean-square
rank discrepancy in the full common-null ensemble is O(1/B).
This is an arithmetic reference theorem on null-preserving
labels; it still averages the alternate marked forces.

### Pointwise low-order rank suppression with exact null retained

For S subset of P_B, averaging the corresponding j_p
leaves every other label fixed. At n>=B their combined
phase offset runs uniformly through a translated grid
of size M_S=Π_(p in S)p. Hence for every rank cutoff

    ||P_S R_n||_infty <=1/M_S.

This also holds for the time average and at every frozen
label, including the literal one. Use the commuting
additive label projections to form the exact ANOVA
components f_A=prod_(p in A)(I-P_p) prod_(p notin A)P_p f
of the rank field f. Then

    ||Σ_(|A|<=d) f_A||_infty
       <= Σ_(|A|<=d) 2^|A| / Π_(p notin A)p.

With m=|P_B|=O(B/log B), fixed eta>0, d=floor((1-eta)m),
this is <=3^m B^(-eta m)=exp(-eta B+o(B)).
This is selected pointwise suppression of low interaction
orders on the EXACT-null common carrier, in contrast to
the raw pole Galois reference. It is not an estimate of the
remaining high-order coherent sum. By orthogonal projection
and AR-RMS its high-order part has squared L²(y) norm O(1/B).
All those projections are of geometric rank and share the
same source anchor.

## AR-04 — Exact common-null Green and historical action bound

(PROVED LOCAL, reference mean and individual matrix elements
including the high-order sector.) Unlike the raw Galois
averages of PL and VA-05, every additive label in AR-01
preserves the entire joint arithmetic null AND anchor.

The Bernoulli Green G(t) has Fourier weights 1/(2pi²h²)
for h!=0, is continuous and bounded by 1/6 in absolute
value. At n<m put g=gcd(M,16^(m-n)-1). The difference
theta_n(y)-theta_m(y) runs through a translated uniform
M/g-grid (each point g times). Exact Bernoulli multiplication
therefore gives

    E_y G(theta_n(y)-theta_m(y))
      = (g/M)² G((M/g)(theta_n-theta_m)).                  (AR-GREEN)

In a block of AR-02 with n<m, g<=16^(m-n)-1<=K.
The diagonal is 1/6. With the Hilbert Green feature Psi,

    E_y ||Σ_block Psi(theta_n(y))||²
        <= ell/6+ell² K²/(6M²).
    (E_y J_B)^1/2 <= sqrt(J/(6B))+K/(sqrt(6)M).

In particular E_y J_B=O(1/B). The exact all-label mean in
the receipt is evaluated using common integer denominators
and AR-GREEN, not enumeration or floating harmonics.

### Full folded action, now under null-compatible additive labels

Use the exact z_n(y) of AR-CHART and PA's g_n(y).
Its Gram kernel is the PL sum of L(s z_n(y)-t z_m(y))
over s,t in {1,2,4,8}, with L(u)=1/4-||u|| and odd
Fourier harmonics only. For each such pair put

    g_(n,m,s,t)=gcd(M,s-t16^(m-n)),   n<=m.

When n=m this means gcd(M,s-t), including gcd(M,0)=M.
Again exact grid multiplication (M/g odd) gives

    E_y L(s z_n(y)-t z_m(y))
      = (g/M)² L((M/g)(s z_n-t z_m)).                     (AR-FOLD)

For n<m in one short block the integer s-t16^(m-n)
is nonzero (s,t are in {1,2,4,8}) and its magnitude is
<=8+8K. Thus the off-diagonal sixteen-term average is
bounded in magnitude by 4(8+8K)²/M². For the diagonal,
||g_n||²<=4. Consequently

    E_y ||Σ_block g_n(y)||²
      <= 4ell+4ell²(8+8K)²/M².

Let A_B(y)=Σ_(j=1)^B ||Σ_(n=B)^(B+j-1) g_n(y)||²,
the literal PA4 normalized-clock-exposure action, evaluated
on the exact common-null histories. Split each prefix across
the same <=J blocks and apply Minkowski, then (a+b)²<=2a²+2b²:

    E_y ||Σ_prefix(j) g_n||²
      <= 8Jj+8j²(8+8K)²/M².

Summation proves the genuine null-compatible mean bound

    E_y [A_B(y)/B³] = O(1/B).                             (AR-ACTION)

Let A^op_B multiply by A_B(y)/B³. It is positive. The
Fourier basis has uniform coordinate magnitude, so its
diagonal equals E_y A_B/B³. By positive-form Cauchy
or directly bounding the character sum,

    |<chi_u|A^op_B|chi_v>| <= E_y A_B/B³ = O(1/B).        (AR-POS)

This is a native temporal matrix-element bound for the
full real-rank historical action, not merely a rank
indicator. It holds for arbitrary u,v including those
whose difference has FULL common-prime interaction order.
In the additive CRT chart, selecting ANOVA degrees in
the multiplication function is exactly a Fourier mask
on the difference character: degree is the number of
p with p not dividing that difference. Thus every retained
high-order matrix element obeys the same AR-POS bound.
Furthermore A_B/B³<=4 for all B (since ||g_n||<=2).
For the orthogonal projection onto ANY collection of
high-order interaction degrees,

    ||proj_hi (A_B/B³)||²_(L²(y))
        <= E_y (A_B/B³)² <=4 E_y A_B/B³=O(1/B).

This is full high-order historical action cancellation
in mean square on an authentic exact-null-conditioned
common-conductor bank. Unlike VA-05, the exact null
does not freeze these additive prime labels. The
canonical force gate still freezes them. No projection
to a vacuum has been asserted for the literal origin.

### AR-04b — Uniform macroscopic pair suppression from the order bank

(PROVED LOCAL, stronger quantitative result on the exact-null
reference; pointwise low-order bound also.) The short-block
argument above does not use the following stronger arithmetic
fact. Uniformly for all integer exponents 1<=h<=4B+3,

    log gcd(M,2^h-1)=o(B).                                (AR-ORDER)

Proof. A prime dividing this gcd has multiplicative order
e=ord_p(2) dividing h and p-1. The primes whose order
e<=B^(1/3) divide prod_(j<=floor(B^(1/3)))(2^j-1).
The logarithm of the product is O(B^(2/3)), so among
p>B there are O(B^(2/3)/log B) such primes. For large order
e>B^(1/3), each e|h imposes p=1 mod e in the interval
(B,2B), containing at most B/e+1 such integers. There are
at most O_epsilon(h^epsilon) divisors of h for every fixed
epsilon>0: for large primes p, a+1<=2^a<=p^(epsilon a);
the finitely many smaller primes contribute a bounded factor
by taking the maximum of (a+1)/p^(epsilon a) over a>=0.
Thus choosing epsilon=1/12 gives O(B^(3/4)) large-order
primes, uniformly in h. Multiplication by log(2B) proves
AR-ORDER. This uses elementary order counting and the same
bank size from PNT. In particular the entire exponential
common conductor cannot recur within the scaling horizon.

Every distinct time-cut pair (n,s)!=(m,t) in AR-FOLD has
slope after removing powers of 2 equal up to sign to
2^h-1 for some 1<=h<=4B+3, because s,t are powers of two.
The gcd with M is unchanged by those powers of 2. Likewise
each distinct-time pair of AR-GREEN has exponent 4(m-n).
Using AR-ORDER in the exact multiplication formulas proves

    |E_y L(s z_n(y)-t z_m(y))| <= (1/4) exp(-2B+o(B)),
                  for (n,s)!=(m,t),
    |E_y G(theta_n(y)-theta_m(y))| <= (1/6) exp(-2B+o(B))
                  for n!=m.                             (AR-PAIR)

This is uniform even at macroscopic separation. Both exact
means now have asymptotics with their leading diagonal paid:

    E_y J_B = 1/(6B) + O(exp(-2B+o(B))),
    E_y [A_B/B³] = (B+1)/(2B²) + O(exp(-2B+o(B))).         (AR-TRACE)

For the folded action each (same-clock,same-cut) entry
is L(0)=1/4; across four cuts it gives exactly one per
clock in every prefix. Every other entry has the bound
AR-PAIR, so sum the genuine prefix exposures. The second
formula also sharpens the uniform POS matrix bound with
its explicit leading constant.

The signed macroscopic action on any fixed lag mask
|n-m|>=epsilon B thus has reference mean exponentially
small. Its high-order component also has L² decay.
For each fixed row n, form the weighted future vector
Z_n=Σ_(m>=n+ceil(epsilon B)) (2B-m) g_m(y)
with true g_m of PA. By AR-PAIR its expected squared norm
equals Σ_m (2B-m)²+O(B^4 exp(-2B+o(B)))=O(B³),
since same-clock mixed-cut terms are exponentially small.
Then ||<g_n,Z_n>||_L²<=2||Z_n||_L²(H)=O(B^(3/2)).
Sum rows with factor 2/B³ to obtain O(B^-1/2) L²
norm of the normalized full macroscopic signed action.
Orthogonal ANOVA projection onto any high-order degrees
is contractive. This proves the genuine null-compatible
macroscopic high-order action bound O(B^-1/2) in reference
L², with no reference variation of the raw P-Q null.

There is a complementary pointwise bound on low-order
terms of that same action. For any distinct pair, among
the common prime bank only O(B^(3/4)) primes divide its
slope by AR-ORDER's counting proof. For a subset S,
averaging in these inactive primes has no effect, whereas
the active ones generate a full additive grid of size
M_active=prod_(p in S,p not dividing slope)p. Exact
L multiplication bounds the absolute projected kernel
by 1/(4 M_active²). If |S|>=eta m, m=|P_B|, fixed eta>0,
then log M_active>=eta m log B-O(B^(3/4)log B)
=eta B+o(B), since m log B=B+o(B). Thus the low-degree
ANOVA sum through floor((1-eta)m), each term a product
of complements and omitted-prime averages, has absolute
bound (1/4)3^m exp(-2eta B+o(B)) on every label.
Summing normalized macroscopic exposures proves the
same exponential scale at the literal label. This
refines PL-04 from the raw Galois bank to an additive
EXACT-null bank with no primary-null cost.

The full residual high-order macro field still has a
potentially coherent pointwise value. The theorem trades
neither the authentic force gate nor selection of y=0
for a statistical independence assumption.

## AR-05 — Carrier-first selected quadratic form and coherence debt

(PROVED identities; selected bound OPEN.)
The measured rank operator and the causal label ket
derive from the same affine history chart AR-CHART.
Take the literal source state |y=0>. In the conjugate basis

    |y=0> = M^-1/2 Σ_u |chi_u>.

For any diagonal-in-label real multiplication field F,
write C_F(r)=<chi_u|F|chi_(u+r)>, independent of u.
Then the literal expectation is exactly

    <0|F|0> = Σ_(r mod M) C_F(r).

The r=0 component is its genuine common-null mean;
a partial sum over any o(B) difference characters of
mean rank (or action) tends to zero uniformly by AR-OFF
and AR-POS. A surviving fixed positive bias in these
observables therefore requires a macroscopic number of
coherent differences; no o(B)-sized set of unchanged
coefficients can supply it. A single interaction degree
may itself contain exponentially many such differences. The full source ket is not a Haar
density or a dephased mixture in the character basis.
For a normalized source-described state with Fourier
amplitudes b_u the relevant factor is the actual
off-diagonal sum Σ_(u!=v) conj(b_u)b_v C_F(v-u).
This is a shared encoding of source and observable,
with causal history retained in C_F, rather than two
assumed independent marginal laws.

For the literal path the high-order rank bound required
for normality is a signed cancellation of that coherent
sum. The small-force gate selects |0>, without pricing
the selected coherent sum. AR-ACTION alone does not
prove its pointwise value small and AR-POS alone gives
the unhelpful bound O(M/B) if the entries are all summed
in absolute value. The no-go control below shows this
loss cannot be ignored.

## AR-06 — Hostile: a null- and anchor-preserving macroscopic lock

(PROVED LOCAL, horizon-dependent common label; source
small-force contract violated.) This test also confirms
that the operator norm cannot obey the small-entry
estimate. Let X=pi/16=Σ_(j>=1)16^-j rP(j) and take the
rational partial sum X_N with N=3B+8. Positivity and
rP(n)=O(n^-2) bound the tail by O(16^-N/N²).
Select y mod M nearest to -M 16^B X_N, using CRT in AR-01.
Thus the completed phase at B is within 1/(2M)+O(16^(B-N))
of zero. During the next

    L_lock=floor(log_16(M/B)) = (1/log16+o(1)) B

clocks, the completed phase is within O(1/B) of zero.
The raw, rounded and shifted charts differ from the
completion by O(B^-2)+O(H_B^-1), uniformly in the shell
and y. The phase remains inside a fixed centered arc
of length 1/8 for this prefix for large B.

The selected-null ensemble contains this exact label, with
the original zero seed and every actual canonical anchor
unchanged. Its shell discrepancy on that arc has liminf
at least 1/log16-1/8>0 since all later hits are nonnegative.
Consequently the norm of mean rank on the label space
does not vanish, in spite of its O(B^-1) individual
matrix-element and O(B^-1/2) RMS bounds.

There is also a direct positive historical action
obstruction. In the locked prefix each shifted state
converges uniformly to zero on the circle. L is continuous
and the corresponding binary feature distance squared
is 2||x-y||, so the four-term folded state approaches
g(0) of norm 2 uniformly. For every prefix j<=L_lock,

    ||Σ_prefix(j) g_n(y)|| >= (2-o(1)) j.

All subsequent PA prefix norms are nonnegative, and

    liminf A_B(y)/B³ >= 4/[3(log16)³] > 0.

Thus the positive-action operator norm also cannot decay
uniformly even though every character matrix entry does.
This label choice differs with B and fails the small-force
gate (at least one j_p/p nonzero). To guarantee this
without assuming anything about the literal path, if the
nearest y=0, use y=1; this increases the matching
error by at most 1/M and preserves the same conclusions.
The finite probe and this deterministic rule do not
assert anything about pi's actual normality. Earlier
TR-06 provides a single fixed infinite envelope mutant,
with distinct quantifiers.

The frame variations preserve exact null and source-
dependent anchors, so null-conditioned vacuum invariance
and anchor stability alone cannot upper-bound the real
rank at a point. The full original small-force passport
distinguishes them. There is still no theorem converting
the selected coherent sum into a force cost that pays it.

## AR-07 — Verdict and next arrow

AR-01/02 give native common-null rank matrices and
uniform temporal small-entry estimates. AR-03 gives
exact floor-sum rank covariance and low-order rank
suppression, uniformly including the selected label.
AR-04 establishes full historical action high-order
cancellation in L² on the genuine exact-null-compatible
reference and bounds EACH high-order character matrix
element. AR-04b sharpens the trace, pays all macroscopic
pair means exponentially and the low interaction orders
pointwise, with a high-order macroscopic L² bound. AR-05 isolates the coherent sum for the
carrier-embedded selected ket. AR-06 refutes a passage
from small entries, vacuum and anchor alone to a pointwise
rank or action upper bound. These uses of the first
common-conductor prime bank are distinct from the earlier
P-only raw-prime Galois conditioning cost.

Next independent proof target: a signed arithmetic
estimate on the full coherent matrix element sum of
AR-05 at the actual joint zero-force MARK, using the
canonical injection sequence itself, rather than a
dephased or freely filled carrier. A valid estimate must
exploit the quantitative original source passport to
exclude the AR-06 histories and TR-06 fixed mutant.
The current proof does not establish that estimate.

**Ledger.** AR-01–04 PROVED LOCAL, classical PNT for
the bank size only. AR-05 algebra PROVED, selected signed
sum OPEN. AR-06 PROVED hostile family. Selected base-16
normality, RH, Collatz, physical EHHS claims OPEN. No
priority claim. Exact finite verification in VALIDATION.md.
