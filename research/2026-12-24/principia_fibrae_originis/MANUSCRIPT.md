# PRINCIPIA FIBRAE ORIGINIS
## Same-endpoint age transversality and actual prime-resolved complementary fiber cancellation

Research child of MEMORIAE ORIGINIS #1048, remote
2f248819ad02e533922803c68c246ba426a3837d, local 0ac83be9,
common tree d99da200b99a7336b7875eec281bdab0af247001.
2026-12-24. No archival source modified.

### Hole contract

* Target: the authentic zero-origin selected anchor, not a uniform
  distribution over candidate CRT indices. Absolute Weyl cancellation
  on the full BBP orbit remains open.
* Cut: compare genuinely distinct birth cuts reaching the SAME
  endpoint. Prove joint cancellation of the inherited complement and
  innovation quotient against bounded tests of the actual protected
  prime packet for a density-one set of admissible observer ages.
* Dependencies: MO-01/02's exact anchor split and signed analytic
  derivative hierarchy; GO's true future kernel; CG-02/03's protected
  prime residue and sparse switch history. UMBRAE provides literal
  row/lane/prime-power/integer marks. The age bank is prescribed before
  observing phases, no seed sampling.
* Weakest sufficient form for this cut: mean-square cancellation over a
  growing sublogarithmic bank of authentic ages, UNIFORMLY in a bounded
  common-endpoint weight (the weight may be data-dependent, but must
  be the same across ages after endpoint transport).
* Novelty tax: this yields actual selected complementary-anchor
  equidistribution jointly with the innovations at most ages, not just
  relative characters or non-atomicity. It is weaker than absolute
  normality; even the same forcing with a forbidden seed passes the
  smooth twisting lemma. The prime-packet persistence lemma uses
  literal source support. The absolute completed phase survives in a
  specific resonant character. No theorem about arbitrary predetermined
  single age sequences is claimed.
* Cheapest falsifiers: align births rather than endpoints, use an
  age-dependent phase weight, forget prime switches, omit the virtual
  field, move a protected primary residue, or include the resonant
  mode. Fresh finite regions, exact CRT checks and directed phasor
  intervals below. A finite receipt is not an asymptotic proof.
* Next lamp: the absolute character or, equivalently, the resonant
  complementary/virtual joint mode conditional on the protected packet.
  Pathway gap; not evidence for or against pi normality.

Read-only antecedents: [MO](../principia_memoriae_originis/MANUSCRIPT.md),
[GO](../principia_genesis_observatoris/MANUSCRIPT.md),
[CG](../principia_compensationis_geometricae/MANUSCRIPT.md),
[PC](../principia_capacitatis_complementariae/MANUSCRIPT.md),
[UMBRAE](../../2026-12-22/principia_umbrae/UMBRA.md).
See [Oily milestone](../principia_memoriae_originis/OILY_MILESTONE.md)
for the positive analytic tower, whose normalization is unchanged here.
Classical CRT, Gauss's supplementary law for 2, Fourier approximation,
Gram estimates and elementary differencing are ingredients; no claim
of academic priority. The new combination is a same-endpoint,
prime-persistent, actual-age selected cancellation theorem.

## FO-01 — Parallel transport to the same endpoint

Use b=16, e(x)=exp(2πix), A=π/16 (classical BBP identification),

    r_j=4/(8j−7)−2/(8j−4)−1/(8j−3)−1/(8j−2),
    U_0=0, U_(N+1)=bU_N+r_(N+1), A_N=b^(−N)U_N,
    T_N=Σ_(k>=1)b^(−k)r_(N+k), U_N+T_N=b^N A.

Choose an absolute endpoint n∈I_B=[B,2B)∩Z and age t,
so that N=n−t is its birth cut. All ages in this manuscript
are O(log B) and hence N>=0 for sufficiently large B.
The actual inherited and virtual lifts are

    Z_(n,t)=b^t U_(n−t)=b^n A_(n−t),
    Y_(n,t,j)=b^t T_(n−t+j), j>=0,
    G_n=b^n A, Z_(n,t)+Y_(n,t,0)=G_n.                  (FO-1)

At j>0 the birth window moves the endpoint to n+j but the
age is still t. Its chronological innovation is

    D_(n,t,j)=b^t r_(n−t+j+1)=b Y_(n,t,j)−Y_(n,t,j+1).

