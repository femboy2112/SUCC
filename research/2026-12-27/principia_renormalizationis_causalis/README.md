# PRINCIPIA RENORMALIZATIONIS CAUSALIS
## Fixed-source vertex renormalization, causal-memory factorization and virtual-pole occupation rigidity

2026-12-27. Additive research child of **PRINCIPIA DIAGRAMMATUM
CAUSALIUM**, #1151 (f583f859444e7286eee4de81028422ebb96ae044).
Actual positive odd accelerated Collatz. Retain the ordered original
source, all Gamma affine numerators, Talisman ports and Newton source
quotients. No main merge or universal Collatz claim.

**Steelman.** If an integer object exchanges arithmetic carry with
virtual poles, it matters *which observer weighs an exchange*. The
finite charge of a hypothetical injective trajectory is not an upper
bound on its actual time. Instead derive a native renormalization
that really transfers to time, characterize its loss of summability,
and constrain the receiving heights and carried precision necessary
to support a deep virtual occupation. The operation is a mathematical
transfer on the existing marked arithmetic carrier, not a physical
quantum interaction or assumed causal energy law.

## RN01 — Categorical marked measures and the native counterterm

Let x_0 be a fixed positive odd integer and x_j its actual odd
trajectory, with k_j=v2(3x_j+1), x_(j+1)=(3x_j+1)/2^k_j. Use the DG
history (actual, not canonical-head time):

    V_j=sum_{i<j} k_i, P_j=2^V_j, Q_j=3^j,
    C_(j+1)=3C_j+P_j,
    E_j=P_j(2^k_j-2), B_(j+1)=3B_j+E_j,
    P_j x_j=Q_j x_0+C_j, B_j=C_j+P_j-Q_j,
    gamma_j=P_j/Q_j, A_j=1+C_j/(Q_j x_0),
    d_j=E_j/Q_(j+1)=gamma_(j+1)-(2/3)gamma_j,
    W_j=gamma_j(x_j+1)=x_0 A_j+gamma_j,
    W_(j+1)=W_j+d_j, W_0=x_0+1.

In the chronological path category of DG01, a source-tagged prefix
inclusion preserves every previously realized edge/occurrence and
the carry read of that edge. Take the finite occurrence set
I_J={0,...,J-1} and the birth occurrence set on the same window.
Reports are functions on these finite marked sets (including exact
source and epoch and any available finer ports); refining a report
gives a function of the finer image to the coarser one. An
unnormalized weighted atomic measure on the marked history pushes
forward by summing weights over fibers. This is functorial under
composition; by the universal property of a finite sum of Dirac
measures, an additive read is uniquely fixed by its values on the
occurrence singletons. These raw measures restrict along prefix
inclusion. Normalization is a separate horizon-dependent operation,
not a projectively consistent probability law on all finite windows.
Unperformed future states are unavailable, not observations. Total
variation contracts under any such report, including a report chosen
at the current growing aperture. This is the operational Yoneda
quotient discipline of Ascensio, applied to actual measures rather
than independent symbolic labels.

We distinguish:
- raw time weight 1 at each j;
- old reserve weight gamma_j;
- critical renormalized time weight W_j;
- local vertex d_j on an edge, and the local receiving-rail cloud
  defined in RN04.

In the free chart u=x+1, a k=1 edge maps u->(3/2)u and
gamma->(2/3)gamma. The product W is therefore exactly invariant on
every free rail. Within the homogeneous power family gamma*u^s,
invariance on every free edge forces s=1, since the multiplier is
(3/2)^(s-1). This uniqueness is restricted to that family, not a
claim against arbitrary rail-invariant or log-periodic functions.

At a discharge to y=x_(j+1), put r=k_j-1, p_j=1-2^(-r). The
receiver-relative vertex is exactly

    d_j = p_j gamma_(j+1),
    eta_j=d_j/W_(j+1)=p_j/(y+1),
    1-eta_j=W_j/W_(j+1),
    W_J=W_0 prod_{j<J}(1-eta_j)^(-1).

For k=1 use p=eta=0, and for k>=2, 1/2<=p<1. Hence 0<=eta<1/2.
The local relative vertex retains the exact rank and receiver,
without an independent energy parameter. Renormalize the actual
nonzero birth at its receiver:

    d_j (y+1)/p_j = W_(j+1).

