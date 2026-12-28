# PRINCIPIA RETICULI PASCALIANI
## Carry-preserving rail intersections, maximum-carry rigidity and the fixed-source correction budget

2026-12-27. Research-only child of SS/FA/GB on #1138 (immutable parent
431dbb1fe847fcf8d599aef4af2c879cbd4caba8). Read-only comparison with SB
#1156 (05ad08b71664a25a7622c2653a240071eb72415d); no sister merge.
PCP #1107 supplies ordered Pascal convolution, GB the exact terminal
cylinder, FA the general least-component-source comparison and RC/FR
the selected-source rank inequality. This packet specializes the
comparison to **equal clocks**, derives a Bellman filtration and
quantized innovation budget, and audits the actual Fibonacci chamber.
No Collatz proof. [Claims](CLAIMS.md) · [Validation](VALIDATION.md) ·
[Receipt](receipt.json) · [Source blobs](SOURCE_BLOBS.txt).

Leah: rail/branch translations should intersect in a Pascal-growing
lattice. The strongest faithful reading is a lifted rank lattice of
marked partial arrows, with a separate fibre lattice of compatible
terminal addresses. It is neither a lattice of literal real curves
nor the claim that every Pascal diamond commutes. The intersection
provides a smaller actual *source*, not a new executed edge.

### RP-01 — The free chronological category and carry-refined Pascal rule

Work with positive odd integers, including the uncut root loop.
A letter a>=1 denotes T_a(x)=(3x+1)/2^a on exactly the domain
v2(3x+1)=a. A word w=(a_1,...,a_n) is an ordered composition of
these partial arrows. Let V=sum a_i, P=2^V, H=3^n and C be defined
by P y=H x+C. Native Oily-Macaroni half-coordinate (k,l)=((x-1)/2,
(y-1)/2) retains P l=H k+B with C=B+D, D-B=P-H. For any cut w=uv,

    C_(uv)=H_v C_u+P_u C_v,
    B_(uv)=H_v B_u+P_u B_v,
    D_(uv)=H_v D_u+P_u D_v.

Composition is associative by direct multiplication. A legal marked
generator assignment uniquely extends to ordered words; the rank
functor to the additive monoid (n,V) forgets carry. The polynomial
lift below records the *entire* finite fibre over that functor.

    C_w = sum_(i=1)^n 3^(n-i) 2^(a_1+...+a_(i-1)).
    F_(n,V)(z) = sum_(|w|=n,sum w=V) z^(C_w).
    F_(n,V)(z) = sum_(a>=1) z^(2^(V-a)) F_(n-1,V-a)(z^3).

Inadmissible indices contribute zero; F_(0,0)=1. This is the
accelerated-letter version of PCP-01, with final odd return
explicitly retained. At z=1 it counts binom(V-1,n-1), by ordered
positive compositions. Equivalently, at an arbitrary declared cut
n=i+j, V=U+W, sum F_(i,U)(z^(3^j)) F_(j,W)(z^(2^U)).
Retain the disjoint cut labels. Full carry at fixed rank is injective:
if n>=2, C-3^(n-1)=2^a1 C_suffix, C_suffix odd, so its binary
valuation gives a_1; recurse and recover the last letter from V.
For n=1 C=1 and a_1=V; for n=0 the word is empty. In particular
coefficients of F before reduction are 1. No ordered chronology is
reconstructed from a naked rank or a reduced polynomial.

On the two-letter A=a=1, B=a=2 grid with A-count g and B-count h,
the two predecessor shifts are z^(2^(g-1+2h)) F_(g-1,h)(z^3)
and z^(2^(g+2h-2)) F_(g,h-1)(z^3). At z=1, binom(g+h,g).
Rail exponents may also be written a_i=e_i+2j_i with e_i in {1,2},
j_i>=0. At fixed parity tape and total rail increment J=sum j_i,
the number of lattice addresses is binom(n+J-1,J) for n>=1.
They are potential marked words, not all arrows at one source.
Increasing j_i multiplies every later impulse's binary factor by 4,
and multiplies P by 4; earlier impulses are unchanged. Thus a finite
difference in C is 3 times the sum of all later impulses. For a set
of distinct increment indices S the mixed difference equals
3^|S| times the sum of impulses strictly after max(S).
This is exact by expansion of powers of 4, not a probabilistic
interaction. Full pre/post words and B,D remain present.

