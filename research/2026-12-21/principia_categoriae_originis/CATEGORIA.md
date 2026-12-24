# PRINCIPIA CATEGORIAE ORIGINIS
## The origin-marked causal category and its augmentation dual

2026-12-21. Additive research child of #979 at ea72fd6ba23bbce7b9d6f8e04430f377230a0b5b.
No modification to the previous donor, main, or consolidation. This packet changes the
proof architecture, not the truth status of Collatz or pi normality.

### 0. Hole contract / dependency cut

Old observable: depth of local response (jet order), then an independently paid
height aperture. Preserve EJ-01–07 in [#979](../principia_coalescentiae_ellipticae/COALESCENCE.md);
remove the requirement that a global proof arrive by a quantitative stopping-time
or height estimate. New observable: *exact, marked, composable causal identifications*.
The success predicate is an origin-respecting descent of successor through a causal
coequalizer, or its dual through a statistical observation functional. In both cases
the augmentation is then forced. The new lamp is an intrinsic construction of the
descent, not an assumption of it. Merely postulating either descent pays no truth
debt: the theorems below prove the exact equivalences as well as the sufficiencies.

Provenance: ES-01–04 in [elliptic spectralis](../../2026-12-19/principia_elliptica_spectralis/ELLIPTIC_SOLENOID.md);
EJ-07 literal BBP and EJ-02–06 scalar jets; actual implementation
[bbp_natural_carrier.py](../../../observational_succ/bbp_natural_carrier.py) at parent;
[repo method](../../../docs/METHOD.md). This paper makes no priority claim for
coequalizers, graph homology, formal group laws, pullbacks, or empirical measures.
All novel claims here are specific constructions, exact equivalences, and adversarial
obstructions in this program; all essential algebra is proved below.

Primary-source orientation (classical ingredients, not evidence for new global
closure): J. C. Lagarias, [Acta Arithmetica 56, §2](https://matwbn.icm.edu.pl/ksiazki/aa/aa56/aa5614.pdf)
uses the actual rational parity sequence and periodic rational cycles; D. H.
Bailey, P. Borwein and S. Plouffe, [On the Rapid Computation of Various
Polylogarithmic Constants](https://ntrs.nasa.gov/api/citations/19970009337/downloads/19970009337.pdf)
(NAS-96-016), displays the exact four-pole pi series. The elementary prefix and
source-identity computations here are spelled out rather than importing typicality
from a completed local carrier. The formal-group classical ingredients are cited
and checked in EJ-01–03; no literature priority assertion is made.

Rival A: arbitrary formal jet agreement across families is the universal causal
proof mechanism. Rival B: fiberwise contact, transverse variation and genuine
source-history descent are separate. OC-04 distinguishes them with m=2; OC-05
shows that no finite atlas of fixed forward-word pairs can globalize the binary
parent relation. Rival C: origin plus unmarked affine dynamics authenticates BBP.
OC-02 kills C by an explicit gauge. The unresolved edges are source-native
recursive certificate construction (Collatz) and source-native digit transport (BBP).
They are pathway gaps; no demonstrated logical impossibility of the global goals.

### OC-01. The marked span category (PROVED)

Let the arithmetic carrier be a positive-integer lattice, or an indexed rational
lattice D^(-1)Z with D a positive integer. A raw one-parameter affine chart is
m = r + Mq with M>0, q integral in a specified interval cut out by the positive
domain. Allow singleton and empty charts. A legal elementary arrow is a span
X <- L -> Y, with the left map an injection and the right map an affine rational
map integral in the declared target lattice. Composition takes the actual fiber
product of the two middle lattices. On charts it solves a linear Diophantine
equation and intersects interval/congruence constraints. These lie again in this
class (allow empty charts). Use isomorphism classes of spans; the canonical
bijection between iterated fiber products gives associativity. Identity spans have
both legs the identity. Permit finite disjoint unions of charts if necessary.

**Marking:** retain ordered elementary arrows and source indices as a path label;
composition concatenates labels. Equality in the marked category is span
isomorphism over the arithmetic endpoints *and* identical path labels, not just
equality of projected affine maps. More formally use the free path category on
legal elementary spans, with a realization functor to their composite spans.
Thus an identity among realized endpoints is a certificate of contact, not
an erasure of distinct histories. Restrictions use pullback of the realized
spans and retain labels; one may identify charts via isomorphism over their
marked base. The category of executed elements consists of points of such charts
and realized arrows with their path labels. Actual Collatz execution is the free
forward path on the functional graph in this category; actual BBP execution
is the unique path from its specified origin in its time-indexed fibers.

For shortened Collatz T(n)=n/2 if n even and (3n+1)/2 if odd, the elementary
span is

    n = 2q+e  <- q ->  3^e q+2e,       e in {0,1}.

For e=0 require q>=1; for e=1 require q>=0. Division is a leg of a span,
not a globally permitted inverse. Preserve every branch mark and source.
No reverse execution is asserted by later taking a causal coequalizer.

For BBP use the literal pinned forcing

    r(j)=4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2)
    U_0=0, U_j=16U_(j-1)+r(j).

Let D_0=1 and D_j=lcm of the reduced denominators of r(1)..r(j).
In lattice coordinates A_j=D_j U_j the marked arrow j is

    A -> a_j A+b_j,
    a_j=16 D_j/D_(j-1),  b_j=D_j r(j).

All coefficients integral; D_j odd by the combined rational formula in the
source. Crucially this is a marked *natural-number time spine*, not a family of
independently choosable local prime states. Exact arithmetic identity recovers
the same U_j as the original machine, although its stored denominator may differ.
Both recurrence and readout are pinned. In particular A_0=0 is mandatory here;
the positive Collatz graph is not redefined to include 0 as a terminating state.

### OC-02. Why a zero seed is necessary but not self-authenticating (PROVED / REFUTED shortcut)

For an affine history x_j=a_j x_(j-1)+b_j, translate x'_j=x_j+c_j with c_0=0.
Its new forcing is b'_j=b_j+c_j-a_j c_(j-1). Recursively, for *any* sequence
b'_j in the full coordinate lattice with the same multipliers, choose
c_j=a_j c_(j-1)+b'_j-b_j. This is an isomorphism of the unmarked time-indexed
affine carrier fixing the seed. In particular choose b'_j=0 and c_j=-x_j:
every actual state becomes zero. This holds also for the integer coordinates
A_j above; no denominators or numerical precision are involved.

A seed-fixing unmarked affine isomorphism therefore cannot authenticate
arithmetic history. It can erase the entire forced signal. Insist that admissible
representation isomorphisms commute with the source marks and actual readout
(or transport the latter explicitly). Do not install Haar or a Collatz fixed
component by quotienting away the forcing. A concrete mutation control sets
b'=0, computes the same multipliers and seed, and detects the difference through
the fixed rational readout. Origin = distinguished section **and** its ordered
forcing, not merely an abstract initial object selected after the fact.

### OC-03. Elliptic realization and the arithmetic fracture (PROVED, using EJ-03)

On the good odd-prime reduction of E:y^2=x^3-x, retain its formal group and
two formal ports P,G. The realization of an integer affine map A->a A+b is

    F_(a,b)(P,G)=([a]P +_E [b]G, G).

F_(c,d) F_(a,b)=F_(ca,cb+d), by the group endomorphism laws. On scalar source
section P=[A]G the output is [aA+b]G. This is functorial on the *realized*
integer affine legs; the free marked category still remembers permutations of
labels yielding the same composite. For rational affine legs clear the declared
positive denominators, embed the resulting integral equality, and retain the
domain pullback. In particular do not invert [3] at p=3 or use good reduction
at p=2. Gaussian (1+i)^8=[16] is the inherited radix fold on the marked curve.

By EJ-03, ord_t([u](t)-[v](t))=p^(h v_p(u-v)) for distinct integers u,v,
h the formal group height. In particular u -> [u](t) is injective as *full*
formal germs (even in characteristic p). Equality of F_(a,b), tested on P=0
and G=0, implies equality of b and a as integers. This makes the realization
faithful on unmarked affine maps, not on historical words. The full vertical
Hasse jet is a faithful observation of a fixed scalar; truncations are congruence
observations, not equality of integers. For a fixed nonzero denominator d,
d(u-v)=0 in Q is equivalent to equality of the cleared integral endomorphisms.

The inverse limit of finite congruence charts alone is the profinite completion,
not the integer lattice. The arithmetic fracture restores its type:

    Z = {q in Q : q in Z_p for every prime p},
    D^(-1) Z = {q in Q : Dq in Z_p for every prime p}.

Proof: reduce Dq=A/B with B>0 and gcd(A,B)=1. If B>1 choose p|B; its negative
valuation excludes membership. Conversely an integer is integral everywhere.
Thus the rational diagonal with all local observations is a pullback, not an
arbitrary coherent family of local states. Example: the coherent residues of
-1 in all Z/2^kZ recover -1, not a positive source in the Collatz category.
A family with 2-adic component 0 and 3-adic component 1 cannot be a diagonal
rational at all (Q -> Q_2 is injective). The positive source cut is independent
of local agreement. This is an exact structural restriction, not a height estimate.

Interpretation in SUCC x FUCC ~ CUCC: SUCC records executed and marked paths;
FUCC observes formal response, carrier characters, and local completion;
the joint representation uses an actual marked diagonal/pullback. The tilde here
is a proposed architecture, not a claim of equivalence of the entire theories.
Gamma/Frobenius controls the local scalar realization as in EJ; it is not a
functor that turns a periodic finite-field point into a terminating integer.

### OC-04. Causal contact is a fiber product, not transverse jet identity (PROVED)

For a fixed parity word w=(e_0,...,e_(r-1)) on its legal cylinder,

    T^r(x) = (3^s x+B_w)/2^r, s=sum e_i,
    B_empty=0, B_(we)=3^e B_w + e 2^r.

This follows by substitution; legality at each step is an actual parity pullback.
The cylinder is a single class modulo 2^r (on Z), by induction: for the
next bit, adding 2^r to the input toggles output parity since 3^s is odd.
Intersect it with positive integers for native paths. On an affine source chart
m=r0+Mq, endpoints of fixed words from x(m),y(m) are rational affine maps.
Their contact fiber product solves one cleared equation c m+d=0:
if c=0=d, the whole common legal chart; if c=0!=d, empty;
otherwise at most one rational point, retained only if integral and legal.
These are three exact types of contact, not three confidence levels.

On any such fiber the endpoint integer labels coincide. Therefore all vertical
formal carrier Hasse derivatives coincide, simultaneously and identically,
in every good odd characteristic (OC-03). Conversely at a fixed source,
cofinal vertical jets of cleared differences in even one good characteristic
force integer equality. This gives the genuine common future; subsequent
forward labels are identical by determinism. It does NOT imply equality of
the transverse derivatives with respect to the source parameter m; the latter
are the rational affine slopes, their higher ordinary derivatives zero on a chart.
Confusing them destroys singleton contact.

Concrete whole-chart identity, m=16q+3, q>=0:

    2m-1 = 32q+5 -> 48q+8 -> 24q+4 -> 12q+2 -> 6q+1 -> 9q+2
    m    = 16q+3 -> 24q+5 -> 36q+8 -> 18q+4            -> 9q+2

The parity words are (1,0,0,0,1) and (1,1,0,0) respectively. Every arrow is
legal for every q; equality is an identity of affine maps and hence a family
of full-jet contacts. No sample amplification or bound is needed.

**Hostile singleton:** m=2, left source 3, right source 2. T^4(3)=2=T^0(2).
The words have different slopes, but the actual source fiber has full vertical
jet contact. More strongly *no* fixed pair of words containing m=2 gives a
whole-chart identity for the odd parent: comparison of slopes from 2m-1 and m
forces r=s+1 (here r,s are word lengths) and equal numbers of odd steps, by
unique prime factorization. Already endpoint equality at these lengths is
impossible: s=0,1,2 gives (5,2),(8,1),(4,2); s>=3 gives 2 vs 1 or 1 vs 2
alternately. Each whole-chart identity containing 2 would force that impossible
equality at 2. Thus even the union of all such whole-chart identities misses
a *known captured* source. Singleton contact is not a pathological failure
of convergence; it is essential to the category.

### OC-05. The coequalizer, successor and a binary parent certificate (PROVED equivalences)

Let C0 be the free abelian group on positive integer labels e_n; C1 the free
abelian group on actual directed edges f_n:n->T(n), boundary

    ∂f_n=e_(T(n))-e_n,    εe_n=1.

Write n ~ m if they have a finite path of undirected edges in this graph.
The quotient C0/im ∂ is the free abelian group on these components: an edge
boundary identifies its endpoints; differences of any path telescope; the
component-sum map and the choice of one generator per component are inverse
on the quotient. Equivalently (in sets) the components are the coequalizer
of id and T. A difference e_a-e_b is in im ∂ iff a~b. This is a finite-chain
certificate, not an actual reverse computation.

Because T is total and deterministic, ~ is precisely eventual common future:
each adjacent edge has one endpoint in the forward orbit of the other;
the common-future relation is transitive by advancing the shorter of two
meeting times on the middle orbit, and reflexive/symmetric. Conversely each
finite meeting provides a path. It follows that [n]=[1] means genuine
forward capture into the 1↔2 cycle. No extra Well-Ordering Principle about
elapsed time or an omega-rule is hidden in this claim.

Let S0(e_n)=e_(n+1). The following are equivalent:

1. Every positive integer is captured in the reference cycle.
2. The augmentation sequence C1 -> C0 -> Z -> 0 is exact at C0.
3. Successor descends to C0/im ∂ (equivalently S0 im ∂ ⊂ im ∂).
4. There is an endomorphism S1 of the free group C1 with ∂S1=S0∂.
5. Every binary odd-parent cell e_(2m-1)-e_m (m>=1) has a finite boundary filler.

Proof: 1↔2 by the component characterization. 2=>3 since εS0=ε.
3=>4: choose a finite integral chain for the image of each basis edge and
extend linearly (one can enumerate chains and select the first certificate).
4=>3 is immediate. 3=>2: f_1 has boundary e_2-e_1, hence all adjacent
differences are boundaries under repeated application of S0. They generate
ker ε by finite telescoping. 1=>5 is immediate. 5=>1: for n even the
binary parent n/2 is an actual edge; for n odd 2m-1 the parent is m. Write
n-1 in binary: the parent is 1+floor((n-1)/2); it deletes its low bit.
Induction on the finite binary word reduces to the empty word n=1. This is
a structural induction on source syntax, not on dynamical stopping time.

The exact elementary successor defects reduce to two families. On n=2k,
S0∂f_n=e_(k+1)-e_(2k+1); the actual odd edge from 2k+1 to 3k+2 turns
it (up to sign) into A_m=e_(3m-1)-e_m with m=k+1>=2. The odd-parent
relation is A_m modulo that same odd edge from 2m-1. On n=2k+1,
S0∂f_n=e_(3k+3)-e_(2k+2); the even edge from 2k+2 to k+1 turns
it into B_m=e_(3m)-e_m with m=k+1>=1. A_1=e_2-e_1 is already a boundary. Thus A alone suffices by
binary source induction; A and B are exactly the two successor naturality
families, not independent conjectures once the full closure is known.

**Open construction, not an axiom:** build fillers functorially out of marked
spans, their contact fibers, and an authenticated, well-founded recursion on
source descriptions. The raw existence of S1 or of an A filler at each m
is equivalent to Collatz, not a weaker proof already earned.
An executable proof schema must derive legal finite paths/certificates for
every source from finite rules, prove totality without assuming orbit capture,
and verify every boundary equation. No querying a completed orbit and declaring
the returned filling to be a proof of totality.

### OC-05b. Universal comparison: which forgetful functor preserves the quotient? (PROVED)

Make the category itself explicit: objects are sets X equipped with an endomap
S, morphisms commute with S. The free object on a set I is I x N_0 with
successor on the second coordinate. Let (N_+,S) be free on 1. On the free
object on edge indices I=N_+, form the two morphisms

    d_0(n,j)=n+j,       d_1(n,j)=T(n)+j.

They are morphisms of successor objects even though T itself is *not* one.
Their coequalizer Q_alg identifies all shifted pairs, equivalently the
smallest S-compatible equivalence containing native edges. Because the
edge 1->2 is among them, Q_alg is the one-point successor object: any
successor map coequalizing the pair satisfies f(1)=f(2)=S f(1), hence
f(n)=f(1) by freeness. Conversely each fixed point in the target gives
such a map. This proves the universal property, not merely a cardinality.

There is a canonical surjection from the native set coequalizer

    Q_native = coeq_Set(id,T) -> U(Q_alg) = {*},

where U forgets the successor structure. This is an isomorphism exactly
when the native relations were already S-compatible, by OC-05. The
construction is therefore an exact comparison between the two universal
properties. A category that *defines* morphisms to commute with arithmetic
successor makes its algebraic quotient trivial immediately, but that is
not yet a theorem about the original computation. The entire proof
obligation is that the comparison map loses no native causal components.
The sought S1 is concrete evidence that each shifted relation added by
the free successor construction was already a native finite boundary.

This is the correct sense in which the global statement can 'drop out' of
the category: prove the comparison is invertible from source-generated
naturality, and the universal property forces the answer. Do not declare
it invertible merely because the target category has been designed well.

### OC-06. No finite fixed-word atlas; what the recursion must repair (PROVED no-go)

Suppose a finite list of pairs of fixed forward words is intended to certify
odd-parent contacts on positive sources m. Allow even singleton and restricted
legal congruence charts; no arbitrary coefficients added to the native maps.
Let R be at least the maximum word length in the list. For a positive multiple
m of 2^R, the first R bits of the path of m are all even, and those of 2m-1
all odd: compare to 0 and -1 in the *auxiliary integer extension* of T,
which are fixed points. This comparison follows from parity-cylinder congruence
in OC-04; it is not a change of the positive source domain.

Every word pair actually legal on these multiples belongs to that auxiliary
even/odd pair of words. The affine endpoint maps, evaluated at m=0, have
values -1 and 0. They cannot agree identically. Consequently each word pair
has at most one equality source among the positive multiples. A finite list
cannot cover the infinitely many multiples. This obstruction even permits a
finite number of arbitrary singleton exceptions. It proves no instance of
positive divergence. It does prove that a finite collection of fixed-depth
affine cells is the wrong kind of universal certificate. The recursion must
be able to construct genuinely new paths as source descriptions grow.
No matter how many local charts are discovered, their union is not a proof.

This is an obstruction along the excluded zero/negative boundary; origin must
be part of the domain semantics, not silently added to the positive graph.
A genuinely recursive grammar may evade the obstruction; totality remains OPEN.

### OC-07. Pi: the dual augmentation problem (PROVED equivalence)

Let alpha=pi/16 = sum_(j>=1)16^(-j) r(j), by the literal BBP formula.
Then 16^n alpha=U_n+R_n with R_n=sum_(j>n)16^(n-j)r(j).
Use exact theta_n={16^n alpha}; the rational finite U_n alone is NOT the
exact digit readout. Let d(n) be the first hexadecimal digit of theta_n, and

    w_k(n)=sum_(i=0)^(k-1) 16^i d(n+i) in X_k=Z/16^k Z.

The reversal of usual digit order makes truncation mod 16^k the prefix map;
it does not change uniformity of words. Addition sigma_k:x->x+1 is the
radix-cylinder odometer, compatible with truncation. It is not time
translation n->n+1 nor a claimed exact phase rotation along the BBP path.

Use V_k=Q[X_k], ∂_k e_j=e_(j+1)-e_j, ε_k e_j=1. These cyclic edges make
im ∂_k=ker ε_k by telescoping. Define a statistical observation into
L=bounded real sequences modulo sequences tending to zero (index N>=1):

    Lambda_k(e_j) = class of ( |{0<=n<N:w_k(n)=j}|/N )_N.

For linearity, regard L as a real vector space restricted to Q. Then
Lambda_k is normalized, Lambda_k(sum_j e_j)=1 in L. Under truncation, the
observations obey the exact summing law over refinements at every N,
no independence presumed. The following are equivalent:

* alpha (equivalently pi) is normal in base 16;
* for every k, Lambda_k annihilates im ∂_k;
* for every k, Lambda_k factors through ε_k;
* at each k, each cylinder class equals 16^(-k) in L.

Proof: factoring is equivalent to annihilating the kernel. The quotient is Q;
normalization fixes the scalar since there are 16^k labels. The quotient by
null sequences is exactly the ordinary limiting-frequency definition, not
an assumption that the limits exist. Thus Haar at every finite cylinder
(and hence the usual uniform product/Haar measure on the inverse limit) is
forced by the dual descent. No arbitrary choice of subsequence is needed.
This is a structural equivalent, not a new proof of pi normality.

This is the same augmentation pattern as OC-05: Collatz asks that a native
boundary image exhaust the augmentation kernel, whereas BBP asks that the
native observation descend through an already exact radix augmentation.
They are dual uses of the same universal property, **not** a duality theorem
identifying their two source dynamics. SUCC's authenticated clock must still
transport the corresponding native data in each case.

### OC-08. What a source-native statistical transport would have to do (PROVED criterion; OPEN construction)

On finite time sets I_N={0,...,N-1}, use families of literal partial bijections
whose domain and range complements have relative sizes tending to zero.
Identify families equal outside a set of relative size tending to zero; compose
on the actual intersection, which still has co-negligible domain and range
by injectivity. Identities and inverses give a groupoid of such almost-everywhere
time correspondences. A correspondence records both source time labels and
their authentic readouts; it is NOT generally a forward execution arrow.

For fixed k, suppose a correspondence sends w_k(n) to w_k(n)+1 modulo 16^k
on its domain except a negligible subset. Discard failures. The resulting
bijection matches label-j members of its domain to label-(j+1) members of
its range, so their frequency sequences differ by a null sequence. This proves
Lambda_k ∂_k=0. If such lifts are constructed at every k, OC-07 gives normality.

Converse (guard against circularity): if all cylinder counts have the uniform
limit at level k, choose the minimum count, match that many source times
from each label fiber, and form cycles passing through successive labels.
The unmatched fraction tends to zero. This is an actual partial permutation
of order dividing 16^k; therefore existence with arbitrary full-readout
matching is merely equivalent to normality. For all levels simultaneously,
one may choose a slowly growing level K(N) whose unmatched fraction tends to
zero (diagonalization) and use its permutations; projected labels then
increment correctly at every fixed k eventually. This does not assert order
16^k on the time set for every k simultaneously.

Two sharp adversarial cuts:

1. Exact phase translation cannot provide the correspondence. If distinct n,m
   satisfied theta_m-theta_n = q mod 1 with rational q, then
   (16^m-16^n) alpha would be rational, contradicting irrationality of pi.
   For raw U_n, all reduced denominators are odd, so even the nontrivial
   dyadic rotation of their classes is impossible. Transport must be at the
   cylinder level, not exact translation of phase points.
2. Time shift is an asymptotically counting-preserving correspondence, but
   does not implement the odometer. For the all-zero digit stream, and for
   stationary periodic streams, time-stationarity does not force Haar.
   A zero-seed translation (OC-02) can manufacture a false phase history,
   so arbitrary gauge equivalence does not repair this.

**Open source-native construction:** a finite-description correspondence rule
derived from the literal four-pole source, zero section and its conductor
marks (plus allowed refinements) that implements label successor modulo
negligible defects. The construction and totality/measure-preserving law must
not select matches by assuming uniform cylinder counts or using arbitrary
time-dependent readouts. One may prove the law algebraically in the quotient
L; no chosen rate of convergence is required. Before asserting a proof,
declare the grammar of such correspondences, show its realization on the
actual source, prove coherence under prefix projections, and reject the
zero-forcing and time-shift controls. No claim of existence is made here.

### 9. Verdict and next proof architecture

Disclosed: origin-marked affine realization and its gauge obstruction; the
different types of contact; exact augmentation equivalences; a fully symbolic
whole-cylinder Collatz filler; impossibility of a whole-cylinder proof at m=2
and a finite atlas of fixed word pairs; statistical transport criterion and
its exact-phase no-go. See [claims](CLAIMS.md) and executable controls.

Neither frontier has moved to PROVED. The actual unsolved structure is now:

* Collatz: construct a recursive, total, *finite certificate-producing*
  source syntax for the odd-parent fillers, admitting both singleton and
  whole-chart equalizers. Derive its naturality, not merely recurrence
  of formal reductions. The binary source recursor is already available.
* Pi: construct compatible almost-everywhere odometer transport from the
  origin-marked BBP arithmetic, independent of normality. Arithmetic time
  stationarity alone cannot do it. The dual uniqueness of Haar is available.

This is a dependency cut, not a theorem by category declaration. We have
specified what counts as a legitimate morphism, what a contact really means,
where all vertical jets become one rail, what the global quotient must do,
and which tempting overlarge morphism classes are false. Future work should
prefer explicit functors, pullback identities, recursive grammars and
totality proofs over additional stopping-time or height-budget estimates
unless those become necessary to discharge a specific morphism contract.