This is well-defined on discharge edges, not on free zero
vertices. It is the actual interaction-picture height
counterterm, not an estimate replacing d. The multiplicative
survival fraction W_0/W_J telescopes from the same sum, preserving
all carry. A source with bounded W keeps a strictly positive
initial contribution; on a periodic tail W grows without bound
and each fixed past birth's fraction tends to zero.

The implementation's native interface is DG.native_history ->
OS.source_reserve -> DC.actual_history -> IC.native_history with
actual word (1 repeated ell-1,r+1), all executed endpoints, Gamma
inverse and Talisman integer ports. This is not a reimplementation
of SUCC using arbitrary sample words.

## RN02 — Exact retrospective birth factorization and a time dichotomy

For a nonempty executed window of J turns, define birth weights

    alpha_0=W_0, alpha_i=d_(i-1) (1<=i<J),
    W_j=sum_{i<=j} alpha_i,
    M=W_(J-1), Z=sum_{j<J} W_j.

The terminal state x_J and terminal birth d_(J-1) are not sampled
in the time window. Native Gamma at shape 1, rho=1 is the cumulative
filter W; its inverse exactly recovers these birth weights. Define
the *prior comparison product* on (i,j) by

    P_J(i,j)= (alpha_i/M)*(1/J).

Define the realized causal attribution measure

    Pi_J(i,j)= alpha_i * 1_{i<=j}/Z.

Only the latter has a legal causal birth before or at its read.
The prior is a mathematical reference, not a jointly performed
history. Pi_J equals P_J conditioned on {i<=j}. Therefore its total
variation from the product is exactly the rejected mass:

    eps_J = 1-Z/(J M)
          = sum_{i<J} i alpha_i/(J M).

Proof: conditional density on the event is 1/P(event); sum
absolute discrepancies on the event and its complement and divide
by two. The time marginal of Pi_J is W_j/Z, birth marginal is
(J-i)alpha_i/Z, and the corresponding product marginals are
uniform time and alpha_i/M. Both marginal TVs are <=eps_J.
In fact the time TV has the exact monotone cut formula

    TV_time = max_{0<=m<=J} [m/J - sum_{j<m} W_j/Z].

This follows because W_j is nondecreasing; the difference
W_j/Z - 1/J changes sign at most once. For 1<=L<=J,

    eps_J <= L/J + (M-W_(L-1))/M.

No statistical assumptions on the original source are used.

**Fixed-source renormalized time theorem.** On a hypothetical
injective positive integer trajectory, RC-07b and DG06 prove
A_j->A_infty<infty, gamma_j->0, sum d_j<infty, hence
W_j->W_infty=x_0 A_infty>0. For each fixed L the tail in the
last displayed inequality tends to at most
(W_infty-W_(L-1))/W_infty. Let first J, then L tend to infinity.
It follows that eps_J->0 and

    TV( W_j/Z on occurrences, uniform on occurrences )->0.

Moreover alpha_i/M converges in TV (extended by zero) to the
probability alpha_i/W_infty on the countable birth index.
Thus the causal birth/time diagram asymptotically factorizes
into the fixed-source birth distribution and the empirical time
distribution. This is a theorem of operational indistinguishability
at growing resolution: *every* sequence of finite-horizon tests on
the performed occurrence sets has discrepancy at most eps_J.
Not independence of raw Collatz valuations, or a claim that the
empirical time law converges to Haar. A still stronger version is
RN03 for growing jet orders.

On an eventually periodic positive trajectory, for period l,
DG06 gives W_(j+l)=Lambda W_j with Lambda>1 after the transient.
There are positive constants bounding W_j above and below by
multiples of lambda^j, lambda=Lambda^(1/l)>1. Consequently
Z/M is uniformly bounded; eps_J->1. For any fixed tail width L,
the W-normalized probability before the final L occurrences is
<=C lambda^(-L), uniformly in large J. Uniform time gives the
last L occurrences probability L/J->0. Taking J then L to infinity
proves TV_time->1. In particular the known root is in this
regime (W_j=2*(4/3)^j starting at 1), not in the injective
regime. Since every positive deterministic history is either
injective or eventually periodic, these two limits exhaust the
possibilities. This is an **asymptotic discriminator**, not a
finite certification of injectivity. TV is on *occurrence*
indices; the state projection can discard the distinction (at
the root both state measures equal delta_1).