Thus the full window of raw decks is determined by
Z_(n,t) plus its actual marked innovations; no raw anchor
has been discarded. At a common endpoint, G_n is exactly
the same for every t. The marks are not independent rolls:
one global history generates the entire two-index family.
Use of endpoints rather than a common birth bank changes
any bounded fixed-age mean by at most 2t/B when reindexed,
but makes the shared factor exactly common to all ages.

For d>=0 an integer and fixed 0<α<1, let

    t0=floor((d+2+α)log_b B),
    M=max(1,floor((log_b B)^(2/3))),
    J_B={t0,...,t0+M−1}.

Then M→∞, M=o(log B), and uniformly for t∈J_B,
b^t/B^(d+2)=B^(α+o(1)). The sublogarithmic width is deliberate:
it enables persistence of the actual prime packet (FO-03).
The 2/3 power balances the RMS Gram cost and the prime-switch
loss (see FO-10). For the smooth twisting lemma by itself, one may instead
use all integer ages between (d+2+α0)log_b B and
(d+2+α1)log_b B, with 0<α0<α1<1. No age in these banks
was chosen according to a measured carrier phase.

## FO-02 — Transverse Gram rigidity at the actual origin

Let P(z) be a fixed nonzero real polynomial, with root
order s at z=1, 0<=s<=d. Write P=(z−1)^s H(z), H(1)≠0.
Let f(n)=P(E)T_n, where E is unit shift in n.
MO-02 proved that, for each fixed k>=0,

    f^(k)(n)=c_(P,k) n^(−s−k−2)+O_(P,k)(n^(−s−k−3)),
    c_(P,k)=(-1)^(s+k) H(1)(s+k+1)!/64 !=0.           (FO-2)

This is from differentiation of the native integral
T_n=∫_0^1 x^(8n)R(x) dx,
R=(1−x)/[(2−x²)(x²−2x+2)], after x=e^(−w).
The continuous n is only used for derivative bounds. The
source/selected phases are evaluated at integer births.

Define genuinely observed-age phasors on the same endpoints

    v_t(n)=e(b^t f(n−t)).

For distinct t,u∈J_B, assume t>u and write
g_(t,u)(x)=b^t f(x−t)−b^u f(x−u).
For any fixed k, uniformly on x∈[B−O(1),2B+O(1)] and
t,u in this bank,

    g^(k)(x)=(b^t−b^u)c_(P,k)x^(−s−k−2)
                   +O_(P,k)(b^t log B x^(−s−k−3)). (FO-3)

Both shifts are O(log B); expanding the power and error
of FO-2 proves the formula. Since b^t−b^u>= (1−1/b)b^t,
the relative error is O(log B/B), uniformly even on
adjacent ages. The sign of every needed derivative is fixed
for large B. This applies equally on the wider age interval
with fixed α0,α1 stated above.

We prove the uniform off-diagonal Gram estimate

    ε_B=max_(t != u in J_B) |B^(-1) Σ_(n∈I_B)
                          v_t(n) conj(v_u(n))| ->0. (FO-4)

Case s=d: put C=(b^t−b^u)/B^(d+2). It lies between constant
multiples of B^(α0) and B^(α1) on the wide bank
(up to bounded endpoint rounding), or B^(α+o(1)) on J_B.
Rescale x=By. The first derivative in y has magnitude ≍C,
the second O(C); integration by parts gives O(1/C).
The unit-grid Riemann-sum error is O(C/B). Both vanish
uniformly. For J_B in particular

    ε_B=O_P(B^(−α)+B^(α−1+o(1)))                      (FO-5)

in this base case. For a fixed positive lag h, a difference
g(x+h)−g(x) has k-th derivative ∫_0^h g^(k+1)(x+v)dv.
Thus it obeys FO-3 with s replaced by s+1 and the nonzero
leading coefficient h c_(P,k+1) (the error constants may
depend on the fixed lag). After d−s repeated fixed differences
the base estimate applies. To lift back, extend the sequence
of unit phasors by zero, average its H shifts and apply
Cauchy–Schwarz. For each fixed H and each pair of ages,
the squared mean is bounded by

    (1+H/B) [1/H+(2/H)Σ_(h=1)^(H−1)(1−h/H)|corr_h|],

where corr_h=B^(-1)Σ a_(n+h)conj(a_n). The missing edges
have mass O(H/B). Apply the same bound to the differenced
phases recursively. Taking sup over age pairs before
B→∞ is legitimate by the uniform estimates and the fixed
finite lag bank. Then H→∞. This proves FO-4 without any
unproved cancellation of the absolute origin.