### RP-02 — True intersections and the ternary seam

The literal rail through s is F_s(j)=((3s+1)4^j-1)/3. It has the same
odd target for all j, and its valuation increases by 2j. Two rails
have a common literal point iff (3s+1)/(3t+1) is a power of 4 with
integer exponent; in that case they share a shifted tail. At equal
j their displacement is 4^j(s-t). Other branches may meet only
after their marked descendants are considered.

GB's terminal cylinder of a word is

    Y_w={positive odd y : y = P^-1 C mod H}.

Necessity follows from the affine equation. Sufficiency follows
backwards: reducing the equation mod 3 gives 2^a_last y=1 mod 3;
its inverse (2^a_last y-1)/3 is positive odd. Divide by 3 and use
the shortened equation, inductively. Thus every y in the cylinder
has one actual source x=(P y-C)/H with literal microstep replay.
For two words w,u, lengths n,m, their terminal fibre product
consists of the pairs of their preimages of a common y. It is
empty iff residues disagree mod 3^min(n,m), otherwise one odd
progression y=y0+2*3^max(n,m) q, q>=0 (y0 smallest positive odd
representative). The two sources progress with slopes
2 P_w 3^max(n,m)/H_w and 2 P_u 3^max(n,m)/H_u.
The usual pullback universal property holds for maps with the same
terminal value: they factor uniquely through that pair. No phase
compatibility is inferred solely from equal rank.

For equal clocks set delta=C_u-C_w. Nonempty intersection iff
H divides delta; then the *even integer* source gap x_w-x_u is
delta/H, because both odd carries and H odd (empty case trivial).
If delta>0, every source of w in the cylinder is larger than its
u competitor. The latter is in the same forward component. Hence
w cannot be a prefix of the least positive counterexample. The
condition is valid even if u's history descends below its own
source or hits the root: comparison is not a chronological reversal
from the selected source.

An elementary translated Pascal square has
    C_(p b a s)-C_(p a b s)=2^V_p 3^|s| (2^b-2^a).
For distinct a,b the cylinders intersect exactly when
    b-a = 0 mod (2*3^(|p|+1)).
Indeed odd difference gives zero ternary valuation of the factor;
for even d=|b-a|, v3(2^d-1)=1+v3(d/2), by binomial lifting of
4=1+3. This proves an exact rail translation threshold: a large
enough even redistribution gives a lawful merger somewhere, not
an arbitrary interchange at fixed input. For example (1,7) and
(7,1) meet but (1,2) and (2,1) do not (C=5,7; distinct mod9).
The same threshold works when shifting delta_a>0 from b to a
(b-delta_a>=1), since the difference is the same affine factor
with 2^a(2^delta_a-1). The necessary upper bound a_i<=2*3^(i-1)
for i>=2 of a maximal word follows by transferring this period
back one position if a_i exceeds it. It is much weaker than RC's
selected no-descent budget and cannot be counted as extra coercivity.

SB/SS staircase blocks A^h and B^s have carries 3^h-2^h and
4^s-3^s, respectively. In reverse order the extra carry is
    C_(B^s A^h)-C_(A^h B^s)
      = 2(3^h-2^h)(4^s-3^s)>0.
Its 3-valuation is ZERO, so these blocks never give a co-terminal
equal-clock intersection, even after a common prefix/suffix.
Indeed common suffix multiplies difference by 3^length and adds
the same carry; prefix multiplies by 2^V_prefix. More generally
GB's {1,2} minimal alphabet is injective on terminal cylinders
at fixed n (reverse last parity selects precisely one of 1,2,
then induct). An intersection within that alphabet cannot be
obtained by permutation alone. A higher-discharge competitor can
still be considered in the full rank fibre; no theorem of global
{1,2} extremality against that larger alphabet is claimed.

