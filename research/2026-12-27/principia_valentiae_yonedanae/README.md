# PRINCIPIA VALENTIAE YONEDANAE
## Terminal resonance, inverse lightning, phase shells and the causal bridge

**Status:** exact arithmetic and categorical theorems on their stated domains;
finite certification of the proposed probes; Collatz remains open. This packet
extends consolidated Ascensio IV (base `52ae61d28721afcf42dc6316aaab008d1ef2da91`).
It does not change the carrier, declare any new primitive law, or replace the
global source-height/reserve obligation. The category precedes the coordinates.

### 1. Lawful objects and maps

Let O be the positive odd integers, M=3O, U=O minus M, and
T(x)=(3x+1)/2^a(x), a(x)=v2(3x+1). T:O→U, so M is the inverse
boundary, not a strongly connected directed subsystem. The forward graph is
deterministic; its free path category cut at 1 has exactly zero or one morphism
x→1. A lateral arrow R(x)=4x+1 satisfies T(Rx)=T(x) and
a(Rx)=a(x)+2; it is not one additional chronological forward step.

Native ordered transport is `Affine23.word(w)`, with w=(a1,...,an),
P=2^V, H=3^n and Py=Hx+C. For an appended label a,
(P,H,C)↦(2^a P,3H,3C+P). Composition retains all translation carry.
A formal groupoid arrow is not automatically a legal chronological path.
`MarkedPath.replay` tests that distinction at the original lifted source.
The chronological charge V−2n, rank debt 13n−8V and optional signed Fibonacci
lane 34V−55n are transported as separate integer lanes, not substituted for
C. Inverse arrows have the opposite chronological signs.

### 2. Terminal compiler theorem (all prescribed finite words)

Write the root rail as y=(4^k−1)/3, k≥1; a(y)=2k. A prescribed positive
valuation word w is realizable from a positive odd seed x to y iff it is
integral and positive under x=(Py−C)/H. Necessity is immediate. For
sufficiency, C≡2^(V−a_n) mod 3, so H divides Py−C only if 3 divides
2^a_n y−1. The last inverse is then a positive odd integer; divide the
identity by 3 and repeat with the shorter prefix. Each inverse has exact
valuation since its target is odd. The empty word is included.

Stronger: for any b mod 3^r, r≥0, the seed congruence is equivalent to

    4^k = 1+3(C+H b) P^(-1)  (mod 3^(n+r+1)).

The inverse of P exists in this ring. For positive m,
v3(4^m−1)=1+v3(m): the case m coprime to 3 follows by the geometric sum;
cubing 1+3^e u increases valuation exactly one by binomial expansion.
Consequently 4 generates 1+3Z/3^(n+r+1)Z, giving exactly one k class
mod 3^(n+r). Lift a digit at a time by testing the three candidates
k+t·3^j in the next modulus. There are infinitely many k and x arbitrarily
large in the specified cylinder. This constructs a legal finite word ending
at 1, not necessarily its first hit if w contains root loops.

**Growth phase.** For r successive a=1 steps,
T^r(x)+1=(3/2)^r(x+1), so landing directly on y=(2^A−1)/3 with even A
requires 3^r | y+1, equivalently A≡1 mod 3^r. Indeed
v3(2^A+2)=1+v3(A−1) for A even, by the valuation of 4^(A−1)−1.
The smallest possible A is 3^r+1 and the smallest positive seed is
(2/3)^r((2^(3^r+1)+2)/3)−1. This doubly exponential-in-r height scale
explains how a terminal growth rail can hide in enormous arithmetic shells.
For r=1: 3→5→1; r=2: 151→227→341→1; r=3: 26512143→39768215→59652323→89478485→1.
For r=5 the minimum is about 1.24e72. If every prefix has P_i≤H_i the
trajectory cannot fall below its seed in that prefix. If some prefix has
P_i>H_i, then avoiding a strict descent there requires x≤C_i/(P_i−H_i).
Thus the exact carry controls the exceptional seed horizon. No arbitrary
infinite valuation word is realized by this finite compiler.

