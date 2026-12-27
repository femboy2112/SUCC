# PRINCIPIA EXHAUSTIONIS RESONANTIAE
## Difference-frame extinction, protected prime leakage, genuine null compensation and the sparse critical shadow

2026-12-24. Research child of RESONANTIAE TALISMANIS #1051,
remote 62d8d0bcb50444533a1154139d06daad229dd312,
local 73545c64fda45fb6179933287cee5ccdd6b3f52d,
identical tree 97a4b4adec7e9896c2a3fec7d7494801ac2e1094.
No change to the literal source or archival work.

### Hole contract and verdict

Target: for every fixed h∈Z\{0}, the ACTUAL zero-origin harmonic
μ_B(h)=B^-1 sum_(B<=n<2B) e(h16^n π/16) tends to zero. Then
dyadic-shell summation and Weyl's criterion give base-16 normality of π.
No independence of CRT ports, no selected residue randomization, no use
of decimal/hexadecimal π digits as research inputs. RT-10 reduces this
to exhaustion of coherent scattering plus complementary leakage.
That reduction is equivalent, not a proof.

The assault below closes THREE independent non-equivalent edges:
(1) a second-order difference-frame bound proves coherent scattering
MUST vanish for the natural P/Q frame, even for arbitrary bounded
multipliers; leakage alone contains the unresolved absolute defect;
(2) literal protected prime components do exhaust their own leakage on
sufficiently long chronological windows, but the actual p-integral null
remainder transmits essentially all their resolved digits and cancels
them; (3) exact interval/periodic shadow controls show that neither
relaxed global force closeness nor arbitrarily high positive density of
authentic local rows establishes origin cancellation. Sparse-edit
Hausdorff dimension gives a quantitative distinction at zero density.

Weakest next target: bound the actual matched complement/prime harmonic
against the explicit rotating primary port (ER-5), not each marginal,
or exploit a genuinely new carry-specific restriction. A sufficient
but testable route is a short-window approximation of the full
complement by histories with small variation at the prime's
mesoscopic cancellation scale. The literal null kills that argument
if it is applied to arbitrary p-integral histories.

Triangulation: constructor (primary arithmetic), adversary (allowed
perturbation boundary), translator (frame operator), and root
independently reconstruct the same source; same-model passes are not
independent empirical evidence. Analytical proofs and exact arithmetic
with literal lane scans are distinct instruments. No normality proof,
physical quantum inference, RH or Collatz theorem. Present obstruction
is a pathway gap, not a proof of impossibility.

Antecedents: [RT](../principia_resonantiae_talismanis/MANUSCRIPT.md),
[FO](../principia_fibrae_originis/MANUSCRIPT.md),
[MO](../principia_memoriae_originis/MANUSCRIPT.md),
[LC-01–04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md),
[LC-05–08](../../2026-12-07/principia_talisman_conductor/SIGNED_INNOVATIONS.md),
[LC-09–10](../../2026-12-07/principia_talisman_conductor/SELECTION.md).
The imported subgroup bound below is classical; its application to the
literal split P/Q protected ports is the paper derivation here. No
academic priority claim.

## ER-01. An optical theorem for difference characters: scattering extinction

Use RT-05's literal P/Q reports at natural ages, fixed 0<α<1:
tP=floor((2+α)log_b B), tQ=floor((1+α)log_b B),
M=floor((log_b B)^(2/3)), b=16; take M successive ages on each
rail, R=2M. For sufficiently large B, M>=1. Let
v_i(n)=e(h b^{t_i} T^{W_i}_{n−t_i}), h≠0 fixed, I_B=[B,2B).
The normalized Hilbert inner product is E_n conj(f)g.
Define the oriented difference frame

    d_0=1, d_(i,j)=conj(v_i)v_j, i≠j.

There are D=1+R(R−1) columns. They have unit norm.
Claim: their Gram Ξ satisfies ||Ξ−I||→0 with power saving,
despite R growing. This is stronger than the original Gram
estimate on V, which controls only first-order pair overlaps.

Proof. Difference of two DISTINCT difference phase vectors,
including the constant, is a nonzero vector of integer coefficients
c_(W,t) in {−2,−1,0,1,2}, with at most four nonzero terms.
Indeed e_j−e_i determines the ordered pair of distinct indices,
and is never zero. Let x=n/B. By RT-2 the phase is

    A/x² + D'/x + O_h(B^(α−1+o(1)) log B),
    A = h/(64 B²) sum_t c_(P,t)b^t,
    D'= h/(16 B) sum_t c_(Q,t)b^t.

