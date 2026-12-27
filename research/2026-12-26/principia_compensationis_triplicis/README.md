# PRINCIPIA COMPENSATIONIS TRIPLICIS
## Ancestral three-port compensation, finite-bank conditional Haar, and the irreducible cofactor interaction

Research-only continuation of PRINCIPIA COHAERENTIAE CYCLOTOMICAE (#1087,
`5695bdb55578794656185543757dddce5185b969`). The full absolutely
selected cofactor cancellation and hexadecimal π normality remain OPEN.
This is a new obstruction theorem, not a claim that the last obstruction
has disappeared. Preserve the original observer, zero seed, chronological
Gamma and every rational carry. The fixed prime bank is a projection of
the original source, not a replacement source.

### 0. Object and source contract

Use the same BBP completion α=π/16, e(x)=exp(2πix), b=16,
G_n=b^n α=U_n+T_n, U_0=0 and

    U_n=bU_(n-1)+r_n,
    r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2).

Here T_n is the actual convergent continuation. In the EN lift write
t=n+d+1, q=b^d (the fixed harmonic h is written separately), so

    hG_t=hq[bU_n+r_(n+1)+T_(n+1)].

The original conic/source demodulation, when used, multiplies the
receiver below; its exact transported defect cannot be suppressed.
CC-04–08 prove a three-port depth and cancellation result, a partial
comparison-class inverse and a primitive saturation gap. They do not
prove decay against the actual selected complementary cofactor. The
sister GA-01/02 (GENESIS), AU-06 (AUREAE), AP-08 (APHEXI), and RNU
(NUMERATORUM) on #1061 pin complementary ancestry, two-clock primary
cancellation and mixed finite-bank analytic bounds. The present pure
finite-bank result allows arbitrary linear twist, then supplies a
conditional *product law* and an exact three-factor response test.
TRANSITUS and GEMINITATIS are read-only sister context: the binary /
ternary bookkeeping does not turn 6m±1 or 12m±1 into prime creation.

Claim levels in CLAIMS.md; source pins in SOURCE_BLOBS.txt. All analytic
asymptotics below take B→∞ with the prime bank and harmonics fixed
unless explicitly stated. Classical ingredients: elementary binomial
valuation/LTE, Fourier inversion, Cauchy–Schwarz, polynomial
approximation on a torus; for the hostile restart only, the PNT lemma
already used in GA-02. No zeros, digit targets or normality assumption.

## CT-01. All fixed primary ports, exact signed carry [PROVED LOCAL]

Let S be any finite set of distinct primes p≥5 containing 5,11,13.
For each literal lane w/(8n-i) whose denominator is p^v u with
v>0 and p∤u, deliver exactly

    a_p(n,i)=w (u^(-1) mod p^v)/p^v

(using least nonnegative representative for the inverse, NOT reducing
the signed result modulo 1). This is the true primary part modulo
p-integral rationals. Retain every signed delivery and winding in
the recurrence P_p(n)=16P_p(n-1)+sum a_p(n,i), P_p(0)=0, for the
declared included depths only. Below, for deep ports take
D_p=p^floor(log_p(B/log²(2+B))) (the parent's stronger 5 cutoff works
also). For shallow ports specify depths 1..k_p with p^k_p<D_p if
both are used. Define

    U_n = sum_(p in S) P*_p(n) + sum_(p in low bank) L_p(n) + C_n

by exact subtraction. P* includes exactly the deliveries whose p^v≥D_p;
L includes the declared shallow ones. C is NOT assumed p-integral at
intermediate or unloaded primes. With full-depth ports it is p-integral
at those primes. The exact equality holds at every step by induction;
all original lane forces, births, numerator signs and carry retained.
This is compatible with CC-03's 13 register and its untouched 5/11
Talisman ancestry. The code checks an independent signed port bank
against the parent on literal rows.

