# PRINCIPIA CLAUSURAE CHRONOLOGICAE
## Root renormalization, integral/complex closure, sparse retrospective jets and the reserve gate

Parent: PRINCIPIA RIGIDITATIS SPECTRALIS at
`a5ef49627fc1688c81e6d24b1d1ee3ad12eb74f8`, draft #1138. Native
Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
This derives chronological closure **conditional on the authentic
fixed-source reserve escape bound** and supplies additional exact
equivalent targets and obstructions. That bound is open; no unconditional
claim of zJ⊆J, global positivity or Collatz termination is made.

## 1. Recover the object and the information loss

O is the positive odd integers, x=2k+1, T the odd accelerated map.
The free Abelian edge boundary is ∂(x→y)=z^k−z^l.
J=im∂ is an additive subgroup, I=(z−1)Z[z], J⊆I.
By SR-03, Collatz ⇔ J=I ⇔ zJ⊆J. The augmentation ideal generated
by J is I unconditionally because 3→5→1 supplies z−1.
Every finite monic quotient is already saturated by SR-07/09.

The user's question is a distinction of observer categories, not of
cardinality: the complex numbers can certainly encode each integer.
Finite-dimensional **linear shift** observations forget different
information from exact integral chronological witnesses. This distinction
has a sharp Banach-space formulation.

Let the complex linear span of actual finite edge boundaries be J_C.
Every weak component of the actual graph is infinite: R(x)=4x+1
has the same successor as x, and R^j(x) are distinct. With address
basis e_k, for any N choose distinct remote same-component addresses
k_1,...,k_N. Then

    e_k − (1/N) Σ e_(k_j) ∈ J_C.

This follows from actual two-edge common-future cospans. For 1<p<∞
the residual norm is N^(1/p−1)→0. For c_0 with sup norm it is 1/N.
Thus J_C is dense in every ℓ^p (1<p<∞) and c_0 **even if there
are other components**. In particular the unweighted Hilbert closure
does not even retain the augmentation, which is not continuous there.

In ℓ^1 the component-sum map A to ℓ^1 of weak components is a
contraction. Its kernel is exactly the closure of J_C: truncate an
ℓ^1 vector in the kernel and, within each occupied component, subtract
its finite component sum at one representative. The truncation's
missing ℓ^1 tail bounds the correction norm. The resulting finite
vector of zero component sums is a finite linear combination of
actual edge boundaries. Also the distance to this closed kernel is
exactly ||Af||_1, by subtracting each component sum at its representative.
For a root difference e_k−e_0 the distance is 0 if rooted, 2 otherwise.

**Integral obstruction gap.** For any f∈I\J and j∈J, f−j is an
integer vector with total sum zero and nonzero. Thus its ℓ^p norm
is at least 2^(1/p), 1≤p<∞ (sup norm at least 1). For e_k−e_0
with nonroot k this is sharp by j=0. The additive integer subgroup
is closed in these norm topologies; complex span and weak/monic
closure are different operations. A strong ℓ² approximation by actual
integral boundaries with error squared <2 would certify exact membership.

Concrete rational splitting control: for k=1 choose N paired rail
copies of k and 0, all disjoint. A signed rational sum of actual
edges leaves residual ℓ¹=2 and ℓ²²=2/N. This control uses rooted
states, not a hypothetical Collatz counterexample. It exhibits the
precise information erased by allowing fractions and Hilbert closure.
Complex coefficients can average away unit defects; actual integral
certificates cannot.

## 2. Triple renormalization: root stabilizer versus legal loop

Use function-composition order in formulas. T_a=(3x+1)/2^a.
All native affine matrices retain carry. The rail R^2(x)=16x+5
sends 1 to 21, and T_6 sends 21 to 1. The affine identity is

    T_6 R^2 = T_2 = G,    G(x)=1+(3/4)(x−1).

If the outward arrow is instead the genuine converse T_6^(-1),
the out-and-back composition is identity. R^2 and T_6^(-1) agree
at 1 but differ on the lift. This distinguishes virtual rail phase
and genuine signed loop, rather than assuming they pay the same
rank. Ground accelerated chronology at 1 is T_2; its nth power acts
as (3/4)^n on x−1.

The anchor 3→5→1 has w=(1,4), n=2,V=5,C=5, hence
W(x)=(9x+5)/32. Let S(x)=x+2 (formal translation). Centering this
path at the root, define

    A=W S,   A(x)=(9x+23)/32=1+(9/32)(x−1).

The two root-centered scaling exponent columns (n,V)=(1,2),(2,5)
have determinant 1. Therefore G and A generate the full root-centered
formal scaling group with slopes 2^u3^v. In particular

    A G^(-2)=G^(-2) A = 1+(x−1)/2.