In a fixed rank C_min=3^n-2^n, by allocating all excess valuation
to the last letter; C_max=3^(n-1)+2^(V-n+1)(3^(n-1)-2^(n-1)),
by placing it all first. Every partial binary prefix sum lies
between these configurations. Their difference
2(2^(V-n)-1)(3^(n-1)-2^(n-1)) is <2H if V-n<=2. Consequently
there are NO equal-clock mergers in those ranks: a nonzero
collision would require at least 2H. This is an exact sparse
boundary of the Pascal lattice.

### RP-03 — Ordered fibre, maximum-carry Bellman recurrence and heredity

For each rank and canonical carry residue r mod H, define the
finite fibre of (C,w) and its count N_(n,V)(r). It is a finite
totally ordered set by full C (injectivity RP-01); max and min
give join and meet, with an empty fibre treated as absent.
This order encodes comparisons of sources over every common
terminal. It is a comparison poset, NOT an added Collatz arrow.
Appending a fixed letter preserves its internal joins/meets
under C -> 3C+2^V; compatible output points are selected by
the actual last-letter cylinder. Multiple parent fibres can
embed into a larger child fibre and introduce new maxima.

    M_(n,V)(r) =
      max_{a>=1,V-a>=n-1,r=2^(V-a) mod3}
       [ 3 M_(n-1,V-a)((r-2^(V-a))/3 mod 3^(n-1)) + 2^(V-a) ].

Base M_(0,0)(0)=0; missing parents excluded, not assigned carry
0. The count recurrence uses SUM of parent counts instead of
MAX. Each resulting winner retains its full word and C,B,D.
The full fibre is recoverable with the same disjoint last-letter
recursion, not inferred from its max or count. Reduced polynomial
in Z[z]/(z^H-1) contains the counts but not the maxima; the
implementation supplies an independent full distribution.

Proof: split unique last letter, enforce the exact necessary
residue by reducing mod 3 and dividing, then monotonicity of
3C+P. The Bellman optimal-substructure implication is exact:
a maximum word's prefix is also maximal at its own rank/residue,
else replacing the prefix by a larger carry at the same residue
and appending the SAME suffix produces a lawful rival at the
finished terminal and increases C by 3^suffix_length times
the earlier gap. Conversely, prefix optimality alone does not
guarantee the next extension optimal: a different last letter
can win. Thus the maximum words form a prefix-closed tree in the
marked path category, not all forward words.

The least positive counterexample, if any, must always follow
this tree. This is FA-03/04's equal-depth, equal-valuation slice,
not a claim to supersede its more general two-dimensional
ancestor bank. An exact least-source certificate may use an
unequal rank that the present filter cannot see.

### RP-04 — Fixed-source quantized correction and finite innovation budget

For an actual uncut history from x>=1, at each n use its exact
V_n,C_n,H_n and let M_n=M_(n,V_n)(C_n mod H_n). Define

    G_n=M_n-C_n,   e_n=G_n/H_n,   m_n=x-e_n.

The winner is realized at the SAME endpoint, so m_n is the
minimum positive odd source in this equal-clock class.
It follows that e_n is nonnegative even and e_n<=x-1.
Appending the selected next letter to the old winner is a legal
path from m_n (same actual endpoint at the cut), giving

    M_(n+1) >= 3 M_n + P_n,
    G_(n+1) >= 3 G_n,
    e_(n+1) = e_n + eta_(n+1),   eta_(n+1) in 2 Z_>=0,
    G_(n+1) = 3 G_n + H_(n+1) eta_(n+1).

This is an exact nonnegative **source-relative correction**,
not a guessed physical budget. At most (x-1)/2 strict innovations
occur, and e_n eventually stabilizes, without assuming Collatz.
If eta=0 the new maximum word is exactly the old maximum with
the performed letter appended, by uniqueness in RP-01. Thus
after the final innovation the competing source and suffix are
coherent forever, not a sequence of freely chosen sources.
In particular, synchronous equivalence (equal endpoint and total
V after the same n) is an equivalence relation: witnesses can be
extended to the maximum of their two lengths; every class has a
unique least positive odd representative, and that representative
is extremal at every prefix. This is not the full component
equivalence of FA.

