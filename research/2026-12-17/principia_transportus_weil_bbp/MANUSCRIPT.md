# PRINCIPIA TRANSPORTUS WEIL–BBP
## Fresh-prime Galois martingales, a sewn determinant, and the missing selection-cost theorem

2026-12-17. Parent #937 GCF, 18f3c33bed00a7caf41f7b3f95256555fe2a020f.
Read [GCF](../principia_campi_gaussiani/MANUSCRIPT.md),
[TEX-05–07](../principia_texturae_arithmeticae/MANUSCRIPT.md),
[AR-06](../principia_rigiditatis_adjunctae/MANUSCRIPT.md),
[TD](../../2026-12-12/principia_transductionis_bbp/README.md),
[XB](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md),
[proof spine](../../../docs/principia/PROOF_SPINE.md),
[CSS supplement](../../../docs/CLAIM_SUPPLEMENT_CYCLOTOMIC_SELECTED_SOURCE.md).
This is an additive paper proof. No imported theorem modified. No zero
positions as inputs; no RH-by-SUCC, π normality or universal Collatz promotion.

**Verdict.** A real (unconditional) fresh-prime martingale theorem on
the authentic rational BBP carrier gives exponentially small exceptional
Galois mass for selected-phase bias with an exponent set by the actual
prime-birth spacing. Dirichlet GRH supplies a square-root scale for the P
spacing; classical Weil positivity supplies it for the authentic mixed
P/Q null where both rails participate (WBT-03b). These are ensemble
results, and classical RH must not be confused with Dirichlet GRH. The unconditional fixed-conductor prime number theorem
already makes the exceptional mass vanish. A source-sewn positive
determinant encodes the *distinguished* embedding's phase decay exactly.
A quantitative relative-entropy transport suffices to bridge those
statements. Exact mark preservation has a large cost, and the existing
sewing rules do not supply the new selection-cost estimate. The proposed
implication RH => π normality remains OPEN. This is a stricter gate,
not a claimed proof of the implication.

## 0. External triangulation — what is now established and what is not

See [TRIANGULATION.md](TRIANGULATION.md) for dated primary evidence and
scope of the recent RH work. The Alpöge–Claude result has multiple
reported independent formal checks; it would be misleading to describe
its status as an ordinary untested preprint. Our packet does not invoke
that formal theorem as a black-box proof of π normality, nor claim that
CUCC reproduces the automorphic argument. Rubinstein's December 11
outline reveals a productive pattern: arithmetic local divisibility,
an independently normalized archimedean size, a broad enough set of
vectors, and a product-formula lower bound on their Gram volume. These
are separate obligations. A positive Gram determinant alone is not
the lower bound. Build the corresponding explicit CUCC transport tests
before drawing conclusions.

## WBT-01 — Native one-sided prime stress criterion (PROVED LOCAL; classical inputs)

Fix the original prime powers Λ(p^k)=log p, zero on other positive integers.
Let ψ(x)=sum_(n<=x)Λ(n), and

    S(x) = sum_(n<=x) Λ(n)(1/n-1/x),
    R(x) = S(x)-log x+1+γ.

