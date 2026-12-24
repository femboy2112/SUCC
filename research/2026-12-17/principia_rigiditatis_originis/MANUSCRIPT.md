# Principia Rigiditatis Originis
## Infinite frame covariance and the native zero-origin identity-current constraint

2026-12-18. Additive child of AF #968,
06382e6cdc2a061b2dd3be05095ebd55056ba18e.
Direct donors: AF infinite frame twist and chronological annihilator;
RW literal relative work, active-window cohort and Green-tail estimates;
IN conditional Fourier bins; MG lifted conductors; CR four-pole force.
All inherited files are read-only.

**Verdict.** The full transported observer is exactly equivalent to
the literal observer under a change of state AND observable. The bare
reduced path port is a different effect, even on the same encoded
carrier. We derive an exact signed phase-block constraint and an
exponential upper bound on the number of origin-passport cylinders
capable of supporting a persistent unmarked identity current. The
original zero-seeded force decodes the unique literal passport with
certified rational intervals. The remaining selection problem is to
exclude that particular passport from the exceptional cylinders at
arbitrarily large active windows. Neither the exponential count nor
the shared infinite-dimensional frame alone proves this exclusion.

## 1. Carrier and the correct transported port

Fix a legal word h on a genuine growing RW active segment. Its B
edges (N_i,M_i,K_i,w) have distinct N_i within the source list and
distinct M_i within the successor list, all addresses comparable to B
with constants depending only on h. The common weight is
w=2^(H-h_0)-1. Use the chronological path labels i=1,...,L=2B,
with sign s_i=-1 at N_i and +1 at M_i, and phase q_i in Q/Z given by
the literal raw U_N or folded Z_N=C_(N+1)/16. Write e(x)=exp(2 pi i x).

\[
|\omega\rangle=L^{-1/2}\sum_i|i\rangle,\qquad
|\psi_v\rangle=L^{-1/2}\sum_i s_i e(vq_i)|i\rangle,\qquad
F_v=\langle\omega|\psi_v\rangle.
\]

AF's countably infinite phase-register twist is the permutation unitary
on |gamma,q> with output |gamma,q+Theta(gamma)>. Distinct path
labels remain distinct even where their phase charges agree (carry
an orthogonal label if needed). With register initialized to zero,
its restriction is V|i>=|i,q_i>. Let P=|omega><omega| and
Pi_co=VPV* on the encoded subspace (zero on its orthogonal complement;
alternatively use the full conjugation of P tensor I by the twist).

**Theorem O1 (disclosed).** The diagram of measurements commutes:
\[
\boxed{V^*\Pi_{\rm co}V=P,\qquad
\langle V\psi_v|\Pi_{\rm co}|V\psi_v\rangle=|F_v|^2.}
\]
For the relative work payload P_R(x)=4-2 sum_(j in {1,2,3,4,6,7})
||jx||, let A=diag(s_i P_R(q_i)). Then for w!=0,
\[
\boxed{\frac{\mathcal W_B}{wB}
=2\langle\omega|A|\omega\rangle
=2\langle V\omega|VAV^*|V\omega\rangle.}
\]
The unweighted expression is defined even for w=0; weighted work
then vanishes. Proof: V*V=I; expand the uniform label state.
The diagonal payload is also retained by the reduced fold, but its
smallness is not implied by a coherent-port probability. QED.

For the old bare path port Pi_b=P tensor I after recording,
\[
V^*\Pi_b V=L^{-1}(\mathbf1_{q_i=q_j})_{ij}.
\]
A phase class of occupancy n_q contributes one eigenvalue n_q/L
and the remaining block eigenvalues vanish. AF Theorem A2 at the
identity bounds sum_q n_q^2/L^2=O_h(1/log B) (all four ordered
source/successor list pairings, exact equality being a fine contact).
Thus
\[
\|V^*\Pi_b V\|=O_h((\log B)^{-1/2}),\qquad
\|P-V^*\Pi_b V\|\ge1-O_h((\log B)^{-1/2}).
\]
This is an operator-norm separation, not a claim about the value of
the literal selected state. Same carrier is not same effect unless
the effect is transported as well.