For any endpoint weights w_B(n), |w_B(n)|<=1, define

    C_t(w,P)=B^(-1)Σ_(n∈I_B) w_B(n) e(b^t f(n−t)).

The vectors v_t have unit norm in the normalized finite
Hilbert space on I_B. Their Gram matrix has diagonal 1
and absolute off-diagonal <=ε_B. Its operator norm is
<=1+(M−1)ε_B, by bounding each absolute row sum (or
Cauchy–Schwarz on its quadratic form). The squared norm
of the adjoint analysis map is the same Gram norm.
Consequently

    (1/M)Σ_(t∈J_B)|C_t(w,P)|²
             <= (1/M+ε_B) B^(-1)Σ_n |w_B(n)|²
             <= 1/M+ε_B.                             (FO-6)

### Quantitative uniform Gram estimate

In the sublogarithmic bank the fixed-lag proof can be
strengthened to a power saving for every fixed d. Put
k=d−s, θ=(1−α)/(4 max(1,d)), H=floor(B^θ).
Use k successive differences with integer lags between 1
and H. The integral formula for each difference gives the
r-th derivative of the k-fold difference as the integral
of g^(k+r) over the rectangle [0,h1]×...×[0,hk].
All shifts are O(dH+log B)=o(B); FO-3 and its power expansion
therefore give a leading derivative of fixed nonzero sign
and size ≍(∏h_i)(b^t−b^u) B^(−d−r−2), with relative error
O((dH+log B)/B). Constants may depend on fixed P,d,α.
After rescaling n=Bx, the phase derivative scale is

    C'=(∏h_i)(b^t−b^u)/B^(d+2),
    B^α ≪ C' <= B^(α+kθ+o(1)).

It is bounded below by a positive constant times B^α,
and its upper power is strictly below 1, since
kθ<= (1−α)/4. The nonstationary first/second derivative
Riemann-integral estimate gives O(1/C'+C'/B)
uniformly in ALL these lags, hence
O(B^(−β)) with β=min(α/2,(1−α)/2)>0.
When lifting one step back the zero-padding edges differ
from the full differenced sample by O(H/B). The displayed
Cauchy–Schwarz estimate with H=floor(B^θ) gives squared
mean O(B^(−θ)+max corr+H/B). Since θ<=1/4, the H/B term
is absorbed by B^(−θ). Iterating k times proves

    ε_B=O_(P,d,α)(B^(−κ)),
    κ=min(θ,β)/2^(d−s)>0.                           (FO-6a)

For k=0 the direct FO-5 already implies this conservative
rate. The proof only uses uniform derivative estimates
of finite fixed order and no unproved exponential-sum
estimate. For the wide age bank replace α in the lower
bound by α0, in the upper exponent and θ by α1.
Thus we may use explicit vanishing thresholds in FO-6.
The same inequality holds with M replaced by the count for
the wider age bank. This is deterministic and UNIFORM in
the choice of a bounded common-endpoint weight, including
a function of all actual raw prime marks and the completed
origin. It is NOT uniform in a different weight for every
age. For every fixed η>0 the fraction of ages with |C_t|>η
is <=(1/M+ε_B)/η²→0. For any fixed finite bank of polynomials
and endpoint tests a common density-one collection follows
by the union bound. A slowly increasing finite test bank
can be chosen by diagonalization, but no effective rate for
all modes is asserted. In particular η_B→0 can be chosen
slowly using the proved bound. Neither stochastic independence
of births nor a random seed nor averaging over CRT candidates
is part of this argument.

## FO-03 — Persistent literal prime packets in the sublog age bank

At integer birth N use the CG full protected prime packet

    P1(N)={p prime>5: p≡1 mod4, 2(N+1)<p<=8N},
    P3(N)={p prime>5: p≡3 mod4, 3p>8N+6, p<=4N},
    S_N= (1/4)Σ_(P1(N))1/p − (1/8)Σ_(P3(N))1/p,
    C_N=A_N−S_N.                                      (FO-7)