**Density-one conductor.** Generalize CC-04 to p≥5: for R=p^a≥55
the four offsets i=7,4,3,2 are distinct modulo R, and their event
positions n=(mR+i)/8 have m residues either {1,4,5,6} or {2,3,4,7}
for the four invertible classes of R mod 8 (including 7). The cyclic
m gaps are 1,1,3,3 in some order. Hence interval lengths range from
(R−5)/8 to (3R+5)/8, ratio ≤4. On a birth the lane weight is a
p-unit and no second lane coincides; in the quotient of p-primary
rational charges by those of depth <a, its nonzero jump precludes
both adjacent epochs being bad. Multiplication by 16 is invertible
there, and between births the predicate is constant. Parent
pR epochs consist of at least two complete children since their
minimum length exceeds the maximum child length. In a bad parent
at least floor(N/2) of its N children are good, hence at least
1/12 of its length; a good parent is already good at child depth.
Clipping outer parent epochs costs O_p(R). For bad-row count E_a
on [B,2B), E_a≤(11/12)E_(a+1)+O_p(p^a). Let λ=log(2+B),
a0=floor(log_p(B/λ^(1/4))), a1=floor(log_p(B/λ)).
Iteration (including the geometric error sum) gives

    E_a1/B = O_p(λ^(-η_p)+λ^(-1/4)),
    η_p=−(3/4)log(11/12)/log p >0.

The upper conductor is ≤16B by the literal denominator envelope.
Excluded low deliveries have depth <a1 and cannot alter higher
depth. Thus simultaneously for all p∈S, outside
ε_(S,B)=O_S(sum λ^(-η_p)+λ^(-1/4)), conductor of P*_p is between
B/(pλ) and 16B. Multiplication by h b^d changes this only by the
fixed valuation of h. Good predicates are constant on the union
deep birth epochs, of which there are O_S(λ²), since each lane at
cutoff D_p has period D_p. Charge seams explicitly.

## CT-02. Selected finite-bank pure character estimate [PROVED LOCAL]

For fixed r=|S|, unit c_p modulo Q_p=p^a_p, Q_p≤C B (allow 1),
an integer interval I of length m≤B and any real θ, set

    f(n)=e(sum_p c_p 16^n/Q_p).
    |sum_I f(n)e(θn)| ≤ C_S[m/sqrt(Q)+B^(1-ε_r) λ],
    Q=product Q_p, ε_r=1/(8 r² 2^r).                 (CT-2)

Negative times use modular inverses. For θ=0 and at least one
a_p>s_p below, omit m/sqrt(Q). (Small B absorbed into constants.)

Proof. Take one actual chronology and split into classes modulo
L=lcm(24, ord_p(16):p∈S), β=16^L, s_p=v_p(β−1)≥1.
On each class the initial coefficient remains a unit. LTE
v_p(β^j−1)=s_p+v_p(j) follows by binomial expansion at an odd prime
and iteration. The orbit fills 1+p^s_p Z modulo p^a_p, period
T_p=p^max(0,a_p−s_p). Local cyclic autocorrelation is the sum of
an additive character over that coset; zero unless
v_p(β^j−1)≥a_p−s_p. There are at most p^s_p such lags, so the squared
unnormalized DFT is at most T_p p^s_p≤Q_p (constant one-point case
has square 1). DC is zero when a_p>s_p by the complete geometric
sum on the coset. CRT factors the DFT on the product of the pairwise
coprime periods T_p (unit relabeling of each index). Its bound is
sqrt(Q) and T comparable to Q up to fixed constants. Fourier
completion with a real linear twist costs
O_S(m/sqrt(Q)+sqrt(Q)log(2Q)); nearest twist mode costs m and the
remaining geometric bounds sum O(T log(2T)). For the untwisted
nontrivial sector the DC is identically zero, leaving only the
second term. This proves (CT-2) if Q≤B^(7/4).

If Q>B^(7/4), take p0 of greatest conductor so Q_p0>B^(7/(4r)).
Set δ=1/(8r²), H=floor(B^δ) and the stride along p
A_p=p^floor((1−δ)log_p B). H A_p≤B. Difference along each distinct
p≠p0, never along p0. At every step extend by zero and Cauchy over
the translate support of length O(B):

    |S|² ≤ C(B²/H + (B/H) sum_(1≤j<H)|S_j|).