The previous OS06 reserve charge/time TV->1 on an injective source
is consistent: gamma is summable; W multiplies it by x+1, which
destroys the summability. Indeed W_j->positive constant, so
sum_{j<J}W_j is asymptotic to J W_infty. There is no free transfer
of the old charge-exclusion theorem across this counterterm.

## RN03 — All-order causal-memory factorization and dual clock transfer

The DG all-order polynomial observable includes all birth choices,
with product multiplicities. In degree m>=1 use **ordered** birth
indices i_1,...,i_m and independent comparison marginals alpha/M.
The causal gate is max(i_1,...,i_m)<=j; coalescing equal choices
gives exactly the multinomial forest multiplicities of DG04.
Conditioning the product of m birth distributions and uniform time
on that gate gives weights prod alpha_i / Z_m on allowed tuples,

    Z_m=sum_{j<J} W_j^m,
    eps_(J,m)=1-Z_m/(J M^m),
    eps_J <= eps_(J,m) <= min(1,m eps_J).

The last inequality is the union bound or
1-u^m<=m(1-u) for 0<=u<=1. Time marginal is W_j^m/Z_m.
All pushed report discrepancies are <=eps_(J,m). Hence on an
injective fixed source, every fixed degree and even growing integer
order m_J with m_J eps_J->0 retains operational time equivalence.
That is a genuinely retrospective all-order estimate, computed
from the finite prefix, not assumed independence of births in the
actual carried path. The comparison product is a combinatorial
device; the gate restores actual chronology. No Wick expectation,
Hilbert state or physical interaction is asserted. If m grows
without regard to eps, the conclusion fails even at fixed finite
window: as m->infty the time marginal concentrates uniformly on
the final maximum-W plateau of length L, so its time TV tends
to 1-L/J. This is a mutation control for unqualified jet rigidity.
On periodic tails fixed m>=1 also gives TV_time->1.

### Renormalize the true discharge impulse separately

At every actual discharge, receiver-side counterterm
(y+1)/p_j turns d_j into W_(j+1), and hence (k_j-1)d_j(y+1)/p_j
into r_j W_(j+1). Use zero on free edges. For any subset E of
actual incoming discharge occurrences, define the finite raw and
critical impulse measures

    I_J(E)=sum_{j in E} r_j/J,
    I^crit_J(E)=sum_{j in E} r_j W_(j+1)/Z,
    r_j=k_j-1.

These are finite measures, not necessarily probability measures.
Here the denominator Z is critical *time*, and the numerator uses
the critical *receiving* vertex. Set Mplus=W_J, a=Z/(J Mplus),
R=sum_{j<J}r_j, e_r=J^(-1) sum r_j(1-W_(j+1)/Mplus). Then

    sup_E |I^crit_J(E)-I_J(E)|
        <= [(1-a)R/J + e_r]/a.

This follows by writing I^crit=(I-deficit)/a, where the total
nonnegative deficit is e_r; a<=1. On an injective source
a->1. Also R/J is uniformly bounded: exact unshifted RC formula
x_J/x_0=(3/2)^J 2^-R A_J, x_J>=1 and A_J<=A_infty give
R<=J log2(3/2)+log2(x_0 A_infty). Splitting e_r at a fixed
chronological cutoff then using W_j->W_infty, R/J bounded proves
e_r->0. This controls even unbounded rank impulses, which simple
TV of time would not justify. Therefore the critical and raw
impulse measures agree asymptotically uniformly over all selected
incoming-place reports. On periodic histories this transfer is
not asserted.

In particular on the conditional reference-marginal escape of
OS08, the critical ordinary-time and critical impulse observers
inherit the same limiting singular masses as the raw observers:

    beta=log2(4/3)+g+eta, beta>=log2(4/3).

Here beta is the joint diagonal -1 time atom (with its separate
real phase conclusion from DC07) and eta the binary -1/3 rank
impulse atom; g is real log growth per actual odd step. This does
not assign a ternary coordinate at -1/3. The beta/eta identification
uses OS08 hypotheses; the measure transfer itself needs no reference
law. Thus the critical renormalization really reaches the unresolved
singular sector. It does NOT exclude that sector. It isolates the
necessary growth from summable charge to raw mass.

## RN04 — Receiving-rail clouds, exponential weighted depth rigidity