These are signed rational representatives; not the sum
of independently reduced primary fractions. The integer
deck and 2-primary correction of S_N are included in C_N
by the exact subtraction, not erased. Verify explicitly why
CG's protected residues also hold for the true prefix A_N,
not just its one-step upper reference B_N. For p∈P1:
if p≡1 mod8, its unique lane is 8j−7=p, j=(p+7)/8,
coefficient 4; if p≡5 mod8 it is 8j−3=p,
j=(p+3)/8, coefficient −1. Multiples 2p,3p cannot hit
these lanes or the even lanes (use their mod8 classes);
4p>8(N+1) and 5p>8N+6. No p² is in range for sufficiently
large N. For P3, p and all multiples >=3p cannot occur
in the prefix; the unique denominator is 2p=8j−2,
j=(p+1)/4, with coefficient −1. All these rows already
lie in the prefix; none is in r_(N+1).
The supplementary law (2/p)=(-1)^((p²−1)/8) and Fermat
give the primary residues of b^(−j) times the signed lane:
1/4 for P1 (both mod8 classes), −1/8 for P3.
E.g. in the first P1 class b^(−j)=2^(-(p−1)/2)/16,
and in the second it is 2^(-(p−1)/2)/4; the signs exactly
compensate. In P3, b^(−j)=2^(-(p+1))≡1/4 mod p,
and the denominator 2p contributes the factor −1/2.
Thus C_N is p-integral at every protected p, including
when rational signs and numerator reductions are retained.
This is the literal zero-origin prefix decomposition;
it requires no analytic approximation of A.

The sets change at monotone interval boundaries. Each
prime in the relevant [cB,CB] range makes at most four
entries/exits in any O(B) window of N around I_B.
The number of such primes is O(B/log B): for integer X
large, the product of primes X<p<=2X divides binom(2X,X)
<=4^X, so their number <= X log4/log X. Cover [cB,CB]
by a bounded number of such dyadic intervals. Therefore
the actual chronological switch set E_B has size O(B/log B).
This is a prime-counting upper bound, not a spacing or
random-prime hypothesis.

Define the reference birth N0=n−t0. For any age in J_B,
birth N lies in [N0−M+1,N0]. If no packet switch lies in
that interval, P1(N),P3(N) and S_N are identical to
the packet at N0. The common endpoint multiplier b^n
is the same for all t. At most

    O(M B/log B) = o(B)                               (FO-8)

endpoints are exceptional, uniformly over the whole bank:
each switch excludes at most M endpoints. All switch
events and signs can be retained in a ledger. In the
raw source split, for those exceptional endpoints the
difference of packets is exactly the sum of intervening
signed entrance/exit terms, with the complementary source
receiving the opposite raw transfer. No bound on each
huge impulse individually is inferred. A unit-bounded
observable changes its mean by at most twice the
exceptional fraction. This count is why a width o(log B)
is required for prime persistence; the wide smooth bank
alone does not imply it.

For every endpoint n and t define

    P_(n,t)=b^n S_(n−t),
    K_(n,t)=b^n C_(n−t),
    Z_(n,t)=P_(n,t)+K_(n,t), G_n=P_(n,t)+K_(n,t)+Y_(n,t,0).

The entire protected packet of labelled (p,j,lane,coefficient)
atoms transported by b^n is constant across ages at every
nonexceptional endpoint, not merely an aggregate modulo one.
The unprotected primes, raw integer and dyadic carry in
K remain part of the selected phase. For arbitrary original
lane c/D the UMBRAE mark map c/D=Σ_[p^s||D] [c(D/p^s)^(-1)]_(p^s)/p^s
+ integer is retained in the reconstructible raw prefix,
weighted by b^(N−j) then b^t. The packet split is a separate
signed rational projection, not an overwrite of those marks.

## FO-04 — Actual selected complementary anchor and quotient

Fix L>=1. For L>=2 take the innovation window
D=(D_(n,t,j))_(0<=j<=L−2) (empty if L=1).
Use d=L−1 and the age bank of FO-01. Let h∈Z,
Q∈Z[z], deg Q<=L−2 (Q=0 for L=1), not both zero.
Then the phase character on the complementary origin
anchor AND chronological innovation quotient is exactly

    h K_(n,t)+Q(E)D_(n,t,0)
       = h(G_n−P_(n,t))+b^t F(E)T_(n−t),
    F(z)=−h+(b−z)Q(z).                                (FO-9)

F is nonzero: evaluation at b yields −h; if h=0 then
Q≠0. Its degree is <=L−1 so its root order is <=d.
Note the restriction that Q(E)D means shifts in the
window index, NOT changes of age; all source labels kept.