Each translated correlation is on the exact overlap interval;
the first difference makes θ a constant. The exponent at prime q
becomes max(0,a_q−s_q−v_q(jA_p)), with actual numerator multiplied
by β^(jA_p)−1, no changed source. The designated conductor is
≤C B^δ; any other conductor loses at most a factor C_S H
unless it is already 1. After r−1 steps Q_p0 is at least
c_S B^(7/(4r)−δ(r−1)), unbounded, so DC remains zero.
Final product ≤C_S B^(1+δ(r−1)), at most C_S B^(9/8).
Completion in that overlap costs O_S(B^(9/16)λ).
Back-propagating each Cauchy inequality halves the power saving
and pays the diagonal B²/H; r−1 steps suffice for the conservative
ε_r stated. For r=1 the large-product branch is empty eventually.
The finite number L of classes and all constants depend on fixed S;
no uniform growing-bank estimate. This is a pure arithmetic result
complementing, not replacing, the sister RNU finite-bank mixed
analytic-age estimate. The modular certificate directly checks each
derivative valuation, not just numerically measured Fourier sizes.

## CT-03. Actual conditional product law [PROVED LOCAL]

For p∈S, x_p(n)={16^(d+1) P*_p(n)} with d=d(B) arbitrary nonnegative.
Let R be the union deep birth epoch together with n mod J_B, where
λ² J_B/B→0. A fixed nonzero vector h=(h_p) gives
Z_h=e(sum h_p x_p). On every good epoch Z_h is exactly the geometric
phase of CT-02 with each active conductor ≥c_h B/λ. For a lag
Δ∈[1,B], all active derivative conductors being ≤p^s_p requires
p^(a_p−s_p−κ_p)|Δ, where κ_p=v_p(16^ord_p16−1) (if torsion
does not divide Δ there is no depth reduction). If at least two
active primes, this makes Δ divisible by a product ≳B²/λ²>B.
On an axis exceptional lags have spacing ≳Q_min≳B/λ.

For an epoch length m clip <J_B rows to a complete number of
residue blocks, preserving the clipped contribution as at most
J_B/B. Short epochs similarly cost at most O(J_B/B).
The squared projection onto equal-size cells is the sum of
squared cell sums divided by their size and B. Diagonals cost
J_B/B per epoch. Summing over equal-residue pairs is exactly the
sum over lags multiples of J_B of the same-epoch contiguous overlap,
without any further residue restriction. CT-02 on each nonshallow
difference gives O(B^(-ε_r)λ) per epoch after division. For an axis,
the count of shallow lags ≤O(m/Q_min) (divisibility gives positive
multiples of the spacing), and their trivial mass contributes
O((m/B)J_B/Q_min). Sum over epochs and pay bad mass ε_(S,B);
refinement only increases squared conditional expectation:

    ||E[Z_h|R]||² ≤ C_(S,h)[λ² J_B/B+B^(-ε_r)λ³+ε_(S,B)]
                      + O_h(J_B/Q_min) on an axis.       (CT-3)

Hence this tends to zero for every fixed nonzero h. Arbitrary
bounded R-measurable test receivers cancel by Cauchy.

**Optional signed quadratic twist, at least two active primes.**
Allow epochwise arbitrary real polynomial g(n) of degree ≤2.
Differencing reduces it to a linear twist. The derivative product
Q'≥c_(S,h)(B/λ)^a/Δ for a active coordinates: each conductor loses
a factor at most C_p p^v_p(Δ) and the factors' product divides Δ.
For a≥2 the extra completion term in CT-02 divided by overlap length
is O(B^(-(a−1)/2)λ^(a/2)). In the same normalized lag count this adds
at most a constant times that bound. This gives the corresponding
twisted projection decay, even with arbitrary epochwise coefficients;
no analogous arbitrary axis quadratic claim.

**Full joint conditional bin law.** Fix K≥2, and write b_p=floor(Kx_p).
For each vector b, approximate its torus box indicator above and below
by continuous functions differing only on a small boundary
neighborhood; approximate these uniformly by finite trigonometric
polynomials (e.g. Fejér convolution). Marginal ordinary Haar
convergence from CT-3 bounds boundary mass by its Haar volume.
Every nonconstant polynomial term has conditional L1 norm tending to
zero by CT-3. First send B→∞ at fixed approximation, then shrink the
boundary. Summing the finitely many boxes proves

    Δ_(B,K,S)= E_R sum_b |Pr(b|R)−K^(-r)| → 0.         (CT-4)

