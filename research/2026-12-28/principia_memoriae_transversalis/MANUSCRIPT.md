# PRINCIPIA MEMORIAE TRANSVERSALIS

**OPERATION TALISMAN, round 3.** Parent #1165,
`3c90897bc85f5c1de16e27f3f30d3e207cf7a145`.
An arithmetic integer is realized; carry is a relational record whose
action can traverse observer frames and resolutions. Recover this as
exact conditional memory of the same marked BBP occurrence, not a
literal claim about quantum states or a mandatory physical nonlinear
mechanism. No normality claim.

[OT-01–08](../operation_talisman/MANUSCRIPT.md) ·
[RE-01–06](../principia_rigiditatis_extensionis/MANUSCRIPT.md) ·
[pinned proof strategy](../../../docs/ascensio/OPERATION_TALISMAN.md).

## Hole contract

**Target (OPEN).** On the original zero-seeded four-tap BBP tape,
all sufficiently large integer X, the OT-07 common first-port bank
and aperture M=16^d, d=floor((2/5)log_16 X), show normalized
complementary charge B_X/(d log 16)→0. No alternative seed, empirical
phase resampling, deletion of rare starts or variable aperture.
The proposed memory gate is the cumulative conditional information in
digits across distances exceeding a chosen local context k, plus the
local conditional digit deficit. It must be tied to the original
entry numerator, not a generic Markov process.

Leverage: exact transport of the charge into conditional
prime-fiber contractions, and separate a provably subextensive seam
channel from the still unpaid complementary memory. If the selected
innovation deficit is paid, invoke OT-07 → fixed words → Weyl → base
16/2. The memory decomposition is not itself a weaker sufficient
theorem; its useful new edges are the uniform lag denominator bound,
chronological locator, relative charge recovery, and seam transmission
budget. Attempting a uniform upper bound for memory across all
historically admissible entries must survive RE-04 and the new periodic
same-tape control below. Finite grid tests falsify overgeneralizations;
they cannot certify the selected asymptotic gate.

## MT-01 — uniform lag deletion, higher difference rigidity
(PROVED LOCAL, arithmetic strengthening)

Use the bank P_X from OT-07 with W=sum log p~X/16, N~11X/32,
L_p=ord_p(16)>sqrt(p)/log p, p=8u+1, L_p|u (since
16=2^4 and 2 is a quadratic residue modulo p). Let
S(h)={p in P_X: L_p divides h}. Fix any A>0, independently of X.
Uniformly over integers 1≤h≤X^A,

$$
\epsilon_X(A):=
\max_{1\le h\le X^A}\frac{\sum_{p\in S(h)}\log p}{W}
\le X^{-1/2+o(1)}.
$$

Proof. For any particular eligible order L at least c sqrt(X)/log X,
p=8kL+1 in [X,5X/4] has at most O(X/L+1)=O(sqrt(X)log X)
possible values. Only divisor orders L|h can occur in S(h).
The elementary divisor bound τ(h)≤C_δ h^δ for every fixed δ>0
follows by factoring h: for sufficiently large primes p,
e+1≤2^e≤p^(δe); the finite remaining primes contribute a bounded
product of max over e of (e+1)/p^(δe).
Thus sup over h≤X^A τ(h)≤X^{o(1)}. Multiply by the maximum
number of primes per order and log(5X/4), and divide by W~X/16
from OT-07 (same classical PNT-AP input, no new prime-distribution
hypothesis). This strengthens OT-04's average lag estimate to an
all-distinct-pairs estimate with a uniform relative error.
Here and below X^{o(1)} denotes the usual subpower bound, not
a numerical rate certified by a finite sample.

For any distinct n,m in I_X, the bank part of the reduced denominator
of U_m-U_n is, exactly, prod_{p∉S(|m-n|)}p by OT-03. Therefore

$$
\log Q_{nm}\ge (1-\epsilon_X(1))W
$$

**for every pair**, not merely almost all hot pairs. There are no
missing p-adic terms or assumed prime independence.

