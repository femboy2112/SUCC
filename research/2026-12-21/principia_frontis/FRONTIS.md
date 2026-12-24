# PRINCIPIA FRONTIS CONIUNCTAE
## Actual chronological joint-prime birth-wave translations and the one-interface rigidity theorem

2026-12-21 — additive pi-only child of LIMINIUM #982, pinned
54665324bc3293f2e46b6447d1f60ddb2181d315. No main, donor or integration edit.
**Base-16 pi normality OPEN.** The object is an actual chronology, not a Galois
ensemble or a family of independent prime clocks.

### Passport and donors

- [Main XXXI frontier B](https://github.com/femboy2112/SUCC/blob/58fc90ef24ef75d0dd070b023979db06a1524b5d/docs/integration/main_xxxi/FRONTIER.md):
  the joint selected-source carry/complement and digit-change wall.
- [#790 NU-01–04, WAVEFRONT](https://github.com/femboy2112/SUCC/blob/838f3ce1dccb4233ec5d6ad54e18f6a2ae5854cb/research/2026-12-09/principia_nucleationis/WAVEFRONT.md):
  actual nested source conductor, prepared Q/Z space, ambient unitary
  translation, sparse activation and distinct counting/real observers.
- [#966 Mangoldtianae](https://github.com/femboy2112/SUCC/blob/0dbc701b573584945c75aeee614155e3e86c1479/research/2026-12-17/principia_rigiditatis_mangoldtianae/MANUSCRIPT.md):
  Pascal/von Mangoldt birth conductor, raw sufficient odd LCM, distinct DU
  projection and identity-embedding remainder.
- [#960 Oleo–Chemiae OC-01/03/05](https://github.com/femboy2112/SUCC/blob/c816f48b1e4052db7a2dc9c4e7ddaf66fc1475bc/research/2026-12-17/principia_oleo_chemiae/MANUSCRIPT.md):
  dyadic isometry, ternary first births and unit rotor, literal common-N marks.
- [#965 RW](https://github.com/femboy2112/SUCC/blob/6b8f5506968f76cc65df3b7b61aae71491eb90b6/research/2026-12-17/principia_rigiditatis_operis_relativi/MANUSCRIPT.md):
  raw signed active-conductor CRT relative phases, source/real triangle.
- [TR-01–04](../principia_turris_radicalis/TURRIS.md), [LM-01–07](../principia_liminium/LIMINA.md):
  authentic zero section, radix/deck solenoid, analytic relative unit and
  joint endpoint corrections. We extend these donors; no priority claim.

Let b=16, r_n=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2),
U_0=0, U_n=b U_(n-1)+r_n. The reduced denominator is odd.
The analytic history is T_n=integral_0^1 x^(8n) R(x) dx where
R=(1-x)/[(2-x²)(x²-2x+2)], U_n+T_n=b^n pi/16, T_n->0.
Thus the real first-cover phase is y_n=U_n/16 mod 1, asymptotically a
base-16 orbit. Define z_n=U_n mod16 in Z_2, represented in [0,16);
TR gives z_n=(2(n mod2)-n) mod16. Define carry c_n=(U_n-z_n)/16 mod1.
It is an odd-order rational phase. Deck means y->y+1/16, not z alone.

### FC-01 — Unscaled native activation schedule and protected stripe [PROVED]

For every odd prime power q=p^a, a>=1, set

    tau(q) = (q+7)/8 if q=1 mod8,
             (q+3)/8 if q=5 mod8,
             (q+1)/4 if q=3 or 7 mod8.

This is the first time that any of the four odd denominator factors
8n-7, 8n-3, 4n-1, 2n-1 is divisible by q. For q=1 or 5 mod8 the
first respective lane is q itself; all earlier factors are below q.
At the first hit the only possible larger factor is q+4 (case q=1 mod8),
which is not divisible by q since q>=9. For q=3 or 7 the
maximum earlier factor is less than 2q, and q itself cannot appear in
the 1/5 mod8 lanes or the not-yet-large 4n-1,2n-1 lanes. At tau only
one lane is at depth a; no other lane is divisible by q. In the original
signed fractions the new normalized p-unit is respectively 4,-1,-1/2
(the 4n-1 lane comes from -1/(8n-2)). All these are p-units. Earlier
U_n has valuation >-a since all earlier r_j do; hence
v_p(U_tau)=-a and q U_tau equals that signed unit mod p.

The actual historical conductor D_n=lcm_(1<=j<=n) den(r_j)
therefore equals product_p p^max{a:tau(p^a)<=n}, with empty power 1.
Containment in the pole lattice follows from the reduced four factors;
the opposite containment is certified at each unique first hit.
This distinguishes both NU's *scaled* source and MG's sufficient raw
LCM from the exact *unscaled* source. No prime-count asymptotic needed.

The next hit of any odd pole divisible by q is

    sigma(q)=(q+1)/2 for q=1 or 5 mod8,
             (3q+7)/8 for q=3 mod8,
             (3q+3)/8 for q=7 mod8.

Indeed in the two 8-lanes the least positive multipliers of q are the
odd residues q and 5q modulo 8; in the 4-lane the multiplier is
3q mod4; in the 2-lane it is 1. The next hit is the second smallest
of their first times or the first time plus q. Substitution gives the
displayed cases, including the tied second hit for q=3. On the *literal*
stripe tau<=n<sigma,

    q U_n = 16^(n-tau) lambda_q mod p,
    lambda_q=4,-1,-1/2 in the three cases.

This is an exact retained primitive-depth source mark. Across the stripe
from n<tau to m in [tau,sigma) identical full rational carry is impossible:
the p-primary orders differ. This does not prohibit near equality on the
real circle. Lower-depth forcing can still affect the full q-unit within
the stripe; only the mod-p leading-unit assertion is made.

### FC-02 — Joint source-wave compiler and exact relative phase [PROVED]

At horizon N write Q_p=p^{a_p(N)} from D_N, and project a rational x with
denominator dividing D_N to its p-primary phase pi_p(x):
if g=gcd(den(x),Q_p), take ((g*x) mod g)/g using p-integral inversion
(with 0 when g=1). Then sum_p pi_p(x)=x mod1. This is the additive CRT
decomposition, not multiplication of independent probabilities.

At each n retain the actual time, all historical depths (even when an
active unit cancels), and the source residues A_(n,p)=[Q_p(n) U_n] mod Q_p(n)
in the p-local ring. At birth Q->Q', include the old additive
coordinate by A->(Q'/Q)A, then apply

    A_(n,p)=16*(Q'/Q) A_(n-1,p)+Q'r_n mod Q'.

This is an exact functorial affine wavefront recursion. The phases of
the carry are C_(n,p)=[16^-1 A_(n,p)]/Q_p(n); since z_n is integral and
16 invertible at every odd prime, their sum is c_n. They embed compatibly
in the common horizon grid. No rail probabilistically decoupled.

The analytic interval period is B_nm=16^(m-n)T_n-T_m
=U_m-16^(m-n)U_n for all n,m. For n,m with z_m=z_n+1 mod16, the
relative deck defect is

    delta(n,m)=(U_m-U_n-1)/16 mod1
              =c_m-c_n
              =sum_p [C_(m,p)-C_(n,p)] mod1.

Equivalently the actual interval is sewn by
((16^(m-n)-1)U_n+B_nm-1)/16. This respects both analytic endpoints
and original chronological source; the retained tensor of all active
rails is evaluated by the diagonal character
chi_h(C)=product_p exp(2 pi i h C_p).
No product of marginal expectations is implied.

At finite horizon the rational circle sum is injective on the full
finite CRT product; exact delta=0 requires all primary differences to
vanish. Weak real-circle convergence does not require that. Nor is
there a canonical group retraction from next prime depth to previous:
if a generator x of order p^{k+1} retracts, p*x is a generator of the
old subgroup order p^k while p times its retracted image is divisible
by p, impossible for k>=1. Keep the actual embeddings/marks, not a
fictional compatible independent truncation.

### FC-03 — Coherent even-depth birth waves over every odd prime [PROVED]

For q=p^{2a}, a>=1, q=1 mod8, the first pole is exactly q and the
literal r_tau includes the pure signed term 4/q. Define its
*individual transported wave* (not the entire accumulated p-primary
coordinate) for n>=tau(q):

    W_q(n)=u_q(n)/q mod1,
    u_q(n)=4*16^(n-tau(q)-1) mod q.

This is the odd-primary component of the contribution to U_n/16
from that specific literal pulse, with inverse of 16 used if needed.
It is a unit. It retains the original chronological birth and is
separable from all other source contributions by linearity. It stays
in the ledger even after subsequent waves enter.

**Tower sewing:** for Q=p² q and n>=tau(Q),

    u_Q(n) mod q = u_q(n).

Indeed tau(Q)-tau(q)=q(p²-1)/8. The order of 16 modulo p divides
(p-1)/gcd(p-1,4), since raising 2 to 4 kills that factor of its
order. This divides (p²-1)/8: for p=1,3,5,7 mod8,
8 divides (p+1) gcd(p-1,4). The order mod q divides
p^{2a-1} times the order mod p (the reduction kernel is a p-group
of that size). Thus the birth-time difference is a multiple of
ord_q(16); the coefficients of both waves are the same 4*16^-1.
This establishes a compatible tower of unit **labels**, not equality
of the angles u_Q/Q and u_q/q, and not equality with U_n's full label.
For a fixed ordinary n only already born waves are present. No future
pulse is injected into an earlier clock.

For p=3 its order at q=3^{2a} is q/3 by the binomial lifting identity
v3(16^d-1)=1+v3(d). At a protected stripe of even-depth ternary birth,
sigma-tau=(3q-3)/8 >= q/3 for q>=9. Its isolated birth wave therefore
traverses the complete unit coset 1 mod3 during the actual protected
stripe. The other, lower-depth source waves remain in the remainder.

### FC-04 — Native simultaneous joint-prime chronological translations [PROVED]

Here is a concrete new correspondence, rather than an arbitrary
time-reconstruction function from observed real phase.

Fix a finite bank S of distinct odd primes, one q_p=p^{2a_p} each,
and a FIXED M divisible by 16 and by ord_p(16) for all p in S.
M may include any additional fixed arithmetic address modulus.
Let d_p=ord_(q_p)(16^M), L=lcm_p d_p. The reduction mod p is 1, so
each d_p is a p-power, and L=product_p d_p. Put s_p=q_p/d_p.
The subgroup generated by 16^M is exactly the principal subgroup
1 mod s_p on Z/q_p: its size is d_p; it lies in that subgroup by
the binomial valuation identity (if 16^M=1 mod q_p it is trivial).
More explicitly v_p((16^M)^k-1)=v_p(16^M-1)+v_p(k) for odd p,
proved by binomial expansion first for k=p and then for p-prime k;
cap the depth at 2a_p. Thus s_p=p^min(2a_p,v_p(16^M-1)).

Take a complete actual chronological window [K,K+ML), K multiple M,
K>=max tau(q_p), and an even a in [0,M-2]. Define two marked sets
A={K+a+Mi:0<=i<L}, B={K+a+1+Mi:0<=i<L}.
The wave-coordinate map

    n -> (u_(q_p)(n))_(p in S)

is a bijection from A onto the PRODUCT of the principal cosets
u_(q_p)(K+a)+s_p Z/q_p; similarly for B, with base unit multiplied
by 16. Proof: each local rotation is a cyclic period d_p. Since the
periods are pairwise coprime, the common integer i runs through every
tuple of local rotation indices exactly once by CRT. This is uniform
counting on a complete actual window, not an independence postulate
on the total source phases. Without paying the base periods one must
respect the common-index gcd compatibilities; product occupancy is
not automatic.

Choose any vector of shifts v_p satisfying

    v_p = u_(q_p)(K+a+1)-u_(q_p)(K+a) mod s_p.

Translation by v_p maps the A coset bijectively onto the B coset.
Their product, conjugated through the two actual chronology maps,
is a bijective chronological correspondence P_v:A->B satisfying

    u_(q_p)(P_v(n))-u_(q_p)(n)=v_p mod q_p ALL p in S,
    z_(P_v(n))-z_n=1 mod16.

Can construct it by local modular inverse rotation indices (or finite
tables), followed by integer CRT of the common i. This uses ONLY
literal born waves and finite marked time, not any digit or full
real-carry lookup. Each v_p/q_p can approximate any predeclared real
angle t_p to circular distance <=s_p/(2q_p), by rounding within its
coset. Increasing depth at fixed M gives arbitrarily fine simultaneously
prescribed relative translations: an actual chronology, not merely
the ambient group. The family is a torsor for product_p Z/d_p:
composition relative to an initial A->B interface, identity and
inverse are inherited from translation of the principal cosets.
For one ternary tower and M coprime to 3 this includes the explicit
Latin bank of q/3 circular wave shifts, each edge appearing once.

**The joint bill, not omitted:** put R_S(n)=c_n-sum_(p in S) W_(q_p)(n).
This retains every OTHER source term including other waves at the SAME
prime, all inactive future marks excluded, and the complete original
rational recursion. Then the exact chronological defect is

    delta(n,P_v(n)) = sum_(p in S) v_p/q_p
                     +R_S(P_v(n))-R_S(n) mod1.       (FRONT-SEAM)

This is the actual signed higher-interaction gate. No assertion that
the last two terms are independent, small, uniformly distributed or
constant. The same partial phase can be obtained from many different
source histories; keep the chronological labels.

At fixed M,S and chosen depths, concatenating disjoint complete windows
covers the two congruence classes except for start/end losses. Depths
can grow slowly with N so max tau+ML=o(N); hence this family supplies
co-negligible partial bijections on these actual classes for every N.
It **does not yet** make the full delta small. A sufficient next
condition: for such windows, there are source-derived shifts v
whose FRONT-SEAM residual tends to 0 in chronological density.
For example if R_S on each of the two cohorts is close in counting
density to respective window constants, shifts can compensate their
difference (mesh s_p/q_p->0 for a growing tower), without individual
prime cancellation. This is a conditional example, not established.
Growing M with N while keeping only one pair of residues silently
loses the fixed-positive-density seam in FC-05 below. FC-04c repairs
this by tiling all even-to-odd residues, rather than assuming a growing
prime bank is free.

### FC-04b — Exact fold of the complete first-birth history at one prime [PROVED]

The even-depth rotor can carry *all first-birth impulses at that prime*,
including the odd-depth ones. Let q=p^A have been born, and for every
v=p^d, 1<=d<=A, let lambda_v be the actual signed unit from FC-01.
Its first-birth pulse is exactly lambda_v/v in the literal force.
The transported carry wave has unit label

    w_v(n)=lambda_v*16^(n-tau(v)-1) mod v,  n>=tau(q).

Every such wave is reconstructible from the top label w_q(n) by
multiplying its reduction mod v by

    k_(v,q)=(lambda_v/lambda_q)*16^(tau(q)-tau(v)) mod v.

In particular the sum of all these birth waves is one folded rotor:

    Phi_q(n)=sum_(d=1)^A w_(p^d)(n)/p^d mod1
            =K_q w_q(n)/q mod1,
    K_q=sum_(d=1)^A (q/p^d)*k_(p^d,q) mod q.

The top term has k_(q,q)=1; every other term is divisible by p, so
K_q=1 mod p is a unit. The fold is **invertible on the top unit
label**: recover w_q by K_q^-1, then reconstruct the entire retained
birth-wave ledger by the marked coefficients. No source impulse is
duplicated: an activation pole itself is exactly a prime power
(or twice it in the original even lane); two distinct prime powers
cannot be the same raw pole event. Other pulses at the same prime
are *not* first births and remain in the unabridged remainder.

For the even-depth sub-tower alone, FC-03 gives k=1 for every even
depth, and the multiplier is 1+p²+...+p^(2a-2), an explicit
geometric fold. General signed odd-depth folds retain the ratios
and time shifts above. This is an arithmetic unit-rotation/fold,
not an assertion about analytic Gamma or elliptic curves.

Because K_q is a unit, folded coordinates occupy exactly the same
size of principal coset in a marked chronological chart. FC-04
applies verbatim to Phi: conjugate the actual label maps by K_q,
choose folded shifts v_p/q_p, and invert by the same common time
CRT. The FRONT-SEAM identity now uses

    R_S(n)=c_n-sum_(p in S) Phi_(q_p)(n)

and retains ALL non-birth or not-yet-included contributions. This
legally removes an entire authenticated first-birth tower from
the residual gate, not just one pulse, but does not eliminate
the repeated-pole history.

### FC-04c — Cofinal joint birth-bank tiling at fixed parity density [PROVED]

The base period M must generally grow as we include more primes.
There is a way to grow it WITHOUT shrinking the density of the
chronological observer. For each complete window [K,K+ML), run
FC-04b for EVERY even a in [0,M-2], matching to a+1. Their domains
and ranges are disjoint and together exhaust the even and odd
chronological labels of that window. Thus the union is an exact
bijection between the full parity cohorts, and every edge has
z_m-z_n=1 mod16. The coarse observer for FC-05 is now the FIXED
M=2 parity clock; the auxiliary chart period need not be fixed.

More precisely choose any cofinal nested bank of odd primes S_k.
Pay the fixed base periods at level k by choosing M_k divisible
by 16 and all ord_p(16). Then choose for every p in S_k an even
depth A_{p,k} tending to infinity with s_{p,k}/q_{p,k} <=
1/(k^2 |S_k|), possible since at fixed level M_k,
s_{p,k}<=p^{v_p(16^M_k-1)} is independent of further depth.
Ensure depths nondecreasing. Choose horizon thresholds H_k increasing,
large enough that (max tau + M_k + M_k L_k)/H_k <=1/k.
For horizon N use the largest k with H_k<=N (ensure H_k unbounded).
Tile the complete windows of level k after all selected births;
the lost initial/terminal chronological fraction is <=1/k.
For every chart and any prescribed vector of target angles, the
folded translations approximate them with SUM of circular errors
<=1/(2 k²). These are genuine chronological permutations of
co-negligible parity fibers, with all first-birth sources eventually
included. No real digit/phase lookup is needed to choose the
charted wave shifts (e.g. prescribe zero on every chart).

Consequently the remaining single gate has a **cofinal** form:

    delta(n,P(n)) = sum_p v_p/q_p + R_{S_k}(P(n))-R_{S_k}(n).

If a source law aligns this full joint remainder in counting
density on the tiled even-to-odd interface, FC-05 with fixed
parity clock gives pi normality. Crucially, including every fixed
birth eventually does not establish that the residual of all
later and recurrent impulses is small: the moving chronological
harmonic sees those terms. No interchange of cofinal and moving
limits or assumption of primary independence is licensed.

### FC-05 — One marked chronological interface forces the whole deck [PROVED EQUIVALENCE]

Let b=16, circle phase y_n=U_n/b mod1. For ANY fixed M>=2, a mod M,
define empirical cohort measures mu_(N,a) on y_n at n<N,
n=a mod M, normalized by their own count. Let F(y)=b y mod1 and
D(y)=y+1/b mod1. Since r_n->0, any joint weak cluster of the M
cohorts satisfies mu_(a+1)=F_*mu_a (cyclic indices) and
F_*^M mu_a=mu_a. Proof: shift chronological labels by one,
discard at most two boundary points and use uniform continuity.
No ergodic or source-independent random assumption.

Suppose for ONE interface a->a+1 there are co-negligible bijections
between the actual cohorts with y_m-y_n->1/b in density. Then for
each cluster, mu_(a+1)=D_*mu_a. But F D=F on the first cover, so

    mu_(a+2)=F_*D_*mu_a=F_*mu_a=mu_(a+1).

Iterate F around the cyclic clock. All M measures coincide, so the
common probability mu obeys F_*mu=mu=D_*mu. Its nonzero Fourier
coefficients vanish: if b does not divide h, D-invariance annihilates
h, and if h=b^j u reduce to u by time invariance. Thus mu=Haar.
Every cluster is the same. Since y_n is asymptotically the ordinary
radix orbit, pi is normal in base16. This uses one fixed positive
density seam; not a global matching or a new estimate of a Weyl sum.

Conversely if pi is base-16 normal, the full orbit measure is Haar,
so for every cluster of the M cohorts their average is Haar and each
is F^M-invariant. Haar is ergodic for F^M: its invariant L² functions
have all nonconstant Fourier coefficients zero (or use mixing on
characters). The cohort measures are absolutely continuous with
bounded densities <=M by their average. To avoid relying on
ergodic-decomposition machinery, the Riemann-Lebesgue lemma gives
for every h!=0, muhat_a(h)=muhat_a(b^(Mj)h)->0 by invariance.
Hence each is Haar. Both adjacent cohorts thus converge to Haar
and arbitrarily coarse circle bins have matching asymptotic counts
after translating by D; pair in each bin, then take successively
finer bins by a diagonal choice, discarding o(N) labels. This is an
existence proof, not an admissible birth-wave selector.

For M multiple of16 and a even, all A/B binary addresses differ by
exactly one, so matching carries c_n is the same as deck matching.
Combining FC-04b/c and FC-05 (the fixed parity clock), the native
goal is reduced to a single co-negligible even-to-odd interface and
the **joint** residual of a cofinal family of explicit chronological
bijections, including all fixed first-birth impulses eventually. The existential counterpart
is equivalent to normality; membership in the constructed wave
family is a stronger sufficient criterion whose necessity is OPEN.

### FC-06 — SUCC/FUCC Green seam and all-order hostile contrast [PROVED]

Let nu_A,nu_B be chronological carry empirical measures at the
interface of FC-05, xi=nu_B-nu_A. The signed SUCC inverse-Laplacian
energy (H=-1/2 d²/dx² on the unit circle) is

    J(xi)=integral integral B2({x-y}) dxi(x) dxi(y)
         =sum_(h!=0) |xihat(h)|²/(2 pi² h²)
         =2 integral_0^1 |G(x)-integral G|² dx,

where B2(t)=t²-t+1/6 and G(x)=xi([0,x]) as a periodic primitive,
endpoint values immaterial. The last identity follows from
distributional derivative G'=xi and Fourier Parseval. Thus J>=0
and J=0 iff xi=0. The uniformly convergent B2 series makes J
continuous on bounded signed measures in the weak topology.
For the one fixed marked interface J_N->0 is **equivalent** to
normality by FC-05 and compactness. Each harmonic of xi is the
difference of means of the **joint diagonal prime tensor character**
from FC-02. Source-side evaluation is exact rational B2 pair sums;
independent CDF integration calculates the same rational. J is
not an estimate, a covariance probability or a newly assumed stress
law; it measures the original SUCC inverse Green geometry on this
specific seam. Generic ambient Haar is not the observed measure.

To falsify any lower-order-factor reconstruction, take any k>=2
distinct odd primes p_1,..,p_k. Assign the 2^k phase tuples
(b_i/p_i), b_i in {0,1}, to equal-weight even-parity versus
odd-parity cohorts. Every proper marginal agrees (one omitted bit
completes either parity uniquely); nevertheless their circle sums are
disjoint by CRT injectivity. Hence J>0. This exact control extends
to arbitrarily high k, including every proper subsystem. It is a
synthetic control of the proposed inference, NOT a counterfeit
claimed to retain the BBP source. All finite carry phases are exact
and the chronological joint tensor cannot be replaced by marginal
means or a finite derivative/moment order.

### FC-07 — Even the complete birth ledger does not fix the analytic endpoint [PROVED countermodel]

This adversarial construction clarifies why FC-04c is not already
normality. Keep the original literal source r_n as a marked
component and add only old-conductor rational pulses epsilon_n.
For arbitrary sufficiently long exact prefix N0, the mutation
can retain the **entire** native first-birth schedule, signed
primitive leading birth units modulo p, all first-birth waves and their folds,
zero seed, positive decreasing forcing, and binary agreement to
increasing precision, while its completed real limit is rational.

Indeed D_{n-1} contains every odd prime power <=4(n-1)-1 by FC-01.
The MG Pascal identity and largest binomial coefficient show
lcm(1,..,m)>=2^(m-1). Removing the binary part costs at most m.
Thus g_n=2^n/D_{n-1}=O(n 2^(-3n)). Choose a rational beta so close
to alpha=pi/16 that abs(16^(N0+1)*(beta-alpha))<g_(N0+1)/4.
For n<=N0 set U~_n=U_n. For n>N0 take the target

    V_n=16^n beta-T_n,   V_n-16 V_(n-1)=r_n,

and choose epsilon_n in g_n Z nearest to V_n-16 U~_(n-1)-r_n.
Set r~_n=r_n+epsilon_n and U~_n=16 U~_(n-1)+r~_n.
Then abs(U~_n-V_n)<=g_n/2 (ties irrelevant), and after the first
step abs(epsilon_n)<=g_n/2+8g_(n-1). At the first step bound it
by g_n/2+abs(16^(N0+1)*(beta-alpha)). These errors are exponentially
smaller than r_n and its first decrease, since expanding the
literal rational force gives r_n=15/(64 n²)+O(n^-3) and
r_n-r_(n+1)=15/(32 n³)+O(n^-4). These expansions follow by Taylor
expanding the four rational functions in 1/n (or differentiate
the same analytic rational expansion to control the difference).
For large N0 positivity and strict decrease therefore hold at
the join and throughout the remaining tail.

Each epsilon_n has denominator dividing D_(n-1), so it cannot
introduce or cancel a *new* depth at n. Inductively the exact
historical D_n and all first activated leading units modulo p are preserved,
including the labels of the original first-birth pulses (they
remain explicit summands of r~). Further epsilon_n lies in
2^n Z_2. From the same zero prefix and affine recurrence,
U~_n-U_n lies in 2^n Z_2 for every n>N0, by induction using
the factor 16. Hence the binary decks remain identical.

But U~_n=16^n beta-T_n+O(g_n), so the completed limit
sum 16^-j r~_j=beta is rational, and the moving first-cover
phase is asymptotically periodic, not Haar. The original
analytic endpoint has been changed; the perturbations are NOT
the authentic rational four-pole force. This is a hostile
source-selection control, not an alternative derivation of pi.
It shows that even a cofinal first-birth geometry plus strong
binary agreement and smooth decreasing real forcing does not
by itself select the full real seam.

The finite probe chooses beta by an exact rational tail enclosure,
then rounds against rational enclosures to precision g_n/4.
This gives the same construction with error <=3g_n/4, preserving
the proof and avoiding uncertified rounding or external digits.
The retained recurrent pulse corrections are exactly where
the rival and true source differ.

### FC-H — remaining native obligation

The next constructive problem is a *relative* covariance law for the
FULL retained source remainder R_S under the explicitly derived
folded principal-unit chronology translations on ALL even-to-odd
charts of the growing auxiliary period (fixed parity observer). Compare the actual (not free product) joint birth-wave
coordinate and its signed remainder as a function on the common
chronological torsor. Test fixed predeclared phase shifts, the
best constant shifts as a diagnostic only, and hostile all-order
marginal aliases. A suitable source-derived selector may use
historical marks but must not just invert the entire observed real
phase; that would only solve the equivalence by assuming its target.
No asymptotic rigidity of R_S is proved here. Neither exact front
births nor wave-torsor occupancy nor finite Green values prove
normality. No Collatz, RH or physical interpretation asserted.