This is a third, independent **formal** root renormalization,
exchanging a translated source for a different clock. It does not
assert arithmetic translation is already an invariant of J. At the
root itself S(1)=3 is connected by the inverse of W, but the affine
S and W^(-1) differ as maps. Replacing S by the actual converse
makes A identity, not the new holonomy. On the root component any
actual signed closed walk has net rank a multiple of (1,2): define
(n_x,V_x) by the first-hit word to 1; every off-root edge has rank
difference (n_x−n_y,V_x−V_y). Telescoping around a signed walk
leaves only the root selfloop contributions. Thus treating the
third formal renormalization as an independently available
chronological loop would be circular.

### Realized positive deck cospans (new lawful family)

For arbitrary nonnegative t, the two actual words

    64t+3  --(1,4)--> 18t+1 <--(2,2)-- 32t+1

are legal, with intermediate 96t+5 and 24t+1 respectively.
This is an exact source-realized half-scale relation

    z^(32t+1) − z^(16t) ∈ J.

More generally if a verified root word w from x_0=2k_0+1 has
P=2^V,H=3^n,C=P−Hx_0, its parallel lifts are x_0+2Pt→1+2Ht;
n root-loop letters 2 from 1+2·4^n t reach the same endpoint.
Both original words are legal by the positive-word cylinder lemma.
Thus

    z^(k_0+Pt) − z^(4^n t) ∈ J       (t≥0).

This includes the exact root-relative compensation rate 2^(V−2n).
When V≥2n and k_0>0 these cospans always descend in the source
ordering by common future. For smaller V there is only a bounded
descent interval. ASC-F9's root contact x_0=251, V=43,n=22
is a concrete negative-surplus control; no universal rank sign.
Finite or countable patches do not cover every actual x by induction
unless an independent coverage theorem is given.

### Why uniform translated squares do not work

Suppose x→y has valuation a, and the shifted sources x+2,y+2 have
positive paths w,v to a common endpoint. Translating the original
edge along its cylinder displaces those shifted inputs by
2^(a+1)t,6t. For those two fixed words to remain a common-future
cospan on a nontrivial affine subprogression their homogeneous gains
must match there: n_w=n_v+1, V_w=V_v+a. This requires
d(x+2)−d(y+2)=a−2, d(z)=V_z−2n_z on the rooted component,
because padding with root loops changes (n,V) by (1,2) only.
Counterexample at x=3, y=5, a=1:
5→1 has V=4,n=1,d=2; 7→11→17→13→5→1 has
V=11,n=5,d=1; difference 1 rather than −1. The discrepancy is
2. Both actual shifted states root, yet no such rank-matched
translated square exists with those same word slopes (including
arbitrary common suffix or independent root-loop padding).
So pointwise zJ stability is a weaker goal than a single
translation-equivariant affine path grammar.

## 3. Retrospective sparse jet annihilation (independent of height)

Let f be a fixed integral boundary target, e.g. z^k−1.
A finite signed integer edge chain c has boundary j=∂c∈J.
Keep all underlying actual source marks, labels, affine carries.
After cancellation define residual r=f−j=Σ_(i=1)^s c_i z^(k_i)
with distinct k_i, nonzero signed integer c_i. Its integral Taylor
jets at 1 are

    b_l = Σ c_i binom(k_i,l).

The s×s matrix with rows l=0,...,s−1 has determinant

    (∏_(l=0)^(s−1) 1/l!) ∏_(i<j)(k_j−k_i) ≠0.

This is the falling-factorial change of basis from Vandermonde.
If ≤S monomials survive, exact b_0,...,b_(S−1)=0 implies r=0,
REGARDLESS of arithmetic height. This is a second, genuinely
different sufficient compactness gate (bounded support cardinality,
not bounded locations). It explains why higher derivatives, not
merely value matching, can ratify a sparse retrospective history.

For recovery rather than zero testing: the first 2S Taylor
coefficients uniquely determine any residual of ≤S monomials,
since the difference of two has ≤2S. In power-moment coordinates
m_l=Σ c_i k_i^l, the leading s×s Hankel determinant is

    det(m_(i+j)) = (∏ c_i) ∏_(i<j)(k_j−k_i)^2 ≠0.

This follows by V diag(c_i) V^T. Signs are retained, no positivity
or statistical independence. Integer jet coefficient conversion
uses Stirling triangular matrices. The support polynomial can be
obtained by the linear recurrence on the power moments; no claim
that discovering the sparse history from low-resolution data is free.

For f=z^k−1 and a chain of L actual signed edge terms, after cancellation
r has at most 2L+2 monomials. If jets 0..d vanish and f∉J, then
s≥d+2, forcing L≥ceil(d/2). The same bound applies to the number
of two-endpoint cospan boundary terms, regardless of their internal
length or multiplicity. Hence:

    f∈J ⇔ exact Taylor windows admit uniformly bounded edge support.

