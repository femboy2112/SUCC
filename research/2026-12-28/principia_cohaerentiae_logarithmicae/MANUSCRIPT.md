# PRINCIPIA COHAERENTIAE LOGARITHMICAE
## Structural recognition, statistical pressure and the input-address budget

2026-12-28 · OPERATION TALISMAN round 9 · additive research.
Parent [LOGARITHMI EXISTENTIALIS #1172](https://github.com/femboy2112/SUCC/pull/1172),
commit de244257e10980a00e0dce5f9d2a13ad4c315cc5.
Builds on #1170 PE, #1171 IO (read-only via LE), CH/MT and native
Gamma/Talisman. [Claims](CLAIMS.md) · [Validation](VALIDATION.md).

## Author's premise and precise hole

Leah: integers are an "infinitely finite recursively affine structure."
Recognition of an affine coupling changes a probabilistic family into a
deterministic model; finite discovery cost should become negligible
against an infinite history, in a backwards-Borwein sense. At the limit
the observer internalizes a model isomorphic/homomorphic to the integers,
leaving zero, virtual-field heat, or statistical randomness.

**Steelman:** exact integer affine coupling can indeed produce a
certificate of prediction with zero residual error; extending known
true constraints cannot reopen the same certified query. At the
conditional statistical level, however, pressure is not prediction
error under arbitrary structural knowledge. A true affine rule receives
an input address whose information cost must be retained. The
unconditional child distribution need not become uniform when its
generator becomes known. We derive a sharp three-term separation,
an arithmetic certification mechanism and an entropy obstruction to
mistaking finite program size for finite input information.

**Fixed target:** original zero-origin BBP source U_n, four signed
taps, full good-prime bank, every prescribed X, d=floor((2/5)log_16 X),
M=16^d, N common starts, unchanged CH/MT completion hypotheses.
OT-08 asks for the entropy defect normalized by d to vanish; equivalently
the depth-AVERAGED PE or LE conditional pressure vanishes, by PE-04
and LE-06/07. Absolute sum exhaustion is stronger and is not established.
No selected-source estimate is promoted. No physics, RH, Collatz or
normality proof.

## CL-01 — Recursively affine carrier and the recognition functor (PROVED LOCAL)

The positive multiplicative J*0 monoid from LE-01 is free on the primes,
with convolution delta_a * delta_b = delta_ab and multiplicative unit
delta_1. The additive zero anchor is distinct. Its Euler log
L = sum_(p,k>=1) delta_(p^k)/k defines the returning radix sector
on p=2, k=4h. LE supplies the fixed positive child metric F_H and
carries the off-rail exit terms. We use that metric without discarding
the formal log marks, or claiming that the generator fixes chronology.

The affine chronological category has ordered clocks n<=m on
the actual common overlap. An arrow acts on the scaled integer lift
Z=D U by A_nm(Z)=16^(m-n) Z + b_nm, with
b_nm=D sum_(i=n+1..m) 16^(m-i) sum_(k=1..4) t_(i,k),
where the four signed BBP taps are rational. The combined b_nm is
integer on this chart. Individual scaled taps need not be integers;
keep them as rationals. Composition has
b_nl=16^(l-m)b_nm+b_ml and identities have slope 1, shift 0.
This is native G_1 (convolutional accumulation); inverse G_-1 retains
the first impulse and signed subsequent differences. Talisman port
reduction mod Q is a homomorphic readout of the affine action
(b_nm is a multiple of Q); complement, winding, and primary quotient
are not replaced by their residues.

A knowledge object is a nonempty set of possible integer lifts, with a
refinement morphism B->A iff B subset A. An exact injective affine arrow
acts by direct image on these sets; direct image preserves composition,
and inclusion. Mixed-modulus bounded reports define
A={a+i h : 0<=i<C} via CRT plus interval intersection, not CRT alone.
The intersection is the greatest lower bound in the inclusion poset
(including the empty contradiction object). For positive affine slope
lambda, A maps exactly to (lambda a+b,lambda h,C).
For an observation q:A->finite child chart, the pushforward
image q[A] is functorial under restriction: q[B] subset q[A].
Recognition is singleton image, NOT the statement of a posterior
probability fitted from prior observed outputs.

This category is a concrete finite knowledge realization, not a claimed
equivalence between all of SUCC and the affine monoid, or between all
possible statistical laws and affine functions. In particular the
chronological input n and the origin anchor are inputs, not free
consequences of knowing the abstract multiplier 16.

## CL-02 — Exact universal affine recognition (PROVED LOCAL)

Let B>=2 be radix, D>0 an integer denominator and
A={a+i h:0<=i<C}, h,C>0. Query y_j(z)=floor(B^(j+1) z / D) mod B,
j>=0; works for signed lifts. Set v_i=(B^j(a+i h)) mod D. Then
y_j(z_i)=floor(B v_i/D). Define t_l=ceil(D*l/B) for l=0..B.
The count of candidates giving digit l equals
C_lt(t_(l+1))-C_lt(t_l), where

    S(C,m,u,v)=sum_(i=0..C-1) floor((u*i+v)/m),
    C_lt(t)=C + S(C,D,B^j h,B^j a)
               - S(C,D,B^j h,B^j a+D-t).

Proof: floor((r+D-t)/D) equals 1 iff a residue r>=t.
The counts are exact even if a or the taps are negative and even if
some digit intervals are empty. The Euclidean floor-sum algorithm
first extracts the integer quotients of u,v, then exchanges lattice
axes for 0<=u,v<m, top=u*C+v; if top<m the remaining count is zero.
Otherwise replace (C,v,m,u) by (floor(top/m), top mod m,u,m).
This recursion terminates by Euclidean descent. The identity follows
by summing one integer lattice under the same rational line in
horizontal and vertical strips (after extracting the quotients).
Thus no candidate enumeration, fitted digit histogram or unbounded
real precision is required. Bit complexity also depends on operand
size; no constant-time claim.

If one count equals C, every possible input yields that digit.
Under any nonempty truthful restriction, that digit remains certified.
This is the precise absorbing recognition state for the SAME query.
A model change, new query, or loss of true membership can reopen
prediction obligations. An empty set does not vacuously certify all
digits. Different compatible lifts can have the same digit; zero
observable residual need not recover the integer or winding.
For example, A={1+i D:0<=i<C}, D>=16, can determine a coarse digit
without determining the full lift. Count weights here are merely
a logical certificate; do not interpret them as actual frequency
or a prior on the fixed BBP source.

### CL-02b — Balanced affine occupancy and a sufficient rigidity estimate

An exact progression also supplies a genuine statistical comparator.
Let g=gcd(B^j h,D), T=D/g, C=q_0 T+r_0, 0<=r_0<T.
The residues from one full T-cycle are exactly one lattice coset of
gZ/DZ. An interval of length D/B contains either floor(T/B) or
ceil(T/B) members (equal to T/B when integral). Each coordinate
of the uniform candidate digit law therefore differs from 1/B
by at most
epsilon = 1_{B does not divide T}/T + r_0/C.
The r_0 remainder marks are retained, not treated as another full
cycle. If B divides T and r_0=0 the law is exactly uniform.
For kernel K_Hmat, |K_Hmat(i,j)|<=K by Cauchy-Schwarz and rotation,
so
    F_H(p_candidate-u)<=min(K,K(B epsilon)^2).
This is an exact quantitative uniformity theorem on declared
complete/near-complete affine cycles.

For an actual context W=w with an explicitly identified input family,
let eta_w be the total variation distance between the empirical
input occupation law on that family (or its ambient marked lift)
and uniform candidate counting. Pushforward cannot increase TV;
||p_actual-u||_1 <= B epsilon_w+2 eta_w. Consequently

    P_j <= K E_w min(1,(B epsilon_w+2 eta_w)^2).    (CL-02b)

An origin-sensitive averaged control making the right-hand side
vanish on the prescribed ladder would discharge OT-08 through LE-06.
The hypothesis is NOT a consequence of affine determinism. In
particular actual n->Z_n follows varying affine arrows and is not
the arithmetic-progression enumeration over alternative anchors.
That substitution would be an ensemble error, so no such eta_w
estimate is asserted. The lattice rigidity lemma identifies exactly
the missing occupancy transport. Both concentrated-input and full
cycle controls are exercised.

## CL-03 — Native recognition and origin authentication (PROVED LOCAL)

On the actual Talisman chart D=LQ, use the full raw integer array Z.
Given only the zero-origin rule
U_0=0, U_n=16 U_(n-1)+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
independently derive Z_start; the exact scaled entry is integer.
Carry a singleton entry forward using CL-01, not target outcomes.
Each raw child is CL-02, identically the carried CH refinement:
Z_j=(L J_j+C_j)Q+B_j,
k=floor(16 B_j/Q), B'=16 B_j-Qk,
E=floor((16 C_j+k)/L), C'=16 C_j+k-L E,
J'=16 J_j+E. Complement-only readout A=floor(16 C_j/L),
E=A+S, S in {0,1}; keep every term including J and k.
The inverse on the image is the inherited PE/CH exact inverse.

For all candidate anchors in any such progression, CL-01 transports
their whole affine family. For a verified literal singleton the whole
raw future on this finite overlap is deterministic. The key
S(n)=(label_p(n)) on MT's declared chronology locator ports depends on
the input clock and marked prime bank, not the child. The orbit period
of each port is its order. When the lcm >= N, distinct clocks in this
overlap have distinct joint labels. The key therefore maps back to n;
the zero-origin rule and signed forcing compute raw digit from n.
For completed words, also pay MT's single completed integer endpoint
and full carry/seam threshold; decode using the known n and that
endpoint. This is a finite structural decoder, albeit a potentially
expensive one. It does not show low-cost real-time digit prediction
without access to the required exact arithmetic. Completion is not
free chronological prediction and must not be used as past-only data.

**Counterexample (native):** take the inherited historical wrong-entry
lock or full-grid seam control. They have the same literal forces and
bank but different entry. With their own singleton anchor,
CL-01/02 predicts their raw tape exactly. The G_-1 error impulse
relative to literal Z starts nonzero and vanishes at subsequent force
steps. Therefore internal prediction error and the wrapped bank action
cannot authenticate the selected source. In particular forward affine
coherence does not select the actual global zero-origin arrow.
Preserve the entry, not just force residuals. This counterexample is
an exact finite arithmetic one, not a claim about a rival literal pi.

## CL-04 — The structural/statistical/logarithmic Ward identity (PROVED)

Fix N occurrence marks with uniform counting measure. At a fixed
depth write W for raw parent context, Y=delta_E for the true one-hot
child, u uniform on the 16-child circle. Let S be a structural tag on
the SAME occurrences. It may be an accessible prime label, joint
locator, carried C,B, exact model input, or a deliberately hindsight
control. A causal application MUST prove availability; the empirical
identity itself is not a future prediction.

Use the LE-05 metric F_H(x)=<x,K_Hmat x> for zero-sum x,
K_Hmat=(c/(4m)) A_H^+, m=16. To avoid notation collisions write
K=F_H(delta_i-u), independent of i by rotation. Let p=E[Y|W],
r=E[Y|W,S]. Exact decomposition of the signed child current:

    Y-u=(p-u)+(r-p)+(Y-r)
    P=E F_H(p-u)              statistical marginal pressure
    G=E F_H(r-p)              structural refinement gain
    V=E F_H(Y-r)              unresolved pressure
    P+G+V=K                                  (CL-04a)

Proof: each difference is orthogonal to the preceding conditional
sigma algebra, since row averages sum to zero; cross terms vanish
in the declared fixed Hilbert metric. The metric is positive definite
on neutral mass; V=0 iff Y is a function of (W,S) on these marks.
For any (W,S)-measurable structural forecast f,
E F_H(Y-f)=V+E F_H(r-f). Hence a sound recognized rule yields zero
loss on its certified domain; past empirical consistency alone does
not certify the rule. G>=0, and enlarging S weakly increases G and
decreases V. An unresolved predictive model loss is not P.

Thus a fully recognized chart (V=0) has P+G=K, NOT P=0.
A perfectly balanced deterministic cycle has P=0,G=K,V=0
when the phase is supplied. Without the phase P=G=0,V=K.
A constant deterministic tape has P=K,G=V=0. These exact controls
separate two notions of zero. Under coarse observation the variance
K-P is a pushforward information deficit; it is not independent
physical heat, or proof that the realized deterministic sequence is
random in an algorithmic sense.

For native W->(W,V_access)->(W,V_access,C)->(W,V_access,C,B_primary),
CL-04 is exactly the LE-06/PE Ward telescope. The refinement release
from the first structural label is the LE accessible term; the
complement and primary releases remain separately visible. Actual
decoder label S(n) makes V=0, even in the wrong-entry control.
Retain raw P, the transported-readout P and the full completion
threshold. LE-06 absolute primary/readout O(1/log X) and terminal
O(d^2/N) costs remain under their literal contact hypotheses;
nothing licenses deletion of seam marks or replacement by simulated
histograms. LE-07 completed-history causal score applies to its
past-only histogram predictor, NOT to an arbitrary hindsight S.
The metric comparison (LE-06a) remains valid at fixed finite H.

## CL-05 — The information budget of structural input (PROVED)

Take ONE structural tag S shared at all depths of one d-word chart.
The actual raw words form nested prefixes W_0=empty, W_(j+1)=(W_j,E_j)
even when raw words across starts do not overlap. For a completed
stream use its completed prefixes instead. Never mix charts.
Write all Shannon entropies in nats; H here as entropy is distinct
from the truncation order of F_H. Chain rule:

    sum_j H(E_j|W_j)=H(W_d)
    sum_j I(E_j;S|W_j)=I(W_d;S)<=H(S)
    sum_j H(E_j|W_j,S)=H(W_d|S)                  (CL-05a)

This is a true shared-tag budget, not a sum of unrelated entropy
allowances for each depth. Under exact structural recognition at
every level, H(W_d|S)=0 and H(W_d)<=H(S).
If OT-08 holds, H(W_d)/d -> log 16. Necessarily

    H(S) >= d log 16 - o(d).                    (CL-05b)

A finite description of the generative rule does not bound the
entropy of its input tag. For the native injective locator
S(n), H(S)=log N exactly. On the prescribed aperture,
d log16 <= (2/5)log X; input capacity log N is available on
the common overlap N asymptotic to a positive multiple of X.
This is a necessary budget, not a proof it is spent uniformly.
Indeed wrong entries pay it just as easily.

There is an exact complementary quadratic bound. For a child law p,
capacity minus F_H(p-u) is the half-average of pair dipole energies:
V(p)=(1/2) sum_(i,j) p_i p_j F_H(delta_i-delta_j).
With Dmax=max dipole price, V(p)<=Dmax/2*(1-sum p_i^2)
<=Dmax/2*H(p), using -log p_i>=1-p_i.
Thus under exact structural decoding,

    0 <= K - (1/d)sum_j P_j
       = (1/d)sum_j G_j
       <= Dmax H(S)/(2d).                       (CL-05c)

In particular if H(S)=o(d), then the average statistical pressure
tends to the MAXIMUM K, not zero. Bounded entropy of a complete
decoder input and vanishing statistical pressure are incompatible.
An observer can internalize a finite rule while requiring a
growing clock address. The abstract instruction and its particular
input are different resources.

The converse OT-style rigidity is conditional: for a fully decoded
chart V_j=0, original OT-08 iff d^(-1) sum_j G_j -> K, by CL-04 and
LE-06. More generally let G_j+V_j complement P_j. A structural
proof sufficient for OT-08 must show near-saturation of that
COMPLEMENT, not zero unresolved prediction error. No selected
lower bound on G_j+V_j is obtained here.

## CL-06 — Backwards-Borwein discovery and the diagonal obstruction (PROVED)

Let T(c) denote the first time a particular fixed context/query c
has a TRUE, forward-valid structural certificate. Optional context
indexing by j requires fixed generator/query meaning, not an
arbitrary relabeling of later histories. Suppose all losses on prior
visits are bounded by Dmax and all subsequent losses are zero.
For a fixed context with infinitely many visits, average loss
<=Dmax*min(T(c),N(c))/N(c) ->0. Finite discovery debt is amortized.
This theorem is deterministic; no independence or stochastic law
is needed. It is the valid finite+infinity heuristic.
It requires eventual certification, persistent model membership, and
a fixed query. The arithmetic floor-sum certificate proves absorption
under restriction, not eventual discovery by an autonomous learner.

For a common N-start ladder of d queries with a time of certification
T_j, a prospectively sound model has average loss upper bounded by

    Dmax/(N d) sum_(j<d) min(T_j,N).             (CL-06a)

If each T_j is finite, this alone does not control the moving ladder.
For example T_j=16^(j^2) and d=floor((2/5)log_16 N): only
O(sqrt(log N)) depths have T_j<N, so the bound's normalized factor
tends to 1. One needs actual uniform discovery or summable weighted
debt, not the formal identity finite+infinity=infinity. Even if
CL-06a vanishes, CL-04 says V plus forecast approximation vanish;
statistical P need not vanish. This is an algebraic obstruction, not
merely a missing estimate. A finite deterministic constant rule
and a balanced cycle both have zero structural error.

## CL-07 — Normality, deterministic recognition, and the moving aperture (PROVED COUNTERMODEL)

A finite cyclic de Bruijn word of order r over m symbols contains
every r-word exactly once in a period m^r. For uniform phase marks,
P_j=0 for j<r, P_j=K for j>=r, and V_j=0 for all j if the phase is
known; G_j=K-P_j. A deterministic structurally known rule has
exactly uniform low-order statistics yet maximal deeper pressure.
Code verifies these identities using exact LE inverse-log energy.

There is even a NORMAL infinite sequence violating the strengthened
moving-aperture condition, not merely a finite periodic fake.
For each r concatenate a block of repeated order-r de Bruijn cycles
with length L_r=m^(r^2) (multiple of m^r). Let N_r=sum_(s<=r)L_s.
For every fixed k, all sufficiently late complete cycles have
uniform k-word counts. A partial trailing cycle contributes at
most O(m^r+k) counts, and each stage boundary O(k). At every
prefix length in stage r, previous length N_(r-1) dominates m^r
as r->infinity. Earlier finitely many stages have asymptotically
zero weight. Thus every fixed k-word has limiting frequency m^-k.
This proves normality directly for this computable digit sequence.
No external normality theorem is needed.

But at stage end N_r and d_r=floor((2/5)log_m N_r),
d_r is of order r^2. On all starts with d_r-word entirely inside
stage r, a context of length j>=r determines its next digit
(the first r symbols determine the periodic phase). At most
eta_r=(N_(r-1)+d_r)/N_r ->0 of marks are outside this assertion.
A phase-free predictor knowing that cycle has zero empirical loss
on good marks, at most Dmax on all others; the conditional mean
minimizes this loss, so K-P_j <=Dmax eta_r for j>=r.
Since r/d_r->0, the average P_j->K along N_r, for any fixed positive
LE cycle metric. The same construction works on windows in a long
stage. Fixed-depth normality does NOT force the growing-aperture
statistical rigidity target for arbitrary sources. This is an
abstract adversarial sequence, not a substitute BBP tape and not
a counterexample to pi normality. It independently falsifies
"normality/recursively affine recognition implies OT-08."

## CL-08 — Infinite internalization, carrier vs completion, next lamp

The direct union of finite initial cuts of N along inclusions is N.
The inverse limit of residue rings Z/(16^d)Z with reduction maps is
the 2-adic integer ring, not N. Even compatibility at all finite
depths does not select a natural number: residue 16^d-1 at every
depth comes from -1, not N. Infinite alternating radix digits
are not even an ordinary signed integer (nonnegative integers have
eventually zero high digits, negative integers eventually 15).
Likewise a finite positive-prime valuation vector reconstructs a
positive integer, but the unrestricted product of valuation sets
has infinite-support points outside the multiplicative monoid.
These are distinct limiting constructions. A coherent family of
finite charts is not automatically a globally realized arithmetic
object, and an infinite elapsed computation is not a finitary proof.
A genuine isomorphism requires the specified category, injectivity,
surjectivity, operation preservation, and origin; none follows from
the fact of observation indefinitely.

When structural recognition is complete, residual error can be zero
relative to that model; when one forgets the input tag, statistical
uncertainty may remain. The exact ledger P+G+V=K explains coexistence,
not a literal new physical vacuum or independent randomness. If the
selected statistical pressure vanishes, the fully decoded model has
maximal structural/marginal separation G (not absence of information).
The original question is now phrased in terms of a fixed arithmetic
source's INPUT redistribution under Gamma/Talisman.

**Next discriminator:** prove an origin-sensitive lower bound on
the average structural release plus unresolved variance (near K)
for the literal completed history at the prescribed d, or an upper
bound via CL-02b on occupancy discrepancy and lattice period for the exact integer affine input labels
after forgetting the locator. The full locator is necessarily capable
of carrying d log16 nats; its mere injectivity,
exact law, or high entropy is not a mixing/marginalization theorem.
A finite cohort of labels or held-out normal-looking cycle cannot
prove that redistribution. The historical lock and seam must remain
distinct from literal entry. OT-08 stays OPEN.
