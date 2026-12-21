# PRINCIPIA TURRIS RADICALIS
## Native BBP zero section, one-deck solenoid descent, and the arithmetic lifting defect

2026-12-21 — pi-only additive research child of #980 at
0b1773c410de4c04090c868a0b8006764a9e56e9. No core, main, consolidation or
previous donor edits. Headline pi base-16 normality remains OPEN.

### 0. Hole contract and provenance

Target: normality of alpha=pi/16 in base b=16, using the actual zero-seeded
four-pole rational recurrence, not an arbitrary sequence of local primes.
[Main XXXI B](../../../docs/integration/main_xxxi/FRONTIER.md) identifies the
selected carry/complement and digit-density wall. #980
[OC-07/08](../principia_categoriae_originis/CATEGORIA.md) formulates a family
of radix cylinder transport problems. We replace that family by one deck
generator on an invertible natural extension, with an exact algebraic filling
of every nonconstant character. No estimate of a Weyl sum is used in the
filling. The remaining hole is **realizing that generator on the marked
chronological arithmetic history**, not proving Haar uniqueness again.

Prior donors (read at exact pins; do not claim priority):
- [#960 OC-01 at c816f48](https://github.com/femboy2112/SUCC/blob/c816f48b1e4052db7a2dc9c4e7ddaf66fc1475bc/research/2026-12-17/principia_oleo_chemiae/MANUSCRIPT.md):
  binary force and steady isometries.
- [#963 VC-01 at 903d846](https://github.com/femboy2112/SUCC/blob/903d8468c8cb60d8a70e1a307774f1ceeee81634/research/2026-12-17/principia_vacui_conjugationis/MANUSCRIPT.md):
  EXACT F_2(0)=0 already proved by eighth-root filtering. TR-01 gives a second,
  shorter reflected differential proof, not a claim of novelty for the theorem.
- [bbp_atomic_substrate.py](../../../observational_succ/bbp_atomic_substrate.py):
  reduced quartic and two quadratic blocks; [bbp_natural_carrier.py](../../../observational_succ/bbp_natural_carrier.py):
  actual natural orbit, exact rational forcing and tail enclosure.
- Bailey, Borwein and Plouffe, [On the Rapid Computation of Various
  Polylogarithmic Constants](https://ntrs.nasa.gov/api/citations/19970009337/downloads/19970009337.pdf)
  (NAS-96-016), authentic pi identity. Aarts and Fokkink,
  [Mappings on the dyadic solenoid](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/CMUC/pdf/cmuc0304/aartsfok.pdf),
  2003, classical inverse-limit group. The solenoid calculations below are
  direct; no claim of originality for its group or Haar uniqueness.

Rivals: (A) exact binary isometry plus local deck automorphism lifts to source
time; (B) deck requires a new chronological correspondence. TR-05 disproves
the literal lift of A at every nonnegative integer; TR-06 disproves fixed
bounded-lag lifts. (C) growing all-place congruence and arbitrarily accurate
real forcing approximation suffice without the exact rational source mark.
TR-07 constructs counterexamples with arbitrary prefix and precision. The
source history must not be erased under any of these operations.

Three candidate cuts: more refined finite character cancellation (retains
old dependency); prime-bank Galois averaging (not an action on actual time);
natural extension and deck correspondence (chosen: exact generator closure
and refutable source-lifting problem). No global proof by category declaration.

### TR-01. The reflected differential selects the zero section (PROVED, alternate proof of VC-01)

Use the literal r(n) for all ordinary integer n, and its reduced form

    r(n)=(120n²-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)],
    U_0=0, U_n=b U_(n-1)+r(n), b=16.

There are no poles at integer n. The denominator is odd on Z_2. The numerator
difference quotient is odd, the denominator difference quotient even, hence
v2(r(x)-r(y))=v2(x-y) for distinct x,y in Z_2. The uniform series

    F(x)=sum_(j>=0) b^j r(x-j)

is a Z_2-valued isometry: r(x)-r(y) is (x-y) times an odd unit and all later
terms have four or more extra binary powers. Each reduction is a permutation,
so F is onto. F(x)-b F(x-1)=r(x); the continuous solution is unique by
iteration of the homogeneous recursion. These are OC-01 facts.

Here is an alternate proof of VC-ORIGIN. The reflected rational differential has
the formal power series and reduced expression

    H(t)=(-4t^6+2t^3+t^2+t)/(1-16t^8)
        = t(t-1)/[(2t²-1)(2t²-2t+1)].

Termwise formal integration evaluated at t=1 in Q_2 gives precisely F(0),
by the four original fractions at n=-j. Series convergence follows from
the factor 16^j, even after division by 8j+a. H(t)=t^-2 R(1/t), where
R(t)=(4-2t³-t⁴-t⁵)/(16-t^8) is the already authenticated reduced BBP
kernel. The real change of variable is not used as a p-adic analytic
continuation through a pole.

In K=Q_2(i), i²=-1, let a=1+i, c=1-i. Put Q1=1-2t² and
Q2=(1-at)(1-ct)=1-2t+2t². Direct differentiation shows

    H(t) = d/dt [
       (log Q2-log Q1)/8
       + (log(1-ct)-log(1-at))/(4(a-c))
    ].

All logarithms mean the convergent p-adic series log(1+u), |u|_2<1.
The decomposition log Q2=log(1-at)+log(1-ct) is the formal
identity with zero constant terms and converges at t=1, since
v2(a)=v2(c)=1/2. So does log Q1. The integral identity is simply equality
of formal power series with coefficientwise primitive, evaluated where
these series converge; no p-adic path-integral assumption.

At t=0 all logs vanish. At t=1 we have Q1=-1, Q2=1,
1-a=-i and 1-c=i. All are torsion principal units; log of each is zero
by log(z^m)=m log(z). Thus F(0)=0 exactly. This is the same theorem as
VC-01 by a logarithmic derivative of the reciprocal quartic rather than
an eighth-root sum. The exact source selects the origin intrinsically.

Consequently for every nonnegative integer n, U_n=F(n) in Q_2.
The recurrence extends uniquely to ALL n in Z by inverse rational steps,
and agrees with F there as well. In particular

    v2(U_n-U_m)=v2(n-m), n!=m in Z,
    F^{-1}(0)=0.

The zero section is not a limiting calibration. Each full binary address
block permutes all source residues at every resolution starting from n=0.
This is local arithmetic Haar, not pi normality.

### TR-02. The exact native solenoid and its observation category (PROVED)

Let Sigma_b be the inverse limit of circles with bonding multiplication b.
Use coordinate j>=0 in T=R/Z, x_j=b x_(j+1). Define i(t)_j=t/b^j mod1
(t real). This is an injective dense homomorphism R->Sigma_b: a cylinder
depending on finitely many coordinates is determined at its deepest level,
where i(R) is onto. The automorphism M:x->b x has inverse left coordinate
shift, and deck translation D:x->x+i(1). Its zeroth projection is unchanged,
its first projection rotates by 1/b. M D M^-1 = D^b. More generally
M^-k D M^k adds i(b^-k): a single generator produces translations by
i(Z[1/b]), dense since this subgroup is dense already in R. This is a
literal group action, not identification of a finite field with a continuum.

The native rational path is s_n=i(U_n) with
s_(n+1)=M s_n+i(r(n+1)), s_0=0. Keep chronological labels and the original
forcing even if a projected phase collides. Let R_n=sum_(j>=1)b^-j r(n+j).
The BBP identity gives U_n+R_n=b^n alpha; since r(n)->0, R_n->0.
Consequently i(U_n) and i(b^n alpha) are asymptotically equal in the
compact solenoid. This is exact in the observation quotient below; no
digit-boundary assumption is needed for continuous observables.

Let L=bounded complex sequences modulo null sequences, and define
A(f)=[(1/N sum_(n=0)^(N-1) f(s_n))_N] for continuous f.
It is positive on nonnegative real functions, normalized, linear, and
A(M^*f)=A(f): r(n)->0 and uniform continuity yield null average
errors, while index shift loses only endpoints. This is actual BBP
observation from zero, not a freely chosen stationary state.

It follows that A((M^*-1)f)=0 and also A((M^-1)^* f)=A(f).
The open arrow is A(D^* f)=A(f). If so, the full group generated by
M and D acts trivially on A by precomposition. All continuous translations
act trivially by density and uniform continuity. Equivalently every weak
cluster of the empirical measures is the unique normalized Haar state.
The inverse limit Haar projects to Haar at every circle; hence normality.
Conversely base-b normality makes the zeroth marginal Haar, and every
finite-coordinate marginal Haar because its time index differs by a fixed
lag. On the actual path, each coordinate of i(U_n) differs by a vanishing
real error from the eventual true lagged phase. Cylinder functions
approximate continuous functions uniformly on the compact inverse limit;
so normality gives full Haar and deck invariance.

### TR-03. Exact character filling by ONE deck generator (PROVED)

For q=h/b^j in Z[1/b] define the character chi_q(x)=exp(2 pi i h x_j).
Compatibility of coordinates makes this independent of representation.
Products, conjugates and constants generate the trigonometric algebra;
it separates points, hence is uniformly dense (Stone-Weierstrass).
M^* chi_q=chi_(bq), D^* chi_q=e(q)chi_q, e(q)=exp(2 pi i q).

For nonzero q choose k>=0 so u=q/b^k is not an integer. Then the
literal character identity is

    chi_q = (M^*-1) sum_(j=0)^(k-1) chi_(b^j u)
            + (D^*-1) chi_u/(e(u)-1).

Empty sum is zero. The first part telescopes from chi_u to chi_q, the second
is exactly chi_u. This is an explicit finite causal/observational filling:
the quotient by time and deck boundaries is one-dimensional, represented
by the constant. Haar annihilates both boundaries and fixes 1, proving
the quotient does not collapse constants. No spectral estimate is
required for this algebraic step.

One need not prove deck invariance on the entire solenoid independently.
For q=h/b^j, h!=0 choose an integral m not divisible by b such that
q=b^a(m/b) for an integer a (divide h by its maximal b-power).
Stationarity under M and its inverse makes A(chi_q)=A(chi_(m/b)).
Thus only the FIRST cover deck invariance on C(T) under rotation by 1/b
is required, for all continuous tests on that cover. Equivalently require

    y_n = U_n mod b in R/bZ,
    A_1(g(y_n+1)-g(y_n))=0 for every continuous g on R/bZ.

The first cover is indeed y_n/b. Raw recurrence gives
y_(n+1)/b = U_n+r(n+1)/b mod1, so the first-cover marginal agrees
in the limit with the zeroth. The proof includes composite b=16:
division is by b, not by an arbitrary common prime.
This compresses the independent all-k transport *construction interface* in
OC-08 to a single deck action; existence is still equivalent to normality.
The universal algebra itself is settled, not the selected action.

### TR-04. The precise source-to-deck lifting square (PROVED criterion)

On the true BBP source define the following different observations on the
same marked time n:

    z_n = U_n mod b in Z/bZ, via the odd-denominator rational number;
    y_n = U_n mod b in R/bZ, via the real quotient;
    c_n = y_n - j(z_n) in R/bZ,

where j embeds the integer residue as a real residue (well-defined group map).
The raw carry c is a real circle coordinate, not an integer digit or a
freely selected phase. Thus y=z+c in the common observation. TR-01
authenticates z=F(n) mod b exactly. The readouts are not interchangeable.

The elementary deck candidate is (z,c)->(z+1,c), producing y->y+1.
A time correspondence consists of partial bijections P_N of I_N with
negligible complements of domain and image, retaining both original times.
If z_(P_N n)=z_n+1 mod b outside a negligible set and the circular difference
c_(P_N n)-c_n tends to zero in density (for each positive epsilon the
fraction with distance>epsilon tends to zero), then it realizes the deck
on y. Uniform continuity and change of finite counting labels imply
TR-03's first-cover law. No convergence rate needed. This is a genuine
commuting square: z is an exact finite cover and c comparison is the
explicit residual. It does not assume independent marginals or replace
the real phase with a binary observation.

A weaker sufficient existence target ignores z and asks for a time
correspondence with y_(P_N n)-y_n-1 ->0 in density on R/bZ. This too is
equivalent to normality if arbitrary readout-dependent matching is
allowed: if normal, partition R/bZ into bL equal cells compatible with
translation by 1, match the minimum of counts in each b-cell rotation
cycle, and let L grow by diagonalization. Unmatched mass tends to zero,
and matched cell diameter tends to zero. This is a converse witness,
not an admissible source-native construction. No equivalence is claimed
for the stronger simultaneous (z,c) construction without an additional
relative equidistribution proof. The chosen engineering target is to build
the latter from exact pole history, not from a lookup of phase labels.

### TR-05. The local deck exists exactly; it cannot lift to ordinary integer time (PROVED no-go)

There is an exact continuous binary odometer

    J=F^-1 composed with (+1) composed with F on Z_2.

It is a conjugate of addition, not necessarily ordinary time successor.
For every ordinary n>=0, J(n) is NOT an ordinary integer. Indeed if
J(n)=m in Z, TR-01 and injectivity of Q->Q_2 imply U_m=U_n+1 in Q.
For all integer j, r(j)>0: its reduced quadratic numerator is positive
at j<=0 or j>=1, and its four denominator factors have the same sign.
All U_m for m<0 are negative by inverse recurrence. U_0=0,
U_1=47/15>1, and U_(n+1)-U_n=15U_n+r(n+1)>1 for n>=1.
Thus no integer m can have U_m=U_n+1. This is not a claim about
finite residue increments: the full conjugate deck fails to preserve the
rational integer source section everywhere on the positive ray.

Exactly at binary aperture k, J_k is a permutation of residues mod2^k.
For any complete block of that length define the canonical representative
lift P_k by replacing the residue n mod2^k by J_k(n mod2^k), keeping
the block index. P_k is a real time permutation and cycles the local
clock; it has no automatic action on c. At k=4, F(n) mod16=r(n) mod16
equals 2(n mod2)-n mod16 (checked by the sixteen residues of the reduced
polynomial). This involution yields a particularly simple lift on Z:

    P(n)=n+1 for even n; n-3 for odd n,
    P²(n)=n-2.

It is a bijection of Z, preserves counting asymptotically on the positive
ray, and increments z. TR-06 kills its proposed real deck law. The
finite-depth P_k are tested on actual rational history below; finite
failure fractions do not alone determine the behavior of arbitrary
growing-depth choices.

There is an even closer hostile control using the *same literal source*:
the negative ray U_-n is generated by the exact backwards recurrence
anchored at zero, retains the full binary isometry, and tends to zero
in R. The last assertion follows by the contraction 1/b and
r(-n)->0: split the geometric sum into a fixed prefix and a tail uniformly
small. It has binary Haar and a real phase concentrating at zero, not Haar.
History orientation is load-bearing even without changing a source pole.

### TR-05b. No continuous real-phase readout descends through the binary clock (PROVED)

Even allowing arbitrary continuous functions of the exact source address in
Z_2 is insufficient. There is no continuous G:Z_2->T satisfying
d_T(G(F(n)),theta_n)->0 along all positive n, where theta_n={b^n alpha}
and d_T is circular distance. This includes exact descent as a special case.
Because F is an isometry, for L=2^k the distance between F(n+L) and F(n)
is exactly 2^-k in the binary metric. Compactness gives uniform continuity
of G. Choose k large enough and then n sufficiently large that
d_T(theta_(n+L),theta_n)<epsilon<1/(b+1) for EVERY n>=n0.
Take the signed representatives delta_n in (-epsilon,epsilon).
The radix dynamics forces delta_(n+1)-b delta_n to be an integer, of
absolute value <(b+1)epsilon<1. Hence delta_(n+1)=b delta_n as reals.
Boundedness for every future n implies delta_n=0 for n>=n0. In particular
(b^L-1)b^n0 alpha is an integer, contrary to irrationality of pi.
The proof also applies to the real first-cover readout y_n/b since
it approximates theta_(n-1) at large n.

Thus a continuous real projection out of the exact complete binary
carrier is not merely unproved; it is impossible even with vanishing
pointwise asymptotic errors. This does NOT rule out discontinuous,
density-quotient or genuinely adelic correspondences that retain the
actual rational section. No claim about measurable maps defined freely
on the countable integer diagonal or convergence merely in density.

### TR-06. Local finite-lag decks are structurally impossible (PROVED)

Suppose the actual pi source admits an almost-counting-preserving time
correspondence P_N with the real deck law on y as in TR-04. Then TR-03
forces Haar, hence the corresponding base-b digit stream is normal.
If the displacements |P_N n-n| were bounded by one fixed C outside
negligible sets, choose a positive-measure cylinder of the true phase
consisting of a run of zero digits of length >2C+3. For n in the central
positions of such runs, all phases y_m for |m-n|<=C lie arbitrarily close
to 0 in R/bZ: choose a longer run if necessary. More explicitly pick
L>=2 such that b^(1-L)<1/8; require the L first digits of theta_(n+d-1)
zero for every integer |d|<=C, i.e. one all-zero block of length 2C+L
starting at n-C-1, ignoring fixed endpoints. Then b theta_(m-1)
belongs to [0,b^(1-L)] for every such m. Raw y_m differs circularly
from b theta_(m-1) by R_m ->0. Thus y_(P_N n)-y_n is close to zero,
not +1, on a set of positive lower density b^-(2C+L), contradiction
to the real deck law. This uses normality only as a CONSEQUENCE of the
assumed law, so rules out the bounded-lag law unconditionally.
In fact for every C, a successful deck needs displacement >C on a
positive lower density of indices (up to its discarded exceptions).
This is a structural support obstruction, not a required rate of convergence.

The elementary lift P above also yields a purely algebraic obstruction:
if y_(P n)=y_n+1 in the density sense, applying twice gives
y_(n-2)=y_n+2. Native recurrence gives y_n=b² y_(n-2)+o(1) on R/bZ.
Combining confines any empirical cluster to a finite solution set of
(b²-1)y=-2b² mod b, incompatible with Haar forced by the deck law.
Counting-preserving reindexings make the two applications legitimate.
Hence the most obvious perfect binary odometer lift cannot be the
real one. Do not confuse a finite clock permutation with the missing
transport.

### TR-06b. The compact binary full-group obstruction (PROVED)

A particularly natural source-time category consists of arrows of the form
n -> n + a(F(n)), with a:Z_2->Z continuous into the discrete integers
and satisfying the declared bijection/legality contract. Compactness forces
the image of a to be finite, so every such arrow has bounded displacement.
Finite words in such arrows, their inverses (when legitimate), and finite
piecewise combinations still have bounded displacement. Any fixed arrow or
fixed finite word in this category is therefore ruled out as the real
deck by TR-06. The conclusion also applies directly to other bounded
cocycles, not just continuous ones. In particular a finite alphabet of
compact-address shifts does not provide the desired morphism unless it
has a genuinely unbounded, source-dependent composition rule.

This identifies an architectural requirement on the next grammar: carry
the noncompact conductor/prime-divisor history (such as the actual odd
pole births of #960) or another authenticated unbounded address mark.
A growing number of compositions can give unbounded displacements but
does not by itself prove the real carry law. We do not declare any particular
prime birth operation to implement that law; this is a necessary escape
from a precisely delimited morphism class, not proof that every bigger
category succeeds.

### TR-07. All-place asymptotic counterfeit theorem (PROVED)

The insufficiency is stronger than marginal Haar. Given ANY finite authentic
prefix length K, ANY sequence of positive error tolerances eta_n, n>K,
and ANY nested even integer moduli M_n (which can contain every prime power
cofinally), there exists an alternative rational zero-seeded history V_n
with odd denominators, satisfying:

* V_n=U_n for n<=K.
* V_n-U_n in M_n Z_p for every prime p dividing M_n, n>K.
* Its forcing t(n)=V_n-bV_(n-1) obeys |t(n)-r(n)|<eta_n for n>K,
  and can be kept positive and strictly decreasing.
* lim b^-n V_n=alpha' where alpha' is a dyadic rational; hence its real
  phase tends to zero, not Haar.

We can choose alpha' distinct from irrational alpha and as close to
alpha as desired; the proof is existence plus exact rational construction,
not a mutation accepted as the real source.

Proof. First shrink eta_n if desired so any perturbation <eta_n preserves
positivity and strict decrease: r(n)>0, r(n)>r(n+1) for n>=1 by the
positive moment representation
r(n)=integral_0^1 t^(8n-8)(4-2t³-t⁴-t⁵) dt, with numerator positive
on [0,1). Include the previous margin at the prefix boundary.
Choose positive eps_n for n>=K with b eps_(n-1)+eps_n<eta_n
for n>K, e.g. use one quarter of the minimum adjoining tolerances divided
by b. Make eps_n->0. Select a dyadic rational alpha' with
|b^K(alpha'-alpha)|<eps_K (density of dyadic rationals).
Write W_n=b^n alpha'-R_n. This is the real target unwrapped history;
W_n-bW_(n-1)=r(n) exactly. At n=K, |U_K-W_K|<eps_K.

For each n>K, let V_n=U_n+M_n j/(1+M_n L), for integers j and L>=0.
Denominator is odd; for p|M_n the difference from U_n has valuation
>=v_p(M_n). The set of such differences is dense in R because the
grid spacing M_n/(1+M_n L) tends to zero. Pick L and j to ensure
|V_n-W_n|<eps_n. All choices are implementable to strict tolerance using
the rational BBP tail enclosure, with no external digits. For n<=K
use V_n=U_n. The forcing difference at n>K is
(V_n-W_n)-b(V_(n-1)-W_(n-1)), hence has the required accuracy and
positive/decreasing forcing if the tolerances were shrunk. At n=K+1
the estimate uses the already fixed V_K. Finally b^-n V_n tends to
alpha', and V_n mod b tends circularly to zero as n grows, since b^n alpha'
is eventually a multiple of b and R_n,eps_n->0.

Taking M_n with increasing prime banks makes the asymptotic local
history congruent at every prime and arbitrarily prescribed finite
depth; the difference of forcings also has the previous modulus in the
local valuations. Any fixed finite time difference has cofinal local
agreement. Clear actual rational denominators to apply odd-prime
formal scalar jets from EJ-03; this cannot decrease the valuation of
the cleared discrepancy (compare at identical denominator). This does
not assert full-germ equality at any individual time, only arbitrary
finite precision along varying times. Taking eta_n superalgebraically
small makes every fixed finite real difference of the forcing asymptotically
indistinguishable to arbitrary algebraic order as well.
A finite prefix, exact zero seed, and arbitrarily strong asymptotic
real/local approximation of the source thus do not force normality. The
counterfeit forcing is NOT the exact rational four-pole function.
Full analytic pole identity/chronology rules it out. This shows why
replacing genuine source by asymptotic jet data cannot pay the open
transport debt.

### 8. Verdict / next lamp

TR-01 is an alternate proof of prior #963, explicitly not a new theorem of
that result. TR-02/03 give the exact categorical closure once the ONE
native deck acts: time boundaries plus deck boundaries fill every
nonconstant character. TR-04 spells out the distinct dyadic address and
real carry marks, so the lift is a checkable commutative square. TR-05/06
exhibit categorical lifting obstructions; TR-07 forbids any proof that
only preserves finite prefixes and asymptotic observations, even cofinal
precision in every local place with arbitrary forcing accuracy.
These are new proof instruments/guards, not a new proof of pi normality.

OPEN: construct a source-native almost-counting-preserving correspondence
from the literal pole-divisor arithmetic, with non-bounded chronological
lags, that realizes the one real deck. The strong version couples the
binary increment to the real carry fiber via TR-04; raw 2-adic deck
cannot be restricted to integer time. The next lamp is a grammar of
legal reindexing diagrams built from exact source denominator activations
and actual chronological compositions, with a proof of coverage and of
carry-fiber transport independent of any uniformity premise. Direct
readout matching, enlarging prime banks, or declaring the abstract deck
to act on the executed path does not pay it. The global status stays OPEN.