Let c_q=sum_(i:q_i=q)s_i. The exact inverse (which-phase erasure)
current relation is
\[
\boxed{|F_v|^2= L^{-2}\sum_q c_q^2+
 L^{-2}\sum_{q\ne r}c_q c_r e(v(q-r)).}
\]
The first summand is AF's infinite bright port O_h(1/log B); the
second is the entire missing coherence, signed and real after
pairing reversed terms. It need not be small by that estimate.
For example, v=0 gives F_0=0 exactly, but a positive first summand
whenever the signed phase-class occupancies do not all vanish.
Consequently the cross-class term can be negative.

For any finite collection of phases in a common lifted conductor D,
the record has a D-dimensional Fourier basis
|hat h>=D^(-1/2) sum_(q in (1/D)Z/Z)e(hq)|q>.
Reading that record gives each h probability 1/D; conditioned on h,
the normalized path state is psi_(v-h). The correction diagonal
diag(e(h q_i)) recovers psi_v exactly for every outcome. This is a
finite conductor identity (and works for arbitrary path amplitudes);
there is no flat normalized Fourier ket on the full infinite group.
The complete twist has a unitary inverse independently of this
finite readout protocol. In contrast, if distinct phases occur,
the orthogonal states (|i> +/- |j>)/sqrt(2) have the same reduced
density after tracing the record. No inverse exists on arbitrary
reduced states. This is a mathematical model of reversible shared
encoding versus lost access, not a theorem about physical ER=EPR,
energy, information destruction or temperature.

## 2. Higher order annihilator and the origin passport

Use precisely the inherited zero initial U_0=0 and original force
\[
r_N=\frac4{8N-7}-\frac2{8N-4}-\frac1{8N-3}-\frac1{8N-2},
\quad U_N=16 U_{N-1}+r_N .
\]
The Green tail T_N=sum_(j>=1)16^(-j) r_(N+j) obeys
0<T_N<=r_(N+1)/15<=1/(64N^2), by RW positivity and monotonicity.
Define xi=pi from the literal zero seed; then
U_N=16^(N-1)xi-T_N. The literal folded lift satisfies
Z_N=16^(N-1)xi-S_N, 0<=S_N<1/(40N^2) (RW).
For comparison drivers xi in [0,1), keep these same fixed tails
T_N or S_N; in the raw case this is exactly the homogeneous orbit
family. The folded family is a comparison of real lifts with fixed
literal tail, not a claim that re-sewing an arbitrary seed always
produces the same anchors. The literal fractional driver is {pi};
the integer part vanishes modulo one.

For any finite collection of chronological steps A>0, the
annihilator product_(distinct A)(shift-16^A) applied to a weighted
sum of legs 16^(N+A j-1)xi-S_(N+A j) deletes the xi term exactly.
This holds at every finite order, including AF's higher curvature;
adding a homogeneous orbit changes no such defect. Conversely two
solutions with the same force from a cut onward differ by exactly
one homogeneous mode, by subtracting the recurrence and iterating.

**Lemma O2 (disclosed).** At every clock j>=1 the exact accumulated
force determines a certified interval for the only literal origin:
\[
16^{1-j}U_j\le\pi\le16^{1-j}(U_j+r_{j+1}/15).
\]
The interval contracts to a point, with width <=
16^(1-j)/(64j^2). For a requested fractional radix-16 digit depth
d, extend the literal chronology until the two endpoints multiplied
by 16^d have the same integer floor; reduce that floor modulo 16^d.
This terminates for every fixed d, because pi is irrational and
hence lies off every radix cylinder boundary. This is an exact
finite passport decoder of the original force path, not a sampled
or independently supplied pi. The interval argument also certifies
a mutated origin provided all forces after j are literal, whenever
the endpoints agree. There is no claim that a mutant must decode.