There is a second exact local-information constraint. For two
distinct equal-rank words, let i be their first different letter
and V_(i-1) their common binary clock. The first different impulse
has binary valuation V_(i-1)+min(a_i,b_i), and every later impulse
has strictly greater valuation on both sides. The first differing
impulse cannot cancel. Hence that is exactly v2(C_u-C_w).
Since H odd, a nonzero displacement in a common fibre has the
same v2, so a strictly smaller actual rival must first differ
at a bit depth <= floor(log2(x-1)). This locates every possible
strict correction inside the original finite binary address
budget. It does NOT bound the time taken for that earlier
disagreement to produce an equal endpoint.

Hostile controls: x=3 reaches root in two accelerated steps with
word (1,4). Even under infinite uncut continuation it is always
extremal: the only smaller candidate is 1, whose total valuation
is 2n; for 3 it is 1 at n=1 and 2n+1 at n>=2. In fact for
rooted integers synchronized equivalence classes are exactly the
cut stopping-word ground charge V-2n: extend both to a common n
after root, and equal clocks iff charges agree; earlier mergers
force the same charge. The inverse trivial rail F_1(j), j>=1,
has charge 2j, giving infinitely many distinct rooted extremal
representatives. So persistent extremality alone cannot even
identify source 1. Separately, the all-one word of length h
from x=2^(h+1)-1 is unique at its rank and safe at all prefixes.
It gives arbitrary finite-height survivors on MOVING positive
sources; the infinite compatible binary address -1 is not
positive. Neither control is a positive nonroot counterexample.

The required new theorem is not merely bounded total innovation
(already proved), but strict innovation OR actual descent for an
always-safe fixed-positive-source nonroot history. A least
counterexample has e_n identically zero by definition, so the
budget does not itself force any innovation. Do not invoke a
strictly positive average innovation absent a selected-source proof.

### RP-05 — Fibonacci debt intersection: the counting firewall

For a no-descent history from x>=13 (every odd state >=x), FR-02/03
and RC-01 give, with r=2n-V, E=55n-34V=34r-13n,

    1 <= (y+1)/(x+1) <= (3/2)^n (14/27)^(V-n),
    A_13(34,55) = 558545864083284007/562220051373121536 < 1.

The bound follows by first shifting the a=1 move around -1 and
then treating each remaining halving at an output >=13:
(x'+1)/(x+1)<=14/27 for those halving transitions. Raising the
inequality to 34 gives beta^n(27/14)^E>=1, beta=A_13(34,55).
Thus E>0 at every nonempty safe prefix; 13n-8V=8r-3n is retained
on its separate Fibonacci frame, and the adjacent debt
34n-21V together with E has determinant -1. All positive odd
x<13 are verified to hit 1 by finite literal replay. No claim
that Fibonacci debt decreases; the inequality forces positive
debt for survivors and can force growth of the required debt.

The naive large-rank pigeonhole comparison at V=2n-1 does
eventually force mergers: at n=10, 48620 compositions vs
39366 ternary-unit slots (2*3^(n-1)). But THAT RANK IS OUTSIDE
THE SAFE FIBONACCI CHAMBER. For n>=1 put K=floor((55n-1)/34)-n.
All words at every safe-compatible rank together number

    sum_(j=0)^K binom(n+j-1,n-1)=binom(n+K,n).

For t=2/5, the exact generating-series bound is
    sum_(j<=K) binom(n+j-1,n-1)
      <= t^-K (1-t)^-n
      <= [(5/2)^(21/34) (5/3)]^n.
And (5/2)^21(5/3)^34 < 3^34 by rational arithmetic. Hence even
all these ranks pooled have strictly smaller exponential growth
than the ternary address capacity. This is a counting firewall:
simple occupancy pigeonholing cannot force a collision in the
asymptotic safe chamber. It does NOT rule out collisions due to
arithmetic nonuniformity. The exact chamber census through n=13
finds 31043 losing words among 203490 words at n=13, counting
each rank separately; the counts include words not actually safe.

Stronger all-clock observation (reference odd 2-adic Haar measure
ONLY): at depth n, winning word cylinders at rank V have weight
2^-V each and number <=2*3^(n-1). Split at L=ceil(5n/3).
For V>=L their total weight <= (4/3)3^n/2^L.
For V<L use the independent cylinder count law Pr(a)=2^-a from
exact binary coding; with t=3/4, E[t^a]=3/5. Markov bounds the
weight of V<=5n/3 by [(3/5)(4/3)^(5/3)]^n. Its cube is
1024/1125<1; the first bound also decays since 3^3<2^5.
The weight of all depth-n extrema therefore tends to zero
exponentially; no no-descent condition used. For a fixed n
the natural density on positive odd seeds equals this union
weight, by countable disjoint binary cylinders and a summable
large-V tail (V>=L' forces at least one a_i>=ceil(L'/n);
or use the geometric rank count directly). More explicitly,
for fixed n the full finite-word partition has total Haar
weight 1, so finite subfamilies yield matching lower bounds
and complementary finite subfamilies give upper bounds.
The infinite intersection has upper natural density zero.
This density statement cannot exclude exceptional individual
positive seeds (RP-04 gives infinitely many such rooted seeds).

