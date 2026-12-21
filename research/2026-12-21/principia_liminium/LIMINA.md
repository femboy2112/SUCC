# PRINCIPIA LIMINIUM
## Endpoint-generated relative deck, chronological gauge and joint prime sewing

2026-12-21 — additive pi-only child of #981 at
9091b6aa954ce6e4298840d7fedd63324cd1da1e. No earlier paths, main, core or
consolidation edited. Headline pi base-16 normality remains OPEN.

### 0. Hole contract: from analytic deck to executed deck

User's direction: the unbounded chronological deck in TR-04 is supported
by the analytic endpoints and their coupling. Steelman: do not add a
translation to an arbitrary carrier, derive its primitive generator from
the literal BBP relative period, with the same origin and forcing.
Then identify what would make it a morphism of the actual time observer.

Pinned provenance:
- [#981 TR-01–07](../principia_turris_radicalis/TURRIS.md): one-real-deck
  criterion, exact binary source, bounded-lag and approximation obstructions.
- [#980 OC-02](../principia_categoriae_originis/CATEGORIA.md): time-dependent
  gauge can rewrite any unmarked affine history.
- [#253 G1–G6 at 2ab8a85](https://github.com/femboy2112/SUCC/blob/2ab8a8527b7ba3f990d75fd618a4bfd034b26b4b/research/2026-10-24/PI_SOURCE_GENESIS_GREEN.md):
  authentic Green period, reduced quartic, Pell endpoint coefficients.
  These are inherited results, not newly discovered coefficients.
- [#960 OC-01/02/03 at c816f48](https://github.com/femboy2112/SUCC/blob/c816f48b1e4052db7a2dc9c4e7ddaf66fc1475bc/research/2026-12-17/principia_oleo_chemiae/MANUSCRIPT.md):
  exact pole marks, genuine ternary births and common-N sewing.
- [#963 VC-01 at 903d846](https://github.com/femboy2112/SUCC/blob/903d8468c8cb60d8a70e1a307774f1ceeee81634/research/2026-12-17/principia_vacui_conjugationis/MANUSCRIPT.md):
  exact binary zero-section identity; used without priority claim.
- [bbp_atomic_substrate.py](../../../observational_succ/bbp_atomic_substrate.py)
  and [bbp_natural_carrier.py](../../../observational_succ/bbp_natural_carrier.py).
  Classical BBP identity: Bailey et al. [author-hosted paper](https://www.davidhbailey.com/dhbpapers/digits.pdf).

Three distinct meanings of endpoint transport:
(A) loops of the marked integration contour (absolute periods);
(B) exact relative differential/coboundary action (boundary periods);
(C) actual chronological reindexing that preserves asymptotic counting.
A and B have exact algebraic tests; C is the missing proof. The new
primitive deck is PROVED in B. Equalizing B and C just by naming an
operator is REFUTED by LM-04 and LM-07. The weakest sufficient C-level
theorem is TR-04's co-negligible real-deck correspondence, whose source
support must be constructed, not chosen by completed phase matching.
Here we derive the relative endpoint sewing form and exact odd-prime
twist necessary for a particular stronger local-preserving lift.
No theorem of normality is inferred from it.

### LM-01. The two-endpoint relative arithmetic category (PROVED)

Set b=16, P(x)=4-2x^3-x^4-x^5, and

    R(x)=P(x)/(b-x^8)=(1-x)/D(x),
    D(x)=(2-x²)(x²-2x+2)=4-4x+2x³-x⁴,
    g_n(x)=x^(8n) R(x), n>=0.

The positive interval is [0,1]; none of the four poles lies there.
Use the rational ring A=Q[x,1/D(x)] with its marked endpoints 0,1.
Let Omega=A dx and dA denote exact rational differentials. Define a
relative period vector space explicitly by

    E = Omega / {df : f in A, f(0)=f(1)}.
    H = Omega/dA.
    e = [dx] in E.

These are elementary relative/absolute de Rham models on the punctured
affine line, but the argument needs no abstract comparison theorem.
There is a short exact sequence

    0 -> Q e -> E -> H -> 0.

Indeed the kernel consists of exact forms df modulo forms whose primitive
has equal endpoint values; [df]=(f(1)-f(0))e because subtracting that
multiple of x gives equal endpoint values. Integration on the actual
oriented interval descends to E and sends e to 1, so e is nonzero.
The absolute class depends on residues: over a splitting field, partial
fractions express any rational differential as derivatives of rational
functions plus simple-pole logarithmic terms. Thus zero absolute class
has all residues zero. The same implication suffices over Q (or descend
a primitive by field trace). Do not confuse the 2/3-adic time poles of
r(n) with the four analytic x-plane poles of D.

Let h_n=[g_n dx] and T_n=int_0^1 g_n(x) dx. Pointwise,

    g_(n+1)=b g_n - p_n,   p_n=x^(8n)P(x),
    int_0^1 p_n dx = r(n+1).

The polynomial p_n dx is exact, so

    h_(n+1)=b h_n-r(n+1)e,
    h_n=b^n h_0-U_n e,
    T_n=b^n alpha-U_n,       alpha=T_0=pi/16,
    U_0=0, U_(n+1)=b U_n+r(n+1).

h_0 has nonzero residue, so h_0,e are independent; the entire marked
history lies in their genuine two-dimensional relative period plane.
This does NOT contradict #253's infinite Hankel rank of T_n: the
affine time arrow is driven by the time-dependent r(n), not one fixed
autonomous linear matrix generating the scalar sequence.

The source history is precisely the extension coordinate -U_n coupled
to its absolute scale b^n, not merely the real number T_n. The map
h_n->absolute class remembers n exactly (b^n [h_0]). The zero origin
chooses h_0, and every subsequent relative coefficient is forced.

### LM-02. Unit deck from the native endpoint derivative (PROVED)

The endpoints and the numerator zero give

    g_n'(0)=0, g_n'(1)=-1      for EVERY n>=0.

At n>=1, the first assertion is the zero of order 8n; at n=0 it follows
from R'(0)=0 (original polynomial has no linear term). At x=1, R(1)=0,
D(1)=1 and R'(1)=-1; the derivative of x^(8n) contributes zero there.
Hence

    [d g_n']=[g_n'' dx]=-e,
    integral_0^1 g_n'' dx=-1.

This is a primitive unit boundary generated directly by the exact
source kernel, with no inserted arbitrary term. In the relative plane
define a marked affine fiber h_n^(a)=h_n+a[g_n'' dx]=h_n-a e,
a in Z[1/b] (integer a for the elementary deck). D_n sends a->a+1.
It translates the arithmetic extension coordinate U_n by one, retaining
the same absolute residue class and chronological index. Its powers
translate by integer multiples of the unit. This is an action on the
relative fiber, not iteration of the differential operator I+partial_x²
on its previous output.

Time on these fibers A_n(v)=b v-r(n+1)e satisfies

    A_n D_n = D_(n+1)^b A_n,
    A_n(h_n^(a))=h_(n+1)^(b a).

It has exactly the conjugacy type of the M,D solenoid law in TR-02;
inverse time here is an algebraic inverse between marked levels, not
an execution of the source backward. Its analytic seam is not assumed:
differentiate the original recurrence twice to get

    g_(n+1)'' = b g_n'' - p_n'',
    [p_n'' dx]=(1-b)e=-15e,

since P(1)=0,P'(1)=-15 and p_n'(0)=0. The source differential generates
the deck and determines the commutator at the next endpoint.

Higher endpoint jets: write s=x-1. Then

    g_n(1+s)= -s (1+s)^(8n) /[(1-2s-s²)(1+s²)].
    1/[(1-2s-s²)(1+s²)] = sum a_j s^j,
    a_0=1, a_j=2a_(j-1)+2a_(j-3)+a_(j-4).

The coefficients are inherited from #253 G4 (Pell products); the
negative-index coefficients are zero. For j>=1,

    g_n^(j)(1)=-j! sum_(ell=0)^(j-1) binom(8n,ell) a_(j-1-ell).

For j<8n, g_n^(j)(0)=0. Thus for each fixed higher derivative order
and sufficiently large n, [g_n^(j+1) dx] is an integer multiple of e,
with an explicit polynomial in n of degree j-1. For example
g_n''(1)=-16n-4, so the corresponding third differential contributes
-(16n+4)e when the zero endpoint contribution vanishes (also at n=0
because R''(0)=0). The first derivative primitive is already -e:
all these relative derivative classes lie on one boundary rail, whereas
their full germs and arithmetic labels are not claimed equal. At n=0,
[g_0' dx]=-(1/4)e; for n>=1 [g_n' dx]=0. The origin anomaly is
preserved by [p_0' dx]=-4e and [p_n' dx]=0 thereafter.

### LM-02b. The chronological endpoint fold and its natural zoom (PROVED)

Keep the ORIGINAL lower endpoint zero, and permit the upper endpoint x
as a declared analytic parameter, not an executed time change. Define

    U_n(x)=integral_0^x (b^n-t^(8n))R(t) dt
          = sum_(j=0)^(n-1) b^(n-1-j) integral_0^x p_j(t) dt.

This is a rational polynomial, not a new transcendental input;
U_n(0)=0 and U_n(1)=U_n. The identity follows from the exact polynomial
division (b-x^8)R=P. Direct differentiation gives the authentic
chronological endpoint

    U_n'(1)=0,
    U_n''(1)=-(b^n-1).

In particular the analytic fold is not a generic lens scaled by fiat.
Its growing curvature is precisely the coupling to the radix clock.

Let eta>=0 be fixed (or eta_n->eta with eta_n bounded), and take
x_n=1-eta_n/4^n for all sufficiently large n. The exact substitution
t=1-u/4^n gives

    U_n(1)-U_n(x_n)
      = integral_0^(eta_n)
           u [1-b^(-n)(1-u/4^n)^(8n)] / D(1-u/4^n) du
      -> eta²/2.

This follows by uniform convergence on any bounded u-interval;
D(1)=1 and the remaining b^-n term tends to zero. The same quadratic
fold holds from the other side for small signed eta (analytic
neighborhood free of poles): substitute over the signed interval;
the integral of u from 0 to eta is eta²/2 even for negative eta.
At eta=sqrt(2) the real phase changes by -1, the inverse elementary
deck; equivalently at eta=sqrt(30) its displacement -15 is +1 in
R/16Z. Thus a vanishing analytic endpoint movement CAN generate the
finite deck. This is a distinct native realization from the
differential boundary operator of LM-02, and also shows the exact
scale at which moving the endpoint is not observationally negligible.
No normality assumption was used.

The analytic tail at the moving endpoint int_0^(x_n) g_n still tends
to zero, but alpha(x_n)=int_0^(x_n)R changes by order b^-n, which
radix magnifies. Each fixed force moment tends to the authentic one,
but it is not exact at the perturbed endpoint. In particular the
empirical observation on varying x_n need not coincide with the
empirical observation on the fixed endpoint x=1. Uniform continuity
in x cannot be applied to this growing chronological family.

#### The coupled two-endpoint normal form

The lower endpoint has a different native scale: for n>0,
U_n'(0)=b^n R(0)=b^n/4. Take y_n=lambda_n/b^n with
lambda_n->lambda>=0 bounded. Then

    U_n(y_n) = integral_0^(lambda_n)
       [1-b^(-n)(u/b^n)^(8n)] R(u/b^n) du -> lambda/4.

The same uniform convergence argument as at the upper endpoint applies.
The coupled endpoint loss of the interval [y_n,x_n] is therefore

    U_n(1) - (U_n(x_n)-U_n(y_n)) -> lambda/4 + eta²/2.

The two natural scales are b^-n at the lower endpoint and b^(-n/2)
at the upper. This is a native linear/quadratic fold pairing rather
than two freely rescalable horizons. The equation
lambda/4 + eta²/2 = d describes analytic endpoint displacements
of any chosen positive real deck magnitude d. It preserves the
original form of the polynomial source for each fixed interval,
not the authentic interval itself. No time-label or counting law
is induced merely by this two-parameter normal form.

In fact the literal first force already locks the marked positive
endpoints. P is positive on [0,1), vanishes at 1, and is negative
for x>1 (its derivative is strictly negative for positive x).
For any oriented interval [a,c] with 0<=a<=c in the positive
chart (e.g. c<sqrt(2)), integral_a^c P <= integral_0^1 P, with
equality only for a=0,c=1. Removing any nontrivial part of [0,1]
or adding a positive-length part above 1 strictly decreases that
integral. Thus nontrivial positive endpoint motions cannot even
preserve the first authentic forcing moment exactly. The zero
seed as a recurrence initialization is not by itself sufficient
to restore the geometrically marked zero endpoint.

### LM-02c. The fold cannot be the whole binary-real deck (PROVED no-go)

For x in Z_(2), the parameterized force
r_x(n)=int_0^x p_(n-1)(t)dt is integral at 2. In its literal four
monomials the only possible halves occur in the even powers
x^(8n-4), x^(8n-2) with odd unit denominators; their sum has no
2-adic denominator. (If x is even both powers are even; if x is
odd both half-numerators are odd and cancel modulo 2.)
Thus U_n(x) mod16=r_x(n) mod16.

If x is odd, its even powers are 1 mod8. The half terms therefore
have the same parity contribution as at x=1, the other terms do
likewise, and U_n(x) mod2=U_n(1) mod2=n mod2. If x is even, for
n>=2 every monomial is divisible by 16 after its at-most-one
power of 2 in the denominator. Hence U_n(x)=0 mod16.
These are exact all-address facts, not samples of a residue search.

A SAME-TIME endpoint fold that also seeks the stronger binary
deck z_n+1 must change parity and so must use an even x. For n>=2
it then requires z_n=15. The exact binary residue
z_n=2(n mod2)-n mod16 from TR-05 shows this is precisely n=3 mod16.
Thus single-upper-endpoint moving diagrams cannot realize the
simultaneous binary/real deck on more than one time residue
class, no matter how precise the endpoint zoom or how the
2-adic endpoint parameter is selected. On that class it CAN produce
both local deck labels and the asymptotic real deck on the MOVED
path: choose rational x_n even at 2 and within o(4^-n) of
1-sqrt(30)/4^n. Such rationals are dense in R (2j/(2l+1) fine
grids), so the local residue is zero and LM-02b gives +1 mod16.
Again these are different analytic source paths, not reindexed
authentic paths.

Even if both integration endpoints are moved independently, at
every even n both U_n(x) and U_n(y) are even for x,y in Z_(2),
so U_n(x)-U_n(y) cannot have the opposite binary parity. Moving
the zero endpoint also violates the stipulated origin unless
explicitly sewn. This reinforces the need for genuine chronological
motion in the coupled binary/real construction. It does not rule
out endpoint parameters with even denominators outside the declared
native 2-integral carrier or a purely real observation action; those
would require separate source legality and cannot simply substitute
for the marked binary clock.

### LM-03. Absolute loops cannot generate this relative arithmetic unit (PROVED)

This is an exact geometric discrimination, not a topological analogy.
Partial fraction reduction gives

    R(x)= x/[4(x²-2)] -(x-2)/[4(x²-2x+2)].

The residues at sqrt(2),-sqrt(2),1+i,1-i are respectively

    1/8, 1/8, -(1+i)/8, -(1-i)/8.

At every pole x^8=16; hence residues of g_n are b^n multiples of these.
By the complex residue theorem, the periods of all closed contours
in C minus the four poles are exactly b^n (pi/4) Z[i]: the integer
winding generators at each pole give the displayed lattice, including
its both generators. Closed contours have zero period against
g_n'' dx (exact differential). Varying an integration path from
0 to 1 without changing endpoints changes T_n by an absolute
period in this lattice. It can never change it by the nonzero
rational -1, because pi is irrational. In contrast LM-02 changes
the relative differential by an exact form with nonzero endpoint
difference, giving that unit without any absolute period.

Thus the endpoint deck is a RELATIVE arithmetic operation and not
an elliptic monodromy around a pole through some secretly changed
contour. At fixed n, its absolute class stays b^n[h_0], so it cannot
land on h_m for any m!=n; for m=n it changes a nonzero relative class.
The relative geometry realizes the deck on the ambient fiber, not
yet the original discrete section.

### LM-04. Endpoint gauge cancellation and zero-origin rigidity (PROVED)

Suppose we try to execute the analytic deck by modifying the differential
at each time in place. Let a_n be any rational sequence, and set

    g_n^a = g_n+a_n g_n'',
    T_n^a = T_n-a_n.

The resulting *actual* sewn forcing from these analytic endpoints is

    r^a(n)=b T_(n-1)^a - T_n^a
          = r(n)+a_n-b a_(n-1).

The zero-seeded recurrence for this modified force solves explicitly

    U_n^a=U_n+a_n-b^n a_0,
    U_n^a+T_n^a=b^n(alpha-a_0).

Proof by exact substitution; both zero seeds are preserved. Hence if
a_0=0, even a sequence of arbitrarily large endpoint deck changes
leaves the completed phase exactly unchanged: every change in the
raw arithmetic extension is canceled by the analytic endpoint tail.
If instead one insists r^a=r exactly, then a_n=b a_(n-1), so
a_0=0 forces every a_n=0. If one insists T_n^a->0, then a_n->0
since T_n->0. A raw unit shift at density one cannot be paid by such
a vanishing modification.

For example, a_0=0 and a_n=1 for n>=1 gives the raw deck U_n^a=U_n+1
at every later time; r^a(1)=r(1)+1 and r^a(n)=r(n)-15 for all n>=2;
T_n^a=T_n-1 cancels the shift in the completed phase. It is not the
authentic force or the authentic decaying endpoint tail. This is a
geometric realization of #980's affine gauge trap, now with the
literal derivative deck and a precise coupled-endpoint cancellation law.

Thus same-time derivative manipulation alone is not the sought time
correspondence. It is a coboundary on a marked section with two endpoint
marks; forgetting either mark produces a false proof. LM-02 establishes
an intrinsic primitive, not invariant counting on the executed section.

### LM-05. Exact two-endpoint correspondence and the prime-factor seam (PROVED)

For a forward chronological pair n<m, L=m-n, define the authentic sewn
endpoint period

    B_(n,m)=b^L T_n - T_m
           = U_m - b^L U_n
           = sum_(j=n+1)^m b^(m-j) r(j) in Q,
    h_m-b^L h_n=-B_(n,m)e.

These are the same coefficient of the relative extension, expressed
by two coupled analytic endpoints and by the literal rational source
interval. In particular the pairwise residue for the single deck is

    E_(n,m)=U_m-U_n-1=(b^L-1)U_n+B_(n,m)-1.

For backward pairs use the same definition B and L with negative b-power;
the forward finite sum is replaced by the negative of the corresponding
forward sum scaled by b^L. The rational equality remains exact.
No chronological morphism is added by asserting this equality.

In the stronger TR-04 lift, the local binary residue increments by 1;
then E in b Z_2 by the exact F isometry (and z readout). The remaining real
carry error is exactly E mod b in R/bZ. Since all rational source
denominators are odd, E/b has odd denominator after reduction whenever
the binary increment is valid. Its rational circle class decomposes
uniquely into the direct sum of its odd-prime primary components.
Explicitly for q=a/d reduced, d=p^s d' coprime to p, the p-component
pi_p(q) is the class of (a (d')^-1 mod p^s)/p^s in Q/Z (zero if s=0).
This follows by CRT of the numerator, and componentwise addition
commutes with integer scalars and with b^(-1) on odd torsion.

Consequently the real deck condition in density is exactly the convergence
of the **joint** circle sum of these endpoint-sewn primary carry defects
to zero in circular distance. An exact zero would require every component
zero by the direct sum; approximate zero does NOT imply individual
component cancellation. Their coherent signs must be retained. The
analytic endpoint difference, not either endpoint alone, is the rational
quantity that has these conductor components. This describes the
source-native coupling on which a real correspondence can act, rather
than a requirement to erase each prime before analysis.

### LM-06. Binary deck forces a full-depth odd-prime twist (PROVED conditional local sewing; exact obstruction)

Consider a prime p>=7 with even multiplicative order of b=16 mod p.
If a pair n,m has binary deck increment z_m=z_n+1 mod16, then m-n is
odd, by v2(U_m-U_n)=v2(m-n) from #963. In particular b^(m-n)-1 is a
p-adic unit (otherwise the even order divides the odd lag). This holds
for negative as well as positive lags.

If U_n has p-primary denominator depth a>0, i.e. v_p(U_n)=-a,
then (b^L-1)U_n has exactly that same depth. Should a proposed stronger
correspondence preserve the original p-primary phase from n to m,
the endpoint cocycle must satisfy

    pi_p(B_(n,m)) = (1-b^L) pi_p(U_n).

This follows by applying the primary projection to LM-05. The RHS has
order precisely p^a. A passive or p-integral new endpoint cannot supply
it; nor can a pure old-rail return b^L=1 modulo p. At p=17 (b=-1 mod17),
the leading scaled new endpoint coefficient must be 2 times the old
one modulo 17. This is exact phase orientation, not a sign guessed
from independent p-adic magnitudes. Equivalently, if v_p(U_n)=-a and
v_p(B)>-a, then v_p(U_m-U_n)=-a so that p rail cannot be preserved.

This is not a claim that successful *real* deck transport must preserve
p phases individually. It identifies the new, necessary joint twist
IF that stronger local-preserving sewing is attempted. The weaker real
law can use signed cross-prime approximation; LM-05 retains all signs.

The hard support is intrinsic and unbounded. There are infinitely many
distinct suitable primes: choose any prime divisor p_k of
16^(2^k)+1, k>=0. Its order of 16 is exactly 2^(k+1) (since its
2^k-th power is -1), so no p_k can repeat, and p_k>=7 (in fact
p=3,5 cannot divide these numbers). For any finite bank of such primes
and arbitrary positive depths a_p, impose

    8n-7 = p^(a_p) mod p^(a_p+1)    for each p,
    n = c mod 2^s                    for any marked binary class.

CRT gives a full arithmetic progression of positive times of positive
density. At all these n, the term 4/(8n-7) has depth a_p, while the
other three poles are p-units. The roots 7/8,1/2,3/8,1/4 are distinct
mod p for p>=7 and coefficients are units. Thus v_p(r(n))=-a_p.
By r(n)=U_n-bU_(n-1), at least one of the adjacent endpoints U_n,U_(n-1)
has depth >=a_p. Pigeonhole gives at least half the entire bank at one
of the two endpoints. This is a genuine simultaneous endpoint statement:
for any finite bank and depths, a positive-density set of endpoints
carries at least half of those deep rails. No independent-rail
probability, asymptotic distribution or Artin primitive-root hypothesis
is used. The endpoints may be different for different p; do not claim
all are active at one selected time without proof. The density depends
on the finite bank and no uniform positive density across an infinite
bank is asserted.

In particular at p=17 the four pole times are n=3,9,11,13 mod17.
Their adjacent endpoint pairs are disjoint, including across successive
periods. Each pair contains a negative-valuation U, so the lower density
of such source labels is at least 4/17. Thus a passive 17-rail return
on all but negligible sources is impossible for a binary increment
deck with local preservation. More generally a co-negligible
correspondence with the stronger local phase-preservation condition must
handle arbitrarily many full-depth endpoint twists on positive-density
sets (for each finite bank), not merely a fixed finite collection of
compact address permutations.

#### An executed positive local twist, with the real seam still open

The literal pair n=10,m=11 has z_10=6,z_11=7. The actual rational
17-primary component of U_10 is 5/17, that of U_11 is again 5/17, and
the endpoint interval B=r(11)=4519/2072385 has 17-primary component
10/17. This verifies the factor-two twist on an actual chronological
pair, without constructing phases from a chosen p-adic label.
But E mod 16 has circular distance strictly between 3 and 4 from
zero, as checked by exact rational comparison. A positive local
realization of the signed endpoint correction is not a real deck.
The finite receipt also enumerates the declared forward-pair window
(sources 1..136, lag <=45) with binary increment and active 17 component;
it contains this one retaining pair. No universal frequency claim.

### LM-07. Finite analytic endpoint jets and finite exact histories do not determine the deck descent (PROVED adversary)

For every finite K>=0 and every J>=0 there is a rational polynomial G(x)
such that

1. All derivatives of G and R at 0 and 1 agree through order J.
2. G(x)>0 for 0<=x<1, G(1)=0.
3. The first K forces from P_G(x)=(b-x^8)G(x) equal the literal forces
   exactly; all later forces are positive and strictly decreasing.
4. The zero-seeded source generated by P_G has rational limit alpha_G
   = integral_0^1 G(x) dx, hence is NOT base-b normal.

The polynomial is not the exact four-pole source. It is a discriminating
control even if J and K are very large: for J>=1 it has the same primitive
analytic deck from LM-02 and arbitrarily many higher relative jet marks.
Indeed its derivative at 1 is -1 and at 0 is 0. The common Green identity
still holds because P_G=(b-x^8)G. A selected orbit from zero approaches
the eventually periodic real phase of a rational number, since its
tails int x^(8n)G dx tend to zero by dominated convergence. Its digit
distribution is not Haar. The actual four-pole BBP normality is not
refuted by this construction.

Proof with an explicit legal polynomial recipe. Write H=R/(1-x)=1/D,
positive on [0,1] with H>=1/4. Let w=x^(J+1)(1-x)^(J+1).
The polynomial D is coprime to w; Euclidean algebra gives Q0 rational
polynomial such that D Q0=1 modulo w. Then H-Q0=w E/D with E
rational polynomial. Approximate H by

    H_N = Q0 + w E/4 * sum_(i=0)^N (1-D/4)^i.

On [0,1], 1<=D<=4, so H_N tends uniformly to H and exactly retains
the endpoint jets through order J. Let W=(b-x^8)(1-x)w.
To enforce the first K literal force moments set

    Htilde_N=H_N + w sum_(i=0)^(K-1) c_i x^(8i),
    integral_0^1 W(x) x^(8(j-1)) sum_i c_i x^(8i) dx
         = r(j)-integral_0^1 x^(8(j-1))(b-x^8)(1-x)H_N dx,
         j=1,...,K.

The rational moment matrix is positive definite: the quadratic
form integrates the square of a nonzero polynomial against W>0
inside (0,1). Thus solve exactly, with c_i rational. RHS tends to
zero by uniform convergence; for fixed K, the coefficients tend
to zero. Consequently Htilde_N->H uniformly, and for sufficiently
large N it is positive. Take G=(1-x)Htilde_N. This proves all four
statements, including any zero-prefix boundary. At any fixed finite
K,J one can find a finite rational certificate of positivity by the
known error |H-H_N|<=||1-D Q0||_1 (3/4)^(N+1) and sum|c_i| (since
w<=1); choose their sum <1/4. This is a calibration of the counterfeit,
not a normality-estimate route.

The full analytic germ, unlike any finite jet prefix, fixes the rational
kernel by identity of analytic functions. The proof does not replace
the literal source with polynomial approximations. It exposes why
an endpoint-generated ambient unit, even together with arbitrarily
many exact history and endpoint marks, is insufficient without
realizing that unit on the actual chronological empirical observer.

### 8. Verdict and next lamp

Disclosed: a concrete relative period algebra with exact zero-seeded
extension coordinate; the intrinsic primitive endpoint deck via second
derivative; all higher fixed derivative orders lying in its boundary
rail; exact time-deck conjugacy, with actual source differential giving
the 15-unit commutator; no absolute contour loop realizes that relative
unit; endpoint gauge cancellation with preserved origin; the exact
two-endpoint rational seam and full-conductor odd-prime twist for
locally phase-preserving deck sewing; finite-jet-and-prefix controls.

The architectural advance over #981 is that the deck is no longer an
abstract operation imported from solenoid symmetry: it is already
generated by the authentic BBP analytic endpoint complex. But this is
a **relative-fiber** construction, not a proof that the real deck acts
on the limit of authentic counting measures. That arrow stays OPEN.
The next task is to construct legal chronological correspondences on
the actual two-endpoint source pairs whose joint circle-sewn carry
tends to the identity after one primitive deck displacement, with
co-negligible domain and range. LM-06 makes explicit what a local
preserving grammar must transport, rather than erase. A genuine
cross-prime grammar may use approximate jointly coupled cancellation
and evade exact individual rail return; its existence has not been
proved. No priority claim or global normality status promotion.