Let W_B(n,t) be any unit-bounded functional of the
actual transported protected packet. It may be an indicator
of a specified prime configuration, a product of phases,
or a test of all its labels, selected using data, provided
it is the same functional at n for every age. If stable,
W_B(n,t)=W_B(n,t0). Then the actual signed mean

    S_t=B^(-1)Σ_n W_B(n,t)
                            e(h K_(n,t)+Q(E)D_(n,t,0))

differs from C_t(w,F) by at most 2δ_B, uniformly in t,
where δ_B is the exceptional fraction in FO-8 and

    w_B(n)=W_B(n,t0) e(h(G_n−P_(n,t0))).

Thus FO-6 yields, using Minkowski for the finite age ℓ² norm,

    [(1/M)Σ_t |S_t|²]^(1/2)
                         <= sqrt(1/M+ε_B(F))+2δ_B ->0. (FO-10)

With M≈(log B)^(2/3), FO-6a and FO-8 give the
explicit root-mean-square bound O_(P,L,α)((log B)^(-1/3)).
(The constants also include the fixed source and prime
count bound.) Consequently the proportion of ages with
|S_t|>(log B)^(-1/6) is O((log B)^(-1/3)).
A bounded fixed collection of modes has the same rate
with its own constants. This quantifies selected-age
prevalence, not the absolute chronological phase.

This is an actual-source theorem with the FULL selected
complementary anchor, not an average over alternative
origin indices or just an annihilator mode. For h≠0,
Q=0, it proves Weyl cancellation of K itself at most
actual ages. For W=e(m P_(n,t)) it proves joint cancellation
of every nonzero complement/innovation character against
every fixed protected-packet scalar character. For the
full marked packet it proves weighted testing in the
same density-one sense for each specified bounded test,
and for common finite collections of them. If a packet
event has positive limiting relative size, divide by its
mass to get the corresponding conditional mean; rare
events with shrinking denominators are not automatically
covered. Uniform selection of a single age simultaneously
for all possible data-dependent weights is NOT implied.

### Localization to sparse marked prime cohorts

FO-6 retains the weight's normalized squared norm, so
for a packet indicator event W with reference mass μ_B
the smooth bound is sqrt(μ_B(1/M+ε_B)), not the unweighted
bound. The actual event at age t has mass μ_(B,t) with
|μ_(B,t)−μ_B|<=δ_B. Whenever μ_B>δ_B, the RMS of its
conditional nontrivial character is therefore at most

    [sqrt(μ_B(1/M+ε_B))+2δ_B]/(μ_B−δ_B).              (FO-11)

The proof works with any growing M=o(log B); specifically
use M=floor(sqrt(log_b B)) for this localized result.
Then δ_B=O((log B)^(-1/2)), ε_B has power decay as before,
and every specified sequence of marked events with
μ_B sqrt(log B)→∞ has vanishing conditional RMS.
The events can themselves depend on B, e.g. a family of
selected protected primes and their labelled residue
configurations. This establishes a density-one-age
conditional cancellation theorem for some vanishing-density
cohorts, not just positive-density cohorts. It does not
cover arbitrarily rare or singleton events, nor simultaneous
selection for the entire family of events. The asymptotic
threshold is a sufficient bound, not claimed optimal.

Putting ν_B = the empirical packet-phase marginal of
P_(n,t0) mod1, the finite joint empirical law of
(P_(n,t), K_(n,t), D_(n,t)) approaches
ν_B ⊗ Haar(T^L) in the following precise sense: for each
fixed continuous test on the finite compact torus,
the difference of its two integrals tends to zero in
density over t∈J_B. Fourier polynomial approximation
and the finite union bound prove this from FO-10; pure
packet characters differ on at most δ_B endpoints.
Any converging subsequence of ν_B therefore has the stated
product extension along suitable good ages, with no
assumption that ν_B itself is Haar. Shearing K↦P+K
preserves the product Haar condition. Consequently the
actual full inherited anchor Z and its finite innovation
window likewise have Haar joint marginal at most ages,
even marked by the protected packet. This is stronger
than MO-03's atom exclusion or MO-02's quotient-only
cancellation. For L=1, this is actual inherited-deck
cancellation with O(log B) age and M→∞, not absolute
carrier cancellation. All same-endpoint weights may be
arbitrary functions of the true endpoint history if
they remain common across the age bank.

### A constructive single-age selector (not a seed selector)