### 3. The 21-phase tower and its spectral skeleton

R^j(x)=(4^j(3x+1)−1)/3, R^3(x)=64x+21. For integral x,
v3(R^j(x)−x)=v3(j), since 3x+1 is a unit. At modulus M_r=7·3^r,
r≥1, R is an automorphism of exact order 3^r: 4^3=1 mod 7, and
R^3 fixes all classes mod 7. Every orbit has exactly 3^r elements
and traverses every class mod 3^r once, hence seven orbits. At r=1:

| label (contact mod 21) | cycle |
|---|---|
| 0 | 0,1,5 |
| 3 | 3,13,11 |
| 6 | 6,4,17 |
| 9 | 9,16,2 |
| 12 | 12,7,8 |
| 15 | 15,19,14 |
| 18 | 18,10,20 |

Each higher cycle maps onto a unique lower one. Phase j_r is the unique
discrete log 4^j_r=1+3x mod 3^(r+1). R increments j_r.
The cycle label is R^(-j_1)(x) mod 21. The inverse limit is seven copies
of the 3-adic odometer, not the discrete naturals. The orbit of an
integer inside the inverse limit is not the whole profinite space.

The permutation matrix E_r of R has every 3^r-th root of unity as an
eigenvalue with multiplicity seven (Fourier characters per orbit).
Let B_r be the diagonal projector onto residues divisible by 3^r.
Then sum_{j=0}^{3^r−1} E_r^j B_r E_r^(-j)=I: each shell hits its
contact once per period. Each orbit has 2·3^(r-d-1) residues of exact
valuation d<r. These are the exact phase/valence counts, not heuristic
partitions of 21. The inverse step I_a(y)=(2^a y−1)/3 consumes one
ternary digit: it descends from mod 7·3^(r+1) to mod 7·3^r on its legal
domain. It cannot be autonomous on the same mod 21: y=1 and 43,
a=2, give 1 and 57. Keep the lifted integer x=M_r q+s:
R sends q to 4q+floor((4s+1)/M_r), s to (4s+1) mod M_r, with all carry.
This is an exact coordinate equivalence, not a claim that R is an
automorphism of positive integers (3 has no integer R-preimage).

### 4. Valence groupoid: a genuine equivalence, and its boundary

For x∈O put y=T(x). The inverse children are
I_(a0+2j)(y), j≥0, where a0=1 for y=2 mod 3 and a0=2 for y=1 mod 3.
They form disjoint successive triads j=3t+s, s∈{0,1,2}.
Each triad follows R and contains exactly one m∈M. All three have the
same next chronological state y. Every x belongs to exactly one triad,
and m uniquely identifies that triad via its actual a(m) and T(m).
Therefore O≅M×{0,1,2} by x↦(m,s), with explicit inverse. In particular
M/3≅O≅N (N indexed from 0), and x↦m/3 is exactly three-to-one.

Define V as the thin groupoid with these triads as its connected
components (identities and exactly one arrow between each pair in a
triad). Then V≅Disc(M)×Pair(3)≃Disc(N). The projection is fully faithful
and essentially surjective; the contact inclusion is a quasi-inverse,
with the unique fibre arrows as natural isomorphisms. This induces the
corresponding equivalence of presheaf categories via reindexing.
Root-connectedness descends to M, since same-successor siblings either
all reach 1 or none do. Division m/3 is a **different map**: no known
natural transformation identifies its root-connectedness with that of m.
Indeed the compression F(x)=m(x)/3 cycles

    1 → 7 → 39 → 13 → 1.