Partition actual occurrence indices into rails. The initial start
is x_0, subsequent starts are receivers y=x_(j+1) of true
discharges with k_j>=2, *that are inside the observed window*.
For start y+1=2^a 3^c u (gcd(u,6)=1), a is the full rank
length; the executed portion has length t<=a. For offsets s=0..t-1,

    x_(start+s)+1=(y+1)(3/2)^s,
    (v2,v3)=(a-s,c+s).

There are a-1 free edges followed by a discharge, unless censored.
Do not count the unperformed terminal rail. W is constant on
these t occurrences. Hence the exact critical charge of the rail
is t W_start and its critical deep mass at binary depth b>=1,
ternary depth c0>=0 is W_start times

    L_(b,c0)(y,t)=max(0,min(t-1,a-b)-max(0,c0-c)+1).

The corresponding raw mass numerator is that same integer count.
This is the compressed exact evaluation of RN02, including growing
depth; it agrees with literal replay. For a receiver of a discharge,
W_start=d_previous*(y+1)/p_previous.

**Local cloud observer.** A different transport is to replicate only
the local birth d_previous uniformly over the entire receiving rail,
without multiplying by height. Give the finite initial rail unit
weight (gamma_0=1). Let L_J be the resulting unnormalized occurrence
measure. This measures exactly one receiving rail per birth, not the
whole future memory of every birth. It is locally determined,
positive, and retains the correct carried rank and executed length.

On an injective source, d_previous<=gamma_start=x_0 A_start/y.
RC-07b origin sparsity implies **all polynomial moments of the
outgoing full rail length, and exponential moments for exponents
theta<1/40**, are summable with respect to positive birth charge:
for any fixed m>=0, 0<=theta<1/40,

    sum_{receivers} d_previous * a^m * 2^(theta*a) < infinity.

Proof: a<=log2(y+1). On a shell [2^L,2^(L+1)), the number
of receivers is <=256*2^(39L/40), by dyadic RC-07b and
equal-time separation. The summand is bounded by
x_0 A_infty 2^-L (L+1)^m 2^(theta*(L+1)). The resulting
geometric series with polynomial factor converges. In particular
even replication over each full receiving rail has finite total
local cloud charge. All exponents here are sufficient bounds, not
claimed sharp.

One exact rational certificate: replace 2^(a/80) by 2^floor(a/80).
Multiply by t. Group L=80q..80q+79, use a<=L+1<=80(q+1),
2^floor(a/80)<=2^(q+1), 2^(-L/40)<=2^(-2q).
The sum of the receiver contributions is at most

    13107200 * x_0 * A_J

on separated receivers at any finite J, plus the exact initial
cloud. The constant is deliberately coarse; identity
sum_{q>=0}(q+1)2^-q=4 gives it.

A joint deep occurrence at offset s requires receiver modulus

    M_s = 2^(b+s) 3^max(0,c0-s),  y+1 == 0 mod M_s,
    M_s >= 2^(b+c0).

Thus y>=2^(b+c0)-1 regardless of the free phase. Let
q=floor((b+c0-1)/40). Use a<=L+1 and group dyadic shells in
blocks of 40 to obtain

    sum_{y>=2^(b+c0)-1} a/y
        <= 819200 (q+2) 2^-q

for equal-time-separated receivers, since
256*40*40 sum_{j>=q}(j+1)2^-j =819200(q+2)2^-q.
It follows that

    L_J(deep b,c0)
      <= initial_deep + x_0 A_J 819200(q+2)2^-q.

For fixed original source, the initial term vanishes eventually
in b+c0; A_J<=A_infty and the nonempty-window local normalizer is
>=1. Hence **joint virtual-pole occupation is excluded uniformly
in every finite horizon even under full receiving-rail cloud
replication**, with an explicit exponential-in-depth bound times
a linear factor. On any eventually periodic source, finite support
of actual states rules out all sufficiently deep cells even including
the transient. This theorem is on the local cloud observer,
not the raw time observer. Because L total stays finite on an
injective history, its occurrence TV from uniform time again tends
to one. RN02 critical cloud uses height scaling and does not have
this bounded total. Both statements hold simultaneously.

## RN05 — Exact raw receiver-height shell rigidity, without independence

Here we count raw actual visits rather than local charge. Fix J,
b,c0 and height cap X>=1. For distinct receiver starts y<=X,
count every possible offset s>=0 that could be a deep visit.
The lattice condition in RN04 forces y+1 to be a positive multiple
of M_s. Since y>=1 and M_s>=2, there are at most
floor((X+1)/M_s) such y (indeed exactly this many candidate odd
integers without imposing actual reachability). Thus

    Low_J(X;b,c0) <= F_X(b,c0)
      = sum_{s>=0} floor((X+1)/(2^(b+s)3^max(0,c0-s))).