For fixed L and rational α in (0,1), the age bank is
computable by integer power comparisons (one may replace
floor((log_b B)^(2/3)) by floor(floor(log_b B)^(2/3))
with identical asymptotics). Enumerate all integer scalar
packet/complement/innovation characters (m,h,Q) with
(h,Q) nonzero, deg Q<=L−2. At each B compute, for each
candidate age and first J modes, certified outer modulus
bounds to accuracy 1/B from their literal rational phases
m P+hK+QD (no pi digit input is needed; the exponential
evaluation can use the existing rational circle/Taylor
instrument). Choose the largest J<=floor(log_b B) for
which an age has all first J upper bounds <=1/J, and
the least such age; if none, take t0 with J=0.
This is a terminating deterministic finite search.
For every fixed J, FO-10 plus the finite union bound
guarantees a density-one set with all J actual moduli
<1/(2J) for sufficiently large B; certified errors
<1/(2J) eventually. Hence selected J_B→∞, and for every
fixed nonzero character the selected modulus tends to
zero along this single computable age schedule. Pure
packet modes retain their original marginal up to δ_B.
The schedule is a literal-source *measurement choice*,
not an independently predetermined age and not an
alternative origin. It provides a constructive version
of the product extension for the scalar packet and
complete deck/innovation torus. Other specified computable
marked tests can be included in the enumeration if their
values admit certified bounded approximations. No
ability to test uncomputable or arbitrary age-dependent
weights is claimed. Crucially, no age selection can
alter the remaining absolute endpoint harmonic.

## FO-05 — Exact location of the last resonance

We must still keep Y_(n,t,0): the observer cannot treat
the completed phase as the inherited deck. Enlarge the
character in FO-9 by k Y_(n,t,0), k∈Z:

    hK + Q(E)D + kY0
        = h(G_n−P)+b^t F_k(E)T_(n−t),
    F_k(z)=(k−h)+(b−z)Q(z).

F_k vanishes identically iff k=h AND Q=0. Every other
character cancels in density over ages with the same bank
and protected weights. For k=h and Q=0 the value is
EXACTLY the completed complementary origin character
e(h(G_n−P)), not a small error. For full origin add hP,
leaving e(hG_n), independent of age at every endpoint.
This is a sharp spectral split, not a claim of normality.
In coordinates (P, H=G−P, Y0, D), after enlarging to
d=L−1, FO-6 and prime persistence prove the nonzero
characters in (Y0,D) cancel against any fixed endpoint
test of (P,H). The map (Y0,D)->Y-window is triangular
unimodular; all L Haar directions are resolved in the
age-selection sense. The joint empirical law is
the reference (P,H) law times Haar(T^L) in tested
density, and K=H−Y0. The shear explains the mask:
the inherited K may be Haar even if H is completely
locked. No independent product between K and Y0 may
be asserted: their diagonal Fourier coefficient is
precisely the surviving H coefficient. A fixed single
age may still be exceptional, and the diagonal character
survives every age.

Adversarial controls:
1. Age-dependent weights w_t(n)=conj(v_t(n)) give C_t=1
   identically, refuting an unrestricted weight theorem.
2. Same authenticated forcing but seed −A (forbidden,
   not rational) yields G_n=0. All the FO-02 smooth
   results persist, even though e(hG)=1 forever.
3. MO-05's rational zero-origin T*_N=1/[64(N+1)^2],
   r*_(N+1)=b T*_N−T*_(N+1), has the same asymptotic
   derivative estimates and hence FO-02; its absolute
   orbit is integer at n>=2. It lacks FO-03's native
   prime marks and is NOT an admissible BBP source.
4. Omit a packet switch in FO-08 and the raw transported
   prime contribution can change by large b^n times a
   reciprocal prime, while its complement compensates
   exactly. Small switch count is not small raw impulse.
5. Averages over an age bank cannot identify the absolute
   mode: e(hG_n) is literally independent of age.

### Verdict and next dependency cut

PROVED actual origin-fiber transversality: in a common-endpoint
age bank, the native complementary anchor is Haar jointly
with the chronological innovation quotient relative to
each fixed full protected-packet test, in the precise
density-one sense above. A source-faithful phase witness
survives throughout. The remaining noncancelling diagonal
sector is a character of the completed origin (or its
protected/complement split), and age transversality alone
cannot prove its mean is zero. In particular this result
does not yet provide the unconditional full chronological
mean at one fixed origin. Need a signed nonresampling bound
on that resonant sector exploiting the zero-origin source
and prime-resolved complementary correlation; any probe
must distinguish the actual four lanes from the matched
rational/forbidden-seed controls. pi normality, RH, Collatz
and physical interpretations remain open.