The reverse direction uses the finite actual path, the forward
direction of the criterion uses sparse annihilation for d large
enough. No such uniform compensation count is assumed. A uniform
bound on signed net debt is not a bound on gross support.
The analogous coefficient-window claim is FALSE: SR-10 supplies
≤4 actual edges for every coefficient depth. On the example k=1,N=8
the exact unpaid remainder is z^26−z^10; its first two nonconstant
jets are 16,280. It matches all low coefficients through 7 and fails
the first exact derivative test. This directly distinguishes
coefficient ratification from Taylor ratification.

### Native Gamma and Talisman payment test

For each derivative order r, keep signed individual contributions
binom(k,r)−binom(l,r) on the ordered receipt list, plus the target
contribution. Native finite chronological Gamma of order ±3/2 at
rho=16 recovers that entire lane exactly. A receipt list is not
a sewn chronology between independent edges. Native Affine23 and
MarkedPath replay each original edge before the sum. The derivative
sum is still an original integer; do not decode only phase averages.

If max exponent H and residual ℓ¹ mass B are independently bounded,
then |b_r|≤B binom(H,r). A paid odd CRT bank with product D>2 times
a true moment bound uniquely decodes the signed value. The native
first_birth schedule and decode_signed are used exactly. The above
z^26−z^10 example is decoded with bank 3^4·7=567 at epoch 61 for
the three jets (0,16,280), true bound 280. Result is nonzero, NOT a
false zero reported after averaging. For a fixed D and finite d,
M=D·lcm(1,...,d), z^M−1 has every jet 0..d zero modulo D,
since binom(M,r)=(M/r)binom(M−1,r−1). Thus even a two-sparse
residual can fool finite unbounded Talisman masks. The sparse zero
test needs EXACT jets, not merely residue zeros, and the bound
must be independently paid. This cannot be inferred from a
normalized Γ lane. These two probes isolate the missing source
support or amplitude budget rather than hiding it.

## 4. Analytic completion: any counterexample has a natural boundary

Let b_k=1 if x=2k+1 is NOT root-connected, else 0. This is a
mathematically defined indicator, not a computable oracle. It is
constant on actual edges and R rails; b_0=0.
If Collatz fails, b has infinitely many ones (R-rail copies),
and B(z)=Σ b_k z^k has radius of convergence exactly 1.
If B were rational, its coefficients would be an eventually
linear-recurrent sequence, hence representable by a finite-dimensional
complex shift (include the finite transient). SR-09 forces any such
edge-invariant sequence constant, contrary to b_0=0 and nonzero b.