Only s<=floor(log2(X+1))-b can contribute; it is a finite
computable sum, exact, with NO asymptotic statistical input. It
is an upper bound for any actual set of distinct receiver starts,
including a finite prefix; does not require the stronger
equal-time separation hypothesis. Repeated receiver starts must
not use it. Geometric summation at s=c0 gives

    F_X <= (X+1) [4/2^(b+c0)-2/(2^b 3^c0)]
         <= 4(X+1)/2^(b+c0).

For c0=0 the exact upper factor is 2/2^b. This joint price
tracks the conversion of binary depth into ternary depth inside
the rail. It is not simply a source residue modulo 2^b3^c0;
the offset transports the congruence.

For equal-time-separated receiver sets (in particular on a
hypothetical injective orbit), RC-07b also bounds the number
of receiver starts <=X by 128*2^(39N/40),
N=ceil(log2 X). Each start can supply at most
max(0,floor(log2(X+1))-b+1) positions at binary depth b.
Take the minimum with the lattice bound. Code uses the integer
ceiling 128*2^(N-floor(N/40)) and min(X,...) to avoid floating
precision. Consequently the low receiver contribution is bounded
by O(X^(39/40) log X) as well as the explicit lattice expression.

**Source-relative carried height gate.** For a canonical source
h and completed-block horizon, OS01 gives at most
B_h=L0+bitlength(q0) actual steps funded by initial length or
binary source quotient, independently of elapsed time. The parent
also reports the exact funded number F<=B_h at this horizon.
No assignment of funding to a particular offset is needed:
at most F positions in any selected subset could be funded.
If Q_J deep visits are observed, then at least

    max(0,Q_J-Low_J(X;b,c0)-F)

are on high receivers y>X and carried precision, in the declared
OS accounting convention. For distinct receiver sets replace the
observed low by the lattice upper bound and F by B_h; for
separated sets use the sharper minimum. Those are valid lower
bounds, not a claim that any finite prefix is separated forever.

Example: on source 27, 10 discharges give 29 actual odd turns and
endpoint 911 (finite non-descent). At b=2,c0=1 there are 12 deep
positions, none generated from receivers <=16. The native funded
number is 2, original budget 3, final q=0. Thus at least 10
actual deep positions are high-receiver carried by this accounting;
even using only the lattice cap and original budget proves at
least 5. No claim about that source's asymptotic nontermination.

For a hypothetical injective canonical fixed source, suppose
for a subsequence of horizons Q_J>=beta J at specified depths
b_J,c_J, beta>0. The finite B_h/J tends to zero. Select
X_J=floor(beta J 2^(b_J+c_J)/16) when it is >=1.
The lattice cap is <=beta J/4 + 4/2^(b_J+c_J).
For sufficiently large J, **at least beta J/2 deep positions
must be carried from receivers above X_J**, and the upper RC
count separately gives the same conclusion for caps with
X_J^(39/40) log(X_J)=o(J). In particular ordinary low-height
receiver support cannot sustain nonzero deep occupation. Any
critical W-time analogue on injective histories has the same
asymptotic lower mass by RN02. If OS08's reference-like escape
has its stated diagonal atom, one may choose cofinally increasing
depths slowly along a subsequence with positive deep mass
(iterated limit, not every arbitrary growing aperture). The
height price and carried tail apply at that sequence.

This is a native necessary renormalization/height rigidity
theorem, not a contradiction: no proved universal upper bound
on the actual high receivers or their carried expansion time
matches the lower price. It does not solve the minimum seed
frontier RC03 or OS07's adaptive raw-tail debt. In a future
proof one would have to rule out these high-receiver carried
clouds for a *fixed original source*, not for a varying source
or only by finite total charge. Finite initial information does
not bound the arithmetic carry-generated precision.

**Hostile source family.** Let y=5*2^(4m)-1, x=(4y-1)/3.
This is positive odd because y==1 mod3. The first step k=2
is a discharge to y, d=2/3; its next rail has length 4m and
initial ternary depth zero. Execute exactly these 4m+1 turns.
At b=2m,c0=m there are m+1 deep positions (offsets m..2m),
so raw fraction (m+1)/(4m+1)->1/4. Local cloud mass is
2(m+1)/(3+8m)->1/4; the initial unit weight and local birth 2/3
are exact. Ordinary gamma mass is

    4(2/3)^m(1-(2/3)^(m+1))/(5-4(2/3)^(4m)) -> 0.

