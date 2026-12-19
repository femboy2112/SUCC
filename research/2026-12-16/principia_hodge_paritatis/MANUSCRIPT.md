# PRINCIPIA HODGE PARITATIS
## Parity-gated affine holonomy, arithmetic Hodge torsion, and braided cycle rigidity

2026-12-16 · authenticated draft PR #934 parent
`9969708741c8dc1da95605161d5696464e7faa7e` (tree
`ad27a27d4d1de6442d59e202dd5e1a33946b154f`).
COLLATZ_PROVED: NO. RH_PROVED: NO.

### Frontier and steelman

User cue: the activating wavefront develops branching causal
rail loops; parity is load-bearing as a causal shape; RH is to
categories as Collatz is to braided categories. The strongest
concrete reading is to distinguish a phase-flat transport cycle,
an affine loop with nontrivial holonomy, and a loop whose **entire
integer and parity-selected history** is authenticated. Derive
the natural connection and integer edge operator from the actual
shortcut map, not a freely chosen positive operator. Find an
explicit categorical braiding, then try to falsify its descent to
the native integer gates. Acceptance: exact graph rigidity, a
quantitative Hodge stress formula, integral torsion accounting,
and a nontrivial braid obstruction with independently checked
finite controls.

Depend on [RM-06](../principia_renormalisationis_multiclock/MANUSCRIPT.md),
[CV-01–03](../principia_causalis_variationalis/MANUSCRIPT.md),
[PY-02/03](../../2026-12-14/principia_pyramidis/THEOREMS.md),
[CY-04/06](../../2026-12-14/principia_cyclorum/THEOREMS.md),
[OR-03–05](../../2026-12-14/principia_orbitarum/THEOREMS.md),
and [the decoder ring](../../2026-12-12/principia_diagonalis/CYCLOTOMIC_DECODER_RINGS.md).
The periodic rational root, single-cycle integral cokernel,
offset rotation/repetition and adjacent exchange torsion are
already established in those packets and have classical
Böhm–Sontacchi/Lagarias antecedents. They are recovered,
not claimed as new. The use of Hurwitz braid moves is also
standard; see [Fu Liu's exposition of the product-preserving
Hurwitz action](https://www.math.ucdavis.edu/~fuliu/talks/p-Hurwitz.pdf).
The new work is the joint graph extension, complete bouquet
stress, short closed-loop graph criterion, and full-twist
denominator theorem for the actual parity-compatible cycles.
No independent author claim or universal Collatz/RH claim.

## HP-01 — Native discrete affine connection and Hodge complex
**PROVED LOCAL**, on a finite connected directed marked multigraph.

Let T_b(x)=(3^b x+b)/2 for b=0,1. Its native domain on
the positive integers is the parity gate x≡b (mod 2).
The affine extensions act on Q, with connection label
g_e=T_{b_e} for a directed edge e:u→v. Its inverse is
used on a reverse traversal of this mathematical transport
graph; this does not assert both traversals are available as
forward Collatz dynamics. The connection on oriented walks is
the ordered composition, not an unordered product of prime
lengths. A gauge change by an invertible affine chart at each
vertex conjugates based holonomy, and transforms all gates
with the charts. Keeping fixed integer gate charts is an
additional requirement.

Define the **integer twisted incidence** and forcing

\[
 (D x)_e=2x_v-3^{b_e}x_u,\qquad
 \beta_e=b_e.
\]

This integer normalization follows directly from clearing the
single shortcut division. It includes self-loops (both
coefficients in the same column) and parallel marks separately.
The authentication equations are D x=β, x∈Z_{>0}^V.
Their mod2 reductions give x_u≡b_e (mod2) automatically;
therefore all native parity gates follow from integral solution
of the edge equations. Conversely every authenticated path
assignment satisfies them. This is an exact typed equivalence.

With a declared positive diagonal edge metric W (unit counting
weights are used throughout the probes), define

\[
 E(x)=\|W^{1/2}(D x-\beta)\|^2,
 \quad M=D^*W D,\quad A=D^*.
\]

The metric is the variation of the actual marked affine
equations, not a physically derived probability law or the
Weil Hodge metric. For potentials x, D is the native forward
difference and D* is the adjoint vertex-injection constraint
(CV-02 analogy). On the real Hilbert spaces let
B=W^(1/2)D, y=W^(1/2)β. The least-squares stress is

\[
 \mathcal E_{\mathbb R}
 =\|(I-BB^+)y\|^2
 =\|\Pi_{\ker B^*}y\|^2.
\]

Proof: the finite-dimensional orthogonal decomposition into
im B and ker B* and least-squares projection. For current
conservation the weighted cycle projector is exactly the
CV-03 construction with this distinct D. This is a Hodge
complex C^0→C^1 (no 2-cells specified); the cycle dimension is
E−rank D, not automatically the untwisted E−V+1. If weights
are unit, the integral analogue is the module

\[
 \boxed{H^1_{\mathbb Z}(G;D)=\mathbb Z^E/D\mathbb Z^V.}
\]

This name is a definition of the two-term cochain cokernel.
Its class [β] must vanish for integral closure; positivity
of the solution is separate. Tensor with R (here the real
numbers) retains the free obstruction and kills its torsion.
In particular one directed periodic word has square invertible
D; its real cycle stress is always zero, whether or not its
integral torsion obstructs authentication. Thus real Hodge
coercivity/vanishing alone cannot prove Collatz integer closure.

Hostile examples: one cycle 100 has exact states
1/5→4/5→2/5→1/5, zero real stress, integral cokernel Z/5.
This is a positive rational cycle, not a positive integer
counterexample. On a tree with a root and both an even and odd
outgoing edge the real equations have solutions, but reduction
mod2 forces contradictory gates; Smith factors are 1,2.
This demonstrates why the localized slope-carrier alone is
insufficient on arbitrary graphs.

## HP-02 — Spanning-tree holonomy and arithmetic obstruction
**PROVED LOCAL**, arbitrary connected finite marked graph.

Use the coefficient ring R_6=Z[1/6], where the linear slopes
of each forward/reverse edge are units. Choose a spanning
tree and a root 0; compose along tree paths to give
x_v=A_v t+B_v with t=x_0, A_v a unit, B_v∈R_6. Tree edges
are solved by construction. For every non-tree edge e:u→v
define

\[
 d_e=2A_v-3^{b_e}A_u,\qquad
 c_e=b_e-2B_v+3^{b_e}B_u.
\]

The remaining equations are d_e t=c_e. These are exactly
the loop fixed-point equations obtained by comparing the
two routes to the head, multiplied by a unit. Choose all
r=E−V+1 non-tree edges. Gaussian elimination using the tree
pivot coefficients 2 or 3^b (units) proves the **module
equivalence** over R_6:

\[
 \operatorname{coker}_{R_6}D
 \simeq R_6^r/R_6 d.
\]

For clarity: recursively remove tree leaf variables from
the tree rows and all other rows; each removal uses a unit
pivot and elementary row/column operations, leaving a single
root variable with the displayed chord column. The forcing
column on the chords is c. With d=0, the cokernel is free
R_6^r and real solvability is precisely c=0. With d≠0,
let g≥1 be the gcd of the d_e in R_6, normalized to a positive
integer coprime to 6 (clear 2,3 denominators and ignore
2,3 factors). Bezout row operations on this single column
give

\[
 \boxed{
 \operatorname{coker}_{R_6}D
 \simeq R_6^{r-1}\oplus R_6/(g).
 }
\]

Hence the real obstruction is the compatibility of loop
fixed points:
d_e c_f-d_f c_e=0 for all pairs (if d≠0).
In that case t=c_e/d_e is unique. Choose Bezout coefficients
λ_e∈R_6 with Σ λ_e d_e=g, and set ζ=Σ λ_e c_e=g t.
The torsion class is ζ mod g, using R_6/(g)≅Z/gZ.
It vanishes exactly when t∈R_6. This is independent of the
Bezout choices under real compatibility. At g=1 the torsion
is zero. At d=0 and c=0 any root t∈R_6 solves the localized
system; further integer and positivity gates still apply.

Equivalently if H_e(x)=a_e x+b_e are based affine holonomies
at the root (not the edge coefficients), the commutator is

\[
 H_e H_f H_e^{-1}H_f^{-1}:x\mapsto x+
 (a_e-1)b_f-(a_f-1)b_e.
\]

It follows by subtracting the intercepts of H_e H_f and
H_f H_e, which have identical slope. If at least one a_e≠1,
pairwise commutators trivial iff all loops have the same
fixed point. Indeed a nonflat map has one fixed point, and
any commuting affine map preserves it. If all a_e=1,
commutativity alone is blind: all translations commute,
but a nonzero translation has no fixed point. That
flat-slope sector must separately require all b_e=0.
Thus a **mixed affine curvature** is load-bearing even when
the multiplicative group commutes.

This construction captures real/free stress and torsion
separately; it is not an imported identity with RH.

## HP-03 — Strongly connected integer graph rigidity
**PROVED LOCAL**, with a nonempty connected directed graph
that is strongly connected and has an outgoing edge at
each vertex (self-loop included).

Modulo 2, D x=0 implies x_u=0 for every tail, hence D has
full column rank mod2. Consequently D has full column rank
over Q and any real solution of D x=β is unique and rational.
Its denominators cannot have 2-primary content: otherwise
multiply by a minimal power of 2 making every coordinate
2-integral, reduce mod2, and get a nonzero vector in the
kernel. If at least one edge is odd, then mod3 the homogeneous
odd edge forces its head to zero; along any directed path
an even edge propagates zero and an odd edge forces the head
to zero. Strong connectivity then gives full column rank mod3.
The same argument excludes 3-primary denominators of a
compatible solution. Equivalently no Smith invariant can
have a factor 2, or 3 under the odd-edge hypothesis.

Combining this with HP-02 and uniqueness of the Smith factors,
for a strongly connected graph with an odd edge,

\[
 \boxed{
 H^1_{\mathbb Z}(G;D)
 \simeq \mathbb Z^{r-1}\oplus\mathbb Z/g\mathbb Z.
 }
\]

There is exactly one possible nontrivial torsion invariant,
supported away from 2 and 3. This extends OR-03 from an
individual directed cycle to interactions among arbitrary
strongly connected marked rails. The rational solution
automatically obeys its labels in Z_2. At each vertex, two
different outgoing parity marks would demand different
reductions mod2, so **no real solution exists** in that case.
This stronger statement requires the strongly connected
(or full mod2 rank) hypothesis; the tree example in HP-01
shows why the unrestricted assertion is false.

If a solution exists, vertices with equal anchor are
identified; outgoing target anchors are then unique because
T is deterministic on Q∩Z_2. The finite quotient is strongly
connected, so it is a single directed periodic orbit. Any
positive integer solution is thus an authenticated cycle
with all apparent branching collapsed to duplicates of the
same state, not a genuinely bifurcating positive cycle.
It is not a proof that the only cycle is 1↔2.

**Finite closed-word test and torsion winding gcd.**
For a fixed root, choose a directed out-arborescence P_v
(root→v, length≤V−1) and directed return paths R_v
(v→root, length≤V−1). Use the nonempty words
P_v R_v and P_u e R_v for every edge e:u→v. Their
lengths are ≤2V−1. Every forward nonempty word w gives the
affine map T_w(x)=(3^k x+c_w)/2^n and unique fixed point
x_w=c_w/(2^n−3^k); original OR-03/Y-PY proof applies.
A graph solution forces every test word to have the same
fixed point. Conversely if all these points agree at t,
the equality T_{R_v} T_{P_v}(t)=t=
T_{R_v} T_e T_{P_u}(t), including the identity for the empty
root path, and injectivity of the return map force every
edge equation. Thus the bounded witnesses characterize
real graph compatibility, no unbounded path enumeration.

For torsion, compare the slopes of P_u e R_v and P_v R_v.
Their difference is ±(A(R_v)/2)d_e, a unit times the chord
coefficient. Conversely any closed-walk slope minus one
is in the ideal generated by the d_e: along a path replace
each edge slope times its tree coefficient by the head
coefficient modulo that ideal, and telescope. Therefore

\[
 \boxed{g=\gcd_{W\ \text{in finite test bank}}
 |2^{|W|}-3^{\#1(W)}|,}
\]

with 2,3 factors removed when needed; with an odd edge in
the strongly connected graph the gcd already has no such
factors. Empty words contribute zero if retained. This
finite bank generates the same ideal as **all** closed
directed walks rooted at 0. Hence a denominator prime
in a compatible strongly connected graph must resonate
with all its closed homogeneous windings, not just one.

If [β] has nonzero free part, no real solution. Otherwise
the localized torsion test of HP-02 is decisive on the
strong graph: t in R_6 and the automatic 2-,3-integrality
force every anchor to be integral. Check positivity
separately. The full finite character projector on the
actual residue ζ in Z/gZ is

\[
 \frac1g\sum_{h=0}^{g-1}e^{2\pi i h\zeta/g}
 =\mathbf 1_{\zeta=0\bmod g}.
\]

This extends the OR-04 cyclic projector to a compatible
graph. It tests rather than proves the required residue
vanishing. The data determining the obstruction are
source-owned; one cannot replace the full character bank
by a few wavelengths without paying the missing information.

A further purely real lower bound: if D has full column
rank and is inconsistent, for counting weights its Gram
determinants obey
det([D β]^*[D β])=det(D^*D) E_R.
The lhs is a positive integer (Cauchy–Binet), so
E_R≥1/det(D^*D). This is exact but not uniform over expanding
graphs.

## HP-04 — Shared-root loops, holonomy and quantitative Hodge stress
**PROVED LOCAL**; first exact rigidity of a two-loop junction.

For two nonempty forward words w,v (chronological), put
n=|w|, m=|v|,
D=2^n−3^k, E=2^m−3^l, and c=c_w,d=c_v.
Every word has nonunit slope (unique factorization), and an
affine fixed point x_w=c/D in Z_2 with its repeated word as
parity itinerary (CY-04). Therefore x_w=x_v iff the two
periodic infinite words coincide. This is equivalent to
wv=vw: if their periodic sequences agree on the first n+m
symbols, read that prefix as wv and as vw. Conversely
commuting nonempty words are powers of a common word:
remove the shorter as a prefix of the longer in the equality
wv=vw and induct on total length; equal lengths imply equality.
Their infinite repeats then match. We obtain the exact gate

\[
 \boxed{\text{shared-root compatibility}\iff
 x_w=x_v\iff wv=vw\iff
 [T_w,T_v]=\mathrm{id}.}
\]

The last equivalence uses the common-fixed-point criterion
of HP-02, since both slopes differ from 1. Note product
order of maps is reversed relative to chronological concatenation,
but commutativity is invariant under reversing the convention.

For the declared map commutator
[T_w,T_v]=T_w T_v (T_v T_w)^(-1), its translation is

\[
 \boxed{\Delta_{w,v}=(c E-d D)/2^{n+m}.}
\]

Set Ξ=c E-d D. If repeated parities first disagree at bit j,
the two actual 2-adic fixed anchors follow the same prefix
until then. Each same-branch step divides the difference by
2 times a 2-adic unit; at the first mismatch the difference
is odd. Hence

\[
 \boxed{v_2(\Xi)=j,\quad v_2(\Delta_{w,v})=j-n-m.}
\]

The denominators D,E are odd. A mismatch occurs at j<n+m
when the words do not commute, by the prefix argument.
Thus the noncommuting holonomy carries the exact first
bifurcation depth. This goes beyond the adjacent swap
formula: it compares arbitrary periodic words, including
different lengths and weights.

**Native quantitative stress.** Model a bouquet of separate
oriented word cycles meeting only at their common root
(don't double-count shared interior edges of general graphs).
For fixed real root t allow residual edge errors
r_i=2x_{i+1}−3^{b_i}x_i−b_i; let ℓ_i=2^i 3^(#ones after i).
Closing x_n=t is equivalent to
ℓ·r=D t−c, by exact path recurrence. Every residual vector
satisfying that scalar equation reconstructs a unique sequence
of interior x_i. With positive edge weights W_w, Cauchy–Schwarz
gives the exact minimum residual energy conditional on t:

\[
 E_w(t)=\frac{(D t-c)^2}{L_w},\qquad
 L_w=\ell^*W_w^{-1}\ell.
\]

The minimizing residual is (D t−c)W_w^-1 ℓ/L_w, so
equality is constructive. This is the affine analogue of
the CV variational shrinkwrap, with a native forced circulation.

For multiple loops let κ_w=D_w²/L_w. Minimizing the sum over
the common root gives the weighted anchor average
\bar x=Σκ_w x_w/Σκ_w and

\[
 \mathcal E_{\rm bouquet}=
 \frac{\sum_{w<v}\kappa_w\kappa_v|x_w-x_v|^2}
 {\sum_w\kappa_w}.
\]

In particular two loops with counting edge weights satisfy

\[
 \boxed{
 \mathcal E_{w,v}=\frac{(c E-d D)^2}{D^2 L_v+E^2 L_w}
 =\frac{2^{2(n+m)}|\Delta_{w,v}|^2}{D^2 L_v+E^2 L_w}.
 }
\]

The source-derived **real Hodge stress is the squared affine
commutator, with the actual causal compliance denominator**.
It vanishes precisely for the commuting/repeated-word sector.
The curvature numerator records first parity mismatch by its
valuation. There is a genuinely new rigidity constraint here;
neither single-cycle torsion nor a pure winding phase gives
the junction stress. General graphs with shared edges require
HP-01 projection or HP-02 elimination rather than summing
independent bouquet energies.

Hostile bound (no uniform real gap): words w=10^(n−1) and
v=010^(n−2), n≥2, first bits different. Their offsets are
1 and 2, both D=2^n−3, and counting L_w=(4^n−1)/3,
L_v=L_w+8. Thus

\[
 \mathcal E_{w,v}=\frac{1}{2(4^n-1)/3+8}
 \longrightarrow0.
\]

The positive rational roots approach zero, so this is a
counterexample to uniform coercivity of the **relaxed graph
models**, not a family of positive integer cycles. At the
shared root the two outgoing gates disagree, so every integer
assignment has at least one odd residual, and counting
integer residual energy ≥1. This exposes the integral parity
constraint that the arbitrarily small real energy conceals.

## HP-05 — A genuine affine braid category, not a metaphor
**PROVED LOCAL MODEL**, no claim that RH is identified with
a category or Collatz with a canonical braided category.

The ambient affine group generated by T0 and T1 is

\[
 G=\mathbb Z[1/6]\rtimes\langle 2,3\rangle.
\]

Every coefficient lies in this group. The commutator of
T1 and T0 is translation 1/4 (RM-06, declared composition);
conjugation by their powers multiplies translation lengths
by 2^i3^j because slopes generate the subgroup. Consequently
all translations in Z[1/6] occur; subtracting the translation
from T1 gives scaling 3/2, completing the generators of
the asserted semidirect product. The additive translations
are exactly the commutator subgroup: the slope quotient is
abelian, and conjugating translation t by scaling 1/2
and taking the commutator realizes translation −t/2 for
all t. Thus the homogeneous clock retains the abelianization,
and the affine offset is genuinely additional information.

The standard Hurwitz exchange on the unrestricted group is

\[
 \boxed{\mathcal R(g,h)=(h,h^{-1}gh).}
\]

Its inverse is (g,h)↦(g h g^-1,g). It preserves the product
g h with rightmost map applied first. Both triple exchanges
R_12 R_23 R_12 and R_23 R_12 R_23 (applied in chronological
order) yield
(k,k^-1 h k,k^-1 h^-1 g h k), so the braid relation holds.
The two pure translations in the Euler flat carrier commute,
giving ordinary symmetric exchange on those conjugation
labels. The full affine group is not abelian.

One explicit **braided monoidal category**: objects are
G-graded sets with a right G action satisfying
grade(x·h)=h^-1 grade(x) h. Morphisms preserve grade and
action. Tensor is cartesian product with multiplied grades
and diagonal action; unit is the singleton grade identity.
For homogeneous x,y define
β(x,y)=(y,x·grade(y)).
This is grade preserving (multiply the new grades), natural
and equivariant; its inverse sends (y,x') to
(x'·grade(y)^-1,y). The first hexagon is the group action
law x·(h k)=(x·h)·k; the other is the diagonal action
on the tensor of the two crossed objects. Taking G itself
with conjugation right action realizes the stated Hurwitz
exchange. The category is an explicit ambient construction,
not a proof that the native positive integer gates form
a braided subcategory.

**Critical native-gate counterexample.** Apply R to (T0,T1):

\[
 T_1^{-1}T_0T_1(x)=\frac x2-\frac16.
\]

For any integer x its value (3x−1)/6 is not an integer
(the numerator is −1 mod3). The total affine product is
unchanged but the factorization is no longer a sequence
of native authenticated steps. Thus the natural affine
Hurwitz braiding does not restrict to the two integer
Collatz rails. The literal maps also do not themselves
satisfy T0 T1 T0=T1 T0 T1: their slopes differ 3/8 vs9/8.
A phase-permutation exchange on fixed-count words can be
made into a flat groupoid (translation by the offset
difference telescopes), but does not repair this native
braiding failure.

## HP-06 — Full braid twist denominator rigidity
**PROVED LOCAL**, for every positive rational periodic
shortcut-Collatz word, including every possible positive
integer cycle.

Write the factorization tuple in group multiplication order
(g_1,...,g_n), reverse of chronological parity order.
Let P=g_1...g_n have affine slope a=3^k/2^n and fixed
base anchor x_0. A positive rational periodic cycle has
0<k<n and a<1: if k=0 its root is zero; if k=n the
root is −1; positivity requires 2^n−3^k>0.
Its reduced common denominator q is coprime to 6
(CY-04, recovered via the actual cyclic recurrence).

The Hurwitz rotation R_1,...,R_(n−1) moves the first factor
to last conjugated by the product of the remaining factors;
that last factor is P^-1 g_1 P. Apply the rotation n times:
the full twist simultaneously conjugates every factor by P:

\[
 \mathfrak F(g_1,\ldots,g_n)
 =(P^{-1}g_1P,\ldots,P^{-1}g_nP).
\]

P remains unchanged. Under its m-th power for any integer
m, the actual intermediate vertices in this *ambient affine
factorization* transform as

\[
 \boxed{x_i^{(m)}=x_0+a^{-m}(x_i-x_0).}
\]

Proof: each intermediate partial product is conjugated by
P^m and P^m x_0=x_0; use the affine expression for P^-m.
This is not the sequence of original native Collatz steps
after twisting. The base and total holonomy are retained.

Because the original word has both parities, some x_i−x_0
is a 2-adic unit. Also there is a transition odd→even in
the periodic word. The head of the odd edge is ≡2 mod3,
and its next even edge produces ≡1 mod3, so some
x_i−x_0 is a 3-adic unit. All differences are integral at
2 and 3 and their denominators elsewhere divide q.

For m>0, a^-m=2^(nm)/3^(km); at the 3-unit difference
the new anchor has valuation −km at 3 (its sum with
the 3-integral x_0 cannot cancel). All new denominators
divide q·3^(km), and the base anchor still has denominator
q. For m<0 use the 2-unit difference and the analogous
2-adic argument. Hence the exact least common denominator
of the intermediate anchors is

\[
 \boxed{
 Q_m=\begin{cases}
 q\,3^{km} &m>0,\\
 q&m=0,\\
 q\,2^{n|m|}&m<0.
 \end{cases}}
\]

**Integer-authentication corollary:** if q=1, no nonzero
full twist has all integral intermediate vertices, even
before the stricter native-factor parity test. The trivial
positive shortcut cycle 1↔2 gives full-twist +1 intermediate
anchor 7/3, −1 intermediate anchor 7/4, and the same
closed base 1. These are bent affine factorizations,
not new native Collatz cycles. This conclusion holds for
every hypothetical nontrivial positive cycle as well. Any
proposal demanding full braid-invariance of authenticated
native paths would therefore exclude even the known
trivial cycle. The correct ambient braid action and native
integer gates must be different levels of structure.

The theorem does NOT assert that all hypothetical cycles
must admit native full twists, so does not exclude them by
contradiction. It is a strong rigidity constraint on the
transport of a cycle under a proposed braid operation.

## HP-07 — Crucible, scope and next arrows

**Executed controls:** exact Fraction word composition and
2-adic parity itineraries for all words through length 10;
pairs through length 5 for commuting, fixed roots, and
first-mismatch valuation; actual Hurwitz triple moves on
eight affine labels; actual full twist moves through word
length 7 plus positive/negative exponents through length 10.
Direct independently assembled D^*D least-squares solves on
all 196 ordered pairs of nonempty words through length 3;
exact SymPy Smith normal forms for every cycle through length
6 and graph controls. Strongly connected three-vertex graph
factorial (216 graphs, directed ring + optional marked
reverse chords) tests rank mod2/3, finite root-word criterion,
localized gcd and Smith forms; all recorded in probe.json.
The no-uniform-gap family is exact symbolically, with finite
checkpoints. These probes validate the stated scope, not
an asymptotic Collatz claim.

| Claim | Verdict | Next decisive discriminator |
|---|---|---|
| HP-01 native twisted incidence, real Hodge vs integral class | PROVED LOCAL | arithmetic torsion survives real relaxation |
| HP-02 connected graph reduction over Z[1/6] | PROVED LOCAL | integer gates outside localized ring |
| HP-03 single cyclic torsion on strong odd graph, finite loop witness and winding gcd | PROVED LOCAL | actual selected higher-loop networks, not fictitious branching |
| HP-04 shared-root free-word rigidity, valuation and normalized bouquet stress | PROVED LOCAL | compare shared-edge stress and retained integer lattice |
| Uniform positive relaxed Hodge stress over incompatible bouquets | REFUTED | exact exponentially decaying first-bit clash family |
| HP-05 ambient braided category | PROVED LOCAL MODEL | does not restrict to integer native paths |
| HP-06 full-twist denominator law | PROVED LOCAL | full native braid invariance REFUTED even on 1↔2 |
| No nontrivial positive integer cycles / no diverging orbits | OPEN | prove [β] nonzero on every nontrivial primitive contracting word or a source-selected descent/stress bound |

The braid construction dominates a plain unordered winding
record in the declared transport and obstruction scope. It
exposes what was discarded by passing to the abelianization,
and it demonstrates an exact mismatch between coherent
factorization and integer realizability. But a single
hypothetical integer cycle could still have zero real
Hodge stress, trivial torsion, and fail every nonzero full
twist (as the known cycle does). No argument here prevents
that combination. The next load-bearing arrow is an
authenticated source law forcing nontrivial torsion or
descent in the selected **primitive** sector, rather than
insisting on braid-invariance the native gates demonstrably
do not possess.
