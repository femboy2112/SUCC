# PRINCIPIA LIMITIS ADELICI — the marked arithmetic boundary problem
## RN-46–54 | 2026-12-14 | PROVED LOCAL except explicitly OPEN goals

This continuation of [signed phase coupling](SIGNED_PHASE_COUPLING.md),
[block root compilation](BLOCK_ROOT_COMPILER.md) and [virtual activation](VIRTUAL_ACTIVATION_FIELD.md)
changes clock to accelerated odd returns. It characterizes the *entire*
ternary boundary image, the exact integer-return depth, the source
orientation at that depth, and a no-go theorem for unmarked boundary
connectivity. It does not establish that a given positive root meets 1.
All completions below are of a declared ordered rational-history rail,
not an identification of Q_2 with Q_3 or a physical interaction.

### RN-46 — normalization and the cross-place boundary equation

For the shortened Collatz map T, set C(x)=(3x+1)/2^k on odd states,
where k=v2(3x+1)>=1. Work backwards from an odd integer endpoint y.
A marked inverse gap k>=1 is

    I_k(y)=(2^k y-1)/3.

This is legal on odd Z_2 and on odd rationals in Z[1/3], irrespective
of ternary integrality: the numerator is odd, and the marked forward
gap has exact valuation k. Let x_0=y, x_j=I_(k_j)(x_(j-1)), and set

    A_j=sum_(i<=j) k_i,
    S_j=sum_(i=1)^j 3^(i-1)/2^A_i,
    Z_j=3^j x_j/2^A_j = y-S_j.

The last equality follows by telescoping one inverse step. The
whole-block inverse of RN-03 with (r,s) is exactly the gap word
(s+1,1,...,1) of length r, in BACKWARD order, so j counts total
odd activations, not whole blocks. Infinite block words correspond
to gap streams starting with a gap >=2 and having infinitely many
such gaps. All streams with k>=2 are legal whole-block streams with r=1.

The terms of S_j have exact 3-adic valuations 0,1,...,j-1. Thus

    S(k)=lim_(j->infty) S_j in Z_3^x,
    Z(y,k)=y-S(k),
    S(k)=2^(-k_1) (1+3 S(shift k)).

For a tail after j, write S^(j)=S(shift^j k). Then

    Z = Z_j - 3^j 2^(-A_j) S^(j),
    v3(Z-Z_j)=j,                          (1)
    x_j = 2^A_j Z/3^j + S^(j) in Q_3.     (2)

In particular, if y is a ternary root (odd, divisible by 3), Z is a
unit and every nonempty backward prefix has v3(x_j)=-j by (2).
Debt in the ternary place is retained under the binary-legal inverse.
The normalized coordinates converge in Q_3; they are not a 2-adic
limit: v2(Z_j)=-A_j (because x_j is odd in Z_2), hence unbounded
2-adic norm. Distinguish the retained binary word and unnormalized
odd rail from its ternary normalization.

### RN-47 — full-range theorem, bounded digit compiler, infinite fibers

**Theorem.** The image of S over streams with every k_i in
{2,3,4,5,6,7} is exactly Z_3^x. Each unit has at least continuum
many distinct streams already in that bounded alphabet. This also
gives the full range over all legal infinite whole-block words.

Proof: Let u in Z_3^x. We require

    u'=(2^k u-1)/3 in Z_3^x.

The six exponents 2..7 cover the six units modulo 9 exactly once;
indeed 2 has order 6 modulo 9. Of the three exponents having
2^k u=1 mod3, exactly one has 2^k u=1 mod9. The other two give
v3(2^k u-1)=1. Either is admissible. Iterate with residual u'.
After j choices,

    u=S_j+3^j 2^(-A_j) u_j,  u_j in Z_3^x.

The error has exact valuation j, proving S=u. Every residual has
two choices and two distinct sequences are different marks, giving
an injection of all infinite binary sequences into the fiber. The
alphabet is finite, so no larger cardinality is possible. QED.

Adding multiples of 6 to any chosen gap preserves the current
mod-9 criterion; recompile the subsequent residual. Therefore
every u also admits streams with arbitrary prescribed finite lower
bounds on each gap, in particular arbitrarily large first gaps.
This assertion does not hold if the *subsequent* original word is
frozen.