This is an actual Riesz-type window on the prime rail, not a Gaussian Gram
selected to look positive. For Re s>0, absolute integration gives

    ∫_1^∞ S(x)x^(-s-1) dx
      = [-ζ'(1+s)/ζ(1+s)]/[s(s+1)].

The integral of R has meromorphic continuation

    F(s) = [-ζ'(1+s)/ζ(1+s)]/[s(s+1)]
             - 1/s² + (1+γ)/s.

At s=0 the pole cancels, by the Laurent expansion of ζ at 1.
In the real interval (-1/2,∞) the expression is analytic, since ζ
has no real zero in (1/2,1) (use the alternating eta series) and
unique factorization gives nonvanishing above one. A nontrivial
off-line zero ρ with Re ρ>1/2 would give a genuine pole at ρ-1
(the denominator is regular and nonzero there).

**Criterion.** It suffices for each ε in (0,1/2) to prove
R(x) <= C_ε x^(-1/2+ε) for all sufficiently large real x.
Indeed put θ=-1/2+ε, g(v)=C_ε exp(θv)-R(exp v); its tail is nonnegative.
Its Laplace transform, up to an entire initial-interval term, is
C_ε/(s-θ)-F(s). A nonnegative locally integrable function with a finite
abscissa of Laplace convergence has a singularity at that real abscissa:
if analytic in a disk around it, expand at a real point just to its
right. The derivatives are the moments with alternating signs, obtained
by differentiating at points strictly inside convergence. The series
for shifting left has nonnegative integrated terms and monotone
convergence would then extend convergence past the abscissa, a
contradiction. Thus the abscissa is <=θ (or is -∞). The meromorphic
expression is holomorphic in Re s>θ, ruling out ρ with Re ρ>1/2+ε.
Let ε decrease and use completed reflection. Conversely classical
RH implies ψ(t)=t+O(sqrt(t)log²t); S(x)=∫_1^x ψ(t)/t²dt, so
R(x)=-∫_x^∞(ψ(t)-t)/t²dt (the constant is determined by the expansion
at s=0) and |R(x)|=O(x^(-1/2)log²x).

Hence this native one-sided bound, full-domain completed Weil positivity,
and RH are equivalent via established criteria. The analytic reduction
is independently derived here; see [Rubinstein](TRIANGULATION.md) for its
closely related Landau reduction with inert primes. No new unconditional
prime error bound is claimed. Fake composite clocks and archimedean/pole
mutants of AR do not inherit the meromorphic identity. This is an
alternative target to the signed form, not a way around authentication.

## WBT-02 — Exact fresh-prime seam factorization (PROVED LOCAL)

Use the literal zero-seeded BBP recurrence, b=16:

    r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)
    U_0=0, U_n=16 U_(n-1)+r(n), α=π/16,
    U_n+T_n=16^n α, T_n=T(8n)=O(n^-2).

For integer B>=2 take I_B=[B,2B)∩Z. Choose **all** primes p≡1 mod 4
in the interval (8B,16B-8). For p≡1 mod 8 put c_p=4; for
p≡5 mod 8 put c_p=-1. Its birth clock is j_p=floor(p/8)+1.

Let L be the lcm of all four pole denominators through clock 2B-1
(not just their reduced denominators). These primes divide L once:
all denominators are <16B, and p>8B, so 2p>16B. Exactly one pole
at j_p has denominator p. In particular no previous register can
contain this prime. Write L=Q ∏_p p. In the canonical decomposition
of Q/Z into the factors of this coprime product, for n in I_B,

    U_n = V_n + Σ_(p: j_p<=n) (c_p 16^(n-j_p) mod p)/p  (mod 1),

where V_n has denominator dividing Q. Proof: project each injection
to its p-primary component, which is c_p/p at j_p and zero otherwise,
and propagate by multiplication by 16. Additivity gives the CRT
decomposition on the full register. Thus this is a true chronological
seam with known birth, not a fictitious fresh independent measurement of
a common phase. Multiple p may be born at the same clock.

For any unit a mod L define the cyclotomic image

    Z_n(a)=exp(2πi a U_n), W_h(a)=B^-1 Σ_(n in I_B) Z_n(a)^h.

a=1 is the literal archimedean embedding. Fix an **arbitrary unit**
a_Q mod Q; use the uniform product of nonzero residues a_p mod p as
an auxiliary counting law P. CRT supplies a unique unit a mod L per
tuple, inducing the actual cyclotomic automorphisms on Q(ζ_L).
The new variable a_p is independent under *this declared finite counting
law*, not in the physical history. It acts on the genuine phase factor
by exp(2πi a_p c_p16^(n-j_p)/p). Nothing about the random orbit of π
or independent digits has been assumed. This is different from
replacing U_n by a random register.

## WBT-03 — Exponential concentration of authentic cyclotomic images (PROVED LOCAL)

Set M_B=max chronological block length, including the initial and ending
boundary blocks. Partition I_B at distinct birth clocks j_p. Write m0
for length of the initial prebirth block (m0=B if no birth), and m_i
for each later block. Fix nonzero integer h and B with 8B>|h|. Reveal
a_Q initially, then all a_p born at the start of each block. Earlier
phases are measurable in the earlier filtration F_(i-1). Put

    Y_i=Σ_(n in block i) Z_n(a)^h.

For any p born there the coefficient h c_p 16^(n-j_p) is nonzero mod p.
The exact conditional average over that coordinate is -1/(p-1),
by summing all nontrivial p-th roots. Other newly born coordinates
also factor, by finite CRT; the remaining unit factors have modulus 1.
Consequently

    |E[Y_i|F_(i-1)]| <= m_i/(8B-1).

The increments D_i=Y_i-E[Y_i|F_(i-1)] are complex martingale differences
with |D_i|<=2m_i. For the real and imaginary increments Azuma's
exponential inequality (conditional Hoeffding bound, then exponential
Markov) yields, for t>0,

    P(|Σ_i D_i|>=t) <= 4 exp[-t²/(16 Σ_i m_i²)].

Indeed for each real coordinate the two-tail bound is
2 exp(-u²/(8 Σ_i m_i²)); if the complex sum has abs>=t then at least
one coordinate has abs>=t/sqrt(2). The initial block contributes
at most m0, the summed conditional drifts at most B/(8B-1). Thus
for η>m0/B+1/(8B-1),

    P(|W_h(a)|>=η)
    <= 4 exp[-(η-m0/B-1/(8B-1))² B/(16 M_B)].

Use sum m_i²<=B M_B. This explicit finite bound holds **for every fixed
complement a_Q**. It uses the chronological birth marks and no
independent-sampling assertion about the actual π trajectory. If there
are no births the displayed premise has no effect.

The classical PNT in the fixed progression 1 mod 4 implies M_B=o(B):
uniformly in a proportional subinterval of [8B,16B], the weighted prime
count is its length/2+o(B), including end blocks. Therefore each fixed
h and η>0 has exceptional mass tending to zero. Fixed-modulus zero-free
region estimates give quantitative rates if desired. Under RH **and**
GRH for the nonprincipal character mod 4, the standard explicit-formula
bound θ(x;4,1)=x/2+O(sqrt(x)log²x) gives M_B=O(sqrt(B)log²B).
Thus for fixed h,η the upper bound is exp[-c_η sqrt(B)/log²B]
for sufficiently large B (absorb constants). This conditional sharpening
uses mod-4 GRH, not classical Weil positivity alone.

The proof is an exact new use of local divisibility (v_p(U_n)=-1 after
its birth), as a fresh coordinate in a chronological character sum.
It certifies exponentially concentrated Galois *images*, not
concentration at a=1. It is stronger than second-moment averaging but
retains the crucial selection quantifier.

### WBT-03b — Classical Weil positivity transports to the mixed P/Q ensemble
(PROVED LOCAL conditional rate, not selected)

Use the exact complementary source RR-01:

    r_Q(n)=2/(4n-3)+2/(8n-5)+1/[2(2n-1)]-1/[2(8n-1)],
    U^Q_0=0, U^Q_n=16 U^Q_(n-1)+r_Q(n).

Take all primes 8B<p<16B-8, with L now the lcm of both sets of
pole denominators. The odd-part denominators in the two charts
are <16B, so p occurs once at j_p=floor(p/8)+1:
 
| p mod 8 | chart | p-primary injection coefficient (mod p) |
|---|---|---|
| 1 | P | 4 |
| 3 | Q | 2 |
| 5 | P | -1 |
| 7 | Q | -2^(-1) mod p |

The last entry comes from -1/(2p), projected to Q/Z's p-component.
Other poles have odd-part denominators <p or cannot contain a distinct
multiple of p in the accessible range. The p exponent is one in L.
Hence for any fixed nonzero integers h,k, the mixed character
e(a[h U_n+k U^Q_n]) has a nonzero fresh coefficient at every such
birth for all sufficiently large B. The entire WBT-03 filtration proof
applies with the union of all births and complement fixed; take
(h,k)=(h,-h) for the actual signed null. No extra independent observer
is inserted.

Under **classical RH alone**, equivalently completed zeta Weil positivity,
θ(x)=x+O(sqrt(x)log²x) gives M_joint=O(sqrt(B)log²B).
Therefore the mixed-character exceptional Galois mass is
exp[-c sqrt(B)/log²B] for each fixed bias threshold. The ordinary PNT
already gives vanishing with M_joint=o(B). This is a genuine
conditional Weil-to-mixed-ensemble square-root scale, with arithmetic
labels and signed P/Q seam retained. It is not a bound on a=1.
Observe that when k=0 the Q births have no coefficient at all; the
same square-root conclusion for the P marginal needs its own
progression estimate (mod-4 GRH suffices). Even vanishing of all
mixed nonzero h,k cannot certify either marginal: the probability law
δ_0⊗Haar on the two-torus has that property and a locked P marginal.
This distinguishes an actually coupled phase from erasing a rail.

### WBT-03c — The literal null is a no-go control; the transverse chart retains π
(PROVED LOCAL)

The complementary conductor CC-03 explicitly asserts I(P-Q)=0.
We independently verify its normalization. Write x∈[0,1] and

    CP(x)=4-2x³-x⁴-x⁵,
    CQ(x)=4x+2x²+2x³-x⁶/2.

Their completion values are the integrals of CP/(16-x⁸) and
CQ/(16-x⁸). Direct rational simplification gives

    (CP-CQ)/(16-x⁸)
       = d/dx [ (1/4) log((2-x²)/(x²-2x+2)) ].

The log is zero at both endpoints. Hence α_Q=α_P=π/16; both
zero-seeded completions are exactly 16^n α. The Q tail T^Q_n is
O(n^-1) directly from its four poles and geometric weights, and
T^P_n=O(n^-2) by GCF. Therefore

    U_n^P-U_n^Q=T^Q_n-T^P_n=O(n^-1).

This is a decisive *authentic* control: WBT-03b gives Galois concentration
for h=1,k=-1, but the actual selected average tends to 1, not 0.
No universal selected inference from the ensemble can preserve the
null. In fact every fixed pair h,k has canonical character average
equal to the P mode of index h+k up to O_(h,k)(B^-1); the correct
joint target would be Haar **on the diagonal** of the two-torus,
not independent Haar on both circles.

Exploit that exact relation by taking the new mixed observation

    Y_n = 2 U_n^P - U_n^Q = U_n^P + (T^Q_n-T^P_n).

For h≠0, its phase hY_n differs from hU_n^P by O_h(B^-1),
while its Galois image has a nonzero new coefficient at EVERY prime
in WBT-03b, since (2h,-h) has both entries nonzero. Consequently
classical completed Weil positivity => exponential concentration
of the **BBP-equivalent mixed chart's Galois images**, at exponent
sqrt(B)/log²B. Normality of the canonically embedded Y chronology
is exactly π normality. This is the strongest direct Weil-to-BBP
ensemble transport here; no need to import mod-4 GRH for the mixed
chart. The selected implication remains open. The null itself specifies
the independent missing discrimination: a viable transport must
retain coherence along the null while disposing of transverse bias,
not average both away.

## WBT-04 — Unitary pair sewing, logarithmic determinant and exact selection gate (PROVED LOCAL)

Declare the finite marked chronological Hilbert basis |n>, n∈I_B,
and diagonal unitary V(a)|n>=Z_n(a)|n>. Everything in this section
also holds with Z_n(a)=e(aY_n), the BBP-equivalent mixed chart from
WBT-03c, with L and Galois coordinates of WBT-03b. We use these
two chart choices explicitly, not an unidentified projection. The joint seam across two
oppositely oriented clocks has operator J=V(a)⊗conjugate V(a).
This is the literal pair address operator obtained by retaining both
clock labels in TEX's matching algebra. No free deletion of off-diagonal
terms. For fixed 0<r<1, the positive sewn Gram is

    G_(B,r)(a)=(I-rJ)^*(I-rJ).

Each eigenvalue equals |1-r Z_n(a) conjugate Z_l(a)|² ≥ (1-r)².
Using the convergent logarithmic power series and the complete pair
sum gives the exact identity

    E_(B,r)(a) := -log det G_(B,r)(a)/(2B²)
               = Σ_(h>=1) r^h |W_h(a)|²/h >= 0.

This is a positive *BBP* form, not the completed Weil form. It is a
sewn determinant of a pair operator, not a determinant of independent
observations. It is positive definite even at a wholly locked orbit.
Its determinant can nevertheless be exponentially small in B².

For a=1, the literal selected BBP tail gives
|W_h(1)-B^-1 Σ_(n∈I_B) e(h16^n α)| <= 2π|h| max_(I_B) T_n
=O_h(B^-2) (or O_h(B^-1) on Y). With fixed r, dominated convergence and strictly positive
weights show E_(B,r)(1)→0 for all integer shells B iff all fixed nonzero
character shell averages tend to zero. The usual successive-halves
argument (proof spine §4) gives the prefix Weyl criterion. Thus the
new single determinant lower bound log det G_(B,r)(1) >= -o(B²)
on all shells is exactly equivalent to π base-16 normality.
This is a reformulation with an explicit algebraic witness, not the
desired estimate. If a persistent selected mode |W_h|≥ε occurs,
that same determinant incurs a deficit at least
2 B² r^h ε²/h in -log det.

For any fixed δ>0, truncate the sum after H where Σ_(h>H)r^h/h<δ/2.
If E>δ, some h<=H has |W_h|≥sqrt(δ/[2Σ_(h<=H)r^h/h]).
For fixed complement a_Q, WBT-03 and union bound therefore give
P(E>δ)<=4H exp(-c_(r,δ) B/M_B) on all sufficiently large shells
with M_B=o(B). This is the same determinant, not a surrogate.

### Exact product formula; why a mean is not a selected lower bound

For r=1/q, integer q>=2, put m_(n,l)=order of e(U_n-U_l):
the reduced positive denominator of U_n-U_l; use m=1 for coincidence.
Average over the entire unit Galois group (not only fixed complement).
The projection of uniform units modulo L onto units modulo m|L is uniform
(by CRT on prime powers). The cyclotomic polynomial identity gives

    average_a log det G_(B,1/q)(a)
      = Σ_(n,l) (2/φ(m_(n,l)))
          log[Φ_(m_(n,l))(q)/q^φ(m_(n,l))].

The square-root pair factors q-e(a(U_n-U_l)) are algebraic integers.
The formula is the actual normalized archimedean norm; finite-place
valuations account for the unnormalized integer norm. It is not a
chosen lower bound or a source of a zero position.
For verification one can evaluate the log ratio by
Σ_(d|m) μ(m/d) log(1-q^-d), from the cyclotomic product.
All E are nonnegative, so every full embedding has det G<=1.
An average-small nonnegative E does not bound the distinguished E
by o(1): the trivial estimate costs the group size |(Z/L)^×|.
Conditioning on the p-coordinates of WBT-02 still costs ∏(p-1).
This is precisely the gap between positivity/volume across all
conjugates and a lower estimate at the selected conjugate.

## WBT-05 — Explicit selection-cost transport (PROVED CONDITIONAL, missing premise OPEN)

For each B fix the canonical complement a_Q=1. Let P_B be the product
counting law above, C_B=B/M_B, and let Q_B be any probability law on
the finite p-coordinate space. On Y use C_B=B/M_joint and all fresh primes;
on P use the progression-restricted set. The determinant must use
the SAME declared chart throughout. Write D(Q_B||P_B) for KL divergence.
For any event A, the binary data-processing bound yields

    Q_B(A) log(1/P_B(A)) <= D(Q_B||P_B)+log 2.

Proof: lump the measure into A,A^c in KL via log-sum; binary entropy
is at most log 2. If P_B(A)=0 then Q_B(A)=0.

**Transport theorem.** Suppose there exists a common sequence Q_B
on every late shell such that

    D(Q_B||P_B)=o(C_B),                              [cost]
    |E_(B,r)(1)-E_(Q_B) E_(B,r)(a)|=o(1).           [mark fidelity]

These assumptions imply π base-16 normality. In fact WBT-04 and the
inequality above force Q_B(E>δ)→0 for every fixed δ>0. Since
0<=E<=-log(1-r), dominated expectation tends to zero. Mark fidelity
then pays the selected determinant. In the mixed chart Y the RH-conditional
rate for C_B is supplied by WBT-03b/c. A stronger sufficient hypothesis
is a coupling retaining the selected phases in mean circle-distance:
if E_Q B^-1 Σ_n ||aU_n-U_n||→0 then fixed h modes differ in expected
norm by ≤2π|h| times that cost, and dominated summation yields fidelity.
The displayed determinant cost is the weaker sufficient condition.

Equivalently if actual |W_h(1)|≥ε and a transport reproduces it up to
o(1) in expected absolute mode difference, its KL is Ω_{h,ε}(C_B).
This is an adversarial calibration, using the event |W_h|≥ε/2.
A nonnormal selected history demands a real selection-information
budget at the fresh-prime scale.

The point law δ_1 has exact fidelity but
D(δ_1||P_B)=Σ_p log(p-1)~4B for P, ~8B for Y, by the ordinary
fixed-modulus or all-prime number theorem (count in (8B,16B)). As C_B<=B this
does not meet the smallness condition. Even an exact preservation of
all p marked components fixes a_p=1: at j_p the fresh coefficient
is invertible, so equality of the marked p phase forces that unit.
Thus TEX's exact same-address copying, by itself, supplies no discounted
selection-cost estimate. A transport cannot silently erase these marks
and claim source fidelity. The ensemble norm bound does not select an
embedding. Conditional on [cost] and [mark fidelity] the theorem is
rigorous and does not even require RH. To obtain the requested
Weil-positivity => phase decay arrow, the new load-bearing lemma would
derive these two premises (or the selected determinant lower bound)
from the completed form and full phase-preserving causal history.

### WBT-05b — Null-conditioned transport, not indiscriminate decorrelation
(PROVED obstruction; conditional ratio OPEN)

In the mixed chart the true null selected mean tends to one.
Any Q_B that preserves this null in mean (expected absolute difference
from the selected mean tending to zero) has
Q_B(|W_(1,-1)|≥1/2)→1. WBT-03b and binary KL therefore imply
D(Q_B||P_B) ≥ c C_B for all sufficiently large B. Thus the o(C_B)
cost premise cannot be obtained by a transport that simultaneously
preserves the null in this sense relative to the *unconditioned*
Galois reference. This is an obstruction on the exact authentic source,
with literal zero seeds, not a source mutation. If it preserves all null
values exactly on the chronological shell, it fixes every fresh p unit
since the null's p-component at j_p is invertible. Such exact
conditioning is a point law in the fresh coordinates.

A viable next reference is instead the null-conditioned ensemble.
For fixed ε>0, let N_B={a: |W_(1,-1)(a)-1|≤ε}. By WBT-03c it contains
the canonical point for all sufficiently large B, so has positive
finite probability. For transverse E^Y and δ>0 the genuine target is

    P_B(E^Y>δ | N_B)
       = P_B(E^Y>δ AND N_B)/P_B(N_B) → 0,

ideally with a proved exponent dominating the residual selection cost
relative to P_B(·|N_B). This is a new factorial joint test, not a consequence
of either marginal concentration result. On N_B, with D_n=e(a(U^P_n-U^Q_n)),
B^-1Σ|D_n-1|²=2(1-Re W_null)≤2ε; since D_n is unit-modulus,
|D_n^h-1|≤|h||D_n-1|. Cauchy–Schwarz gives the exact chart comparison
|W_h^Y(a)-W_h^P(a)|≤|h|sqrt(2ε). Thus a shrinking null-conditioned
aperture would preserve the P marginal in phase while leaving a
well-defined joint ratio to estimate. The same comparison holds with
a mean-square circle-distance aperture, using the 2π Lipschitz bound.
A factorial finite probe below counts all four cells using that
rational aperture and the inherited fixed-width primitive tent.
It is a calibration of the joint diagnostic, not an asymptotic estimate. Both numerator and denominator
may be exponentially small; product of marginals is not authorized.
If the conditional reference also supplies a fidelity transport with
KL little-o of the conditional large-deviation exponent, WBT-05's
binary entropy proof works verbatim. Vary null widths against diagonal
Haar and locked-P controls; check projected phase and all literal marks
rather than treating approximate null as exact source reconstruction.
This conditional transmission is OPEN. It states the desired
SUCC×FUCC compatibility as a discrimination between coherent
longitudinal null modes and transverse selected modes.

## WBT-06 — Hostile zero-seeded law and no source-blind volume promotion (PROVED LOCAL)

A stringent control keeps the zero seed, any finite literal prefix,
the odd-prime primary clock arrays (therefore WBT-02 and WBT-03)
and arbitrarily close source injections, but not the exact four-pole law.
This is a fixed sequence, not a different seed on each shell.

Choose any prefix length N and small η>0. Take a dyadic rational k
so close to α that |16^(N+1)(k-α)|<η/4. Put d_n=0 for n<=N.
For n>N choose dyadic d_n approximating 16^n(k-α) with
|d_n-16^n(k-α)|<=e_n, where 0<e_n<=min(η/100,2^-n),
and e_n may be made to decay arbitrarily quickly. Define
U'_n=U_n+d_n and r'(n)=r(n)+d_n-16d_(n-1).
Then U'_0=0 and the prefix is literal; all odd-primary components
are unchanged at every n. At N+1 the force error is <η, and later
it is bounded by e_n+16e_(n-1). The errors can be chosen smaller
than any prescribed positive error envelope after the first altered
clock, and the first alteration can likewise be made arbitrarily small.
The dyadic precision is permitted to exceed the authentic pole height.
For large n, 16^n k is an integer, and
U'_n=16^n k-T_n+O(e_n), so its selected phases tend to zero, not Haar.
At each fixed shell take L' to include the added dyadic denominators.
The fresh p-primary factors are unchanged, hence the very same
conditional concentration bound holds for this mutant, including
canonical complement, with the same M_B. Its selected determinant
instead has E→Σ r^h/h=-log(1-r).
For the stronger joint control apply that **same** dyadic correction
to Q: U'^Q_n=U^Q_n+d_n and r'^Q(n)=r_Q(n)+d_n-16d_(n-1).
The exact signed null U'^P-U'^Q=U^P-U^Q is preserved at every clock
and at every Galois image, not just approximately. Its mixed chart
Y'_n=Y_n+d_n then has selected phases tending to zero since the literal
null already tends to zero. Every odd-prime birth mark of both observers
is unchanged, and WBT-03b's counting proof remains in force with
the enlarged dyadic complement. Thus even exact null preservation
and vanishing odd-rail residuals are insufficient if the force may
change by arbitrarily small dyadic corrections. This does not refute
any theorem retaining the literal four poles and all authentication signatures; the altered injection fails that contract.
It refutes using only approximately authentic forcing, exact odd rails,
finite-prefix agreement, zero seed, even the exact null, global
positivity and Galois coverage to certify selection. Related prior wrong-anchor controls:
XB-05, CSS-05, and the proof spine. The additional new target here is
the determinant/martingale theorem with a fixed zero-seeded mutation.

## WBT-07 — Native two-sided lift accounting and what it would need (PROVED LOCAL algebra; applications OPEN)

Inspired by the recent independent RH mechanism, formulate the minimal
CUCC amplification instrument without hiding a lower bound in a definition.
Suppose on a given scale x and lift count m an authenticated family of
D independent source vectors has archimedean Gram determinant Δ>0.
Let H be an agreed common log-size baseline per vector, R the
actual prime stress of WBT-01, and E_U,E_L nonnegative cost budgets.
If every vector has squared norm <= exp(H-mR+E_U), Hadamard gives
log Δ <= D(H-mR+E_U). If an independent arithmetic argument using
finite places, indices and the product formula gives
log Δ >= D(H-E_L), then cancellation yields

    R <= (E_U+E_L)/m.

If independent proofs show E_U+E_L=O_ε(x^ε(1+m²/x))
uniformly at m~sqrt(x), WBT-01 proves RH. Count, normalization,
and cost are hypotheses, not supplied by ordinary tensor copies
of the same vector. More generally the arithmetic lower bound can be
on the average of conjugate log determinants if the upper bound
holds at every conjugate. This is the safe direction of the global
argument. For BBP, WBT-04 gives a determinant whose selected logarithm
must be lower-bounded. The global average in that theorem is known
to be small; transporting the lower bound to the single marked embedding
requires the new selection-cost accounting in WBT-05.

Two concrete crucible checks: rank-deficient copied vectors satisfy
individual norm bounds but have determinant zero; independent diagonal
vectors with arbitrarily small lengths satisfy an arbitrary upper norm
bound but not the required lower bound. The arithmetic product formula
cannot be replaced by positive Hermitian geometry or a local loop
identity. In the actual completed zeta application, the full signed
prime, archimedean and pole terms in AR-06 are still mandatory; fake
composites and matched non-Euler controls remain negative controls.

**Next verdict-changing probe:** build an actual mixed completed-Weil
to Galois determinant map, derive a source-preserving finite-place
height/denominator budget carrying the zero seed, and price its
postselection. It must (i) use actual source coefficients on both
boundaries, (ii) preserve the canonical embedding or pay an explicit
phase transport error, (iii) distinguish WBT-06 from the literal
forcing, (iv) give a uniform cost o(B/M_B), or directly a selected
log-det lower bound -o(B²). For an independent RH proof, construct
the native integral lift family, prove rank and both cost bounds
without using the asserted RH theorem. The reported formal proof
provides reference architecture, not SUCC proof credit.

## Status and reproducibility

WBT-01–04 are proved local in the domains stated, with named classical
external equivalences/prime distribution estimates. WBT-05 proves a
conditional implication with a precisely unsolved premise; WBT-05b
refutes a null-preserving cheap transport against the unconditioned
reference and isolates the conditional ratio. WBT-06
proves the scope-limited hostile control. WBT-07 is elementary
amplification accounting, with independent RH and BBP arithmetic
applications both open. See exact certificate and separate numerical
Gram implementation. No finite check constitutes either conjecture's
proof. No scholarly priority claim; search and sibling review bounded.