## 3. Exact signed digit-window constraint (the unmarked current)

Set c_n=1_(n in successor list)-1_(n in source list).
Thus c_n in {-1,0,1}, sum c_n=0, and sum |c_n|<=2B. Set
x_n(xi)={16^(n-1)xi}, u_n(xi)=16^(n-1)xi-tail_n modulo one.
For a digit block of length m>=1, let
b_(n,m)=floor(16^m x_n)/16^m. Its start is digit n (1-indexed).
Define the unweighted relative score and its block approximation:
\[
D_B(\xi)=B^{-1}\sum_n c_n P_R(u_n),\qquad
D_{B,m}(\xi)=B^{-1}\sum_n c_n P_R(b_{n,m}).
\]
On the literal origin D_B is exactly W_B/(wB) where w!=0.
Let mu_M^m,mu_N^m be the respective empirical distributions of the
m-digit words on the two lists. RW gives range [1/7,4] and
Lipschitz constant 46 for P_R on the circle.

**Theorem O3 (disclosed, pointwise for every comparison driver).**
\[
\boxed{|D_B-D_{B,m}|\le E_{B,m}:=
\frac{46}{B}\sum_n |c_n|\left(16^{-m}+\frac1{40n^2}\right),
\qquad |D_B|\le\frac{27}{7}\operatorname{TV}(\mu_M^m,\mu_N^m)+E_{B,m}.}
\]
Proof: circle distance between u_n and b_(n,m) is at most
16^-m+1/(40n^2). Apply the Lipschitz bound and triangle inequality.
For the second inequality, the histogram difference has total
mass zero; center P_R at the midpoint of its range and apply the
definition of total variation (half the L1 distance). QED.
In particular E<=92*16^-m+O_h(B^-2).

For fixed integer v the analogous amplitude
F_v=(2B)^-1 sum c_n e(vu_n) differs from its block approximation by
at most 7|v|(16^-m+1/(40 min(n)^2)), using 2pi<7. Consequently
the literal unmarked Fourier question is a signed block-frequency
question in the authentic origin passport, not in the bare
phase-recorded marginal. The result does not need any random
digit assumption and does not equate this restricted family of
signed tests with full pi normality.

## 4. Exponential origin-cylinder exclusion constraint

The following is a COUNT of possible passports, not a law of the
literal BBP arithmetic path. Fix m and condition Lebesgue measure
on any fixed digit prefix of length p<min(addresses). The remaining
radix digits are independent uniform, since any finite specified
extension has measure 16^(-extension length) relative to its prefix.
Let J=max(addresses)+m-1, the last digit used by the block statistic.
There are exactly 16^(J-p) equally sized extension cylinders.

**Theorem O4 (disclosed).** For epsilon>0, if E_(B,m)<=epsilon/2,
the set of drivers with |D_B|>=epsilon is covered by at most
\[
\boxed{2\,16^{J-p}\exp[-\epsilon^2 B/(256m)]}
\]
extension cylinders, uniformly over the chosen prefix. For each
fixed nonzero harmonic v, if the amplitude approximation error
from O3 is <=epsilon/2, the corresponding event |F_v|>=epsilon
has a cover with 4 instead of 2 in this bound.