The map y-S has exact range y-Z_3^x for an arbitrary fixed y.
For every ternary root y the image is the same set Z_3^x, including
for y<0. When y>=1 all inverse states with k>=2 remain positive real
rationals; when y<=-1 they remain negative. Thus even signed
rational legality and positivity do not separate the projected
unit ranges of distinct positive roots.

### RN-48 — exact annuli of finite marked histories

Fix a finite inverse gap prefix w of length j, with A_j,S_j,Z_j
as above. Among admissible continuations, the exact images are

    S(w followed by tail) = S_j + 3^j Z_3^x,
    Z(y,w followed by tail) = Z_j + 3^j Z_3^x.

Indeed the tail sum runs over all units (RN-47) and 2^(-A_j) is a
unit. The signs are immaterial for the unit set. These are annuli,
not balls: v3(Z-Z_j)=j, with two residue classes modulo 3^(j+1).
If a whole-block prefix is prescribed, choose all future gaps >=2,
so the next block starts correctly and the equality still holds.
The inverse sections for distinct marks may have identical images;
the projection forgets the exponent word even at infinite precision.

### RN-49 — integral lifetime and exact return gate

Take y an odd integer and let L=v3(Z), with L=infinity if Z=0.
Since Z in Z_3, L is nonnegative. Then

    x_j in Z   iff   j<=L;
    v3(x_j)=0             when j<L;
    v3(x_j)=L-j           when j>L.        (3)

At j=L finite, x_L is integral with possibly positive ternary
valuation; it is a root iff

    S^(L) = -2^A_L Z/3^L mod3.             (4)

Proof: every x_j is in Z[1/3] and odd in Z_2. Integrality is therefore
v3(x_j)>=0. Equation (2), with a unit tail, gives (3) and at j=L
the sum of two ternary units gives (4). This covers j=0, too.
For positive y, all inverse states up to L are actual positive odd
integers (inductively an inverse positive integer is >=1). For
negative y they are negative. For j>L the fractional history never
returns to the integer carrier. In particular a ternary root has
L=0: its root obstruction is not removed by completing at 3.
When Z=0 the stream is an infinite genuine inverse integer history;
all states have v3=0. This is possible from every ternary unit
endpoint, not from a ternary root.

For fixed y a unit, every Z of valuation L>=1, and Z=0, is attained
(RN-47, since y-Z is a unit). Thus every integral lifetime occurs.
Among units Z, admissibility additionally requires y-Z to be a unit.
For a specified finite inverse word, the gate is equivalent to the
finite congruence 3^j | (2^A_j y - 2^A_j S_j), whose second term is
integer. Equation (3) is its infinite marked-boundary realization.
No additional approximation or ergodic hypothesis is used.

### RN-50 — terminal orientation compiler and shell alias theorem

Let y be a positive odd ternary unit and fix ANY Z with
L=v3(Z) finite and >=1. There are bounded-alphabet histories with
that exact Z whose last integral state x_L is a ternary root, and
others whose x_L is a unit. For the first L-1 steps compile
u=y-Z by RN-47. At that stage

    x_(L-1)-u_(L-1) = 2^A_(L-1) Z/3^(L-1)

has exact valuation 1. The two are congruent mod3 but not mod9.
Among the two admissible exponent classes mod6 for u_(L-1),
exactly one satisfies 2^k x_(L-1)=1 mod9. This makes x_L a root;
the other makes it a unit. Compile the remaining residual
without restriction. The construction uses only gaps 2..7.
Adding 6t (t>=0) to the last chosen gap, then recompiling its
tail, provides infinitely many distinct positive root sources of
the same length and same exact boundary Z, as x_(L-1)>0.
The orientations certify different root labels, not different
global convergence verdicts: all these sources end at y.

Conversely fix ANY authenticated finite inverse prefix from y to
a ternary root n=x_j, j>=1. The boundary image of all its infinite
extensions is exactly

    Z = 3^j 2^(-A_j) (n-S^(j))
    image = 3^j Z_3^x.                     (5)

This follows because subtracting a unit from a multiple of 3
permutes the units, and the tail has full image. The shell knows
the odd-return depth but neither its binary clock A_j nor its
source n. This is an exact alias even at infinite precision.
Example: endpoint y=1, gaps 6 and 12 give distinct positive
roots 21 and 1365; each has the entire shell 3 Z_3^x. The gap 2
gives x_1=1 (unit); choosing an appropriate continuation can also
produce Z of valuation one. A boundary-only assertion of source
identity or terminal root orientation is therefore REFUTED.
For the connection problem, a projection can identify different
marked sources and hide whether a target source was represented.