More generally on any translated integer difference cube contained in
I_X, with positive lags h_1,...,h_r, let Δ_h Z_n=Z_(n+h)-Z_n,
Z_n=D U_n (historical conductor at the common end). Exact chronology
gives

$$
\Delta_{h_1}\cdots\Delta_{h_r} Z_n
\equiv b_n\prod_i(16^{h_i}-1)\pmod Q.
$$

Each primary b_n mod p is a unit. The p-part is killed exactly
by the union of S(h_i), so the rational difference's bank-denominator
log mass is ≥(1-rε_X(1))W. This remains asymptotically full for
r≤X^(1/2-δ) with any fixed δ>0, whenever the difference cube fits.
The sign-alternating sum is an unwrapped integer; no real-valued
absolute or mod-one reduction is used to infer a different gap.
For two distinct base starts of a fixed lag cube apply one more
lag difference: its bank part is nonzero eventually. Thus the
fixed-lag higher-difference report is injective on valid starts
in this regime. These are compulsory retained prime marks; they
are not real small-gap exclusion estimates.

### MT-01b — three-port chronological locator

The large bank's complete joint order is superpolynomial: for every
fixed A>0, if its lcm were ≤X^A, all ports would lie in S(lcm),
contradicting MT-01. In fact **at most three actual ports suffice to
separate every start of I_X** for all large X. Choose one, with
lcm t≥X^(1/2-o(1)). If t≥N, stop. Otherwise t≤X eventually.
Among ports with lcm(t,L_p)/t≤X^(1/3), each L_p divides some
t j, 1≤j≤X^(1/3). By the uniform counting proof (not just the
weight conclusion) their number is at most X^(5/6+o(1)),
whereas |P_X|~X/(16 log X). Choose another port giving an increase
> X^(1/3). Repeat if still below N. After two such increases
t>X^(7/6-o(1))>N. The labels of these at-most-three ports
are injective on the common interval: equality forces the start
difference to be a multiple of their joint order, hence zero.

This is a categorical *locator*: the marked occurrence maps faithfully
to the tuple of actually admitted cyclic labels, and every further
prime label, winding, quotient, and completed word on the fixed tape
factors through the inverse on its image. An explicit inverse can
recover the discrete logarithm mod each order and solve the compatible
generalized CRT on I_X. It does not construct an equivalence of
real and adic normed fields; it reveals a finite clock in the
actual prime bank. In particular H(key)=log N, not the sum of
three independent label entropies. Revealing the whole key
trivializes prediction by revealing time; it cannot prove normality.
Moreover the same locator works for every counterfactual entry with
the bank intact. Construction uses only prime orders, not observed
digit statistics.

## MT-02 — self-restored complementary charge on ANY partition
(PROVED LOCAL)

Choose an arbitrary partition F of the N actual marked starts;
F(n) is the fiber containing n and m_F(n)=|F(n)|≥1.
Define

$$
C_F(n)=1+\frac1W\sum_{\substack{m\in F(n)\\m\ne n}}
\sum_{p:L_p\nmid(m-n)}\log p.
$$

This is exactly TALISMAN's nonself charge in units of one start,
with the **known self count** restored as 1, not a fake charged
prime pair. All pairs and their exact prime-difference predicates
are retained. By MT-01 with ε=ε_X(1),

$$
1+(1-\epsilon)(m_F-1)\le C_F\le m_F,
\qquad
0\le\log m_F-\log C_F\le e_X:=-\log(1-\epsilon).
$$

The estimate is independent of the number or geometry of cells,
holds for arbitrary word/context intersections and seams, and also
for any subbank of weight ≥cW with fixed c>0 (replace ε by ε/c).
This is a relative factor estimate, not merely an additive bound
that deteriorates as cells get fine. No statistical independence.

For a raw radix-M partition, λ=M m_F/N, original χ=(M/N)(C_F-1).
If M≤N, then 1+χ≥(1-ε)λ, and 1+χ≤1+λ.
Averaging logs over actual starts and using
E(1/λ)=#occupied/M≤1 and Jensen gives