### RP-06 — Exact counterexample exclusion inside the safe chamber

The small intersection (1,3,3) versus (2,4,1) has C=31,85;
y=11+54q, x=51+256q versus 49+256q. Useful as a local
positive control, but it drops below 51 before the endpoint.

A genuinely safe witness found by exact finite search is

    w = (1,1,1,1,1,1,1,2,5,1,1,3)
    u = (2,1,2,1,4,1,2,1,1,1,2,1)
    n=12, V=19, E=14, H=531441, P=524288.
    C_w=835825, B_w=421489, D_w=414336.
    C_u=4024471, B_u=2015812, D_u=2008659.
    C_u-C_w=6 H.

Actual trajectories:

    2815 -> 4223 -> 6335 -> 9503 -> 14255 -> 21383
         -> 32075 -> 48113 -> 36085 -> 3383 -> 5075
         -> 7613 -> 2855.
    2809 -> 2107 -> 3161 -> 2371 -> 3557 -> 667
         -> 1001 -> 751 -> 1127 -> 1691 -> 2537
         -> 1903 -> 2855.

All selected prefixes from 2815 satisfy P_i<=H_i (literal
integer tests), so every source in the whole cylinder is safe.
This gives a permanent, rigorous exclusion of
    x = 2815 + 1048576 q, q>=0
from being the least counterexample, despite no strict descent
within the first 12 turns. The rival is 2809+1048576q and the
shared endpoint is 2855+1062882q. Both clocks and every carry
exact. Full reverse enumeration at y=2855 with n=12,V=19
confirms exactly two words and the minimum source 2809; this
is not just an unverified comparison. Native FA at sufficient
inverse depth also excludes this family; the new contribution
is the Pascal-structured extremal witness and its filtration.

Finite literal scan over 13..50001 and a disjoint 50003..100001
holdout (odds only, n<=20, stop at first strict descent) compares
the forward-only and Pascal-max filters. The effect is sparse at
this aperture: 4 and 8 distinct pre-descent rejections respectively.
The minimum in the first window remains 27 for n=4..20.
Neither census estimates divergence or selected-source density.
The rank-count and source-count experiments have different domains.

### RP-07 — Native Gamma, paid Talisman and the exact stopping target

The innovation lane I_0=0, I_i=3^i eta_i gives
    G_i=3 G_(i-1)+I_i,
    G=(1-3 L_-)^-1 I, I=(1-3 L_-)G.