The critical time differs negligibly from raw (W constant on
the long receiving rail). Thus **uniform source-independent
exclusion of even the local receiving-rail cloud is false**.
Source heights grow, and fixed-source constants in RN04 are
essential. The OS02 q=0, unit-5 family also constructs arbitrary
next expansion depths; performing that next whole rail in our
native compiler verifies it is carried, not an outgoing rank
merely forecast in a finite prefix.

## RN06 — Adelic vertex counterterms and chronological Newton precision

For each actual nonzero discharge write r=k_j-1>=1. The DG integer
vertex has the exact factorization

    d_j = 2^(V_j+1)*(2^r-1)/3^(j+1),
    nu(r)=v3(2^r-1) = 0 if r odd, 1+v3(r) if r even,
    U_r=(2^r-1)/3^nu(r), gcd(U_r,6)=1.

Proof of the ternary valuation: odd r gives 2^r-1==1 mod3;
even r=2m gives 4^m-1, and the elementary binomial lifting
v3(4^m-1)=1+v3(m), since cube multiplies the valuation by one
and an exponent prime to 3 adds none. The same binomial argument
applies at any odd prime to a unit congruent to 1. Consequently

    v2(d_j)=V_j+1, v3(d_j)=nu(r)-(j+1),
    |d_j|_infty |d_j|_2 |d_j|_3 = U_r.

The product notation uses the ordinary positive real absolute
value and normalized p-adic absolute values. The factor U_r is
the exact residual outside the binary/ternary clocks, not a
new input energy. In particular the seven seam is explicit:
v7(U_r)=0 if 3 does not divide r, else 1+v7(r/3), because
2^3-1=7 and 2 has order 3 modulo 7. On 7->11->17->13->5->1
the last vertex d=1792/243 has U_r=7, v2=8 and v3=-5.
No identification with a Klein quartic representation is needed.

At a discharge x+1=2*3^c*u, its full receiving equation is

    2^r (y+1) = 3^(c+1)u + (2^r-1).

Thus c'=v3(y+1)=min(c+1,nu(r)) unless the valuations coincide;
on equality c'>=nu(r), determined by the retained sum, NOT
automatically strictly larger. The finite holdout contains
resonant cases of both types. This is the native RF phase seam
in the actual chart. It shows exactly how virtual vertex prime
content meets the original unit; the new prime factors of U_r
are not automatically prime factors of the receiving integer.

**Finite-prime support rigidity.** For any fixed finite set S
of odd primes >=5, let h_p be the multiplicative order of 2
mod p and c_p=v_p(2^h_p-1)>0. For h_p|r, binomial lifting gives
v_p(2^r-1)=c_p+v_p(r/h_p); otherwise it is zero. Hence the
p-power is <=p^c_p*r. The ternary prime power is <=3r.
If U_r were supported only on S, then

    2^r-1 <= 3 * prod_{p in S} p^c_p * r^(1+|S|).

For fixed S this fails for all sufficiently large r (exponential
dominates polynomial, e.g. compare ratios or logs). Therefore an
unbounded family of actual discharge ranks necessarily activates
primes outside every fixed finite additional-prime bank in the
exact vertex numerator. In particular conditional reference-like
escape with unbounded discharge ranks cannot have a fixed finite
bank carrying all prime support. This is a finite-prime
obstruction for exact diagram amplitudes, not an obstruction
to integer trajectories themselves: fixed-source arithmetic
carry can create new primes. No external prime oracle or
unproved Zsigmondy hypothesis is used.

**Two very different completions.** Let S_J=sum_{j<J}d_j=B_J/3^J.
The binary valuation identity and actual integer W give

    v2(S_J+x_0+1)=V_J+v2(x_J+1)>=J+1.