### RN-51 — reference boundary entropy (not a selected-source law)

Declare a reference law: independent uniform k_i in {2,...,7}.
For each m>=1, the exact histogram of S_m mod3^m is uniform over
the 2*3^(m-1) units. Every residue has exactly 3*2^(m-1)
length-m words mapping to it.

Proof: the first m-1 residuals must each remain units (otherwise
the next term cannot match); the mod9 compiler gives two choices
at each such step. The final exponent merely needs mod3 agreement,
which gives three choices. This works with any representative of
the target residue. Total count is 6^m. The infinite S has Haar
probability on the unit group, by matching each finite residue
partition. For the finite word W and visible residue U,

    H(W)=m log 6,
    H(U)=log 2+(m-1) log 3,
    H(W|U)=log 3+(m-1) log 2.

In bits, the unresolved word entropy grows by one bit per
odd activation. This is an explicit Oily-Macaroni ledger for a
declared projection/reference, not a claim about the entropy of a
fixed actual orbit or a universal source-conditioned bound.
The deterministic fibers of RN-47/50 are stronger than this
reference-law average for the nonidentification statement.

### RN-52 — simultaneous real boundary and normalization firewall

If all k_i>=2, the same rational partial sums converge in R:

    0<S_R<=sum_(i>=1)3^(i-1)/4^i=1,
    Z_R=y-S_R.

For y>1, Z_R>=y-1>0 and the real positive x_j>=
(4/3)^j (y-1), since y-S_j>=y-1. Yet for y a ternary unit
one can impose Z_3=0 by RN-47, obtaining infinite *integer*
ancestors. There is no conflict: this is backward growth, and
every such ancestor has a finite forward path to the chosen y.
For y=1, choosing k_1>=3 makes S_R<=1/2 and gives strictly
positive Z_R even when Z_3=0. Arbitrarily large first gaps with
recompiled tails give S_R<=2^(2-k_1), so every fixed ternary
boundary fiber can approach S_R=0 along real coordinates.

Thus the place-dependent boundary is genuinely a product
coordinate, not one scalar with a common analytic limit:

    (Z_R, Z_3; retained word, y)

with Z_j divergent in Q_2 norm. There is no continuous identity
extension from the binary completion to the ternary completion:
integers 2^(2m) tend to 0 in Z_2 but equal 1 mod3. Retain the
rational arithmetic coordinates and their marks instead of
postulating a cross-place evaluation map. Separate the real
height, 3-adic integrality, 2-adic legality, and finite source
identity in the CUCC record.

### RN-53 — finite connecting geometry as a source-marked BVP

Fix a specific positive odd ternary root n, and target y=1.
A certificate consists of a finite inverse gap word w of length j,
an optional infinite legal continuation, and the SAME source n:

    2^A_j (y-S_j) = 3^j n;
    v3(Z)=j (automatically for a root);
    x_j=n with all exact marked transitions.

The finite equality alone suffices: all intermediate x_i are actual
positive odd integers because the forward replay from n has the
specified gaps by RN-46. Equivalently, the full tail boundary
identity is

    Z = 3^j 2^(-A_j) (n-S^(j)),

with S^(j) computed on the same continuation, not independently
selected. The complete marked boundary condition is therefore
equivalent to an authenticated finite path to y. One may always
extend a finite gap path with gaps >=2; if using whole blocks,
require the cut to be an actual block boundary. A finite prefix
ending at y=1 can be completed to such a forward block boundary
by more trivial 1->1 steps when needed.

The universal marked coverage assertion for y=1 is equivalent
to positive Collatz: ternary roots are a subset; conversely every
positive odd ternary unit m has a positive ternary-root ancestor
I_k(m) by solving 2^k m=1 mod9 with k>=1 (one exponent class mod6).
If all roots reach 1 then m does, and even starts reduce to odd.
This equivalence is a precise target, *not a proof*.

What has been discharged:
* binary-legal history -> all possible ternary boundaries;
* boundary valuation -> complete inverse integer-lifetime ledger;
* known oriented mark -> exact root/source and finite replay;
* unmarked boundary -> source coverage is refuted as an inference,
  even with all ternary digits and with a known target/depth.