This is averaged conditional total variation (twice the usual TV).
Neither observed pointwise independence at every R nor uniform
convergence in K or S is asserted. In particular, arbitrary
time-indexed receivers cannot be smuggled into R.

### Literal shallow clock extension

A signed p-delivery at depth 1≤v≤k is determined modulo 1 by n
mod p^(2k) (p^v divisibility and inverse modulo p^v of the quotient
are fixed). For odd p, use forcing numerator modulo p^k and block
length L_p=(p−1)p^(2k). The forcing repeats and 16^L_p≡1 mod p^k;
the same affine block translation repeated p^k times adds zero.
Starting from zero, the sequence repeats with period dividing
J_p=(p−1)p^(3k) at all times. For p=2, 16 annihilates any initial
mod-2^k charge after ceil(k/4) steps; thereafter the period divides
2^(2k). Pay the transient; keep the unreduced integer winding in
the original ledger. For the native high lift q~B^4, every p=2
source primary phase is integer since the raw denominator power
is at most 16B. This is a phase identity, not deleting binary
carry or the Talisman null register. Thus any fixed bank of actual
shallow phase reports (including 2 and 3), the inherited legal
AP finite reports, and the 12/24 clocks can enter J_B by lcm, if
its growth meets CT-3. Not every full-depth report is shallow.
A diagonal sequence of arbitrarily slowly increasing finite banks,
depths and resolution K exists by the finite-stage limits, with
thresholds chosen after each fixed stage; no effective uniform rate,
no unrestricted revelation of all source history.

## CT-04. The authentic three-port cofactor interaction [PROVED LOCAL]

Let core P={5,11,13}, fixed h≠0, Z=e(h sum_(p∈P)x_p), and set

    W_n = c_t e(h q [r_(n+1)+T_(n+1)
                         +16(U_n−sum_(p∈P)P*_p(n))]).

Here c_t is any actual bounded selected receiver, |c_t|≤1; in the
native Gamma energy take z_t=e(hG_t) and c_t=conjugate((TΓ* TΓ z)_t)
for unnormalized nonnegative age weights of total ≤1. Then W is the
actual complete cofactor, including every other deep phase, shallow
phase, signed carry, source/tail and receiver. The exact selected
amplitude is E[ZW]=E[c_t z_t]; for this Gamma receiver it equals
||TΓ z||² on the declared shell and inner-product boundary convention.
If the ridge uses a projection/conic demodulation, insert it explicitly;
the result covers every bounded receiver (or uniformly bounded after
rescaling), not an unproved identification with a reference receiver.

Write b=(b5,b11,b13) and y for auxiliary bins, with K>|h|. Let
g(R,y,b)=E_actual[W|R,y,b], taking g=0 for empty cells. Define the
comparison measure μ=actual marginal of R times the uniform
product on y,b. This is a comparison of the *same actual cell means*,
not a new source. On this product space let A_i average over b_i
only, hold R,y and other b fixed, and

    D=(I−A_5)(I−A_11)(I−A_13).

These are commuting orthogonal projections, and D is the projection
onto the purely three-port interaction. Its explicit eight signed
contrasts at b are the average over independent uniform replacement
b' of sum_(J⊂P)(−1)^|J| g(b with J coordinates replaced by b').
This is a third mixed difference with all cross-terms, not a
finite-difference claim about a changed BBP force.

Let Z_K=e(h sum b_i/K). It has zero mean in each coordinate
because K does not divide h. Its distance from Z is ≤6π|h|/K.
Since |g|≤1, replacing actual cell masses by μ costs at most
Δ_(B,K,S). Averaging any coordinate of Z_K gives zero, so all
seven lower-order components of g vanish in its product integral.
Consequently

    | E_actual[ZW] − E_μ[Z_K Dg] |
              ≤ 6π|h|/K + Δ_(B,K,S),                    (CT-5)

    |E_actual[ZW]| ≤ ||Dg||_(L²(μ)) + 6π|h|/K + Δ_(B,K,S).

