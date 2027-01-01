# PRINCIPIA RENORMALIZATIONIS FERROVIARUM
## Bidirectional rail normal form, quantized discharge ceiling, signed chronology and exact expansion menu

Additive research continuation of [PRINCIPIA COERCIVITATIS RETROSPECTIVAE](../principia_coercivitatis_retrospectivae/README.md)
(#1140, ae8ac4eff41cb23a3048dd6b7d009e59466516ab), with read-only
[PRINCIPIA CLAUSURAE CHRONOLOGICAE](https://github.com/femboy2112/SUCC/blob/33d6e92d2602227dc24f8488ade5451547027849/research/2026-12-27/principia_clausurae_chronologicae/README.md)
(#1138 sister). No global termination claim.

## Hole contract

We retain positive odd values x, genuine accelerated T(x)=oddpart(3x+1),
root 1, directed legal parity words and their full affine carry.
The goal is original-source strict descent of a co-terminal source,
not merely contraction of an unmarked quotient. The exact new object
is the maximal binary/ternary valuation-one rail, with both ends,
duration, phase and discharge. Prove a faithful Laurent presentation
on contracted rails, exact carry-paid one-step growth criterion, and
a fixed-source constraint on accumulated gain. These are independently
attackable lemmas, not an assertion that a finite observer completes
infinite dynamics. Global target remains: each nonroot canonical head
has a finite strictly smaller co-terminal head. It is equivalent to
Collatz, so the missing cofinal edge remains open. An independently
established negative-drift domination on the same source (and separate
cycle exclusion) would close it. Falsifiers: negative signed clock
family, phase resonance, root fixed point, mixed-source clock swap,
one-step expansion, distinguish finite residue density from orbit
sampling, unbounded no-descent prefix. Holdout: odd values 15001..149999
after exact branch derivation, and head-only certificate windows to
32769. No heuristic density-to-all lift.

## 1. The bidirectional rail is a finite arithmetic object

For every positive odd x, uniquely factor

    x+1 = u*2^a*3^c,   gcd(u,6)=1,   a>=1, c>=0,
    L=a+c.

The two invariant rail labels are (u,L). Its phase k ranges 0..L-1:

    x_k=u*2^(L-k)*3^k-1.
    h=x_0=u*2^L-1,   z=x_(L-1)=2*u*3^(L-1)-1.

The original x equals x_c. For k<L-1 its next valuation is exactly
1 and T(x_k)=x_(k+1). Conversely a legal valuation-one predecessor
of x exists iff 3 divides x+1; it is (2x-1)/3, positive odd and
strictly smaller. Check by solving 3p+1=2x: integrality holds
iff x=2 mod 3, and positivity follows x>=5; the predecessor is
odd and its exact valuation is 1. Iterating this predecessor ends
exactly after c steps. Thus the rails partition *all* positive odd
integers, not a chosen finite residue window. h is the unique minimum
and z the unique maximum of the maximal rail; its length is L states.
The root 1 is the one-state rail (u,L)=(1,1).

When the rail finishes, define discharge r=v2(u*3^L-1)>=1,

    T(z)=y=(u*3^L-1)/2^r,   exact discharge valuation = r+1,
    y+1 = (u*3^L+2^r-1)/2^r = u'*2^a'*3^c',
    L'=a'+c',  h'=u'*2^L'-1.

This is the full-state recursion of the rail map F(h)=h' for every
canonical head (3 does not divide h+1). In particular the carry
2^r-1 belongs to the same source u; it cannot be dropped from the
formula acquiring the next rail. Equivalently a'=v2(u*3^L-1+2^r)-r.
All lengths and phases are exactly defined after a finite discharge
(the original all-1 rail cannot be infinite for an integer).

## 2. Phase resonance and the authentic ternary debt

Write nu(r)=v3(2^r-1). Then

    nu(r)=0 if r odd, else 1+v3(r).

Proof: odd r gives 2^r=-1 mod3. If r=2s, v3(4^s-1)=1+v3(s):
for 3 not dividing s the geometric sum after extracting 4-1 is not
divisible by 3; cubing a number A=1 mod3 adds exactly one to
v3(A-1) since A^2+A+1 has valuation 1. Factor s by powers of 3.
The discharge formula and gcd(u,3)=1 give

    c' = min(L,nu(r))                      if L != nu(r);
    c' = L+v3(u+(2^r-1)/3^L)              if L = nu(r).

The second line is a true resonance, not a freely supplied phase.
For fixed L,r with nu(r)=L, every c'>=L can be realized by a
suitable positive 3-unit odd u on the same binary discharge
cylinder u*3^L=1+2^r mod 2^(r+1). Proof: choose u with the
desired exact v3(u+(2^r-1)/3^L), respecting u not div3; when
the target valuation is zero choose the noncancelling unit
modulo3. CRT combines this with the declared odd residue modulo
2^(r+1). Choose a positive representative. No independence of
successive rails on a *fixed* source follows from this construction.

Let w=L-c'. Then w<=0 iff nu(r)>=L, equivalently
2*3^(L-1) divides r. In such a discharge r>=L, so y<h (use
the exact gain criterion below, or (u*3^L-1)/2^L < u*2^L-1
for all nonroot cases; L=1 and r>=2 gives (3u-1)/4<2u-1).
Direct descent is then available even before head normalization.

Hostile control (fixed L=1,r=2): for every k>=0 set
u=8*3^k-1, h=16*3^k-3. The full discharge yields

    y=2*3^(k+1)-1, c'=k+1, h'=2^(k+2)-1,
    w=-k, a'=1.

Hence the head chronology can have arbitrarily negative weight with
positive genuine tail chronology and with the same L and r.
L and r alone cannot encode the output phase on resonance. This
explicit family defeats any blanket assertion of positive head
clock or uniformly bounded phase at a fixed pair (L,r). Sources
vary with k, so this does not construct a divergent fixed source.

## 3. Quantized rounding: the discharge carry cannot reverse growth

For w=L-c' (possibly negative) the head transition obeys the
exact affine equation

    h'+1 = lambda*(h+1) + eta,
    lambda = (3/2)^w * 2^(-r),
    eta = (1-2^(-r))*(2/3)^c',   0<eta<1.

Proof substitute y+1, normalize by (2/3)^c', and h+1=u*2^L.
Both h+1 and h'+1 are positive even integers, and eta lies
strictly between zero and one. Thus the exact rounded form is

    h'+1 = ceil(lambda*(h+1)),
    (h'+1)/2 = ceil(lambda*(h+1)/2).

The second follows by dividing the affine identity by 2, making
the error <1/2. The homogeneous input is never an integer for
an admitted marked transition: its difference from an integer
is a nonzero number <1. In particular

    h'>h  iff lambda>1,
    lambda<1 implies h'<=h.

If lambda<1 then h'+1<h+2, and the unit lattice spacing
forces h'<=h (evenness provides stronger spacing). If lambda>1,
the correction is positive, so h'>h. Lambda=1 is impossible:
3^w=2^(w+r) for integer w leads to w=0 and r=0 by unique prime
factorization, but r>=1. Non-strict equality h'=h is possible
at least at root; it is an actual one-rail periodic obstruction
candidate, not an automatic contradiction. For w<=0, lambda<=1/2,
and the same strict eta bound forces h'<h.

We did not replace carry with a rounding oracle: r,c' and eta
are computed from the *same* original u by the full discharge.
The ceiling is a theorem about the result of authentic transport.
The ordinary unnormalized affine map also rounds, but the specific
normalized coefficient here includes the complete ternary phase
and both real/prime valuations. This is a quantified local rigidity
statement, not a proof that the marked gains must contract globally.

### Closed expanding-branch menu

Let W(r)=min {q>=1: 3^q>2^(q+r)}, computed by integer comparisons.
Then the exact growth predicate simplifies to

    h'>h   iff   L >= L_min(r)=nu(r)+W(r).

If h'>h, lambda>1 forces r<w<=L (since 3/2<2), so r<L;
nu(r)<L, hence c'=nu(r). The inequality is then precisely
w>=W(r). Conversely L>=L_min implies L>=r+1 (because W(r)>r),
so c'=nu(r) and lambda>1. This eliminates all source dependence
from the *growth predicate conditioned on L,r*. It does not
eliminate source dependence from the actual next L,r,u.

A one-rail fixed h>1 has lambda<1. It must also have r<L:
if r>=L, lambda<=(3/4)^L<=3/4, so
(h+1)(1-lambda)>=1 as h>=3, contradicting eta<1 at equality.
Therefore c'=nu(r), w=L-c'>0, and equality forces

    u * 3^c' * (2^(w+r)-3^w) = 2^r-1.

For each L,r satisfying 1<=r<L there is at most one candidate
u, which still must satisfy positivity, gcd(u,6)=1 and exact
literal discharge. This finite Diophantine screen is complete
within an L-bound. For arbitrary X, L<=floor(log2(X+1)), so
one-rail fixed heads <=X are O(log^2 X), hence density zero.
We do not claim to exclude all nonroot one-rail cycles; the finite
screen through L=256 reports root only.

### Natural density of expanding canonical heads

Use natural counting density conditional on h positive odd and
3 not dividing h+1, not an orbit distribution. For fixed L,
v2(h+1)=L holds with conditional density 2^-L, by CRT independence
from the mod3 restriction. Within L, u ranges over odd 3-units;
v2(u*3^L-1)=r fixes one odd congruence mod 2^(r+1) and has
conditional density 2^-r. Therefore the exact growing-head density is

    D = sum_(r>=1) 2^(-r-nu(r)-W(r)+1).

Derivation: sum 2^(-L-r) over L>=L_min(r), first for finitely
many L; the omitted count has density tending to zero since
v2(h+1) large is a shrinking dyadic cylinder. Nonnegative
summands permit rearrangement. Since W(r)>=r+1, tail after
r=R is at most sum_(r>R) 4^-r = 1/(3*4^R).
The exact rational interval in receipt.json for R=20 gives
D between approximately 0.2701495346601215 and 0.2701495346604247.
Fixed-head density is zero, so strict contraction has complementary
natural density. This is a real counting theorem, not a stochastic
assumption. No equality of successive branch draws or conclusion
about an exceptional integer is implied.

## 4. Category-first contraction of the chronological module

Let R=Z[t,t^-1], O the root-relative localized module of #1139,
presented by e_x for positive odd x, equations
t e_x=e_(T x), e_1=0. Since every x=x_c in its unique rail,

    e_x=t^c f_h,   f_h=e_h.

Eliminate every interior rail generator via the genuine internal
valuation-one edges. The only surviving defining relation per rail
is the discharge:

    t^L f_h = t^c' f_h',
    f_h' = t^w f_h.

This is an **isomorphism of presented Laurent modules**, not just
an image or an analogy. Explicit inverse sends f_h to original
e_h; forward map sends e_x to t^c f_h. Internal edges and
discharges map to zero relations, root to zero; the two compositions
are identity via native internal edge chains. This proof performs
all relations and needs no cofinal claim. w may be negative.

Change anchors to rail tails g_h=t^(L-1) f_h. This is multiplication
by a unit on each generator. Then

    g_h' = t^(L'-1+w-(L-1)) g_h = t^a' g_h,

where a'=L'-c'>=1. This is the exact positive chronological
normalization. From the old tail, one actual discharge reaches
phase c' on new rail, and a'-1 actual valuation-one edges reach
its tail. The duration is precisely a', NOT the signed w.
No virtual reversal is a new forward arrow. The two clocks differ by
the coboundary

    a' = w + L'-L.

On a closed head loop the sum of w is the strictly positive sum
of a', so the gauge does not fabricate a zero-time cycle.
A cycle of more than one head must contain both strict growth and
strict contraction; a fixed head is the separate one-rail case.
Unrooted orbits correspond faithfully: an actual orbit enters and
leaves every nonroot finite rail in finite time and visits the
tail of the next, so contraction to head graph cannot fabricate
or erase a root basin.

### Connection to chronological closure J on the sister branch

Let original odd index m=(x-1)/2 and I=(z-1)Z[z], J additive
subgroup spanned by z^m-z^n for actual odd Collatz edges.
At t=1 there is a natural isomorphism

    O/(t-1)O == I/J.

Proof: I has the free integral basis z^m-1, m>=1; edge
relations agree with e_x-e_(T x), e_1=0. Specializing the explicit
Laurent presentation at t=1 gives exactly those generators and
relations. Equivalently rail head basis and unweighted discharge
edges present the same quotient. This is no assertion that J
is already an ideal. Since z-1 belongs to J by 3->5->1,
zJ subset J would imply J=I. Conversely on this functional graph
root-relative component generators survive specialization if
nonroot components exist: the unweighted presentation has one
free integer generator per nonroot weak component, by grouping
vertices and using finite paths. Any weak component sharing root
is rooted; an undirected edge connects vertices with the same
eventual-root property. Thus J=I iff O=0 for this carrier.
This converse is special (e.g. abstract R/(t-2) can vanish at
t=1 but not as R-module). No generalization to arbitrary observer
linearizations or complex finite dimensions is permitted.

## 5. Original-source multi-rail composition and reserve bridge

Begin at arbitrary positive odd x in phase c0 of head h0.
Take N actual discharges, retaining h_i, L_i, r_i, c_(i+1).
Let final head h_N and arrival phase c_N. Define

    S=sum_(i<N) (L_i-c_(i+1)),
    R=sum_(i<N) r_i,
    A=sum_(i<N) (L_i-c_i),   V=A+R.

Actual directed replay yields

    T^A(x)=T^c_N(h_N),
    S=A+c0-c_N.

Here A counts real accelerated odd steps, V the full binary
valuation sum, and R the discharge excess over valuation one.
No clocks are reinitialized after changing the head. This is
the common-future certificate from the *original* x; each endpoint
word is retained. If h_N<x, it eliminates x in favor of a smaller
source in the Laurent module. When h_N already has certified
odd stopping time p, a valid bound for x is
A+max(0,p-c_N); if terminal nonroot and p exact, this equals
the exact remaining time, and if terminal root first arrival
occurs at A when replay stopped there. Note c_N may exceed A:
the cospan remains lawful but does not certify the narrower
b<=n first-wait grammar from #1140 solely by itself. We do not
erase or silently reorient such a cospan. Strict head descent is
a genuine sufficient route to induction even in that case.

The native RC excess identities on the actual word use
2A-V=A-R and 55A-34V=21A-34R. In head-clock coordinates,

    (S-R)-(A-R)=c0-c_N,
    (21S-34R)-(55A-34V)=21(c0-c_N).

This makes the endpoint compensation explicit. A signed head
reserve may differ greatly from genuine elapsed time on the
resonant family. Time cannot be inferred from just a formal
affine multiplier.

On any finite marked history the native computational Gamma
filter transports the signed clock identity linearly:
G_s(a')=G_s(w)+G_s(Delta L); at s=1,rho=1 the latter is
the genuine endpoint L_N-L_0. For arbitrary invertible
finite Gamma shape the full lanes remain invertible by -s.
No boundedness of unseen lanes follows. The code also runs native
forward/reverse Gamma on both words of each seam, and decodes
every signed clock via an admitted Talisman conductor with
sufficient derived aperture. All actual endpoint equality is
cross-multiplied with full affine carry. A mutated word and a
nonhead input are rejected, including the example 45->17 and
7->11 (do not falsely join at 11).

### Exact accumulated ceiling and carry-cost envelope

Writing lambda_i,eta_i for each edge, composition without loss
gives

    h_N+1 = (h_0+1) Lambda_N
          + sum_(i<N) eta_i product_(j=i+1)^(N-1) lambda_j,
    Lambda_N=3^S/2^(S+R).

Separately exact multiplicative transport yields

    (h_N+1)/(h_0+1) = Lambda_N * P_N,
    P_N=product_(i<N) (1+(2^r_i-1)/(u_i*3^L_i)).

The factor equals (y_i+1)/(y_i+2^(-r_i)) < 1+1/y_i.
This retains the whole chronological carry, not a no-carry
product approximation. For actual pairwise distinct discharge
values y_i>=m>=3 odd, reorder y_(i)>=m+2i. Then

    P_N^2 <= product_(i=0)^(N-1) (m+2i+1)/(m+2i-1)
            = (m+2N-1)/(m-1).

Proof (1+1/y)^2 <= (y+1)/(y-1) for y>1, and the latter
decreases with y. This is an exact rational square bound,
not a numerical asymptotic. It is weaker than dedicated
Ascensio occupation estimates but self-contained and adapted
to the normalized discharge clock. Not valid through repeated
discharges in a cycle; the verifier rejects repeats and floor
violations.

For a hypothetical least nonroot source m, m is necessarily
a head (otherwise its smaller head reaches it); all subsequent
heads and arrivals are in its nonroot component, hence >=m.
If its orbit is injective, all actual y_i are distinct.
Then h_N>=m and

    Lambda_N^2 >= (m-1)/(m+2N-1),
or
    (2^(S+R)/3^S)^2 <= (m+2N-1)/(m-1).

So a hypothetical injective least nonroot trajectory cannot
have repeated normalized contraction with a cumulative gain
beating this explicit inverse-square-root envelope. In
logarithmic form its signed rank debt R-S*log2(3/2) is at
most (1/2)*log2((m+2N-1)/(m-1)). No density assumption.
A proved opposite strict inequality at some finite N would
force an original-source descent (or violate distinctness/floor).
A separate analysis must handle periodic survivors; even the
strong local rounding theorem alone cannot exclude globally
compensated growth/contraction cycles.

## 6. Finite exact validation and next dependency cut

The test suite checks rail partition, complete expansion menu,
literal tail clock, the fixed-pair negative-time family, actual
Gamma/Talisman seams and mutated words, composition and the signed
reserve, exact interval arithmetic, distinct carry envelope, finite
one-rail cycle screen and triangular roots. Separate holdout:
45,000 heads in odd-value interval 15001..149999 compared to
independent literal forward and backwards valuation-one implementation.
12,159 expanding, 32,841 contracting, zero fixed in this interval.
The exact density theorem is not fitted to those observations.

Head certificate algorithm: for each head h in increasing source
order, search at most cap discharges, following actual original
phase. On first smaller already-certified head z, obtain full
common future via the composite legal word and give p(h) as above.
The proof of exact p(h) uses the smaller source's exact time, and
if arrival is root the first macro hit of root is selected. The
signed relation is replayed at its actual A,b. Censor no-match
cases. At odd-value bound 8193 cap 12, 2693 nonroot heads certified,
38 unresolved. At bound 32769 cap 64, all 10923 nonroot heads
certified; max selected macro depth 21, max arrival time 113 odd
steps. Every p is verified by independent literal arrival and
nonarrival one step earlier; these are not record-sized ranges.
The bounded L<=256 one-rail cycle screen enumerates 32640 (L,r)
pairs, giving only root. It is not a universal 1-cycle proof.

Next lamp: prove a source-fixed bound on the *number and debt of
expanding branches* from the exact CRT menu and phase resonance,
coupled across repeated discharge. The required inequality is
not a mere average density (which is now known); it must force
the accumulated gain/carry below original source for every
unrooted candidate, or prove separate structural exclusion.
Do not reset source or assume independent draws of u. The
sister sparse-support/Taylor and integral closure criterion is
compatible with the exact contracted module; it is not established
by this research packet. Pi-normality and RH are not addressed.