**External classical input, Pólya–Carlson theorem:** an integer-
coefficient series of radius one is rational or cannot be analytically
continued through any point of its unit circle. Source: Fritz Carlson,
Über Potenzreihen mit ganzzahligen Koeffizienten, Math. Z. 9 (1921),
1–13, [primary scan](https://people.math.ethz.ch/~airibar/Polya_Carlson.pdf);
modern explicit statement in [Bondarewicz, Fel'shtyn, Ziętek, Theorem
2.3](https://www.impan.pl/shop/en/publication/transaction/download/product/116499?download.pdf).
The radius, integrality and nonrationality hypotheses are paid above.
Consequently the following dichotomy is exact:

    Collatz true: B=0.
    Collatz false: every point of |z|=1 is a natural boundary of B.

Thus proving ANY meromorphic continuation of B through an open
boundary arc would prove Collatz. It is not supplied by finite
Gamma inverse windows. In particular, finite rational spectral
tests cannot detect this infinite-complexity channel.

A three-level *address* generating-function renormalization:
let U(z)=1/(1−z)−B(z) be the rooted indicator series. Formal
order-one Gamma with rho=16 has virtual pole:

    Q(z)=U(z)/(1−16z)                       [virtual]
    (1−16z)Q(z)−1/(1−z)=−B(z)              [ground]
    (1−z)B(z)=Σ (b_k−b_(k−1)) z^k          [carrier charge]

where b_(-1)=0. This is the exact order-one Gamma algebra
on address-index lanes; it is not identified with an observed
unbounded chronological Γ series. The virtual pole can be removed
algebraically, and ground pole subtracted, but multiplying by
nonzero rational factors cannot cancel a natural boundary.
Any continuation of the carrier charge on an arc gives a continuation
of B off the finitely many multiplier zeros/poles; this contradicts
the natural boundary unless B=0. This realizes the user's three
renormalizations in analytic coordinates, separately from the
root-centered affine stabilizer of §2.

### Quantized Hardy energy without the external theorem

Write d_k=b_k−b_(k−1). If b≠0, choose the first k≥1 with b_k=1,
so b_(k−1)=0. The rail on indices is r(k)=4k+2. For each j≥0,
b_(r^j(k))−b_(r^j(k−1))=1. The intervals
(r^j(k−1),r^j(k)] are disjoint, because the next left endpoint
exceeds the current right endpoint; in explicit form r^j(k)
=(4^j(3k+2)−2)/3. Each interval has at least one unit jump,
hence contributes ≥1 to both absolute variation and squared
integer energy. Therefore for N≥k,

    Σ_(i=0)^N |d_i|² ≥ 1+floor(log_4((3N+2)/(3k+2))).

In particular, finite Hardy H² norm of (1−z)B is equivalent to
Collatz. Parseval identifies its radial circle energy with
Σ |d_i|² r^(2i), diverging at least logarithmically as r→1:
take N=floor(1/(1−r)), where r^(2N) is bounded below for r≥1/2.
This does not claim a positive density or a nontrivial actual orbit.
The logarithmic divergence is forced even for a sparse defect.

For finite address lane g=Gamma_1(rho)d, native inverse gives
d_i=g_i−rho g_(i−1), zero past. Thus
||d||_2≤(1+|rho|)||g||_2 on each identical finite prefix.
Any uniform bound for that exact transformed derivative energy
would give an impossible bounded defect unless b=0.
For rho=16 this is a necessary energy lower bound, not a uniform
bound on the forward filter nor any chronological-observer
intertwiner. With stable rho=1/16 the filter and inverse are bounded
on ℓ². The rail-only control in probe.py is explicitly NOT an
actual Collatz-invariant indicator; no counterexample is fabricated.
The required source-derived upper bound on the hypothetical
indicator energy remains open.

## 5. Authentic RC compensation ⇒ exact zJ stability (quantitative)

Use RC-01/03 from PRINCIPIA RESERVAE CAUSALIS, whose definitions,
proof, archival implementation and claim boundary are source-pinned.
For a fixed original x≥3, r_i=2i−V_i. The first strict descent is
J_x, the first passage to reserve k is tau_k. RC-01 proves a finite
horizon h_3(k) before which strict descent or reserve k before
descent occurs. RC-03 defines M(k)=min{x:tau_k(x)<J_x}; M
nondecreasing and M(k)→∞ is the open global compensation grounding.
No root-loop renormalization alone bounds reserve recharge.

**Conditional theorem, finite exact version.** If M(k)>X, every odd
x≤X reaches 1, with an explicit recursively concatenated chronological
word: take the first descent (within h=h_3(k) turns), then use the
already constructed word of the smaller odd state. Induction on x
gives first-hit length ≤((x−1)/2)h. During each block beginning at
a state y≤X, the shift estimate T(u)+1≤(3/2)(u+1) yields peak bound

    max encountered state + 1 ≤ (3/2)^h (X+1).

These are actual marked source-specific witnesses, not analytic
approximants. Their C values compose by the native carry law.
For any edge x→y, take X≥max(x+2,y+2). A paid k with M(k)>X
then yields actual roots of x+2 and y+2 and constructs their
difference by subtracting those finite root chains. Thus
z∂(x→y)∈J. If M(k)→∞, every generating edge is covered,
so zJ⊆J, J=I, and Collatz. More generally any source-relative
bound on pre-descent reserve for each original x implies the same
result. This is a proof of the implication the user requested,
not a proof of its still-open premise.

The new quantitative route supplies simultaneously: bounded-height
witnesses H_N, bounded-support exact jet witnesses and the integer
norm threshold. It also shows how the known finite minima become
constructive local closure rather than a statistical estimate.
Independent literal scan recovers M(k) up to the tested levels
using RC's all-one seed bound and first-passage horizon (not
loading the archived recursive compiler). M(20)=27,M(21)=703
give the explicit finite gate through 701. The probe actually
constructs and replays all 351 odd rooted witnesses through
that cap; the 703 gate mutation rejects. These tiny caps are
proof calibration, not a competitive Collatz verification record.

## 6. Next falsification gate

A successful global proof needs at least ONE of the following exact
sufficient certificates, all equivalent to root coverage in the
respective senses proved above:

- authentic RC minimum M(k)→∞ (or seed-relative support/renewal bound);
- for every fixed root difference, uniformly bounded gross signed
  cospan support for exact Taylor windows (no height bound needed);
- a genuine integral strong-norm approximation with residual below
  the lattice gap, rather than rational splitting;
- meromorphic continuation on any unit-circle arc of B, or bounded
  Hardy energy of its first difference.

Finite shift observer completeness eliminates none of these missing
premises. The triple renormalization provides exact additional
source-realized cospans, but its formal affine group enrichment is
NOT authorization to use translation globally as a causal arrow.
A future proof must pay source support, Gross compensation or
analytic energy using the authentic reserve and admitted observations.
No proof of those global bounds is contained here.