Proof is the tower identity, two error bounds, and the orthogonal
projection identity; no assumption of W independence. If a
subsequence has coherent magnitude ≥a>0, for any sufficiently large
fixed K the purely three-port signed interaction retains L² norm
at least a−6π|h|/K−o(1). The same is true with any fixed additional
bank of real primary and shallow reports already conditioned on.
Equivalently, if the actual receiver is approximable in L1 by a sum
of bounded proper-subset functions of the three port phases with
arbitrary (legal) R,y dependence, with errors tending to zero at
sufficiently fine fixed K, the response vanishes: on the product
measure each such term has exactly zero coefficient; the bounded
sum's mass mismatch is charged by CT-4. Uniformly controlled
approximation is a *sufficient* property, not established for C_n.

Thus additive unary or pairwise compensation, or any
sum of these cannot sustain the selected three-port response.
A true surviving response requires a signed interaction inseparable
across ALL three ports. Notice that this conclusion is about
the receiver, not just the distribution of the primary labels.
The exact remaining criterion is the signed coefficient
E_μ[Z_K Dg] in the iterated fine-grid limit; ||Dg||→0 is stronger
and sufficient. Merely proving decay of every pair is insufficient.
Cross-clock or residual coefficients are not inferred from the
modular primary proof. A Gamma contraction bound alone cannot force
a strict decay rate for actual coherent modes.

### CT-04b. Freeze the *actual* Gamma receiver, isolate the cofactor alone

For a wide actual monotone EN-04 fleet, one can separate the receiver
from the three-way cofactor rather than let the receiver supply the
triple interaction. Let total retained mass ≤1 and a=max_j w_j=O(1/M)
as in the native crew prior; use EN's cyclic finite shell convention.
Let H=||TΓ z||², c=conjugate(TΓ* TΓ z), so ||c||₂≤sqrt(H).
The exact shift difference of the finite monotone weight vector
has l1 norm ≤2a (including both ends). Since TΓ* is a contraction
in sup norm, ||c(t+1)−c(t)||∞≤2a.

Refine R by contiguous clock blocks of length
L_B=floor(B^(1−ε_r/2)) (pay the last partial block).
The CT-3 proof is unchanged except its number of intervals is now
E=O_S(λ²+B/L_B). Its error bound is
O_S(E J_B/B + E B^(−ε_r)λ + ε_(S,B) + J_B/Q_min on an axis),
so CT-4 remains true for fixed J_B, and more generally when those
errors vanish. On each block freeze c at the first actual row c_R,
which is R-measurable and obeys |c−c_R|≤2aL_B.
For a wide crew choose B^(1−ε_r/4) ≤ M=o(B), so 2aL_B→0.
This is a sufficient width regime, not all causal histories or
an assertion that this width schedule alone is equivalent to normality.

Now define V=W/c formally by the exponential alone (no division
when c=0), |V|=1, and g_V=E_actual[V|R,y,b]. Apply CT-5 to
c_R g_V, noting D commutes with the R-factor, and use Cauchy
under the product measure (its R marginal is the actual one):

    H ≤ (sqrt(H)+2aL_B) ||Dg_V||_(L²(μ))
          + 2aL_B + 6π|h|/K + Δ_(B,K,S).                 (CT-6)

Hence if H tends to a positive a0 along a subsequence, the
purely three-port interaction of the true complementary phase
ALONE has liminf norm ≥sqrt(a0)−6π|h|/(K sqrt(a0)) at fixed K,
then ≥sqrt(a0) in the iterated fine-grid limit. This is stronger
than CT-5's receiver-inclusive necessary condition. Conversely,
uniformly vanishing signed triple coefficient against these
slow receiver blocks suffices for actual H→0 in this regime.
We did not assume that the native cofactor itself is slowly
varying; the receiver is slow because of the actual Gamma weights,
whereas the unwrapped complementary rational source and T_n are
fully retained. This is a quantitative target for the true
signed numerator ridge, not its proof.

## CT-05. Two discriminating hostile controls [PROVED COUNTERTHEOREMS]

**A. Pure triple coupling.** Let the core bins be independent fair
bits, choose independent ξ=+1 with probability 3/4, −1 with
probability 1/4, and let W=ξ(−1)^(b5+b11+b13), Z=(−1)^(sum b).
Then all proper-subset conditional means of W vanish exactly, and
every port pair and all port bins are independent. Nevertheless
E[ZW]=1/2 and ||Dg||²=1/4. This is strictly sub-saturated coherence.
A parallel pair-only W cancels exactly; deliberately unbalanced
cells demonstrate the necessity of Δ. This is an information
countermodel, not the source. It refutes inference of CT-05's
desired full cancellation from conditional Haar plus pairwise
cofactor probes. The continuous uniform-torus analog uses
W=ξ conjugate(Z) and gives the same coefficient.

