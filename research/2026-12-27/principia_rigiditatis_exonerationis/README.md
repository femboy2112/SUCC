# PRINCIPIA RIGIDITATIS EXONERATIONIS
## Fixed-source repeated discharge, exact rank cylinders, density coercivity and integral chronological jets

Research-only stacked child of [PRINCIPIA RENORMALIZATIONIS FERROVIARUM](../principia_renormalizationis_ferroviarum/README.md)
(#1141, ca93545033628e4dc81d7a0d70eb0f7695ee5184). Read-only sister
[PRINCIPIA SIGNI AFFINIS](https://github.com/femboy2112/SUCC/blob/42dbe90c019be4eed1875fb34b3d7e4ea208efb5/research/2026-12-27/principia_signi_affinis/README.md)
(#1138) checked. All arithmetic is actual positive odd accelerated
Collatz T(x)=oddpart(3x+1), root 1. Distinguish finite words, complete
infinite trajectories, residue-counting densities and proof of cofinality.

## Hole contract

Domain: original positive odd source fixed, native bidirectional
valuation-one rails indexed by unit u coprime to 6 and length L>=1.
Directed steps remain actual Collatz steps; head-to-head arrows
are the marked cospans of #1141, not fabricated forward steps.
Target: every nonroot head has a finite strictly smaller co-terminal
head (equivalent to Collatz by strict source induction). Sufficient
new lamp: for each fixed h>=7, some finite horizon N violates the
necessary surviving-head rank-debt bound proved below, or exhibits
another legal strict descent. Must handle both periodic and injective
survivors and must not assume independent samples along a fixed
integer. Coercivity is proved for natural density and for any
fixed repeated *expanding* marked block; arbitrary aperiodic or
periodic contracting words remain receivers of the open obligation.
Novelty tax: exact two-prime prefix cylinder and conditional pair
counts, explicit finite repetition bound, exponentially decaying
finite waiting-tail density, and integral chronological jet
classification are independent new lemma edges. They do not
prove the cofinal statement. Hostile probes: resonant negative
clock family, root unit-frame ternary escape, synthetic long
expanding block runs, exhausted binary quotient, infeasible phase,
arithmetic clock vs address evaluation. Fresh holdout 16,670
heads with unit 100001..109999 and L in {1,2,3,5,9}.

## 1. Retaining the full affine unit signal

Recall x+1=u*2^a*3^c, gcd(u,6)=1, L=a+c; head h=u*2^L-1.
At discharge r=v2(u*3^L-1)>=1, y=(u*3^L-1)/2^r.
The next arrival has y+1=u'*2^a'*3^c', a'>=1, c'>=0.
Hence the exact affine unit transition is

    2^(r+a') * 3^c' * u' = 3^L*u + (2^r-1).            (1)

It includes the original affine carry, not just the exponents.
Conversely if positive 6-units u,u' obey (1) for admitted ranks,
then subtracting 2^r gives
3^L*u-1=2^r*(2^a'*3^c'*u'-1). The factor is positive odd,
so r is the exact valuation, and the output has exactly the
specified a',c'. This is a necessary and sufficient legal
discharge, with next length L'=a'+c'. There is no independent
choice of a,b,c after fixing the complete source.

Fix L0 and a marked word ((r_i,a_(i+1),c_(i+1),sigma_(i+1))),
sigma in {1,5} marking the residue of u_(i+1) mod6, also
mark sigma_0. At prefix i let

    V_i=sum(r_j+a_(j+1)),  B_i=sum c_(j+1),
    T_i=sum L_j,          S_i=T_i-B_i,
    P_i=2^V_i*3^B_i,     Q_i=3^T_i.
    C_0=0, C_(i+1)=3^L_i*C_i + P_i*(2^r_i-1).

Then P_i*u_i=Q_i*u_0+C_i by chronological induction.
The same S_i is the signed head time of #1141, and V_i is
the binary valuation of the actual tail-to-tail word (not the
same as the head-to-discharge length; the endpoint phase
and L differences are retained). In particular V_i>=2i.

### Exact Gamma pulse signal

Expand each unit block into L_i forcing slots, zeros except
last slot equal to P_i*(2^r_i-1). The native order-one Gamma
convolution with rho=3 has value C_i at the endpoint of block i.
Indeed the preceding accumulator is multiplied by 3^L_i and
new pulse added. Inverse order -1 recovers every original pulse.
This expanded tape is a marked *head block* signal; its signal
length sum L_i is not asserted to be the actual odd-step
chronology. The raw actual words and phase-boundary relation
of #1141 remain separate. The implementation calls the true
native Gamma and Talisman signed port on P,Q,C,V,S, and
replays the affine discharge for every compiled mark. Carries
are never deduced from masked equality without aperture.

For clarity the classical Gamma function itself appears as an
infinite-length normalization of the native kernel
c_s(n)=(s)_n/n!. For Re(s)>0,

    Gamma(s)=lim_(n->infty) n^(s-1)/c_s(n).

Proof: by integration by parts the beta integral
B(s,n)=integral_0^1 t^(s-1)(1-t)^(n-1)dt=(n-1)!/(s)_n.
Substitute t=x/n in n^s B(s,n). For n>=2 the exponential
factor is dominated by e^(-x/2) on 0<=x<=n; dominated
convergence yields integral_0^infty x^(s-1)e^-x dx.
This proves the kernel limit on that domain without analytic
continuation. It does not assert any particular infinite
Collatz input signal converges or that Gamma supplies a missing
future pulse. The finite exact order-one pulse identity is the
operative arithmetic bridge.

## 2. Fixed-source binary/ternary address theorem

For every prefix i, actual unit membership and its chosen
sigma_i are equivalent to

    Q_i*u_0 + C_i = P_i*sigma_i  mod 6*P_i.           (2)

Since numerator positive for positive u0, these congruences for
all prefixes give positive integral units. By (1) they are
sufficient for the whole marked word. Conversely actual replay
satisfies them. Separate (2) into mod 2^(V_i+1) and mod 3^(B_i+1).
The binary coefficient Q_i is odd, so each prefix picks a unique
binary residue modulo 2^(V_i+1). Check compatibility of the
nested congruences, rather than assuming all words legal.
For the ternary equation, v3(Q_i)=T_i:
- if T_i>=B_i+1, check the carry/residue congruence independent
  of u0;
- otherwise, require the right hand side divisible by 3^T_i,
  then invert the resulting unit and solve modulo 3^(1-S_i).

Include the initial mod6 unit. Thus if every linear congruence
is solvable and compatible, the exact source set is a single
nonempty CRT cylinder

    u_0=U+M*q, q>=0, 1<=U<M,
    M=2^(V_N+1)*3^H, H=max(1, max_(i<=N)(1-S_i)).     (3)

Otherwise the marked word is impossible. Proof via gcd reduction
and generalized CRT: powers of a prime are nested and their
compatible intersection is the deepest congruence, then two
different primes combine. U is positive since it is odd and
a 3-unit. Every positive lift realizes all marks by (2).
Every prefix source is positive because C>=0,Q>0,P>0.

At the final marked time the same q has not disappeared:

    u_N = b + 2*3^(H+S_N)*q, b=(Q_N*U+C_N)/P_N.

The slope is twice an odd integer since H+S_N>=1; b is a
unit and the ternary residue is fixed. This final-quotient
formula explicitly retains the current aperture. The maximal
negative signed clock, not simply the last clock, gives the
ternary precision demand 3^H. V_N grows by >=2 each discharge,
so a single fixed u0 eventually has q=0. **Exhaustion does not
annihilate the retained U.** Example u=7 from h=27 has q=0
already on a small prefix, but remains nonroot. The problem is
to force the *least compatible sources* of bad words beyond
every fixed bound, not just grow the modulus.

Centered unit cocycle: set xi_i=-C_i/Q_i and e_i=u0-xi_i.
Then e_i=(P_i/Q_i)u_i, hence |e_i|_2=2^-V_i and
|e_i|_3=3^S_i (u_i is a 6-unit). These valuations are exact.
But even for rooted h=1 the unit u remains 1 and S_i=i;
the ternary error grows! This unit-normalized -1-frame is
not the sister's root-centered k-frame (whose error vanishes
at root). Do not transfer its root-contact criterion across
this change without compensating the centered unit. That
negative control is exercised explicitly.

## 3. Conditional binary pair law (counting theorem, NOT random orbit axiom)

In a compatible marked prefix cylinder, the next unit is
u=b+2*3^J*q with J=H+S_N>=1, q>=0. In the next block,
fix positive r and a'. The exact two binary valuations are
equivalent to the single congruence

    3^L*u = 1+2^r*(2^a'-1) mod 2^(r+a'+1).            (4)

Indeed y= (3^L*u-1)/2^r is odd and y+1 has valuation a'
iff y=2^a'-1 mod 2^(a'+1). Conversely (4) gives both
exact valuations (a'>=1). Since the coefficient of q is
twice an odd integer, (4) picks exactly one q residue
modulo 2^(r+a'). Thus the *conditional counting density*
for that pair in every admitted fully marked cylinder is

    Pr_density(r,a' | all earlier full marks) = 2^(-r-a').

This is a finite address theorem with actual ternary resonance
retained. The next ternary phase is not independent of r,u,L;
it is refined after (4), not sampled anew. Exact CRT precision
gives the binary law even if earlier c' was very large.

### Justification of finite-depth natural-density law

For fixed L0, consider all positive odd u0 coprime to 3 ordered
by size (not along an orbit). The initial sigma has two
arithmetic-progression classes of equal conditional density.
Within any full marked cylinder the q's range over all
nonnegative integers, so (4) has the displayed density. Rank
pair classes are disjoint and sum to one, as both geometric
series sum to one. For fixed next pair the output ternary
phase and next unit sign refine the class into at most
countably many arithmetic progressions. This refinement has
total density one relative to the pair: on the pair's q
progression the numerator defining y+1 is a nonconstant
integer affine function after division by a fixed 2^r;
the condition v3>=k has either no solutions or exactly one
residue modulo 3^(k-d) for sufficiently large k, where d is
the valuation of its nonzero linear coefficient. The tail
density therefore tends to zero. All actual positive y+1
have finite c'. Signs complete the two possible unit residues.
Thus the conditional total mass of refinements equals the
pair density. Induction yields a countable partition of
full marked histories at each fixed depth with summed
natural densities exactly one. Any subunion has its summed
natural density: approximate both event and complement
from below by finitely many cells. No exchange of a pointwise
n->infty limit with source averaging is required.

Consequently for any N and prescribed ranks r_i,a_(i+1),

    density = product_(i<N) 2^(-r_i-a_(i+1)).

This is the law of 2N independent geometric ranks **in
finite-depth source counting**, not a probability assignment
to an individual deterministic integer trajectory. One can
use the resulting discrete distributions for moment sums and
Markov bounds. No convergence of unbounded empirical
sample means is asserted, and density-zero exceptional sets
may contain a fixed positive integer.

Example: once a prefix ends in any L, pair r=1,a'=1 occurs
with density 1/4 and sets c'=0,L'=1; no expanding transition
is possible at length 1. If current L=1 there is already
no strict expansion; if L>=2 that pair expands now but
prevents next strict expansion. Thus survival through two more
strict expansions has conditional density at most 3/4.
Iterate on the full prefix partitions: N consecutive expanding
head transitions have density <=(3/4)^floor(N/2), uniformly
over initial L0. This is strictly weaker than their pointwise
exclusion, and the exact long-prefix family below defeats any
uniform pointwise maximum.

## 4. Exact fixed-source repetition rigidity

Consider a nonempty fully marked block with return length
L_end=L_start. Its affine unit map is F(u)=(Q*u+C)/P,
P=2^V*3^B, Q=3^T, V>=1 and C>0 (all carry terms positive).
Residue marks do not change this affine law. Suppose the
same valuation/phase block is repeated N times lawfully
from one fixed positive unit u. Let

    d(u)=(Q-P)*u+C.

Then d(F(u))=(Q/P)*d(u). Since Q odd, P has v2=V,
each intermediate boundary unit is odd, and C and Q-P
are odd (first carry pulse odd, later pulses even),
every nonzero d(F^N(u)) is an even integer. Hence if d(u)!=0,

    N <= floor((v2(abs(d(u)))-1)/V).                 (5)

Proof: v2 at the k-th boundary equals v2(d(u))-kV, and
every nonzero even integer has valuation at least 1.
If d(u)=0 then F(u)=u, and if legal this is a genuine
periodic rail orbit (return to same L, hence same head).
Since Q odd and P even, Q!=P. The only infinite-repeat
candidate is the fixed point u*=-C/(Q-P). For an expanding
block Q>P, C>0 implies u*<0, impossible for a positive unit.
Thus no positive fixed source can indefinitely repeat an
expanding return-length block. In fact any ultimately periodic
rail-rank itinerary (with its actual L,r,a,c; residue signs
unnecessary for affine equality) forces an eventual genuine
cycle by applying the same argument after its finite transient.
An injectively escaping orbit must have an aperiodic full
macro word. Periodic blocks that are exactly fixed are not
excluded by (5). This is an arithmetic repeated-word bound,
not a generic proof that all possible expanding words end.

### Sharp hostile family and the -1 virtual pole

Take L=2, r=1, a'=2, c'=0. The induced unit map is

    F(u)=(9u+1)/8,   F(u)+1=(9/8)*(u+1).

Here u*=-1 exactly. For u0=6*8^N-1, every first N repeats
is legal, with u_i=6*8^(N-i)*9^i-1 (odd 3-units).
At the N-th boundary, v2(u_N+1)=1, so next repetition fails.
Bound (5) is attained exactly. All N transitions expand;
the source grows exponentially with N. The virtual binary
fixed address -1 produces the formal infinite expanding
tape, but it is not a positive unit. Its finite shadows
persist arbitrarily long as their sources change. The
fixed-source bound does useful work here that a constant
waiting-time cap cannot. This does not show every expanding
itinerary is eventually a repeated block of this type.

## 5. Fixed-source expansion debt and exact density coercivity

For a head h>=7, run N discharges without ever obtaining
a smaller normalized head. Write R=sum r_i, A'=sum a_(i+1),
S=A'+L0-L_N. Define the integer expansion debt

    D_N=5R-3A'.

The exact earlier carry product Pcarry from #1141 obeys
Lambda_N*Pcarry=(h_N+1)/(h+1)>=1 with
Lambda_N=(3/2)^S*2^-R. Because every arrival y_i>=its head
h_(i+1)>=h, its carry factor
(y_i+1)/(y_i+2^-r_i)<1+1/h. This argument allows cycles,
never requires distinct arrivals. Since L_N>=1,

    (3/2)^S <= (3/2)^(A'+L0) <= 2^((3/5)*(A'+L0))

using 3^5<2^8. Raise the gain inequality to the fifth power:

    2^(D_N-3L0) <= Pcarry^5 < (1+1/h)^(5N) < 2^N.

The last strict bound holds for h>=7 since (8/7)^5<2.
Thus a necessary fixed-source inequality for surviving
the first N normalized heads is

    D_N < N+3L0.                                    (6)

This is a **pointwise** constraint, both cycle and divergence,
with no source reset and no distribution hypothesis. If it is
violated, the actual finite prefix must contain a smaller head,
giving an authentic original-source cospan via #1141. The floor
h=3 is explicitly discharged to 1; h=5 is not a head. For
injective paths one can use the sharper prior distinct-discharge
bound; (6) trades sharpness for a universal finite path test.
Actual elapsed odd time differs from A' by its declared
endpoint phase; do not replace it with the signed clock.

Now the independent finite-depth density distribution (Section 3)
allows an exact Chernoff estimate for the *set of sources* with
no smaller head through N. Choose q=19/20. For each pair,
the distribution of positive r,a' has weights 2^(-r-a'), hence

    E_density[q^(5r-3a')] =
      (q^5/(2-q^5)) * (q^-3/(2-q^-3)) = mu.

Both geometric sums converge. For N pairs the moment is mu^N
by the exact finite-depth pair distribution. This is an
expectation of the discrete density law, not a purported
measurement of infinitely many times along one source.
If (6) holds, q^D_N >= q^(N+3L0). Markov on the nonnegative
variable gives the finite waiting-tail density bound

    Pr_density(no smaller head through N | L0)
       <= q^(-3L0)*theta^N,
    theta=mu/q=10425680000/11218432959 <1.

Combine the canonical head length density 2^-L0 from #1141;
sum q^(-3L0)2^-L0=1/(2q^3-1)=4000/2859. Therefore among
canonical heads the normalized waiting tail satisfies

    upper_density(no smaller head through N, h>1)
       <= min(1, (4000/2859)*theta^N).                (7)

Natural density exists for the finite-depth survival event:
on each full marked cylinder, each h_i and initial h is
affine in its q, hence all finitely many survival inequalities
are linear; their intersection is an interval of integers,
with conditional density zero or one (or identically true).
The full partition has density mass one as proved above;
summing by L also legitimate by shrinking dyadic tail.
The root has density zero. As N grows, the set that never
gets a smaller head lies inside each finite survivor set, so
has upper density zero. This is a rigorous normalized-head
finite-stopping/retrospective-descent density theorem with
an explicit exponential tail. No claim of novelty priority.
It does NOT prove cofinal annihilation, root-basin density,
or pointwise recurrence: a density-zero set can contain a
least exceptional source. There is no summable probability
over a *fixed integer* justified by this computation.

## 6. What O/(t-1)O parameterizes; -1 and integral higher clock jets

Retain R=Z[t,t^-1] and the root-relative localized O with
t e_x=e_(T x), e_1=0. Let I=(z-1)Z[z] and J additive
subgroup of actual address edge boundaries using m=(x-1)/2.
The prior specialization O/(t-1)O ≅ I/J sends e_x to
[z^m-1]. The residue z^m-1=-1 mod z for m>0 is a legitimate
signed root-relative polynomial charge. However J contains
z-1 from the actual 3->5->1 history, and its constant term
is -1. Thus evaluation at z=0 does **not** descend to an
invariant on I/J. The z address variable is distinct from
the chronological parameter t. Specializing t=1 is the
actual coequalizer; t=0 is inadmissible in a nonzero Laurent
coefficient ring because t is a unit. The formal -1 fixed
unit of Section 4 is another exact but distinct statement.

### Global component decomposition

On a functional directed graph, any two vertices in a weak
component have a common forward endpoint at finite (not
necessarily equal) times. For a single edge obvious, and the
co-terminal relation is transitive by advancing the earlier
meeting along the same deterministic forward path. Hence
any finite undirected connecting path supplies a directed
cospan. Therefore in O each generator in a component equals
an integral t-shift of a chosen generator. No relation
connects distinct components (presentation is their direct
sum). Root component contributes zero. In a nonroot
component with eventual period d, each path enters that
cycle by the common endpoint property; the relation
t^d-1 kills the chosen generator, and no other independent
annihilator exists: shift a finite Laurent relation far
enough forward, group coefficients at the d distinct cycle
vertices. The remainder modulo t^d-1 must be zero. In
a nonperiodic component, any representative's forward path
is injective and any polynomial relation after a time shift
would combine distinct free basis vectors; annihilator zero.
Thus as R-modules

    O ≅ direct_sum_nonroot_components C
         ( R                 if injective,
           R/(t^d_C-1)       if eventually periodic ).

Choices of cyclic generator are not canonical, but the
components and periods are. Specialization at t=1 sends
both types to Z; I/J is free abelian on the nonroot component
set. It gives their parameterization with chronology forgotten,
not sufficient to recover periods or shifts. An arbitrary
R-module need not have this property; e.g. R/(t-2) specializes
to zero despite being nonzero. Exact graph structure supplies
the stronger conclusion. A hypothetical periodic component's
odd-step period d equals sum a' around its distinct tail cycle,
not the number of rail objects, by #1141 positive cocycle.

### Integral jet hierarchy at epsilon=t-1

Since t=1+epsilon becomes invertible modulo epsilon^k, the
free type at depth k is Z[epsilon]/epsilon^k. Periodic type is

    Z[epsilon] / (epsilon^k, (1+epsilon)^d-1).

The second relation is epsilon*(d+binom(d,2)epsilon+...).
Thus depth 1 specializes to Z in both types. At depth 2
the periodic additive group is Z plus Z/d supported on epsilon;
free type is Z plus Z. More generally the associated graded
of the epsilon-filtration is Z in degree zero and Z/d at
every positive degree for a periodic component; Z in every
degree for a free component. Proof at degree j>=1: work
in the finite truncated ring mod epsilon^(j+1). A nonzero
multiple of (1+epsilon)^d-1 has first nonzero coefficient
d times the first coefficient of the multiplier (integral
domain for the leading coefficient), so at order j the
relations on the coefficient are exactly multiples of d.
Every such multiple can be produced by multiplying by
epsilon^(j-1). This determines the graded groups, not a
claim of splitting all higher integral extensions.

In characteristic p, write d=p^v*d0 with p not dividing d0.
The binomial/Frobenius identity gives lowest power
epsilon^(p^v) with unit coefficient in
(1+epsilon)^d-1. Hence the periodic k-jet dimension is
min(k,p^v), whereas free type has dimension k. In contrast
over C at t=1 the periodic first/higher local torsion
disappears (d invertible). Integer quantized chronological
jets preserve information erased by such linearization.
This is a conditional invariant of a realized component,
not an assertion nonroot cycles exist. A finite-dimensional
observer with access to its component presented as an
abstract module differs from the sister's **address-shift**
linear observers on Z[z]; no contradiction with their
specific finite address observer theorem is claimed.

## 7. Validation and next dependency cut

Seven new targeted tests include exact CRT compilation vs
independent literal macro replay on randomly preselected
sources and fresh q lifts; exact binary rank cells in a
1024-q resonance holdout; inadmissible phase and q=0 controls;
sharp finite repeated-block bound; fixed-source debt check;
native Gamma pulse recovery and admission ports; integral
time-jet relation matrices and finite-field ranks. Probe
on 16,670 heads in a separately declared unit window
100001..109999 and five initial lengths, literal trajectories
through 32 macro discharges, exact debt and compiler spot
checks. Observed frequencies are not the proof of the
density formula. Explicit expanding block through 128
repeats calibrates the fixed-source bound. The full
repository suite is not run in the verified partial mirror.

The next proof target is no longer a statistical rank law.
That law is exact on finite source cylinders. What remains
is to prove a **fixed-source minimum-height divergence of
the bad compatible cylinders** or another deterministic
estimate forcing a violation of (6) on every surviving
source, and address periodic nonroot candidates. In
particular, apply the marked affine unit cylinder rather
than reset its quotient at each rail. Any such theorem must
handle arbitrary aperiodic rank words and positive unit
fixed points of contracting affine blocks. Neither (3)'s
growing modulus, (5)'s repetition bound, (7)'s vanishing
density nor chronological specialization implies emptiness
of the remaining sparse set on its own.
