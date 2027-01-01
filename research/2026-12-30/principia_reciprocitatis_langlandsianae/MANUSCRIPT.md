# PRINCIPIA RECIPROCITATIS LANGLANDSIANAE
## Native character realization, Frobenius clocks, charged codes and the conditional innovation boundary

Research child of EC (#1188, 269a0f8aeb59538df96cd18372093324357be8d2).
**RO-R / EC-06 / CC-R / OT-08 OPEN.** Five concrete bridges, including
a source-sensitive sufficient gate and a stronger no-go for a Gaussian
moment-only transfer. No theorem from an unverified external semantic
identification is used. No new proof of Langlands, RH or pi normality.

### Contract and native objects

Use the literal signed lanes in their order, not an independently
sampled prime alphabet:
```
r(n) = 4/(8n-7) - 2/(8n-4) - 1/(8n-3) - 1/(8n-2)
U_0=0, U_n=16 U_(n-1)+r(n)
D_n=lcm_{i<=n} denom(r(i)), a_n=D_n U_n in Z
T(n)=sum_{j>=1}16^-j r(n+j), X_n=U_n+T(n)=16^(n-1) pi.
```
D_n odd. Each J*0 journal arrow retains the ordered lane impulses,
unwrapped affine lift, conductor ratios, origin and chronological
cut. Talisman is the jointly realized marked view, not an independent
probability product. Native atlas: B=2^m, L=2^floor(9m/20),
K=C0 2^ceil(2m/5), M=16^h least such power >=2K, b=log2 M=4h.
C0 fixed positive integer, probe uses C0=1. For n in [B,2B),
Q_n=floor(M U_n), R_n=M a_n-D_n Q_n, w_n=Q_n mod M.
The completed quotient C_n=floor(M X_n) differs by 0 or 1 for
all large B. The exact integer lag equation RO-5, unwrapped force
segment and completion seam are mandatory. On complete cells J of
length L, Z_B counts ordered same-raw-word pairs with lag > H,
H=O(log B), H>=h. RO-R asks M Z_B/(BL)=B^o(1); it is equivalent
to CC-R and sufficient for OT-08, not claimed necessary for OT-08.

### RL-01 (PROVED, classical character algebra) — GL1 with the radix still attached

Let chi_0, chi_-4, chi_8, chi_-8 be the four real characters on
the units mod 8, extended by zero on even integers. At residues
1,3,5,7 their vectors are (1,1,1,1), (1,-1,-1,1),
(1,1,-1,-1), (1,-1,1,-1), respectively, listed here by residue
with columns in the displayed character order. Let
```
A(s)=sum_{n>=1} [4/(8n-7)^s -2/(8n-4)^s
                      -1/(8n-3)^s -1/(8n-2)^s].
```
For Re s>1, character orthogonality on the odd classes and
two separate 2-primary scaling maps give exactly
```
A(s)=(3/4-2*4^-s-2^(-s-1))*L(s,chi_0)
     +(3/4+2^(-s-1))*L(s,chi_-4)
     +5/4 L(s,chi_8)+5/4 L(s,chi_-8).
```
The odd weight vector is (4,0,-1,0); its inverse character
coefficients are (3,3,5,5)/4. The residue 4 is 4 times an odd
integer, and residue 6 is 2 times an integer congruent 3 mod 4.
Thus the factors at 2 are not thrown away. The principal
coefficient vanishes at s=1, cancelling its simple pole; the
grouped sum is convergent there, by the mean value theorem on
the four terms and zero sum of their coefficients. This is a
finite linear combination of GL1 L-series with local factors,
not a new automorphic representation or Euler product for A.

That unweighted identity loses chronology unless we restore the
eightfold carrier. For 0<|t|<1 set
```
F_j(s,t)=sum_{m>=1} chi_j(m) t^m / m^s,
A(s;t)=sum_{n>=1} t^(8(n-1)) [four original inverse-power lanes].
```
Each F converges normally on compact s and |t|<1 (entire in s).
The four lanes of A, retained SEPARATELY, are precisely
```
A_1 = t^-1 (F_0+F_-4+F_8+F_-8)(s,t)
A_4 = -2*4^-s t^-4 F_0(s,t^4)
A_5 = -t^-5/4 (F_0+F_-4-F_8-F_-8)(s,t)
A_6 = -2^(-s-1)t^-6 (F_0-F_-4)(s,t^2).
```
Proof is the coefficient identity on each residue; the apparent
negative powers of t are removable in each filtered lane. The
finite version at n<=N uses denominator cut 8N in the odd
filters, 2N in A_4 and 4N in A_6. All coefficients of t^(8(n-1))
are the original signed records. Uniqueness here is formal
power-series coefficient recovery, not abstract automorphic
multiplicity one. Derivatives obey t*d_t F_j(s,t)=F_j(s-1,t)
on the interior, but the prefactors in the lane formula must
also be differentiated. Treat them as chronological shifts.

At s=1 and t=16^(-1/8), A(1;t)=pi by the original BBP identity.
At t=1 the analytic boundary is the grouped unweighted A(1),
NOT pi. Equivalently the authentic moment kernel
P(x)=2(1-x^3)+(1-x^4)+(1-x^5) gives
A(1;t)=integral_0^1 P(x)/(1-t^8 x^8) dx. This follows by a
uniformly convergent geometric series for |t|<1 and recovers
the same ordered forces. An external L-function theorem need
not control the radial parameter or the radix carry of A.
The twisted F's are additive/radial power series, not themselves
claimed to be Hecke L-functions.

This is the exact source-faithful character interface with
classical rank-one reciprocity (cf. Tate's thesis). The
unweighted character projection alone cannot discriminate
time-reordered forces; the full lane power series can. The
infinite coefficient equality does not give a quantitative
selected-orbit estimate. Next probe: control a marked *two-age*
matrix coefficient with both the radial weight and carry
interval, rather than import a zero bound for unweighted A.

### RL-02 (PROVED, classical Kummer bridge and native local return masks)

For odd prime p put L_p=ord_p(16) and I_p=(p-1)/L_p. For positive
k with p not dividing k, complete splitting of p in
K_k=Q(zeta_k,16^(1/k)) is equivalent to
```
k | (p-1) and 16^((p-1)/k)=1 mod p
            iff k | I_p.
```
This is the usual unramified Kummer residue criterion: finite-field
multiplicative group cyclic, all roots of unity available iff
k divides p-1, and one k-th root then gives all the roots.
Use the splitting field of X^k-16 (p odd, p not dividing k),
not an independent product of hypothetical Frobenius generators.
The ramified possibilities are excluded. For any k,j,
K_k K_j=K_lcm(k,j): both inclusions follow from cyclotomic
containment and Bezout on lcm/k,lcm/j for the positive real
radicals. This also exhibits why overlapping clock predicates
must not be multiplied as independent densities.

For each actual lag d>=1 put k_p(d)=(p-1)/gcd(p-1,d).
Then k_p(d)|I_p iff L_p|d. Thus the Talisman prime nonreturn
mask is the complement of this splitting predicate in the
p-dependent Kummer field K_{k_p(d)}. Since k_p(d)|p-1 it is
unramified at p. For the p-power historical conductor, the
exact valuation needed by CO-01/02 is
```
v_p(16^d-1)=0 if L_p does not divide d;
v_p(16^d-1)=v_p(16^(L_p)-1)+v_p(d/L_p) otherwise.
```
This is the odd-prime lifting-the-exponent identity (or binomial
expansion of a principal unit). It keeps the extra possible
Wieferich depth. Consequently for a character frequency k
the exact unresolved p-primary exponent is
max(0,v_p(D)-v_p(k)-v_p(16^d-1)); CRT assembles the predicates
but not the real sign or unwrapped winding. No conflation of
historical conductor with an Artin conductor, or of the map
16 on an additive group with an absolute Galois Frobenius.

Quantitative import boundary: effective Chebotarev on a FIXED
finite collection of K_k controls the population of those
splitting predicates; appropriate Dedekind GRH can give more
effective estimates. The relevant field degree/discriminant
and varying-k uniformity would have to be paid for Talisman's
growing clock cutoff. Nor does prime nonreturn imply distinct
raw words (EC-05 exact native counterexamples). Here no new
asymptotic bank estimate is claimed, and none is needed for the
remaining deductions. A result on fixed fields, even if verified,
would not prove the selected long-lag bound.

For background on the splitting/index equivalence and overlaps,
Moree & Stevenhagen, Computing higher rank primitive root
densities, arXiv:1203.4313, Introduction. This bridge is proved
above at its claimed residue level; no particular theorem of
constantterm/gln is assumed.

### RL-03 (PROVED, finite charged observer dictionary and carry-preserving prefix functor)

Read the external GaussianModel as a donor of typed questions,
not as a blanket theorem. Its actual ChargedBits/Defs.lean
defines reversible bit permutations with restricted reads/writes,
height-preserving actions on subobjects, centered charge flags,
an exact bilinear pairing and a uniform fourth-moment bound.
Defs/Code.lean uses arithmetic flows, prime divisors, continuous
codes, congruence, height, Lipschitz and faithfulness hypotheses.
Theta/Main.lean constructs such codes through ultralimits and
the Categories and CodesGiveWeil machinery. See PROVENANCE for
the immutable statements. In this packet we construct only the
finite native counterpart, not an instance of their World or
their arithmetic-flow prime equidistribution hypotheses.

**Objects and maps.** Source is the category of marked J*0
journals (CC-01): objects an absolute clock, historical conductor,
unwrapped state and source passport; arrows concatenated paid
affine force segments. A chronological arrow maps U_a to
16^(b-a) U_a+F_ba with the entire segment. Free marked composition
has the usual unique extension to such affine arrows by
concatenation; no claim that an affine endpoint uniquely
recovers a journal. Binary observer at level j<=b receives
Q_(n,j)=floor(2^j U_n), R_(n,j)=2^j a_n-D_n Q_(n,j),
and its residue mod 2^j, retaining the full source mark.

Put k=2^(b-j), Q_n=k Q_(n,j)+s, 0<=s<k. Then
```
R_(n,j)=(D_n s+R_n)/k is an INTEGER in [0,D_n).
```
The original Euclidean identity proves divisibility and the
bounds. Conversely storing s, R_n and the original mark
recovers Q_n; the smaller chart by itself cannot recover s.
These maps compose by nested Euclidean division. The readout
after any legal Gamma arrow is the same whether computed on
the full chart or at smaller aperture from the *transported
full witness*. It is not an autonomous action on erased word
labels. Each smaller seam is exactly
```
floor(C_n/k)-Q_(n,j) = 1_{C_n-Q_n=1 and s=k-1}.
```
Thus all binary observation depths can be sewn without inventing
a boundary or dropping a carry. A local gate on binary labels
can be inverted as a permutation of label space, but it need
not lift to a native legal Gamma arrow. Indeed multiplying
circle phase by 16 collapses x and x+1/16 at the next readout;
on the original unwrapped rational chart Gamma is injective,
and its inverse is defined on its marked image. Do not identify
these domains.

For all actual chronological cells, a prefix node is the
realized count fiber tagged (cell, prefix). Its child fibers
form a disjoint union and the leaves retain every occurrence's
clock and full source mark. The count and signed charge of a node
are N=N_0+N_1 and Delta=N_0-N_1. These two integers recover both
child counts (N+Delta)/2,(N-Delta)/2; they do not recover an
assignment of occurrences absent the journal. Refinement
commutes by grouping the same marked occurrences. This is
the finite count/charge algebra and exact signed J-address
splitting. It supplies a native analogue of charge flags on
realized subobjects; it is not an external equivalence of
categories of representations.

On the auxiliary *uniform* Boolean cube, Rademacher site values
epsilon_i=(-1)^bit_i have independent joint law. The linear
observable q_xi=sum xi_i epsilon_i satisfies
```
E q_xi=0, E q_xi q_eta=<xi,eta>,
E q_xi^4=3||xi||_2^4-2 sum xi_i^4 <=3||xi||_2^4.
```
This follows by expanding and retaining even multiplicities.
The measured chronological word law is a different state on
that algebra. Even with all native marks kept, a universal
auxiliary charge calculation says nothing about its selected
point. Moreover treating ALL Walsh characters as independent
linear charges is invalid even on Haar: the normalized sum of
M Walsh characters is sqrt(M) on the zero word and zero
elsewhere, so its fourth moment is M at squared norm one.
(The same obstruction with the trivial character excluded is
of order M.) No constant fourth moment for this full
interaction family can be imported.

### RL-04 (PROVED, selected conditional code-to-collision inequality)

The donor's useful lesson is to prove a quantitative bound on
a faithful code, not merely to exhibit a charge algebra.
Here is the precise native finite bridge.

On a fixed equal-cell atlas, use E_j=(2^j/(BL)) sum_{J,prefix
length j} N^2 for the actual chosen word readout. E_0=1,
E_b=M/(BL) sum N_word^2. Each node gives
2(N_0^2+N_1^2)=N^2+Delta^2. Thus
```
E_(j+1)-E_j = 2^j/(BL) sum_{J,prefix length j} Delta^2. (RL-1)
```
This is a nonnegative chronological prefix energy identity,
not a claim that the arithmetic reveal increments of CC-03
have fixed sign. Every Delta is a signed *next bit* charge
conditioned on an actual prefix fiber. It is a different
conditioning from the Gaussian linear-charge law on a word
with its prefix forgotten. Equivalent multiplicative growth:
if eta_j=sum Delta^2/sum N^2, then E_b=prod(1+eta_j),
0<=eta_j<=1. So log E_b=o(log B) iff sum eta_j=o(log B).
This identity is descriptive, not a proof of a bound.

A more usable sufficient budget separates cold and hot nodes.
Fix c>=0 (or bounded c), a prescribed schedule 0<=delta_j<=1.
A node is cold if N<=c L/2^j. Among other nodes let bad be
|Delta|>delta_j N, and let
```
b_j = (2^j/(BL)) sum_{bad nodes} N^2.
```
Cold contribution to RL-1 is <=c because Delta^2<=N^2
<=c L N/2^j and sum N=B. Good hot contribution is <=delta_j^2 E_j;
bad hot contribution <=b_j. Consequently
```
E_(j+1) <= (1+delta_j^2) E_j + c + b_j
E_b <= (1+c b+sum_{j<b} b_j) prod_{j<b}(1+delta_j^2).
                                                         (RL-2)
```
The second inequality follows by iteration and all factors >=1.
All weights are declared before inspecting the word values.
The condition
```
sum_{j<b} delta_j^2 = o(log B),
1+c b+sum_{j<b} b_j = B^o(1)                             (RL-R)
```
therefore suffices for E_b=B^o(1), on the literal marked atlas.
In particular it suffices for RO-R, CC-R, and via RC-06/CP-03
OT-08; if using completed word charges, the raw squared count is
within the RO-02 factor two (seams retained). Diagonal and
short-lag debt remain M(1+2H)/L=o(1). One simpler sufficient
condition is a sublog sum of squared maximal conditional
biases only on hot nodes, with b_j=0. RL-R as written is an
OPEN source-dependent sufficient condition, not necessary.
It tolerates tiny, arbitrary or missing-prefix fibers and
purchases bounds only for expensive imbalanced hot fibers.
It is derived algebraically, not fitted to measured scales.

Why this is a useful attack rather than an assertion of
Gaussianity: the actual independent target is now a weighted
preimage charge estimate at each binary mouth of each native
cell. Its empirical conditional mean is computed from the
smaller raw Euclidean quotient in RL-03; in particular
Delta=sum_n 1_{floor(2^j U_n) mod 2^j=p}
*(-1)^(floor(2^(j+1) U_n) mod 2), with n in the fixed cell.
A bound may use the signed four lanes and fixed origin there;
an estimate from the target E_b itself would be circular.
It is not enough to control pairwise moment flags on the
unconditioned bit vector. The next theorem is to derive a
non-circular budget for hot selected conditional charges.
No pruning of source data or replacement by Haar is permitted.

### RL-05 (PROVED / REFUTED) — even all fixed-order Gaussian charges can hide a hot native-grid deformation

We now give a stronger global control than a constant lock,
which visibly fails even first moments. This control has
asymptotically correct joint moments of every FIXED degree,
even on the raw words, yet fails RO-R at essentially its
largest possible power scale. It is a single computable
source, realized using the exact RO-03 old-conductor
correction mechanism, not a distinct reset at each epoch.
It is explicitly NOT the exact four-pole BBP force.

**Finite code.** For b bits and integer 1<=t<=b, choose
r with 2^r>sum_{i=0}^{t-1} binom(b,i). Greedily pick b
columns v_i in F2^r: forbid XORs of at most t-1 previously
picked columns (including zero). Fewer than 2^r forbidden
so the selection succeeds; no nonempty set of <=t columns
has zero XOR, by looking at its latest column. If r>=b
the ordinary coordinate basis is also valid. For uniform
seed a in F2^r output the b bits <a,v_i>. For every set of
<=t sites that linear map is surjective, so these bits
are independent uniform. This is a genuine orthogonal
array, not a random heuristic. Its support is <=S=2^r
and r=O(t log b). The implementation reduces unused
leading ambient bits. Uniform seeds may encode the same
word: multiplicity is retained.

**Sliding word repair.** A list of independent codewords
would not respect the physical shift by a hex digit. Form
the cyclic word over the S seed symbols by concatenating,
for a=0,...,S-1, the one-symbol word [a] then [a,u] for
u>a in ascending order. Length S^2. Every ordered pair
of successive symbols (including the cyclic last/first)
occurs exactly once: ascending pairs within the two-symbol
pieces, reverse pairs at the next piece, with the last
symbol S-1 of each group providing the corresponding
wrap-to-next-group transitions and final cyclic seam.
Diagonal pairs occur once as well. For S=1 trivial.
Group a starts at position a(2S-a), making random access
computable by integer binary search.

Replace each symbol by its b=4h coded bits, considered as h
hex digits. This periodic hex sequence has period P=h S^2.
A sliding b-bit word at ANY hex clock consists of a suffix
and a prefix of adjacent coded symbols (or one entire
symbol). Under a uniform period the within-symbol offset
has uniform law, and conditional on it the adjacent seed
pair is uniform independent. Every selection of <=t
distinct bits in the sliding word is therefore exactly
uniform independent, despite its support <=P. The same
argument applies to a substring of <=b consecutive bits
starting at a hex boundary. This respects actual digit
overlap, not an arbitrary list of independent labels.

**One global computable origin.** For each dyadic epoch
[B,2B) set b=log2 M as above and let t=max(4,floor(sqrt b))
clipped to b. In the digit slots n+1 for n in that epoch,
repeat its periodic sequence, starting at its left
absolute boundary. A finite prescribed original prefix
overrides the corresponding initial digits only. This
defines ONE computable real y. It is irrational: for
an eventually periodic hex sequence of period q, for
large b two sites 4q bits apart would agree identically
in every sufficiently late word, contradicting the
asymptotically zero pair correlation below. The arbitrary
finite prefix can be as long as desired.

As B grows, b=Theta(log B), t grows, r=O(sqrt b log b)=o(b),
P=2^o(b)=B^o(1). Each length-L cell differs in total
variation from the stage period law by at most
epsilon_B=(P+2h)/L: omit at most P residual clocks of a
period decomposition and at most 2h terminal boundary
clocks for windows of length <=2h hex digits. This bound
holds uniformly over cells, even if the period is not a
divisor of L. All fixed-degree bit correlations converge
to the independent value. For any real coefficient vector
xi, |q_xi|<=sqrt(b)||xi||_2; for fixed q<=t the difference
of its q-th moment from the independent model is bounded
by 2 epsilon_B b^(q/2)||xi||_2^q. In particular covariance
converges uniformly in unit coefficient directions (by
polarization), and fourth moment <=(3+o(1))||xi||_2^4.
This does not assert an actual Gaussian distribution;
it matches the Rademacher linear charge law to every
fixed degree, which includes the donor's linear moments.

But every completed cell is supported on <=P+h words
(the terminal extra words retained). Cauchy yields
E_b >= M/(P+h)=M^(1-o(1)). Thus the binary innovation
product is huge and RL-R cannot hold on this source.
Already the completed finite charged code is a counterexample
to deducing dispersion from any fixed finite collection
of linear charge moments. This argument works even if
the number of moments required grows arbitrarily slowly,
here sqrt(b); high-order conditional prefix observables
capture what ordinary charge moments miss.

**Retain the native historical grid and origin.** Choose
the common finite prefix using RO-03's old-grid precision
at s>=128. Then |y-x|<=16^-prefix_depth<=a*_(s-1),
x=pi/16. Apply RO-03 greedy rational correction on
g_n=D_floor(n/8), with separately marked impulses e_n.
This yields U'_0=0, force r'(n)=r(n)+e_n,
X'_n=16^n y; |e_n|<=17/g_(n-1), positive modified force,
D'_n=D_n, the leading prime births and all late primitive
anchor marks and relevant banks preserved by RO-04.
Every fixed polynomial asymptotic jet agrees with r and
every fixed-order eventual difference sign is preserved.
No exact native Gamma equivalence: its force marks reject
this correction. The correction is computable because
y has computable prefix intervals of width 16^-depth.
The marked deck reconstructs all changed carry; it is a
different exact force, not a BBP counterexample.

By RO-03's positivity bounds, T'(n)<=3T(n)/2=O(B^-2).
At every sufficiently late clock the raw quotient differs
from the completed one by at most one, so raw support
<=2(P+h) per cell. It follows that on this single GLOBAL
zero-origin deformation
```
raw full charge >= M/[2(P+h)],
normalized long-lag charge >= M/[2(P+h)]-M(1+2H)/L.
```
Hence RO-R fails by a power (M=B^(2/5+o(1))).
We can also show the *raw* linear charges remain correct.
A +1 seam needs frac(M X'_n)< M T'(n) (allow <= for
bounds). For large B, M T'(n)<2^-t, so the next t binary
digits beyond the b-bit completed word are all zero.
In the periodic stage that substring is uniform by the
sliding-word argument, giving seam frequency <=2^-t+
(P+2h)/L in each cell. All raw word moments of fixed
degree q differ from the completed ones by at most
2 b^(q/2)||xi||_2^q times this seam frequency. Since
t grows like sqrt b, this tends to zero for each fixed q.
The same construction therefore preserves asymptotic
Gaussian linear pairing and fourth-moment control on
the RAW history itself, not merely an imagined
completed word with erased carry. Both seams and all
mark changes remain recorded. This is the key new
quantitative no-go.

Nothing about this adversary refutes the full Gaussian
World/Code hypotheses or their Weil theorem: we have
not constructed their objects, and our fixed-source
pointwise statement is different. It refutes exactly
the proposed transfer from unconditioned bit-charge
moments (even all fixed orders and with native-grid
anchoring and flat-source invariants) to selected
collision exhaustion. The EC-04 same-force wrong-entry
lock supplies the other independently failing guard:
exact later force is insufficient without the origin.
Here even origin and asymptotic Gaussian moment
signatures together cannot substitute for exact force.

### RL-06 (OPEN) — discriminating source-sensitive transport

The remaining obligation is specific: derive RL-R or
a weaker direct RO-R estimate on the original r(n),
not on a Gaussian law of candidate origins. For a
useful imported code theorem we would require a typed
map from the full native marked source to its domain,
proof of each applicable hypothesis (rank, degree,
height, support, continuity, congruence, faithfulness,
and the relevant bound), and an explicit inequality
on the selected conditional bit charges with all
constants uniform on the moving atlas. A pairing or
height on the ensemble is not a bound on evaluation
at this chosen origin. Full character closure also
does not authorize replacing source-conditioned
prefix charge by an independent Gaussian observable.

Concrete next lamp: exploit RL-01's exact lane-resolved
radial matrix coefficients and RL-02's local order
masks to estimate the signed prefix charges in RL-04
on high-occupancy fibers using the actual rational
numerator and smaller-modulus Euclidean remainders.
Target a subpower bound on the hot bad-node square
mass, or pay the relative bias at all but o(log B)
levels. A theorem based on origin, conductor, fixed
jets, primitive nonreturn and fixed-degree charge
moments alone is now decisively refuted by RL-05.
Require registered mutations of one forces' exact
coefficient, one mark of the entry, and the raw/complete
carry seam. Do not claim RL-R proven because it is
algorithmically computable per finite scale.

RL-04 is a new conditional code-to-collision route
with a precise quantitative price, not a proof of
source escape. Legitimate next work can improve that
price or refute the proposed route. Keep the original
OT-08 and all upstream quantifiers. No main merge.