**B. Absolute ancestor cannot be replaced by late marks.** Extend
GA-01/02 from perfect lock to sub-saturated primitive periodic lock.
The odd literal envelope
M_s=lcm_(v≤s)(2v−1,4v−1,8v−7,8v−3) contains every odd integer
≤4s−1; U_s has odd denominator (the two even lane terms combine).
GA-02 via PNT gives log M_s≥(4−o(1))s. Remove every prime power
for any fixed reported S plus 2,3 to obtain odd Q|M_s, losing
O_S(log B). Let s=B−O(log B) precede the lifted shell,
N=2B+O(log B) beyond it with a sufficiently large tail margin.
Fix j=12 or 24 and β_j=1/(16^j−1).
Choose an odd k at distance <2 from
Q(β_j−16^(s−N)U_N), set δ=k/Q, and define the single foreign
restart U'_n=U_n+16^(n−s)δ for n≥s, with *unchanged* T_n.
The full phase is then within
2·16^(n−s)/Q +16^(n−N)r_(N+1)/15 of the periodic orbit
16^(n−s)β_j for the whole B-shell. This tends to zero uniformly
since log16<4. All literal forces and later denominatorial
envelopes, all primary p-phase reports for p∈S (difference is
p-integral), all shallow phases in the declared bank, and every
common-suffix P/Q null difference remain unchanged. Birth labels
and the clock can be identical. An identical shift of both rails
does not claim to preserve the old prefix or absolute numerator.

CC-08 periodic counter proves the primitive mod-j Fourier coefficient
of this orbit has modulus ≥(4−7/15)16^(j−1)/(j(16^j−1))>0.
Indeed subtract the zero sum of primitive roots; the last chord
≥4·16^(j−1)β_j and earlier total ≤7·16^(j−1)β_j/15.
Its modulus is strictly less than one: the demodulated terms are
not all collinear since the radix recurrence is incompatible
with perfect primitive clock lock (CC-08). A shift of the orbit
changes only this coefficient's unit phase. The periodic control
therefore defeats vanishing even when perfect primitive saturation
has been ruled out. Under the same absolute ancestor audit GA-1,
δ has odd numerator and odd denominator, so δ/16 has nontrivial
2-power denominator: the immediate predecessor is illegal. The
control proves exact ancestry is necessary but does NOT quantify
its sufficiency for the one true zero-origin phase. Tests check
literal force invariance, raw envelopes, primitive positive lower
bound versus certified analytic error and exact predecessor rejection.

## CT-06. Verdict, remaining discriminator and next work [OPEN]

The desired absolute-cofactor impossibility is not yet proven.
CT-01–04 eliminate bounded additive proper-subset compensation
and isolate a signed triple contribution in the actual cofactor.
CT-04b freezes the actual wide Gamma receiver. CT-05 rejects two attractive unearned proofs, including
one with actual suffix forcing. The remaining gate is a quantitative
absolute **numerator** rigidity estimate, controlling CT-5's signed
mixed interaction with exact genesis enforced and paying the analytic
tail plus all primaries outside the observed bank. In particular,
load-bearing next probe: condition on actual predecessor-cone
numerator increments (not unrestricted time/absolute-state labels);
prove a bound on the triple contrast versus aperture/relaxation,
with the GA-1 audit rejecting the periodic restart and the actual
cofactor retained. A new observation that merely determines n
trivially destroys the product law; it is not a valid substitute.

Discrimination ledger: literal source/contact κ verified up to
pinned finite replay; source map σ exact as a signed algebraic
decomposition; fixed-bank projection pathway φ resolved by CT-2/3;
absolute three-way φ remains unresolved; commitment to the π endpoint
ρ not evidence; μ contains exact modular, factorial and ancestral
probes but lacks the uniform signed numerator estimate. Shared
source and same evaluator are not independent evidence. No quantum
or physical mechanism claim. No natural density, normality, twin
prime infinitude or unrestricted growing-bank theorem inferred.