$$
D_{\rm KL}(P_M\Vert u_M)-e_X
\le \mathcal B_X(M)\le
D_{\rm KL}(P_M\Vert u_M)+\log2.
$$

This extends OT-05's charge bridge to **all apertures M≤N**,
including depths approaching log_16 X, without its absolute error
condition M/ell=o(1). For M>N the lower error is instead at most
max(e_X,log(M/N)), by
(1+χ)/λ≥min(1-ε,N/M); do not ignore the sampling diagonal.
At M≤N the completion tail is <1/M eventually; OT-07's
entropy bridge to true words still applies. The OT-08 aperture
itself is unchanged.

## MT-03 — exact transverse seam address and its exhaustion
(PROVED LOCAL, explicit carry channel only)

Let V_n=U_n+T_n=16^n π/16 as in RE-01. At n, define the raw
d-word A and completed d-word W by their integer floors modulo 16^d,
with FULL endpoint carry

$$
E_{n,d}=\lfloor16^dV_n\rfloor-\lfloor16^dU_n\rfloor.
$$

The implementation retains these unwrapped differences even at
off-schedule depths where E can be large. If 16^d T_n<1, E is a
bit and W=A+E (mod 16^d). For every level j≤d the carry E_(n,j)
is likewise a bit; if it equals one at any j it must be one at
every higher level (nested floors). Thus all d refinement seam bits
have one threshold R∈{0,1,...,d}: R=0 if none, otherwise the first
changed digit. If R>0 the raw digits before R are unchanged, the
digit R is incremented mod 16, and every following raw digit
is 15→0. This includes the all-15 cyclic wrap; the unwrapped
endpoint carry bit pays the change of winding. Knowing R gives an
invertible coordinatewise digit translation on the entire word;
hence any corresponding conditional entropy, conditional mutual
information, or marginal count computed **given the same R**
agrees up to that relabeling for raw and completed words (same empirical clocks, same R).

In particular the whole transcript of scale-seam carries has entropy
≤log(d+1), not d free bits. For either digit word Z,

$$
\sum_{j=1}^d I(R;Z_j\mid Z_{<j})
=I(R;Z_1,\ldots,Z_d)\le \log(d+1)=o(d).
$$

This is unconditional subextensive exhaustion of the **incremental
information supplied by the completion seam** across resolutions.
It is a native fixed-source carry-information budget valid on every
finite window satisfying the small-tail condition, irrespective
of actual digit distribution. At the prescribed depth the condition
is satisfied eventually. Also H(Z|R) differs from H(Z) by no more
than log(d+1); for the whole-word raw/completed comparison the
stronger log2 bound of OT-07 still holds. One can compute the full
conditional memory decomposition below in the seam-marked frame
without deleting the seam; use the unconditioned version for OT-08.

**Boundary:** H(R) does NOT upper bound the sum of arbitrary
cross-frame correlations (a copied latent bit may appear repeatedly).
Nor does this exhaust the primary overflow kappa_n or complementary
integer quotient path of OT-02. The information of a register observed
once differs from the information that can be reused in many
predictions. Do not add independent seam guesses at each refinement
or confuse the completion tail with the arithmetic complement.

## MT-04 — exact cross-frame charge memory and innovation
(PROVED LOCAL identities and conditional reduction)

At each X, draw only a uniformly selected start n∈I_X as notation
for empirical counts. The source is deterministic. Let Y_1,...,Y_d
be its completed d-word, and h_j=H(Y_j|Y_<j). All words, including
their future positions outside the right overlap endpoint, come from
one true completed chronological tape (RE-01).
For 0≤k<d define P_j=Y_1...Y_j, R_j=Y_(j-k)...Y_(j-1)
for j>k (empty if k=0), Q_j=(R_j,Y_j). Interpret each record as
a partition of the original N starts. Define

$$
\mathcal M_{d,k}
=\sum_{j=k+1}^d I(Y_j;Y_{<j-k}\mid R_j).
$$

Exact chain rule gives the nonnegative decomposition