The rank impulses 2-a, 13-8a, and 55-34a use the same native order-one Gamma with rho=1 to recover r, D_6 and E; their signed inverse recovers every impulse, without treating them as independent reserves. Use GB's occurrence-graded Gamma with the selected path sign
(-1)^V_i: even+odd equals full G; inverse Gamma recovers I.
With equal ranks the paired signed carries differ by G/2 each,
so summing B,D recovers G and no subtraction of scale or
primitive G is allowed. Every extremal winner is replayed
independently from its own actual source; a change of winner
is a comparison change, not a splice into the performed timeline.
Retain full words, P,H,C,B,D, both raw and dressed lanes,
actual suffix and phase. Native cut-at-root gamma_receipt is
used only on its own recorded prefix; the gap chronology is
explicitly uncut, not silently confused with a cut tape.

Talisman observes exact finite characters q mod 3^d at its
paid conductor; use the existing first_birth/masked_family
path. The cleared G is ALWAYS zero at depth n, even for a
large nonzero displacement. To recover e mod 3^d from a raw
G residue requires depth n+d, by exact divisibility by 3^n.
Reading the *computed* quotient e at depth d is not a free
raw read. If 3^d>x-1, that quotient residue plus the proved
source interval determines e uniquely. In the tiny 51/49
control G=54, n=3; depth 3 aliases G=0, depth 4 separates,
and the paid depth-1 quotient reads e=2. In the 2815 family,
e=6 aliases 0 mod3 but not mod9. Receipt retains operands
and actual born epochs; binary first-difference depth remains
a separate paid-information issue, not silently supplied by
ternary Talisman.

Define L_P(n) to be the minimum positive odd x>=13 with all
prefix states >=x through n and all prefixes maximum-carry.
The final maximum already implies earlier maxima. RP-05
restricts V to a finite rank chamber. For each maximal word
the canonical deck x=2U+1+2Pq (q>=0) meets x>=13 and the
upper bounds x<=floor(C_i/(P_i-H_i)) for every P_i>H_i;
all other prefix bounds automatic. This gives an exact finite
integer interval (infinite upper allowed); the minimum over the
finite rank chamber is L_P(n). The executable uses a best-first queue keyed by the exact minimum of each safe prefix interval. Each child interval is a subset of its parent; a first depth-n pop therefore has the globally least seed, without a numerical source cap. The finite branching rank window ensures termination; no polynomial runtime claim. For each n a sufficiently large
all-one source realizes it as a finite upper bound (not
necessarily the minimum). L_P(n) is nondecreasing by heredity
and safe-prefix inclusion. If Collatz holds, every x>=13
eventually descends, so L_P(n)->infinity by finite-window
exhaustion. Conversely, if Collatz fails its least positive
odd counterexample is >=13, is forever safe and forever
maximal by RP-02. Thus

    Collatz iff L_P(n) -> infinity.

Exact uncapped minima at n=1..40 and held-out n=45,50 are 15 for n=1..3, 27 for n=4..36, and 703 for the sampled n=37..50. A separate increasing-source loop agrees at each sampled height. This is finite validation only; no asymptotic claim.

This is a strengthened necessary-form frontier relative to
RC forward-only, but weaker than FA's general component
minimum check. It is not a new independent equivalent proof.

**Open RP-08.** Prove selected-source extremal escape
impossibility (or divergence of L_P) by actual global phase
constraints. Candidate probe: a simultaneous bound on coherent
staircase regeneration in the maximum-carry tree, using native
FR rank, SS/SB exact block-switch core, and a paid quotient
innovation gate. Must force descent or positive innovation,
not just show an average over the entire rank chamber. Hostile
alternatives: always-extremal rooted charge classes, moving
all-one preload, FA/SS finite rectangle shields, singular
high-discharge reset, and aperiodic low-valuation escape.
No nontrivial cycle or fixed-positive-source escape excluded
by the present theorem. The proof obligation is a pathway gap,
not an access gap or a completed proof.

Reproduce: from repository root, run
python research/2026-12-27/principia_reticuli_pascaliani/probe.py
and python -m unittest discover -s tests -p 'test_*.py'.