It is not the usual ternary digit deletion nor a strict Lyapunov descent.
Writing d=s(m)−s(x), F(x)=(4^d(3x+1)−1)/9, with negative d allowed
on the indicated fibre and exact division. Under independent uniform
binary/ternary local Haar windows the slot s has probabilities
(16,4,1)/21 (geometric valuation weights); the contact slot is uniform
conditional on s, by independent x mod 3. Thus E[d]=1−2/7=5/7 and
mean homogeneous log2 scale is 10/7−log2(3)<0, since 2^10<3^7.
This is a one-window distribution, not temporal independence, and the
cycle falsifies pointwise strict contraction.

**Yoneda boundary.** Let C be the directed chronological path category
cut at 1. The representable presheaf h_1=Hom_C(−,1) takes values ∅ or a
singleton. Collatz is exactly h_1≅1, the terminal presheaf; equivalently
the root inclusion admits the universal arrows x→1. An equivalence of
the valence groupoid with a countable discrete category is real, but
does not prove this causal representability claim. Equal cardinality,
density, and finite image coverage alone cannot manufacture these arrows.

### 5. Stronger joint local saturation theorem

The seven certified contacts 21,3,27,9,33,15,39 represent the seven
cycles modulo 21. Their finite root words are reproduced in the probe.
Every R^j of these is root-connected (same successor). Hence **every
residue mod 7·3^r has an explicit rooted positive odd representative**,
bounded above by R^(3^r−1)(39). For a prescribed word w and prescribed
source b mod 7·3^r choose a rooted y satisfying

    P y = C + H b (mod 7·3^(n+r)).

The congruence determines a unique y class. Use its phase and cycle label
to find the R-lift; increase j by complete periods to make x>any given
bound. The inverse legality proof of §2 applies. Moreover the exact
valuation prefix occupies one binary cylinder modulo 2^(V+1), because
Hx+C≡P mod 2P and H is invertible there. Taking the actual finite prefix
of any desired odd representative long enough yields rooted points in
every compatible joint binary/ternary/7 cylinder, infinitely often.
This is an explicit joint finite-observer coverage theorem, stronger
than counting separate local images. It does not imply integer coverage.

To exhibit the precise missing compactness: let h_r(x) be the least
rooted positive odd representative of x mod 7·3^r. It exists, and is
nondecreasing along refinement. Then x reaches 1 iff sup_r h_r(x)<∞:
a bounded nondecreasing integer sequence stabilizes, and the limiting
representative must equal x. Uniform h_r(x)≤2·7·3^r−1 for all residue
classes is equivalent to Collatz, since it forces the least positive
odd representatives themselves to lie in the basin. The exponential
rail bound obtained here is far larger. Global source-height tightness,
not more local votes, is the indispensable obstruction.

### 6. Inverse lightning: exact absorbed Green operator

For each y∈U choose legal inverse exponent a=a0+2j with normalized
binary cylinder weights p_j=(3/4)4^(−j) (normalize 2^(−a)).
The unique terminal slot j0 mod 3 absorbs with probability
(16/21)4^(−j0)≥1/21. Let K be the substochastic operator on U
(nonterminal inverse jumps), B the corresponding boundary kernel to M.
Then ||K||_∞≤20/21 and S_n(y)=(K^n 1)(y) bounds survival.
This gives uniform inverse absorption from ANY unit, not just 1.
This stochastic choice is declared, not an empirically established
physical measure or a probability law for forward Collatz.

**Source-resolved exact recurrence.** S_0(y)=1 on units, 0 on M.
S_n depends only on y mod 3^(n+1). For L=3^n and an active parent,
the child residue mod L repeats with j period L by the rail theorem.
The aggregate weight of j∈[0,L) is 3·4^(L−1−j)/(4^L−1).
Using S_(n−1) evaluated on child residues and zero on boundary gives
the exact recurrence. This is a directed inter-depth transport, not a
same-depth finite automaton. The first suprema b_n=||K^n||_∞ are

    b1 = 20/21
    b2 = 67360/87381
    b3 = 3716744743371680/6004799503160661.