$$
d\log16-H(P_d)
= k\log16-H(P_k)
+\sum_{j=k+1}^d (\log16-H(Y_j\mid R_j))
+\mathcal M_{d,k}.
$$

This separates bias/local conditional predictability from remote
context reuse. For k=0 it is total correlation plus single-digit
bias. Conditional independence of a k-step law is not the same
as uniformity. Equivalently M is the KL divergence of the
empirical full-word law from the inhomogeneous k-step Markov
envelope formed from its same-sample local conditionals and initial
k-word law (arbitrary assignments on zero-probability contexts).
Indeed the log likelihood difference factorizes as the sum of
log conditional likelihood ratios below. The Markov envelope is
an accounting instrument, not a fitted independent witness.

In each start's fiber the empirical prediction probability is
m_(P_j)/m_(P_(j-1)) (full past), or m_(Q_j)/m_(R_j) (recent past).
All these fibers can be marked by the MT-01b locator, so these
are cardinalities of **actual** primary clock marks. Using MT-02,
the exact native observable of remote memory is

$$
\widehat{\mathcal M}_{d,k}
=\frac1N\sum_{n\in I_X}\sum_{j=k+1}^d
\log\frac{C_{P_j}(n) C_{R_j}(n)}
{C_{P_{j-1}}(n) C_{Q_j}(n)}.
$$

Four charged fibers on the same start; not four independent
sources. Each log-count error is in [-e_X,0], two positive and
two negative signs. Therefore

$$
|\widehat{\mathcal M}_{d,k}-\mathcal M_{d,k}|
\le 2(d-k)e_X=o(d)
$$

uniformly over every k and every depth d (actual completed
words, with full chronology). Each summand may be signed; the
unmodified empirical conditional information is nonnegative on
average. No false per-start positivity claim. The full-prefix part
telescopes exactly to log(C_(P_d)/C_(P_k)). The other terms measure
the same marked starts through sliding context partitions.
This is new prime-resolved **memory accounting** with subextensive
error, not a selected upper bound on memory itself.

### MT-04b — shift transport and an innovation gate

All shifted start windows for a short query differ by only their
ends. For any j>i, the law of the last i digits at j differs in
total variation by at most (j-i)/N from the law of the first i
digits on I_X (cap at one). For joint laws of (context,digit)
at TV distance t, conditional digit entropies differ by at most

$$
g(t)=t\log16+H_2(t)
$$

where H_2 is binary entropy (nats). Proof: decompose both laws
as common mass 1-t plus respective remainders. The conditional
entropy of each mixture is between the weighted conditional
entropies and that sum plus H_2(t), by adding one membership bit.
The digit alphabet is fixed, so no exponential context-size
penalty. Since conditioning on additional history decreases entropy,

$$
h_j\le h_i+g((j-i)/N).
$$

For d=O(log X), g(d/N)=o(1) (eventually increasing over the
small range). Thus the local term in MT-04 equals
(d-k)(log16-h_(k+1))+O(d g(d/N)), even for a growing k.
Together with MT-02 and MT-03's whole-word bridge, for k=o(d),

$$
\frac{\mathcal B_X}{d\log16}=
\frac{\log16-h_{k+1}}{\log16}
+\frac{\widehat{\mathcal M}_{d,k}}{d\log16}
+O(k/d+g(d/N)+e_X+1/d).
$$

Hence the chosen OT-08 gate is exactly the local conditional
deficit plus the remote-memory charge up to paid vanishing errors.
No appeal to stationarity of a trimmed hot set.
For a specified fixed θ∈(0,1), if OT-08 succeeds then
h_(floor(θd))→log16 by the approximate monotonicity and
the remaining (1−θ)d tail of the deficit. Conversely if these
one-step innovations tend to log16 for every fixed θ<1, the
first floor(θd) deficits average o(1), the rest cost at most
(1−θ)log16 each; let θ→1. This is an equivalent one-step
fiber-split criterion for OT-08. A single fixed θ test at a
growing depth would already imply qualitative fixed-word uniformity
by the same earlier-slope comparison and OT-07's all-clock
coverage, but not necessarily this stronger prescribed-scale gate.
Do not treat the equivalent innovations as an independent proof.

