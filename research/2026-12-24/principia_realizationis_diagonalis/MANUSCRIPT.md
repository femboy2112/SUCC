# PRINCIPIA REALIZATIONIS DIAGONALIS
## The Cantor support, the marked source, and the rail that selects a point

Pinned parent DDI #1025 at 4d4262f971350270dbf4c96209b65dfa3eae1d29.
Source provenance: [COMPLETIONIS CP-03](../../2026-12-12/principia_completionis/README.md)
already distinguishes realized quotients from their limits; [CUCC](../../../docs/CUCC.md)
records marked reciprocal constructibility and the all-ones boundary.
[BC-0–6](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md)
provides the literal zero-origin BBP isometry, including the negative
neighbor. Main [CURRENT_FRONTIER](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md)
and [CLAIM_AUDIT](../../../docs/integration/main_xxxii/CLAIM_AUDIT.md) retain
the difference between source-specific uniqueness and unknown typicality.
No unmerged sister theorem is imported. Classical antecedents:
Cantor diagonalization and M. H. Stone, *The Theory of Representations
for Boolean Algebras*, Trans. AMS 40 (1936), 37–111,
[DOI](https://doi.org/10.2307/1989664).
The relevant Stone correspondence is also explained in
[Marcus Tressl's notes, §§2.3–3.1](https://personalpages.manchester.ac.uk/staff/marcus.tressl/papers/StoneDualityBooleanAlgebras.pdf).
We give explicit maps and proofs in the models rather than claim novelty
for these classical ingredients.

## RDD-01 — Realization as a lifting obstruction

Work in classical Set. X is a nonempty marked carrier. A sequence of
surjective finite reports q_k:X→C_k (k≥0), with surjective bonding maps
r_{lk}:C_l→C_k for l≥k, satisfies q_k=r_{lk}q_l and composition. Assume
reports jointly separate X; without separation first pass to the joint
quotient and retain its underlying source fibers. Write C=lim_k C_k,
η(x)=(q_k(x))_k. Given a coherent target t∈C, form its inverse system
of *actual source witnesses*

    W_k(t) = {x∈X : q_k(x)=t_k}.

Each W_k is nonempty, and W_{k+1}⊆W_k. Its limit is exactly
η^{-1}(t) = intersection_k W_k, by the identity-inclusion bonding maps.
Equivalently the realization problem is the fiber/pullback of η over
the point 1→C selecting t. Finite-level existence does not imply that
the pullback is inhabited. This is a failure of the inverse-limit functor
to preserve a pointwise epimorphism: the natural transformation from the
constant diagram X to (C_k) is levelwise surjective, yet its limit η
can fail surjectivity. No identification of all cones, objects or
arrows merely from pointwise surjectivity is justified.

Suppose a declared height h:X→N₀ is proper in the discrete sense
K_H={x:h(x)≤H} finite for each finite H. Then

    m_k(t)=min{h(x):x∈W_k(t)}

exists, is nondecreasing, and

    t realized  ⇔  sup_k m_k(t)<∞.                    (1)

If x realizes t then m_k≤h(x). Conversely if m_k≤H, all nested finite
sets W_k∩K_H are nonempty. Their intersection is nonempty (a descending
chain of subsets of a finite set stabilizes); separation gives a unique
x. Indeed m_k eventually equals h(x), because every other member of K_H
is excluded at some finite level. Thus the exact limit in extended
naturals is either the source height or infinity. Without properness
the forward bound need not suffice: take the binary ordinal carrier
below and h=0 everywhere. Every m_k=0 even at the all-ones virtual point.

This is a witnessed boundedness theorem, not an effective test of global
boundedness from finite values. An authenticated uniform bound H and
a separating finite aperture on K_H can provide a finite selection;
without that bound, a finite plateau is no proof of eventual stability.
It is invariant under isomorphisms of the marked systems, or mutually
cofinal finite-report recodings with a bijection of actual carriers.
If height sublevel bounds transport in both directions the boundedness
criterion is invariant; numerical costs need not be invariant.

## RDD-02 — Completion is a reflection, not a source inverse

Define a category Obs of jointly separating countable towers as above.
A morphism f:X→Y is lawful if every finite Y report q^Y_k∘f factors
through some finite X report q^X_l (l may depend on k).
This is the declared finite-information uniformity, not every continuous
map on the dense source. Identities and compositions factor by
substitution. Complete objects are those whose η is onto.

For f and a coherent t, define its completed kth coordinate by the
finite factor applied to t_l. It is independent of the chosen level:
pass to a common dominating level; equality on every source state
implies equality there by surjectivity of that report. Similarly the
result is coherent, and the construction respects identities and
composition. C is itself an object with its finite evaluation maps
surjective (the original source projects onto each C_k). Its completion
is canonically C. If Y is complete, any lawful f:X→Y extends uniquely
to a lawful map C_X→Y. Existence is the coordinate formula;
uniqueness follows from equality on the dense/source-surjective
reports using a common level for each target coordinate. Thus completion
is left adjoint (a reflector) to inclusion of complete towers; the unit
is η, and the counit on complete objects is an isomorphism.

This is the standard finite-information completion universal property.
A completion isomorphism alone cannot recover the unit's image: N₀ with
binary residues and Z₂ with those same residues have identical finite
quotient systems but different realized sources. The reflector is not
conservative: η_N is not an isomorphism although its completion is.
This is the categorical form of the missing ordinal rail.
Nothing here asserts that an arbitrary pro-isomorphism with no marked
source or lawful report transport preserves source realization.

## RDD-03 — Native ordinal inverse limits, Cantor support and selection

Take X=N₀, q_k(n)=n mod b^k, b≥2. C=Z_b := lim Z/b^k (for b
composite this notation means this inverse limit, not a field).
A coherent t has unique least representatives r_k∈[0,b^k), r_0=0,
with r_{k+1}=r_k+d_k b^k, 0≤d_k<b. The minimum witness in (1) for
h(n)=n is r_k, with full fiber

    W_k(t) = r_k + b^k N₀.

Consequently t realized iff (r_k) bounded iff eventually stable iff
(d_k) eventually zero. The full quotient/remainder is retained; r_k
alone is not a known source mark. The all-(b−1) target has r_k=b^k−1
and is −1 in Z_b, not a natural number. A finite plateau of any length
can be followed by a new nonzero digit.

For b=2 the completion is the Cantor space {0,1}^N. Its finite
cylinders are all full and each contains an injected copy of the whole
Cantor space (append any infinite suffix). The support is uncountable:
if the sequences were listed, flipping the nth bit of the nth row
would escape the list. Countably many finite histories do not imply
countably many coherent selections of histories.

The product of two such spaces is isomorphic, even homeomorphic, to
one by interleaving even and odd digits, with explicit inverse.
Binary summation maps this product continuously onto [0,1]^2; dyadic
endpoints have two possible expansions and must keep the seam label
or use a declared choice of expansion. Conversely the map
(d_i)↦Σ 2d_i/3^{i+1} injects the Cantor space into [0,1]
(first differing ternary digit dominates its subsequent tail).
In particular the real plane is uncountable; it has the same
cardinality as the Cantor space (the entire plane injects into a
countable union of squares, each encoded by a pair of digit streams
with an integer cell label, and the Cantor space embeds in a line).
This is classical, not a discovery of the plane's cardinality.
It is NOT a homeomorphism between the connected Euclidean plane and
totally disconnected Cantor space; cardinality does not measure holes
or dimension. Nor does cardinality imply an epistemic assumption.
Even the countable family of computable streams is not the whole
Cantor space. Knowing an entire support set, even exactly, is not
identical to knowing a selected point of that support.

**Support selection rail.** For any declared predicate/restriction S⊆X
the exact candidate support after level k is S∩W_k. A finite selection
is certified precisely when that intersection is a singleton, with
membership/nonemptiness and exclusion justified; the full coherent
target selects precisely the intersection over all k. Without S
every finite residue class in N₀ is infinite. Under a certified
0≤n≤H, a modulus b^k>H isolates at most one natural number, and if
a matching candidate exists it is exactly r_k. Neither a postulated
candidate nor a confidence level gives existence. On the uncountable
completion any finite *residue* transcript is compatible with
uncountably many branches; finitely many interval inequalities on
a continuum ordinarily leave a continuum unless the assumptions
force a singleton. An infinite separating family can identify a
point even when no finite subset does. Observation has to be
lawful and separating; the count of observations is not a guarantee.

**The primal section does not automatically commute.** At level k,
the canonical min section s_k(t_k)=r_k chooses j=0 in
n=r_k+b^k j. Although q_k s_k=id at each level, the two maps
s_{k+1} and s_k r_{k+1,k} into the constant source differ by
d_k b^k at target t. These sections are therefore not a compatible
family whenever a next nonzero digit activates. A single source
realizes the diagonal iff these minimum sections stabilize along that
target, i.e. commute eventually, and the carry sum is bounded.
The all-ones branch chooses j=0 at *every separate aperture* yet the
minimum witnesses never stabilize. So declaring the local primal
choice is insufficient; an actual common source or a proved height
bound is what closes the diagram. This is a candidate precise
mathematical distinction between an assumed rail and an authenticated one.

For the actual arithmetic BBP observer F, and the uniform experiment
n∈{0,...,L·2^k−1}, write n=r+2^k j (0≤j<L).
BC-4 makes y=F(r) mod 2^k a permutation of r, so (y,j) is a
bijection to the full product. The law has H(y)=k bits,
H(j|y)=log₂ L and H(n|y)=log₂ L; y alone says nothing about which
j was selected. The uniform law and the finite range are supplied
experimental assumptions. The identity follows simply from counting
the equal-sized fibers and is exact even before taking an asymptotic
limit. For an independently authenticated selected n, there is no
reason to assume its conditional law is uniform. The mark j=0
corresponds exactly to the first block, rather than being deducible
from support fullness. This is a finite entropy ledger with distinct
source and report information, not a theorem of physical entropy.

This is the precise limited reading of Leah's primal j*=0 rail:
distributed support plus the extra source-authenticated selection
condition, not an inference from support fullness to an actual point
or a statistical estimate. Main's LC-03/LC-04/RP-04 already provide a
different arithmetic uniqueness result for j=0; its selected-work
typicality inequality remains OPEN (CURRENT_FRONTIER §1.3).
Our theorem does not derive it or identify those different maps.

## RDD-04 — Stone duality and the split source/boundary extension

Let B_res be the Boolean algebra of subsets of N₀ which are unions
of congruence classes at some level. Let Fin be the ideal of finite
sets in B_mark, the Boolean algebra generated by B_res and all finite
sets. Every element has a unique presentation

    E = R △ F,   R∈B_res, F finite.

Closure follows since changing finitely many bits in either operand
changes only finitely many bits of a Boolean combination. Uniqueness:
a nonempty periodic set contains infinitely many n, so two periodic
sets with finite symmetric difference are equal. Hence the map
ρ:E↦R is a Boolean homomorphism: its output is the unique periodic
part, it is onto, and its ideal kernel is Fin. Inclusion
ι:B_res→B_mark satisfies ρι=id. Accordingly B_mark/Fin ≅ B_res is
a split quotient; this is NOT an assertion that the Boolean algebra
is a direct product.

For ultrafilters on B_res, at each finite partition exactly one class
is chosen, coherently. Conversely a coherent t defines an ultrafilter
by membership in its finite class unions. Thus its Stone space is C.
A B_mark ultrafilter either contains a singleton {n}, hence evaluates
at n, or contains no finite set and factors through ρ (finite
modifications cannot affect membership in an ultrafilter containing
all cofinite sets). The second type is indexed by t∈C. The full space

    C_mark = { (n,n):n∈N₀ } ∪ { (t,∞):t∈C }
        ⊂ C × (N₀∪{∞})

has the topology of the one-point compactification in the second
coordinate and finite residues in the first. The graph is dense:
every basic cylinder at (t,∞) contains an n in the indicated residue
class above any prescribed H. It is compact: the displayed graph
plus boundary is closed in the compact product, since all finite
second coordinates are isolated and first coordinates Hausdorff.
The clopens specified by R△F match exactly the ultrafilter topology
(the finite singleton tests and residue cylinders generate it).
The natural projection π:C_mark→C forgets height and is the Stone
dual of inclusion ι; the boundary embedding s(t)=(t,∞) is the dual
of ρ, so πs=id. Over a natural n there are **two** points, (n,n)
and (n,∞); over a nonnatural t only (t,∞). There is exactly one
continuous section: selecting (n,n) would make {n} open in C as
the preimage of the open singleton {(n,n)}, impossible because
every residue cylinder contains other points. Thus only s is
continuous, and it selects escaped boundary, not actual source.
This is a split categorical quotient with no continuous
source-preserving section. It is a strictly stronger obstruction
than uncountable cardinality alone.

Successor extends as (n,n)↦(n+1,n+1), (t,∞)↦(t+1,∞).
Continuity follows from continuous translation in C, and continuous
successor on the one-point compactification; its image omits the
isolated actual origin (0,0). In the unmarked C it is invertible.
The boundary −1→0 is NOT a path into the actual origin:
(-1,∞)→(0,∞). This exactly distinguishes the reversible analytic
clock from the rooted chronological arrow. The ordinary predecessor
partial map is not made total on the source by completing.

## RDD-05 — Exact diagonal realization rigidity and halting boundary

Return to DDI's Boolean self-test digit_a(n) of the binary ordinal clock.
For p:N₀→N₀ use V_a={digit_a(n):p(n)=a}. The two diagonal digits
h_-(a)=1−OR V_a and h_+(a)=1−AND V_a (empty OR=0, AND=1)
are uniquely realized in Z₂ irrespective of computability. By RDD-03:

- h_- is ordinal-realized iff for all sufficiently large a, some
  n in p^{-1}(a) has digit_a(n)=1.
- h_+ is ordinal-realized iff for all sufficiently large a, every
  n in p^{-1}(a) has digit_a(n)=1 (empty fiber is vacuous).
- Both realized iff eventually the fibers are nonempty and have
  the single profile {1}.

For h_- the first condition requires n≥2^a in every sufficiently
large fiber, plus the specific binary carry alignment: merely
having n≥2^a does not suffice. Countermodel p(2^{a+1})=a for a≥1,
all other n map to 0, gives each large fiber a large member with
digit_a=0. The identity p(n)=n has both diagonals all ones, whereas
the leading-position encoder ℓ(n)=floor(log₂ n) (ℓ(0)=0) has
h_-=0, h_+=1 at address 0 only; the two actual states 0 and 1 collide.
These are declared arithmetic encoders, not claim of an actual
BBP-Gamma measurement law.

**Computable bounded-fiber family.** Let M be any deterministic machine
on empty input and T∈N₀∪{∞} its first halting step. Define the total
computable encoder

    p_M(n) = ℓ(n) if M halts within ℓ(n) steps, else n.

For given a, every candidate in p_M^{-1}(a) is either n=a or in the
finite leading-position block [2^a,2^{a+1}−1] (also include 0
when a=0). Simulate only the declared bounded number of steps for
each candidate. Thus the *entire local fiber*, both Boolean profiles
and both diagonal digits are uniformly computable even without
knowing T. For a≥1 the leading block contributes only 1 values
and is occupied exactly when T≤a; the only possible 0 value comes
from n=a, present as an identity point precisely when ℓ(a)<T.
At a=0, n=0 always contributes zero and n=1 contributes one iff T=0.

Therefore, with 2^∞=∞ for these comparisons,

    h_-(a) = 1_{a<T},       h_+(a) = 1_{a<2^T}.

If M never halts both are all ones: the same virtual −1. If it
halts at T then their actual ordinal realizations are

    D_- = 2^T−1,             D_+ = 2^(2^T)−1.

Put c=2^T−1. For T≥1, ℓ(D_-)=T−1<T (at T=0, n=0 still maps to
0), so p_M(D_-)=c. For D_+, ℓ(D_+)=2^T−1=c≥T, so p_M(D_+)=c.
At coordinate c, D_- has digit 0 (including c=0) and D_+ has
digit 1. They are EXACTLY each other's oriented collision witness.
The bounds are exact, not asymptotic; the complete local profile
needs finite though potentially exponential enumeration.

Consequently no uniform algorithm, even with these total computable
encoders, bounded local witness access, and a program computing every
diagonal digit, decides ordinal realization: either decision would
decide the halting problem. This is stronger than the parent's
unbounded-fiber query control: even effective finite-fiber access
does not resolve the global question. It also makes a universal
finite uniform height budget impossible (halting times unbounded).
Realization conditional on a supplied halting bound remains
decidable for this family. No physical computation speed is claimed.

## RDD-06 — Native BBP source transport, analytic boundary and real mark

Use the original signed four-pole r(n) and U_0=0,
U_{n+1}=16U_n+r(n+1). By inherited BC-0–4 the arithmetic 2-adic
extension

    F(t)=Σ_{j≥0}16^j r(t−j)

is an isometric bijection of Z₂ with F(0)=0 and F(n)=U_n for all
n≥0. This does NOT equate rational real phase, completed π phase, or
a digit-reversal code. The paper theorem is inherited, not independently
kernel-verified here. Its finite exact modular formula uses
ceil(k/4) taps at modulus 2^k, odd rational denominators inverted
mod 2^k; all four signed lanes remain in literal r.

For coherent arithmetic state y∈Z₂, its minimum ordinal witnesses
are the unique r_k∈[0,2^k) with F(r_k)≡y mod 2^k. To lift from k to k+1
test r_k and r_k+2^k; exactly one works by isometry and permutation.
Thus r_k are consistent. Realization iff bounded r_k, equivalently
y∈F(N₀). Under the native transport the entire ordinal fiber is
r_k+2^k N₀. In every complete chronological block of 2^k consecutive
indices each source residue appears once (BC-4); under the explicitly
uniform law on that block the report entropy is k bits and support full.
This not a law for selected source centers or real π digits.
With a certified bound H<2^k the finite inverse selects r_k or
excludes all bounded actual points. This is the actual support-selection
rail in this arithmetic observer, not an assumed j*=0 BBP spectral bound.

The all-ones ordinal diagonal −1 maps to **F(−1)=−1/21**, from
BC-6, whereas the all-ones *arithmetic state* is −1 itself. They
are distinct. Neither state is U_n because each is a negative
rational and U_n≥0 as rationals, embedded injectively into Q₂.
At the first boundary, inherited F(−1)→F(0)=0 under the source
odometer; with the height mark it remains (0,∞), not the actual zero.

For all n≥1 r(n)>0 (literal numerator 120n²−89n+16>0, denominator
positive), so U_n≥(47/15)16^{n−1} and U_n strictly increases.
If a target y is supplied as an **exact rational 2-adic integer**,
membership in the realized orbit is decidable: reject a negative
rational, and for a nonnegative rational walk the increasing exact
U_n until U_n≥y; compare equality. Growth proves termination.
This depends on the symbolic rational target, not merely any digit
oracle. In contrast one can transport the uniformly computable
halting diagonals of RDD-05 through F using the finite modular
formula. Membership of those computable coherent 2-adic targets
in {U_n} is equivalent to halting, while every finite report
is realized by a real chronological index. There can be no uniform
algorithm deciding membership given arbitrary such coherent digit
programs. The arithmetic source is genuine; the adversarial
diagonal target is a constructed query, not a claimed π orbit datum.

The joint graph of original marks (F(n),U_n) in Z₂×R is closed:
any convergent sequence has bounded second coordinate and hence
bounded n; finite candidate set forces a graph point. In
Z₂×[0,+∞] the closure is precisely that graph ∪ (Z₂×{+∞}):
for any y and finite aperture choose n≡r_k mod 2^k as large as
necessary; U_n grows without bound. This is homeomorphic to
C_mark of RDD-04 via (n,n)↦(U_n,U_n in real coordinate), first
coordinate interpreted 2-adically, and (t,∞)↦(F(t),+∞).
Continuity/functoriality follows from F and the strictly monotone
proper sequence U_n on the one-point compactification. The full
real carry thus detects the escape which the arithmetic coordinate
cannot identify. For minimal witness r_k≥1,

    0 < 1/U_{r_k} ≤ (15/47)16^(1−r_k).

For virtual targets r_k→∞ this goes to zero. At t=−1,
r_k=2^k−1 and the upper bound is (15/47)16^(2−2^k).
This is a precisely declared reciprocal redshift of a real **source
mark**, not a derivation of physical vacuum, Gamma kinetic scale,
spectral decay, or actual real phase distribution. Retain winding,
rational denominator/remainder, future tail T_n and the signed poles
when coupling to real phase (BC DC-0). The graph with a real-circle
projection alone may have a much smaller or correlated boundary;
no independence/product claim is made for that phase.

## Next lamp

The established support-separation theorem buys a finite certificate
only with a truthful height or independently justified separating
restriction; the halting control forbids an unrestricted uniform
realization oracle even when all fibers are locally accessible.
For genuine source-selected analytic targets we must now derive a
source-dependent bound or explicit unbounded growth of minimum
ordinal lifts from its signed pole/Gamma and chronological marks.
That requires the actual joint support and carry, not an assumed
closure or full marginal distribution. The precise next dependency
cut is a **source-derived support-selection certificate** linking
a specified analytic target to the ordinal-lift height across
refinements; a matched false support with identical finite marginals
must fail it. This is not the existing selected-typicality or normality
inequality in disguise. No general automatic proof transformation,
topological dimension theorem, physical model, or flagship status
promotion follows.