Consequently every actual infinite positive odd trajectory admits
the convergent binary-adic series S_J -> -(x_0+1) in Z_2:
the full original shifted source is recovered at the stated
retrospective precision by Newton inversion of 3^J mod
2^(V_J+v2(x_J+1)). This is exact finite data, not an unknown
source oracle. On an injective source the *real* S_J converges
to the finite strictly positive DG06 value, so it cannot equal
the same diagonal rational as the binary limit (the embedding
of Q in Q_2 is injective). On periodic sources the real sum
diverges. There is no unconditional diagonal-realization lemma:
e.g. the rational sequence 1-2/3^(2^n) increases to 1 in R and
converges to -1 in Z_2 by 3^(2^n)==1 mod 2^n. This is an explicit
non-Collatz control defeating the illicit identification of place
limits, even with monotone positive rational sums.

The *unrenormalized* ternary series never converges on an actual
infinite positive odd orbit. Every such orbit has infinitely
many discharges (a free rail has finite length from positive
integer source). The shifted state obeys x_j+1<=(x_0+1)(3/2)^j
since each branch a<=3/2 and b<=1-2^(1-k) with
(3/2-a)(x+1)>=b for x>=1 (equality of free branch, otherwise
check 2^k>=4). Hence 2^(k_j-1)<(x_0+1)2^(j+1) and
r_j<=j+bitlength(x_0+1). On nonzero vertices,
nu(r)<=1+floor(log3 r), so v3(d_j)<=floor(log3(j+B))-j
with B=bitlength(x_0+1). This tends to minus infinity along
discharges; the terms fail the necessary 3-adic null condition.
This explains why a coordinate-independent unrenormalized
adelic series is the wrong object, without implying integer
termination or excluding hypothetical injectivity.

The lawful ternary retarded read uses the moving **integer**
chart B_J=3^J S_J. Its residue at depth m is

    B_J == sum_{i=0}^{min(m,J)-1} 3^i E_(J-1-i) mod 3^m,

directly from native Gamma shape 1, rho=3 with the exact tape E.
No truncation is used until a port explicitly requests it;
B_J, Q_J, P_J and source and all previous E/C are retained.
Binary retrospective read and ternary suffix read occur on the
same original history; Newton inverse and authentic Talisman
masked-seam port recover the corresponding integer lanes at
declared sufficient aperture. This is an actual two-place
counterterm, not simultaneous convergence of S_J in incompatible
charts. The residual U_r, including its prime support, remains
fully reconstructible from E_j,Q_(j+1),r,V_j.

## RN07 — Proof frontier and reproducible checks

The key comparison is no longer an analogy:
- old reserve and local receiving-rail cloud are summable on
  injective sources and exclude their own deep occupation;
- the unique homogeneous critical counterterm produces raw
  operational time (and all fixed jet orders, plus controlled
  growing orders) with an explicit finite TV error;
- the critical raw sector must, under OS08 hypotheses, retain
  its singular atom; RN05 prices it in high receivers and
  genuinely carried precision, not source-bit consumption;
- the relative vertex and adelic prime-resolved numerator have
  exact retrospective constraints. They do not yet bound raw
  high-height rail supply, nor exclude a nonroot integer loop.

The next decisive probe is a *same-fixed-source* upper bound on
the share of **executed long receiving rails** among high-height
receivers after source-quotient exhaustion, with native conditional
source residues and chronological carry enforced. Compare this to
the RN05 lower lattice/RC shell gate and OS07 adaptive tail
inequality. The finite-prime numerator constraint can organize
carry seams but does not establish a fixed prime bank. No density,
analytic continuation, summability, finite test, or operational
indistinguishability is promoted to global termination.

Validation: independent literal accelerated replay on 320
deterministic holdout sources in [24001,30999], 12,800 actual turns,
7,898 nonzero discharges, 632 ternary resonances, 1,456 selected
deep visits at the sampled depths, 186 prefixes with repetition.
Exact critical/old/local measures, finite TVs, prime-resolved
vertices and both place reads checked. Seven ordinary canonical
sources with six completed discharges plus the 27 high-carried
certificate; five native q=0 regenerative examples with actual
next rail fully performed; 175 exhaustive finite receiver lattice
comparisons; root-tail and varied-rank/long-receiver controls.
No generated infinite escape, no inference from sample frequencies.

Run from repository root:

    python -m unittest discover -s tests -p 'test_principia_*.py'
    python research/2026-12-27/principia_renormalizationis_causalis/probe.py

Compare exact stdout to receipt.json. See [CLAIMS](CLAIMS.md) and
[PROVENANCE](PROVENANCE.md). All proofs scoped to their declared
domain. Collatz, the raw singular exclusion, and nonroot-loop
annihilation remain OPEN.