## MT-05 — hostile balanced short words with extensive transverse memory
(PROVED LOCAL; stronger counterexample to entry-uniform exhaustion)

RE-04 produced a constant lock. That could be explained entirely by
local bias, so it is not a decisive falsifier of a remote-*memory*
estimate. We now force a repeating high-order de Bruijn word, using
the literal BBP forces, original bank and the *historically admitted*
entry conductor only. The old constant lock stays as a negative
control (zero remote memory on its locked portion).

Fix the original bank/window and let a be its left endpoint,
L_a=D_a/Q as in RE-03, log L_a≥9X/16+o(X). Choose
H=floor(X/8) consecutive starts, d=d_X and
e=floor(sqrt(d))≥1 eventually. A cyclic de Bruijn word of order e
in alphabet 16 contains each e-word once per cycle of length
P=16^e=X^{o(1)}; construct it as an Euler circuit in the directed
graph of (e-1)-words with the e-words as edges (balanced and
strongly connected, including e=1 as loops).
Rotate its first digit to 5, then repeat for H+d-1 digits; let
z in [0,16^(H+d-1)) encode this target cylinder at start a.
Every one of the H controlled d-words lies fully within the target.

By RE-02, entry candidates with the actual winding and bank residue
form a grid of step 1/L_a. More explicitly let L=H+d-1,
M'=16^L, t^-≤T_a≤t^+ be the exact depth-L source tail interval.
Choose a point Ũ_a=U_a+j/L_a just below

$$
w_a+(z+1/2)/M'-(t^-+t^+)/2
$$