Proof. Color distinct addresses by residue modulo m. Within one
color the digit blocks are disjoint and independent; no independence
is claimed across colors. For score X_n=c_n P_R(b_(n,m)), all
nonzero terms have range width <=4, and sum E X_n=0 because the
same uniform grid law occurs at every address and sum c_n=0.
For an independent copy X'_n, Jensen and symmetry yield
E exp(t(X_n-E X_n))<=E exp(t(X_n-X'_n))<=exp(8t^2).
The last inequality follows from cosh y<=exp(y^2/2) by comparing
power series and |X_n-X'_n|<=4. Write S=sum_n(X_n-E X_n),
S_a for each color sum. Holder with m factors gives
\[
\mathbb E e^{tS}\le\prod_a(\mathbb E e^{mt S_a})^{1/m}
\le e^{8mt^2\sum_a n_a}\le e^{16mBt^2}.
\]
By Markov, t=eta/(32m) and its negative,
Pr(|S|>=eta B)<=2 exp(-eta^2 B/(64m)).
Since |D_B|>=epsilon implies |D_(B,m)|>=epsilon/2, use eta=epsilon/2.
The latter event is constant on the cylinders and their conditional
measure is their fraction. This proves the count including the
possibly overlapping source/image addresses. For fixed harmonics
apply the same range-width bound separately to real and imaginary
components of c_n e(v b_(n,m)); each has width <=2. The event
|F_(v,m)|>=epsilon/2 implies one centered component sum has
magnitude >=epsilon B/sqrt(2), in particular >=epsilon B/2.
Apply the two-sided estimate and union bound. QED.

For each fixed epsilon>0, choose m large enough and then B large
enough that the relevant approximation radius is <=epsilon/2.
Thus any persistent literal bias must occupy an exponentially
small fraction of continuations of EVERY prefix ending before
the selected window. This is a dimension/entropy deficit in the
set of counterfactual passports, not a lower bound on the
algorithmic complexity of pi or a proof that pi avoids it.

**Corollary O5 (disclosed, conditional on the specified window
schedule).** Along any countable window schedule for the fixed word
with J<=C_h B for large B and sum_windows exp(-delta B)<infinity
for every delta>0 (in particular a bounded number of growing
exponential-size windows per native clock depth), the limsup
exceptional set |D_B|>=epsilon has Hausdorff dimension at most
max(0,1-epsilon^2/(256m C_h log 16)). Identical for |F_v|.
Proof: take p=0 in O4. At exponent d in (0,1] above the stated
threshold, the sum of d-powers of cylinder lengths is bounded by
a constant times sum exp[-epsilon^2 B/(256m)+(1-d)J log 16],
which converges by hypothesis. Its tails tend to zero; use the
definition of Hausdorff measure. QED. A measure-zero, even
dimension-deficient set can contain a particular computable number.

## 5. Crucible and next mountain

1. Exact portability: O1 demonstrates basis covariance on the
   common encoded carrier. Bare/reduced equality is **refuted** by
   operator-norm separation and the two-state dephasing witness.
2. Origin passport: O2-O4 are **disclosed**, with exact hypotheses.
   The rational probe decodes the original zero-seeded four-pole
   force and compares signed raw and folded work to block scores
   and total variation on genuine RW cohorts. Only exact rational
   comparisons certify the inequalities. The receipt's millionths
   are display summaries, not proof precision.
3. Hostile control: reproduce AF's one-force edit at clock 10 on
   word (3,2), segment [547,821). The same local binary/ternary
   marks and all later literal forces persist, and the higher
   annihilators cannot see the homogeneous change. Its normalized
   unweighted work and decoded length-four block score are both
   negative and macroscopically biased on this finite window. This
   is a finite counterexample to identifying local curvature and
   frame equivalence with a small unmarked work score, NOT a claim
   of asymptotic nonnormality of the mutated origin.
4. **Open / conjectured:** show the unique O2 passport escapes the
   O4 exceptional cylinders for every fixed positive epsilon and
   sufficiently large genuine windows. The exact origin is one
   point, and exponential rarity does not place that point outside
   the exceptional set. The higher annihilator annihilates the
   very parameter needed for this step. The next discriminator
   must retain zero-boundary information while exploiting the
   force passport, e.g. a signed radix-block transport inequality
   on the actual cumulative numerator or an origin-sensitive
   estimate for the off-diagonal term in O1. Do not introduce
   independent refreshed tail digits, Haar seeds, or substitute
   the marked port for the unmarked literal current.
5. None of these results establishes pi normality, Collatz,
   RH or physical ER=EPR. The target remains native absolute
   cancellation rather than averaged-embedding cancellation.