What remains OPEN: prove that every specified positive root is
represented by one of the marked cylinders for y=1, or construct
an actual common-future certificate via the RN-09/RN-45 mechanisms.
The entire unit image for y a root is not evidence of such a path;
the image for y=1 contains all nonzero shells irrespective of
which roots occur. Claiming coverage from surjectivity onto shells
would therefore be circular. RN-51 gives a reference overlap
ledger, not a way to replace the missing selected-source estimate.

Next discriminator: hold out n, fix its actual source mark, and
bound the cost of producing a finite w satisfying the exact
identity rather than a congruence. A candidate method must
distinguish (i) correct source and literal replay; (ii) root
aliases such as 21 vs 1365; (iii) positive/negative and fractional
rational transport; (iv) same shell with a terminal unit. An
arbitrary-precision shell hit without the correct source remains
AMBIGUOUS. A global proof must control an unbounded index/height
or exhibit a well-founded rank on unresolved sources; no such
control is claimed here.

Fellowship: Frodo = forward literal source and chronology; Sam =
ordered inverse gaps and residues; Smeagol = ternary completion
and shell projection; Gandalf = integral lifetime, source equality,
and finite replay; Gollum = unmarked aliases plus false transfer
of reference entropy. CUCC is the jointly authenticated record,
not an extra independent causal witness.

### RN-54 — conditional whole-block geometry in every boundary shell

Strengthen RN-50: fix any positive odd ternary-unit y, any exact
Z in 3^L Z_3^x with finite L>=1, and a prescribed final root growth
grade r in 1..L. Then there are infinitely many marked whole-block
histories with that SAME boundary Z, last integral odd-return depth L,
a positive ternary root n=x_L, and v2(n+1)=r. In particular r>=2
puts the root in the 3 mod12 lane. This is a simultaneous boundary
and finite geometry existence theorem, but its source is compiled,
NOT a specified input n.

Proof: use RN-47 to compile the first h=L-r gaps with k>=2,
retaining both x_h and the unit residual u_h. By RN-49 x_h is a
positive ternary unit. Their difference has valuation r:
x_h-u_h=2^A_h Z/3^h. Now choose s>=1 in the single exponent class

    2^s x_h = 3^r (2^(-r) mod3) - 1 mod3^(r+1).

Such a class exists since 2 generates the units modulo 3^(r+1)
(RN-05, by elementary order lifting). Append the backward gap
word (s+1,1,...,1) of length r. Its endpoint is

    n=2^r (2^s x_h+1)/3^r -1.

The quotient q=(2^s x_h+1)/3^r is positive odd integral and is
congruent to 2^(-r) mod3. Hence n is positive, divisible by 3, and has
v2(n+1)=r. Literal forward replay of the block gives x_h.
The intermediate backward states are positive integer units:
all except n are proper odd forward returns of n. At each t<r
of this block the residual difference has valuation r-t>=1,
and the corresponding residual is therefore a unit. At t=r
the difference has valuation zero, and since n is a ternary
root the new residual is a unit as well. RN-47 compiles its
infinite tail with all gaps >=2; this gives precisely Z.
The prefix h and final block join legally (each block starts
with a gap >=2). This proves existence for all r stated.

The freedom to add positive multiples of 2*3^r to s leaves all
these facts unchanged (recompile the tail). It produces
unbounded real n, while in Z_2 the roots converge to

    n_* = 2^r/3^r - 1,

because v2(n-n_*)=r+s. This binary boundary pole is not itself
an integral root: it is nonintegral rational with v3(n_*)=-r.
Thus at a single fixed normalized ternary boundary, source
geometry has arbitrarily large real height and an exact binary
accumulation point with nonzero ternary denominator debt.
This is a precise version of visibility differing across places.
Its quantifiers are important: we construct infinitely many
sources in the shell, not every source in the shell's growth
grade. No inference of global source coverage is justified.

## Reproduction / claim status

Run python3 boundary_probe.py from this directory (stdlib only).
See [boundary receipt](BOUNDARY_RECEIPT.md). RN-46--52 and RN-54 are local
exact theorems within the declared model; RN-53 is an equivalence
and open coverage target. All finite results are scoped to the
executed probes. No claim of global termination, spectral gap,
physical adelic coupling, or selected-source Haar law.