and choose the preceding grid point if this equals U_a.
The rounding error is <2/L_a. The residual tail width is
O(16^-L/a²)=o(1/M'), and log L_a-L log16≫X
since (log16)/8<9/16. Thus the full interval Ũ_a+[t^-,t^+]
is inside the desired cylinder for all large X. The starting digit
5 guarantees unchanged winding even with tail and rounding.
The entry shift is a nonzero multiple of 1/L_a; thereafter
**all** four original signed forces, all chronological conductors
and bank residues, and all future primary overflows are retained,
including outside the controlled prefix. This is a wrong original
entry selected afresh at each scale, never a claimed homogeneous
BBP zero-seeded history or an infinite counterexample to normality.

On the subset S of these H controlled starts (mass α_X=H/N→4/11)
the complete d-word has at most P distinct values, so
H(P_d|S)≤log P=e log16=o(d). Every cyclic (k+1)-word with
k<e occurs uniformly over one period. Over this contiguous
H-start empirical subset at any offset j, the law differs from
its cyclic uniform law by TV ≤P/H=o(1). The conditional entropy
continuity estimate of MT-04b, which depends only on the output
alphabet, applies uniformly for k<e. All local conditional
digit entropies are log16-o(1) there, even for increasing k<e.
By the same chain rule (for the conditional start law),

$$
\mathcal M_{d,k}(S)
\ge (d-k)\, (\log16-o(1))-e\log16
=d\log16-o(d).
$$

The lower bound transfers to the **whole overlap**, even if the
remaining uncontrolled starts are arbitrary. With Z the indicator
of S, write M as H(P_k)+sum H(Y_j|R_j)-H(P_d).
Condition the positive terms on Z (they can only decrease), and
upper-bound H(P_d) by H(P_d|Z)+H(Z). Thus

$$
\mathcal M_{d,k}(I_X)
\ge \alpha_X\mathcal M_{d,k}(S)
 +(1-\alpha_X)\mathcal M_{d,k}(S^c)-H_2(\alpha_X).
$$

Both conditioned remote-memory sums are nonnegative. Therefore for
every fixed k (indeed for k<e eventually)

$$
\liminf_{X\to\infty}\frac{\mathcal M_{d,k}(I_X)}{d\log16}
\ge4/11.
$$

MT-04's prime-resolved estimate transfers the same lower bound to
the charged memory observable on this comparison family, and
MT-04's nonnegative decomposition plus MT-02 recovers positive
normalized total charge. The **whole-window** local conditional
law is not claimed uniform: it is the controlled slice that gives
perfect asymptotic short-word tests and still forces extensive
remote memory on the whole. This is stronger than RE-04 and closes
a possible loophole "prove remote memory exhaustion for all
locally legal entries, then handle the local bias separately."

Moreover a period register on the controlled block has entropy
only e log16=o(d), while the remote memory is d log16-o(d).
The same small latent information is reused many times. Thus
bounded incremental information from a carry register, finite
chronological labels, or uniqueness of source are not in themselves
upper bounds on predictive *reuse*. They can coexist with
extensive memory. This is precisely the distinction between
MT-03's genuine seam-channel exhaustion and the unpaid selected
complementary-memory exhaustion.

## MT-06 — the remaining selected memory gate (OPEN)

We now have an actual source arithmetic constraint (uniform lag
and higher-difference denominator retention, compact chronology key)
and exact recovery of cross-frame likelihoods from complementary
charge without losing the carries. An explicit seam-channel supply
is subextensive. But the complement's ability to **reuse**
information under the fixed literal entry and future forces is not
bounded above by these facts.

Weakest sufficient route on the pinned scale: for a chosen
k_X=o(d_X), prove h_(k_X+1)→log16 and
hat M_(d_X,k_X)=o(d_X) on the original zero-seeded chronology,
or equivalently use the near-full-depth one-step criterion of
MT-04b. The local conditional deficit cannot be silently assumed
away; if all fixed short contexts are already uniform on the actual
source, failure of OT-08 necessarily appears as extensive remote
memory for every fixed k. Conversely bounded memory alone cannot
remove genuine local bias. No independent upper estimate of
either component's sum has been obtained.

**Next lamp:** a selected *fiber splitting* estimate for actual
prefix cylinders at the declared moving depth: compare the
prime-charge cross ratios of (full prefix, recent context, new
digit) on one original history using the literal earlier numerator,
the chronological complement quotient and full force/overflow.
If it applies to the periodic wrong-entry control it is false;
if it assumes the prescribed empirical innovation or merely bounds
a source ensemble it is circular/insufficient. Higher difference
coercivity is a lower retained-mark condition, not by itself a
real coincidence exclusion. The remaining gap is a pathway gap
with a calibrated hostile probe, not a logical impossibility
claim about π. OT-08 is unchanged, no competing moonshot.

| ID | Verdict | Discriminating guard |
|---|---|---|
| MT-01/01b | PROVED LOCAL (PNT-AP inherited) | uniform lag/denominator audit, difference cubes, locator injection |
| MT-02 | PROVED LOCAL | exact self-restored count, arbitrary partition, singleton and deep sampling |
| MT-03 | PROVED LOCAL, seam channel only | full endpoint carry and suffix threshold; no register-reuse inference |
| MT-04/04b | PROVED LOCAL identity / conditional bridge | direct four-fiber cross ratios, conditional-entropy shifts |
| MT-05 | PROVED LOCAL; refutes uniform remote-memory exhaustion | same-force, entry-conductor periodic de Bruijn reset; constant lock null |
| MT-06 / OT-08 | OPEN | original entry prevents adaptive resets; still need selected innovation |

Provenance: no archival theorem altered. PNT-AP and the order
density argument are as used in OT-07/SCE-06.
[Source passport](../../../docs/principia/SOURCE_PASSPORT.md) ·
[SCE](../../2026-10-24/PI_SOURCE_COLLISION_ENTROPY.md) ·
[exact implementation](../../../observational_succ/talisman_memory.py) ·
[calibrated tests](../../../tests/test_talisman_memory.py) ·
[receipt](RECEIPT.json) · [validation](VALIDATION.md).
Paper deductions and finite receipts are different instruments.
No priority claim, imported Lean proof, or new theorem of normality.