By submultiplicativity, E_y[tau] = sum S_n(y) ≤
(sum_{j=0}^{d−1} b_j)/(1−b_d), b0=1.
At d=5 the exact bound is <127/20=6.35 jumps, versus the one-step
bound 21. The finite denominator and integer numerator tables are
reproducible, not a Monte Carlo estimate.

The absorbed Green map is G=(I−K)^(-1) B=sum K^n B and G1=1.
For complex order s the operator-binomial series (I−rho K)^(-s)
converges absolutely for |rho|<21/20. This is a second operator
calculus, on the stochastic inverse graph; do not identify it with
native chronological Gamma without a demonstrated intertwiner.

**Weighted Kraft identity (exact root component).** A boundary contact
m with first-hit forward word w=(a_i), length n, V=sum a_i,
o=#odd a_i, has unique root-cut inverse path, of weight
W=prod p(a_i)=3^n 2^(−V−o). The only loop traversable before such
a path from root 1 is its legal selfloop a=2, probability 3/4.
No other repeats are possible in a first-hit path of a deterministic map.
Resumming root loops, the absorbed boundary mass is

    mu(m)=4W=4·3^n/2^(V+o)=4/[2^o(m+C/3^n)].

The last equality is the exact affine root equation. On non-rooted m
define mu=0. Uniform absorption proves sum_{m∈M} mu(m)=1 without
assuming Collatz. Its support is precisely the rooted boundary and
−log2 mu(m)=log2(m+C/3^n)+o−2 there. This is a probability-conserving
inverse discharge law with all carry; no counting of all M is smuggled
into normalization. An infinite zero-mass set of contacts is not excluded.

**Positive harmonic certificate.** On O let p(x)=p(a(x)|T(x)).
Consider the root-cut equations f(1)=1, f(x)=p(x)f(Tx), x≠1.
There is exactly one bounded solution: product on rooted paths;
zero on nonrooted x, by |f(x)|≤(3/4)^N||f||∞ along arbitrary
nonrooted prefixes. Collatz is equivalent to its strict positivity.
More generally any bounded, strictly positive subsolution satisfying
0<f(x)≤p(x)f(Tx) off root already proves Collatz by the same inequality.
No such global subsolution is constructed here. This is the exact
testable target for reserve/Gamma/Talisman coupling. Normalized mass
alone is not proof of full support.

### 7. Native carrier ports and proof obligations

- Lift each constructed word with `MarkedPath(diagonal(...)).replay`
  and compute prefix `Affine23` objects. The exact C,V,n and signed
  debt/charge histories are retained; prefix carries are never replaced
  by expected slopes. The implementation gives roundtrip
  `gamma(gamma(lane,3/2,16),-3/2,16)=lane` on each finite lane.
  This uses the consolidated unnormalized chronological Gamma, not
  the newly introduced stochastic Green operator.
- At r≥1 use `first_birth` to choose the historical epoch at which
  both 3^r and 7 are admitted by the original-zero Talisman conductor.
  `masked_family` produces paid paired turns on *declared* integer
  operands. CRT reconstructs the phase residue. Two distinct lifts
  differing by 2M_r alias; native `JointFamily.descend` must reject
  an unwrapped target, while a phase target descends. Earlier epoch
  must reject admission. This is finite operational descent, not
  oracle access to unknown global history.
- Next genuine advance: obtain a coercive global source-height bound
  on h_r, or construct the bounded positive subsolution using native
  mixed-orientation reserve. The two targets are equivalent to the
  desired root coverage in the senses above; neither is claimed paid.
  The weighted Kraft law gives a calibrated normalization for a
  proposed subsolution; test on growth-chain extrema and compression
  cycles before asserting any pointwise inequality.

Reproduce from repository root:
`python research/2026-12-27/principia_valentiae_yonedanae/probe.py`.
See CLAIMS.md and VALIDATION.md for scope, hostile controls, and provenance.