If a rail coefficient vector is nonzero, its largest surviving
power dominates: sum of the absolute contributions of all
lower exponents is at most 2b^t/(b−1), whereas the largest
contributes at least b^t. Hence there is no signed-radix
degeneracy, and C=max(|A|,|D'|) satisfies
c_h B^α<=C<=B^(α+o(1)). The sign of the coefficient is retained.

Derivative in x is (−2A−D'x)/x³. If |D'|<|A|/2, its
absolute magnitude is ≫C. Otherwise |D'|≍C, and away
from an interval of width O(C^-1/2) about −2A/D', the
magnitude is ≫C^1/2. The first derivative is monotone
on at most two pieces, since the second derivative has
linear numerator 6A+2D'x. Integration by parts on the
remaining pieces (variation of reciprocal derivative is
bounded by twice its supremum) gives O(C^-1/2).
Riemann error O(C/B) and the phase replacement error
above show uniformly for distinct columns

    |Ξ_ab| = O_h(B^-α/2 + B^(α−1+o(1))).              (ER-1)

Gershgorin or the absolute row-sum bound gives
ε_B=||Ξ−I||<= (D−1) max offdiag=o(1). All log-sized
column counts are absorbed in the power saving.
Contrary to an independent-sampling argument this
is a deterministic analytic calculation on the same endpoints.

For ANY multiplier w:I_B→C, |w|<=1 (it can depend on
all data), RT's C=V* D_w V has C_ij=E w d_ij; C_ii=μ=Ew.
Conjugating the difference columns just permutes them,
so Bessel via the Gram upper bound proves

    |μ|² + sum_(i≠j) |C_ij|² <= (1+ε_B) E|w|².       (ER-2)

For the actual unitary carrier w=e(hG_n),

    0<= S_B=R^-1 sum_(i≠j)|C_ij|²
             <= (1−|μ|²+ε_B)/R = O(1/R).              (ER-3)

Consequently the previous exact trace identity sharpens to

    L_B = 1−|μ|² + O(1/R + ||Γ−I||),                 (ER-4)

where L_B=R^-1||(I−Π)D_w V||_HS² and Π=V Γ^-1 V*.
The same holds for the actual finite null-derived cofactor
by RT-04; the cofactor error in w is O_h(B^-2+1/H_B).
It also holds for the forbidden common seed (w=1).

This is a proof step: it rules out O(1) exhaustion by
scattering in this specific frame, even for a normal endpoint.
It is NOT an upper bound on μ. The *unaveraged* offdiagonal
sum can remain O(1); do not claim every entry tends to zero
uniformly for arbitrary w. A multiplier conj(d_ij) makes
one selected entry 1, a finite-rank control for the normalization.

Operator form. Let F be the analysis/synthesis operator of
difference columns under the normalized inner product.
K=(1/R) sum_(i,j) |d_ij><d_ij|, with d_ii=1, is a
positive operator with K=J+(1/R) sum_(i≠j)|d_ij><d_ij|,
J the constant projector. Hence ||K−J||<=(1+ε_B)/R.
Its quadratic response is R^-1||V*D_w V||_HS², agreeing
with the projected energy to O(||Γ−I||) for |w|<=1.
The natural frame's Schur-square spectral filter therefore
sees only constant mass in the asymptotic normalized norm.
It does not itself discriminate the actual origin from a
locked origin. This provides a finite-frame no-go theorem
rather than a heuristic about Hilbert space.

## ER-02. Actual prime-primary ports mix at a mesoscopic scale

Let B a large integer, J_B=[B,floor(3B/2)) and consider
all primes 6B<p<8B. These are NOT H-births; they are
protected high-primary marks in the actual P/Q history.
Write p=8j−s, with s∈{7,5,3,1}; j<=B for large B.
The single literal odd address p lies in P if p≡1 mod4
and Q if p≡3 mod4. The four coefficients by p mod 8
are 4,2,−1,−1/2 for residues 1,3,5,7 respectively.
The last is a half-coefficient, not −1.
Every literal address up to n<3B/2 is <12B<2p.
Hence no other multiple of p has entered either rail
through the whole interval (even factors of denominators
are handled by the half-coefficient). In particular p²
does not enter. Define u_p(n)=[c_p b^(n−j)]_p/p,
where c_p is the coefficient reduced in F_p (2 invertible).
Exactly one state U_n^W has p-primary coordinate u_p(n),
the other is p-integral. This is a frozen actual signed
prime packet; no probabilistic steps.

For fixed 0<η<1/4, all but O(B^(1−2η)/log B) of these
primes have T=ord_p(16)>B^(1/2−η). Indeed every exceptional
prime divides product_(k<=floor(B^(1/2−η)))(16^k−1);
log of that product is O(B^(1−2η)), each distinct prime
costing log(6B). PNT (as used in LC) gives asymptotic
density one in this prime interval.

Imported theorem (Bourgain–Konyagin, 2003, §2;
Bourgain–Glibichuk–Konyagin 2006 extension):
for any fixed δ>0 there is γ(δ)>0 such that for
H a multiplicative subgroup of F_p^*, |H|>=p^δ,
sup_(a≠0)|sum_(x∈H)e(ax/p)|=O_δ(|H| p^-γ).
Primary source:
https://doi.org/10.1016/S1631-073X(03)00281-4
(Comptes Rendus Math. 337, 75–80, §2);
https://doi.org/10.1112/S0024610706022721 (JLMS 73,
380–398). Only the subgroup estimate is imported,
not any distribution statement about π.

For any consecutive subinterval K⊂J_B with length
L>=B^(1/2+η), every good p as above, and any k not 0 mod p,
uniformly in starting point and orientation,

    |E_(n∈K) e(k u_p(n))| <= O_η(B^-κ)               (ER-5)

for some κ>0. Proof: use fixed subgroup exponent
δ<1/2−η, so full periods have mean O(B^-γ).
If T<=B^(1/2+η/2), discard incomplete remainder
at cost <=T/L=O(B^-η/2).
Otherwise completion gives O(√p log(2T)) for
any partial period. Here is the proof: for each character
of the cyclic subgroup H=<b>, extend it to F_p^*;
average all its extensions to express the twisted H
sum as average of full multiplicative Gauss sums.
Their modulus <=√p (for nontrivial χ use squaring
and additive orthogonality, for trivial χ the sum
is −1). The Fourier coefficients of a consecutive
cyclic interval have normalized ℓ¹ norm O(log(2T))
by the geometric progression bound
min(L/T, 1/(2 min(j,T−j))). This proves the partial
period bound independently of shift or a.
Divide by L, giving O(B^-η log B), plus full periods.
Both cases establish ER-5. No claim for arbitrarily
short intervals or harmonics divisible by p.

Stronger native orientation test: choose α,η with
0<α<1/2−η. Restrict the RT natural reference columns
to J_B; their Gram/difference proofs apply unchanged
on the fixed rescaled interval [1,3/2]. Their phases
have ∂_n=O(B^(α−1+o(1))) uniformly. Partition J_B
into consecutive intervals of size between L and 2L
with L=ceil(B^(1/2+η)); the remaining fraction can
be bounded by O(L/B). Each d_ij varies uniformly by
O(B^(α−1/2+η+o(1))) on one such interval, using
the mean value theorem and |e(x)−e(y)|<=2π|x−y|.
Freeze d_ij at the block's first endpoint. ER-5 then
gives every entry E e(k u_p)d_ij = O(B^-κ') for
some κ'>0, uniformly across good p and k not 0 mod p.
For w=e(k u_p), use trace projection energy <=
(1−||Γ−I||)^−1 R^-1 sum_ij |C_ij|² = O(R B^-2κ').

    L_B(e(k u_p)) -> 1                               (ER-6)

uniformly across good protected primes on J_B.
Thus actual distinguishable prime excitations really
escape to the frame complement. This does NOT assert
the product of such multipliers escapes, nor that
the full carrier's p-integral complement varies slowly.
The next section supplies a literal counterexample to that composition.

## ER-03. The signed null contains a perfect compensating carrier

Use signed σ_p=+1 when p is in P and −1 when in Q;
define u=σ_p u_p (canonical representative modulo one).
Let Δ_n=U^P_n−U^Q_n=T^Q_n−T^P_n.
The actual p-integral remainder r_p(n)=Δ_n−u(n)
has denominator prime to p (with signed integer winding
retained). By RT-2, |Δ_n|=O(B^-1).

For fixed k≠0,

    e(k r_p(n))=e(−k u(n))[1+O_k(B^-1)],
    e(k u(n))e(k r_p(n))=e(k Δ_n)=1+O_k(B^-1).        (ER-7)

Thus ER-5 and ER-6 apply individually to the true
signed u and to the true p-integral remainder. For
the remainder use the pointwise O(B^-1) error in
the operator multiplication. Each separately leaks
all its normalized energy; their PRODUCT leaks
O(B^-2) because (I−Π)V=0 and w differs uniformly
from 1 by O(B^-1). This does not even require changing
a single source tap. Mixing and p-integrality do not
imply independence or compositional leakage.

Entropy consequence on J_B (or any ER-5 subinterval):
fix ε>0 small enough relative to κ, q=b^j<=B^ε with
q→∞. To avoid any extra discrepancy import, use the
elementary interval trigonometric approximation
described next. A periodic interval indicator has
Lipschitz upper/lower sandwich with boundary width
δ, integral error <=4δ and Lipschitz constant <=1/δ.
Convolve each sandwich with the Fejér kernel of
degree H. Its first circular absolute moment is
O(log H/H), by the bound min(H,1/(H x²)) on the
kernel. The resulting sup norm error is
O(log H/(H δ)); the Fourier coefficients have
modulus <=1. ER-5 for 1<=|k|<=H<p yields interval
discrepancy O(δ+log H/(Hδ)+H B^-κ).
Set H=floor(B^min(κ/2,1/2)), δ=H^-1/3.
Thus discrepancy D=O(B^-κ0) for some κ0>0.
No fitted digit histogram is used.

For X=floor(q{u}) and Y=floor(q{−r_p}) in the uniform
empirical sample of n, TV distance of X from uniform
<=qD/2=o(1). The mismatch probability of X,Y is
<=O(q/B+qD), by the union of q boundary neighborhoods
and the uniform signed-null error. Choose ε<min(κ0,1)/3,
so both errors multiplied by log q tend to zero.
Couple X to a uniform q-valued variable with mismatch
=TV (match common probability in each cell). For
any two q-valued variables with mismatch E,
H(X|Y)<=H_2(E)+E log(q−1), by conditioning on the
mismatch indicator. This elementary bound in both
directions shows H(X)=log q−o(1) and
H(X|Y)=o(1). Therefore

    I(X;Y)=log q−o(1).                               (ER-8)

The p-integral remainder carries essentially ALL
of the resolved primary symbols in an opposite orientation.
These are empirical finite-window Shannon entropies;
not physical entropy, and not a probabilistic assumption
about the actual prime path. This is a direct source-native
falsifier of marginal mixing plus independent leakage.
It also explains why retaining integer, residue and
signed chronological marks is loadbearing.

## ER-04. The actual absolute carrier's matching complement

At an endpoint in J_B write U^W_n=u_p(n)+z_p(n)
on the rail W owning p, with z_p(n) p-integral.
Let f_p=e(h u_p), v_p=e(h z_p).
The actual common phase e(hG_n) differs from f_p v_p
by O_h(B^-1), by the true tail (O(B^-2) if W=P).
Thus for EVERY protected p the same absolute harmonic
on J_B equals

    μ_J(h)=E f_p v_p + O_h(B^-1).                    (ER-9)

ER-5 makes the finite bank {e(k u_p): |k|<=K}
near-orthonormal for any fixed K, uniformly in good p,
since its Gram entries are harmonics k−l.
Bessel pays total complementary coefficient energy
<=1+o(1). If |μ_J|>=ε along shells, each good p's
actual v_p must retain a matched −h coefficient of
size at least ε−o(1). The remainder in ER-7 proves
that this is an attainable compensation mechanism
for a p-integral history, not an absurdity.

A genuinely usable sufficient cut: partition J_B
into the mesoscopic intervals of ER-5. For some
good p=p(B), if the actual v_p can be approximated in
L² average by a bounded block-constant vector with
error o(1), then ER-5 and Cauchy–Schwarz give μ_J=o(1).
More generally the sufficient bound is
|E f_p(v_p−E(v_p|blocks))|=o(1).
This criterion is not necessary (generic fast vectors
can cancel), and the block-constant approximation
is NOT proved for actual carrier complement. ER-7
explicitly shows it fails for at least one genuine
p-integral null remainder. This is a concrete
probe-gap/pathway-gap rather than a new normality claim.

To cover a full shell via these protected-prime windows,
apply the same construction with starting B' at the
second half of the shell (e.g. B'=floor(3B/2)); the
remaining interval has length comparable to B' and
falls in its permitted window. A uniform result of
the sufficient type on such comparable intervals
would control μ_B; ER-5 itself already holds there.
One projection or one local interval does not pay
all absolute harmonics.

## ER-05. Critical interval universality with small and sparse edits

Use g'_n of LC-01 (actual reduced common denominator gcd),
b=16, literal positive P forcing rP, Q forcing rQ.
Thus (2n−1)/3<=g'_n<=3(2n−1), and rP(n)=O(n^-2).
Fix integer d>=1 and a sufficiently large authentic
prefix M=M(d) or larger. Define a whole real target interval

    I_M=b^(-M)[U^P_M+1/g'_M, U^P_M+2/g'_M).

For ANY A* in I_M preserve BOTH authentic histories
through M. Allow changes only at n_i=M+di (i>=1).
Define D_M=b^M A*−U^P_M. At scheduled n=n_i let
m=n−d, R_i=sum_(j=m+1)^n b^(n−j)rP(j), and define

    E_n = (floor(g'_n (b^d D_m−R_i))−1)/g'_n,
    D_n = b^d D_m−R_i−E_n.                            (ER-10)

At unscheduled j put E_j=0 and D_j=bD_(j−1)−rP(j).
Use the same E_j added to both literal forces.
At each scheduled clock the floor identity places
D_n∈[1/g'_n,2/g'_n). It is nonnegative.
Moreover b^d g'_n D_m >= b^d g'_n/g'_m > b^d/9 >=16/9,
and g'_n R_i=O_d(1/n)<1/2 uniformly for M large
(d fixed), so E_n>=0. This proves positivity also for
the first changed clock, not merely late times.
For n at scheduled clocks E_n<=2b^d/g'_(n−d);
hence E_n=O_d(1/n) uniformly as M→∞.
All nonscheduled changes vanish, and intermediate
residuals are O_d(1/n) by the fixed d-step recurrence.
Induction shows exact raw U'^P_n=b^n A*−D_n.
Since D_n→0 its completion is A*. Same for Q:
shared changes preserve Δ_n at EVERY clock, Δ_n→0.

Because the common change denominator divides g'_n,
each changed reduced force denominator divides the
respective ORIGINAL reduced denominator. No claim
of unchanged pole coefficients on an edited row.
Both forces stay positive. The state offset
U'^W_n−U^W_n has denominator dividing H_n of LC-04
(induction), so every primary component at p∤H_n
remains EXACTLY unchanged on BOTH rails, including
all protected p>2n−1. Thus the entire ER-02 protected
prime data and the actual signed null survive.

For any q>1, sum_(j>M)|E_j|^q<=C_(d,q) M^(1−q);
the ℓ^q tail norm tends to zero. More generally its
weighted ℓ^q sum with n^β weight tends to zero if
β<q−1. Uniform tail sup tends to zero. All endpoints
A* in a genuine interval of length b^-M/g'_M can
be selected by such changes. In particular choose a
b-adic rational within that interval (grid spacing
strictly smaller than the interval length).
Then b^n A*∈Z for all sufficiently large n, so
absolute harmonic is completely locked to 1.
By choosing d arbitrarily large, every desired
positive tolerated density of edit clocks admits
these controls; the constants grow with d and no
zero-density construction follows.

All of these shadows violate the original small-P
selection on nonzero edit clocks: LC-03 says any
common nonzero correction has |E_n|>=1/g'_n and
rP(n)<1/g_n. They are NOT alternate literal BBP sources.
They refute any proof of normality relying solely
on exact null, protected high-primary packets,
reduced supports, positivity, arbitrarily long authentic
prefix, globally tiny ℓ^q changes, or arbitrarily
small FIXED positive edit density without a quantitative
constraint on the envelope. The exact pointwise force
grammar is a real missing discriminator.
This strengthens RT-06's one rational critical shadow
to interval surjectivity with norm-smallness and sparse
scheduled edits. It does not imply any authentic π
digit statistic.

## ER-06. A geometric cost at genuine zero edit density

Fix M,K integer with K>=1 and allow arbitrary
common edits E_n=a_n/g'_n, a_n∈{0,...,K}, n>M.
This includes every nonnegative common edit with
E_n<=C/n for uniformly fixed C after enlarging K
since g'_n<=6n. Convergence is absolute.
After N fixed edits the possible remaining completion
interval has diameter <=sum_(n>N)b^-n K/g'_n
=O_K(b^-N/N) (the literal tail is fixed).
The number of prefixes through N with at most δN
nonzero edits is bounded by sum_(j<=δN) binom(N,j) K^j.
For 0<δ<=K/(K+1), entropy estimate (binomial theorem
with optimizing parameter or Stirling) gives logarithm
<=N[H_2(δ)+δ log K]+o(N).
For all endpoints admitting liminf edit density <=δ,
cover by intervals of this size for infinitely many N
with density <=δ+ε. For every s greater than
[H_2(δ+ε)+(δ+ε)log K]/log b the sum of s-powers of
diameters over N converges; tail covers prove vanishing
s-dimensional Hausdorff measure. Let ε↓0.
Hence

    dim_H <= min(1,[H_2(δ)+δ log K]/log b).            (ER-11)

For larger δ use dim<=1. At δ=0 dimension is zero,
even though the bounded-height critical edit class
fills a whole interval by ER-05 for sufficiently
large finite K depending on d. This is a cover bound,
not a conclusion about which particular endpoints
lie in the zero-dimensional exceptional class. A rational
endpoint might lie there. Nor does it exclude a nonnormal
endpoint at zero edit density. We have precisely
distinguished the sparse and small-norm obstructions.

## ER-07. Protected chronologies are highly redundant, not independent

Use all good primes in (6B,8B) across BOTH rails. The PNT
and the exceptional-prime product estimate yield
log M_B=sum_good log p=(2+o(1))B. If two endpoints
n,m in J_B share the entire exact protected vector, then
for every good p, p | 16^|n−m|−1 (the signed unit cancels).
If n≠m, their product M_B divides that nonzero number,
whose logarithm is at most (B/2)log 16 < 2B.
Contradiction for all large B. Hence the entire vector
identifies the chronological index exactly, and remains
injective if any o(B/log B) coordinates are removed.

Even O(log B) genuine, marginally mixing prime ports
suffice. Give each unresolved pair of n,m equal
counting weight. For a fixed difference d, the total
log p weight of agreeing coordinates is <=d log16;
the ratio of max/min log p in the band tends to 1.
Thus for every pair the fraction of agreeing good
coordinates is <=(log16)/4+o(1)<0.70 for large B.
Averaging over available coordinates ensures a choice
reducing unresolved pair count by a factor <=0.70.
Repeat at most ceil(2 log B/(-log 0.70))+1 times
until none remain; a previously chosen coordinate
cannot decrease unresolved count, so choose a new one
if there are remaining pairs. This is a constructive
finite greedy witness, not sampling actual primes as
independent random variables.

The empirical entropy of the full exact joint vector
is exactly log |J_B|, whereas each q-bin marginal for
good p has H>=log q−o(1) by ER-03's discrepancy
bound, uniformly at q≈B^ε. Quantization cannot increase
joint entropy. Consequently total correlation
sum_p H(bin_p)−H(all bins) is Ω(B) at this q scale,
since the number of good primes is ≍B/log B.
These are SAME chronological data, not an ensemble.
They reveal an informational saturation mechanism:
one cannot hold all the other exact prime marks fixed
and vary a single primary residue merely by reindexing
within this window. LC's random CRT perturbation is
not a native chronological move. This does not prove
the absolute harmonic is zero.

## ER-08. Density-one exact local forcing is not enough above the critical envelope

Strengthen ER-05 to growing gaps. Let w(n)>0 be any
nondecreasing divergent function; no lower growth rate
is imposed. Put W(n)=min(w(n),exp(sqrt(log n)),sqrt n).
For M sufficiently large choose each gap
d_i=max(1,floor(log_b W(n_(i−1)))).
Use exactly ER-10. Then d_i→∞, d_i=O(log n),
b^d<=sqrt(n) and b^d<=w(n) for all sufficiently
large start clocks n. The scheduled set has asymptotic
density zero: after any initial finite portion its
spacing is at least an arbitrarily large fixed number.
All literal P/Q force rows outside that set are unchanged.

For consecutive scheduled clocks t,n=t+d, monotonic
positive rP and LC-02 give
R<=b^d rP(t+1)/(b−1)<=b^d/(8t+1)^2.
Thus for every t>=1 (including arbitrary finite prefixes),

    g'_n (b^d D_t−R)
      >= b^d(g'_n/g'_t)(1−g'_t/(8t+1)^2)
      > (16^d/9)(1−6/81)>1.

This proves E_n>=0 uniformly regardless of gap size;
it also strengthens fixed-gap positivity above.
After each scheduled clock D_n in the same exact
positive interval; between schedules |D_j|=O(b^d/t)
uniformly, which tends to zero for the growing gaps.
The corrections are O(W(n)/n)=O(w(n)/n) on the chosen
clocks since n/t→1, and in fact n^-1+o(1).
For every fixed q>1 the ℓ^q tail norm tends to zero
uniformly as M→∞ (bound n^-q+o(1) by n^-(q+1)/2).
The shared completions still fill the entire I_M,
including b-adic rational locks. All the exact history,
local denominator support, positivity and protected
primary conclusions of ER-05 survive.
Notably the force perturbation is ℓ^q-small for q>1,
NOT asserted ℓ¹-small. Indeed for growing gaps at
large t, the lower estimate gives E_n ≳ b^d/t;
since b^d>=d and Σ d/t≥Σ log((t+d)/t)=∞,
the ℓ¹ sum diverges.

Therefore density-one literal forcing authenticity is
insufficient if a slowly divergent multiplier above the
critical 1/n envelope is allowed on exceptional clocks.
The analytic P-tail law is NOT authentic on those shadows,
even at unchanged rows whose future includes edits.
This is a hostile control for any argument upgrading local
density-one authenticity to global time-orbit normality.
ER-06 distinguishes fixed bounded-height critical edits;
zero density at fixed critical constant remains unresolved,
not ruled out by the dimension result.

## ER-09. A conditional multi-prime leakage gate via relative periods

A positive extension past single prime leakage is possible
without a randomized packet. Take a finite packet S of
protected good primes, each with fixed nonzero coefficient
h_p mod p (sign included). Choose a distinguished q∈S.
Let T_p=ord_p b and D=lcm_(p∈S\{q}) T_p, D=1 for
empty complement. Suppose for some fixed ε>0

    D<=B^(1−ε),  T_q/gcd(T_q,D)>=B^ε.                 (ER-12)

Let F(n)=∏_(p∈S)e(h_p u_p(n)), actual primary phases.
For 1<=k<=floor(B^(ε/2)), shifting kD clocks exactly
annihilates all other prime phases in the ratio
F(n+kD)conj(F(n)); at q the remaining multiplier is
h_q(b^(kD)−1), nonzero mod q for large B.
On overlap intervals of length ≍B, ER-5 pays this
correlation uniformly by O(B^-κ). Extend F by zero.
Apply shift-averaged Cauchy–Schwarz to H such shifts:
the mean-square bound is
O(H^-1+HD/B+max_(1<=k<H)|correlation_k|).
Derivation: compare the sum of H shifts with H times the
original sum (zero-padding, or discard edge mass <=HD);
expand the squared norm of the shift average; group
cross terms by (k−l)D and use the triangle inequality.
This yields a power saving. For a smooth natural difference
weight d_ij, shifted correlations multiply by
d_ij(n+kD)conj(d_ij(n)), whose derivative has the
same O(B^(α−1+o(1))) bound. The block-freezing proof
of ER-6 pays the correlation uniformly, provided
α<1/2−η. Therefore F also has full complementary
leakage on J_B under the period gate, not merely
vanishing individual prime means. The number of primes
can grow as long as the hypotheses and actual packet
labels persist (the estimate depends on D and T_q,
not on independence).

The period gate has an unconditional prevalence theorem for
ANY ONE selected integer period D=D(B)<=B^(1−ε).
For fixed 0<θ<ε/2, every protected prime with relative
order T_p/gcd(T_p,D)<=B^θ divides the nonzero integer
product_(k<=floor(B^θ))(16^(Dk)−1).
Its log is O(D B^(2θ)), so there are at most
O(B^(1−ε+2θ)/log B)=o(B/log B) such primes.
Together with ER-02, almost every protected prime is good
AND has relative order >B^θ, uniformly in the choice of
D. This does not assert one fixed p works simultaneously
for every D (D could equal T_p).

For an arbitrary D-periodic complex vector W with |W|=1,
the same shift ratio cancels W exactly. If |W|<=1,
write W at each residue class as the average of two
unit phases: for W=re^{iφ}, take e^{i(φ±arccos r)}
(choose φ=0 if r=0). Both are D-periodic. Thus the
same power bound holds uniformly over all such W,
including multiplied by a natural smooth difference
weight. In this use take H=B^(θ/2), so HD=o(B).
Consequently the empirical conditional expectation
of e(h u_p) on n mod D has L¹ norm o(1), by duality
with bounded D-periodic weights, and L² norm o(1)
since its magnitude <=1. In contrast the authentic
signed-null compensation e(h r_p) is within O(B^-1)
of the opposite primary phase, so its L² distance to
the entire D-periodic subspace is 1−o(1).
This is a direct arithmetic limit on selected periodic
observer toolkits, not just generic weight orthogonality.

If the actual p-integral *carrier* complement could
be approximated in L¹ by a bounded D-periodic weight
times one of the slow natural phase references, with
D sublinear by a fixed power, this theorem would force
the actual absolute matched product small. The error
must vanish and the period/weight must be justified from
actual carry rather than selected to reproduce the
unknown harmonic. This gives a second concrete
criterion; ER-03's actual null compensation fails it.
The period may depend on the shell but not on the
individual evaluation endpoint. No claim of that
approximation is made.

This is a genuine conditional multi-port bound. It does
NOT prove that a packet containing all relevant primary
coordinates satisfies ER-12. Failure of the relative-order
gate is an explicit arithmetic obstruction. Even if a
selected packet passes, the uncompensated remainder
still has to be controlled; ER-7 rules out a blanket
composition theorem. Next probe: measure relative
order lcms on protected packets, then attempt a bound
for the remaining signed complement rather than
declaring long order itself a source of independence.

## ER-10. The microscopic Talisman anchor hides the entire protected port

This sharpens the null-control mechanism inside the actual
conductor coordinate, without a changed source. Let
H_n be LC-04, for W=P,Q define
a_n^W=frac(H_n U_n^W)/H_n, v_n^W=frac(U_n^W)−a_n^W.
For P these are exactly the authentic LC-04 anchor and
cofactor (the integer winding does not change fractions).
For Q use the exact transported signed null and floor,
not an independently chosen seed. Both v denominators
divide H_n and 0<=a_n^W<1/H_n.

For the owner of a protected p>6B (n∈J_B), p∤H_n.
The entire p-primary component u_p(n) of U_n^W is
therefore a component of a_n^W. Its raw remainder
j_p(n)=a_n^W−u_p(n) is p-integral. Exact factorization:

    e(h a_n^W)=e(h u_p)e(h j_p),
    |e(h a_n^W)−1|<=2π|h|/H_B.                     (ER-13)

H_B grows faster than any fixed power, by RT-04.
Thus both factors separately exhaust their own leakage
by ER-06 for fixed h≠0 (one differs from inverse of
the other by superpolynomial error) yet their product
has leakage O_h(H_B^-2). The high-primary port lives
entirely in a MICROSCOPIC discarded-from-phase but
retained-in-history anchor. This is not just the signed
null cancellation from ER-03, and is a stronger exact
obstruction to using protected high-primary marginal
mixing to prove full origin leakage. That mixing can be
complete before the actual cofactor harmonic changes
at all. The prime data remain essential for reconstructing
the anchor/carry; none is discarded from the receipts.

For a true new common H-birth n=(p+1)/2, p>3,
H_n=p H_(n−1). Let A_old=H_(n−1)a_(n−1)^P∈[0,1).
Using LC-04, H_n b v_(n−1)^P is an integer multiple
of p, so the selected new integer k_n obeys

    k_n mod p = floor(p {b A_old+H_(n−1) γ_n}).

Proof: k_n is floor(H_n frac U_n^P); the old winding
and old cofactor contribute integers divisible by p
to this floor modulo p. Use floor(p x) mod p=
floor(p frac x). This is an exact coupled birth-digit
formula directly from the original forces. It distinguishes
the new p-coordinate of k_n from the explicit raw
p-primary residue of U_n^P: the fractional anchor term
now enters at full p-digit resolution. The right side
is selected from the actual rational history; neither
uniformity of that fractional coordinate nor independence
of its successive evaluations follows.

The next absolute calculation therefore must target
the true common-history cofactor births and subsequent
signed products (LC-10), or the actual matched whole
complement of ER-9; isolated high-primary coordinates,
even with their individual leakage fully proved, cannot
be added to infer global leakage.

## ER-11. A frozen chronological conductor reproduces the entire shell

This further tests a proposed mechanism attributing phase
mixing to the enlargement of the common lattice alone.
Freeze M=H_B at start B. For each W=P,Q, independently
round the *actual* initial fraction and subsequent actual
forces on that single lattice (not an independently chosen
seed):

    K^W_B=floor(M frac U_B^W),
    K^W_(n+1)=[b K^W_n+floor(M r_W(n+1))]_M.

The two histories are coupled by their original forces;
retain the exact raw U, null, marks and residuals alongside
this approximating chart. Use the unwrapped recurrence
with initial error in [0,1/M); at each step the genuine
force minus rounded force is in [0,1/M). Then circle
error satisfies

    ||U_n^W−K^W_n/M||_T <= (b^{n−B}+ (b^{n−B}−1)/(b−1))/M.

By LC-04, log H_B~2B (PNT). For any fixed
0<c<2/log b, uniformly n∈[B,(1+c)B],
the error is exponentially small, even after multiplying by
any fixed polynomial-sized harmonic. In particular c=1/2
covers J_B. The true common conductor's new births
through the interval are NOT needed to approximate any
fixed harmonic; their raw history remains essential for
exact reconstruction and future transport. The frozen
approximation is NOT a valid small-force rational shadow
with instantaneous LC-03 denominators; it is only a
certified chart for finite-window phase observables.

Thus enlargement of the common lattice alone cannot
supply a phase-randomization proof without addressing
the already selected initial digit field and rounded
forcing correlations. An argument exploiting signed new
births must use correlations that actually alter the
observable, not count births as repeated random seeds.
This result strengthens microscopic-anchor invisibility
with an explicit chronological recurrence, not a separate
digit input.

## ER-12. Inherited multiplicative Cartier symmetry, now with complete prime-power lift

This is a separate, purely algebraic constructive route to
the actual selected common carry. The odd/composite weighted lane
decimation and simple-prime compression were ALREADY established
in [SL-02/03/06](../../2026-12-06/interferentia_sparse_lane_gamma/THEOREMS.md).
ER-14/15 reindex that theorem with Cartier extraction; not new
source symmetry. ER-16/17 make the highest- and full-depth
congruences explicit, including all lower-depth terms and p-unit
twists. The proposed application to the common birth-digit is open. Index the literal lanes
by positive ADDRESS m, not chronological row n. For
m=8j−s put c_W(m) equal to the literal coefficient
(in Q's residue 7, use −1/2); absent lanes are zero.
Define

    a_W(m)=c_W(m)16^(−ceil(m/8)),
    F_W(z)=sum_(m>=1) a_W(m) z^m/m.

Thus exactly F_W(1)=A=π/16 and
F_W truncated through degree 8N at z=1 is A_N^W=b^-N U_N^W.
No π digit or new seed input. For odd q define
χ_4(q)=(-1)^((q−1)/2), χ_2(q)=(-1)^((q²−1)/8),
σ_q interchange P,Q iff χ_4(q)=−1, and set
τ_q=χ_2(q) 2^(-(q−1)/2). Then

    a_W(q m)=χ_4(q) τ_q^m a_(σ_q W)(m).              (ER-14)

Proof by the eight residue classes: for lane m=r mod8
and r!=0, c_W(m)16^-ceil(m/8)=
c_W(r)2^(-(m+8−r)/2).
For q≡1 mod8 the lane and sign are unchanged.
For q≡5 mod8 the odd addresses 1↔5 and 3↔7
exchange, with χ_2(q)^m=−1 and shifted coefficient
ratio absorbed by powers of 2; the even lanes are unchanged.
For q≡3,7 mod8, multiplying m by q switches 2↔6
and preserves 4; the even tap coefficients in the two
rails have opposite signs after their powers of two.
For odd lanes q≡3, m=3 maps to 1 and m=7 maps to 5,
with the χ_2(q)^m sign; q≡7 instead m=3 maps to 5,
m=7 maps to 1 with positive χ_2. Q follows the same
residue check with P/Q exchanged. The residue 0 is
absent on both. Equivalently the normalized residue
tables c_W(r)2^(-(8−r)/2) after multiplying by
2^(-r/2) yield precisely the signed rail-permutation
law. The powers of sqrt(2) are only a proof notation;
a_W, τ_q and all resulting samples are rational.
Exact per-residue checks are included.

Define the Cartier extraction C_q(sum_m f_m z^m)=
sum_m f_(qm) z^m, a formal power-series map.
Then the EXACT intertwiner is

    q C_q F_W(z) = χ_4(q) F_(σ_q W)(τ_q z).           (ER-15)

There is multiplicative coherence:
C_r C_q=C_(qr), χ_4(qr)=χ_4(q)χ_4(r),
σ_(qr)=σ_r σ_q, τ_(qr)=τ_q^r τ_r=τ_r^q τ_q
for all odd q,r. Check by substitution in the explicit
power and sign formulas (r,q odd). Different composite
factor orders give the same extracted tape, with the
complete orientation and scale preserved, not arbitrary
irrational labels. Extraction alone forgets information.
The complementary q residue channels
C_(q,a)F=sum_(k>=0) f_(qk+a)z^k, 0<=a<q,
reconstruct F=Σ_a z^a C_(q,a)F(z^q) exactly; the
same quotient/remainder decomposition gives their
compositional indexing by Euclidean division. This is a
lossless graded source representation, not invertibility
of the zero channel alone.

Now let p odd, q=p^d and q<=8N<pq (greatest
power of p at most 8N). Define K=floor(8N/q)<p.
The exact top-primary residue of A_N^W is

    q A_N^W mod p
      = χ_4(q) sum_(1<=k<=K) a_(σ_q W)(k)/k mod p.   (ER-16)

Indeed only addresses divisible by q survive mod p
after multiplication by q; the surviving terms of
A_N are a_W(qk)/(qk). Apply ER-14; τ_q≡1 mod p
by Euler's criterion for 2, since
(q−1)/(p−1)≡d mod2 and χ_2(q)=χ_2(p)^d.
No boundary defect: all actual nonzero address lanes
through 8N have row ceil(m/8)<=N. This is the compressed
authentic BBP tape at the smaller-scale address budget K,
not a freely sampled primary label.

Keep all p-primary depths for the FULL residue mod p^d:
for j=1,...,d put q_j=p^j, K_j=floor(8N/q_j).
The explicit reconstruction is

    p^d A_N^W ≡
      sum_(j=1)^d p^(d−j) χ_4(q_j)
        sum_(1<=k<=K_j, p∤k)
          τ_(q_j)^k a_(σ_(q_j) W)(k)/k    (mod p^d). (ER-17)

Every rational denominator in this expression is a p-unit.
All p-integral original terms vanish mod p^d after
multiplication by p^d. The p-unit twist is explicit:
τ_(p^j)=η_p^{1+p+...+p^(j−1)} with
η_p=χ_2(p)2^(-(p−1)/2)≡1 mod p.
The twist is generally NOT 1 modulo higher powers;
dropping it would discard arithmetic carry. More sharply,
at layer j expand the principal unit EXACTLY modulo p^j:

    τ_(p^j)^k ≡ sum_(r=0)^(min(k,j−1)) binom(k,r)
                                  (τ_(p^j)−1)^r (mod p^j).

Multiplication by p^(d−j) in ER-17 makes the discarded
terms multiples of p^d. Thus the complete prime-primary
residue is determined by a finite tower of compressed
literal tape jets with p-coprime k filter: at depth j use
orders 0,...,j−1, each weighted by the corresponding
principal-unit power and binomial coefficient. These are
the usual coefficient derivatives divided by r!, evaluated
at 1 for that finite compressed polynomial.
The first twist is exactly the Fermat quotient:
η_p−1 ≡ −p Q_p(2)/2 mod p², Q_p(2)=(2^(p−1)−1)/p,
because η_p²=2^(-(p−1)) and η_p≡1 mod p. Higher jets,
not just the top chi orientation, are necessary.
For r>=1, binom(k,r)/k=(1/r)binom(k−1,r−1)
is a polynomial of degree r−1. On each retained address
class k=c+8pℓ (1<=c<=8p, p∤c), the literal coefficient
is a_W(c)16^-pℓ. Thus all r>=1 jets reduce to finite
polynomial-geometric sums, computed exactly by applying
(u∂_u)^j to (1−u^(L+1))/(1−u) at u=16^-p. Only
order zero retains the harmonic 1/k. Evaluate rationally
before reducing modulo p^j if an intermediate denominator
seems nonunit; the original binom(k,r)/k is p-integral.
This is an explicit native prime-power carry reconstruction,
not an independent prime phase approximation.

This theorem is exact for all odd prime powers and all
chronological horizons, regardless of the distribution
of primes. To recover LC birth formulas, multiply the
signed residues of the unamplified A_N by b^N, with
all other primary coordinates and raw winding retained.
It is a genuine structural reduction of the original
source degrees, including the prime-power coupling; not
a normality bound. E.g. for p>sqrt(8N), the p-primary
congruent signed representative is χ_4(p) times the
compressed prefix divided by p. If p also <=N^(1−η)
for fixed η>0, this prefix is exponentially close to
A (a bound follows directly from geometric decay of
a_W), but multiplying a small real difference by b^N
can destroy the bound. No inference about the absolute
chronological harmonic is licensed by replacing the
short compressed tape with its completed A.

A positive graded primary consequence. Fix integer a>=1 and
1/(a+1)<δ1<δ2<1/a, and use primes N^δ1<=p<=N^δ2.
For sufficiently large N the highest address depth is p^a,
K=floor(8N/p^a) grows by a fixed power, and K<p.
The signed top residue representative is
χ_4(p)^a F_(σ W) truncated at K, evaluated at 1, divided
by p^a. Multiplying this representative by p^(a−1)
is a DECLARED real rescaling, not the full p-primary state.
Because both complete sources are A and omitted terms are
exponentially small uniformly in p, the real sum of rescaled
representatives equals A Σ_p χ_4(p)^a/p + o(1).
Using the classical fixed-modulus PNT in progressions and
partial summation (as in FO's protected-prime arithmetic),
Σ_(N^δ1<=p<=N^δ2, p≡r mod4)1/p→(1/2)log(δ2/δ1)
for r=1,3. Therefore the signed rescaled sum tends to zero
for odd a and A log(δ2/δ1) for even a. At odd depth its two
orientation masses separately tend to ±(A/2)log(δ2/δ1).
This is a specific signed prime-power parity law at an
unamplified real endpoint, not full-clock or selected-phase
cancellation. The signed representative has only authenticated
top residue modulo p; the lower-depth contributions in
ER-17 must still be retained for the full p^a primary state.

The next arithmetic lamp is now much more concrete:
use ER-17 in the actual chronological H-birth digit
of ER-10, with all p-unit twists, other-primary
residuals and integer carries, to bound their coupled
signed products. Raw primary congruences alone do not
give the selected cofactor digit, by ER-10. A proof
must control the cross-prime selected floor, not infer
it from independent prime moments.

## Dependency verdict

PROVED: exact multiplicative Cartier source compression and full prime-power residue reconstruction; scattering extinction and near-rank-one
quadratic filter in the declared frame; actual protected
prime leakage on mesoscopic intervals (one classical
subgroup theorem imported); exact opposing null carry
with growing-resolution mutual information; interval
universality under sparse bounded-height common
critical edits and an entropy-dimensional bound.

OPEN: full actual complementary leakage =1 for each
fixed nonzero harmonic, equivalently absolute Weyl
cancellation. Local prime mixing has been proved but
is defeated by a literal source-native compensator.
Neither a high-dimensional frame, local uniqueness,
nor typicality of the forbidden CRT comparison ensemble
can pay the missing matched product.

Next cut: construct a probe isolating the difference
between the raw actual selected p-integral complement
z_p and the signed null compensator r_p, controlling
the matched residual in ER-9 with *original* small P
force at every chronological row and coupled prime birth
history. A bounded short-window approximation is one
falsifiable sufficient avenue, not an assumed model.
Any proof must fail on the ER-05 controls for the exact
hypothesis they alter, and must not compose ER-6 over
prime factors. Retain raw phases, signed local winding,
whole null track and all omitted history.
