# PRINCIPIA RIGIDITATIS RADICIS
## Authentic P/Q routing, triangular Hodge compensation and temporal rank rigidity
2026-12-16. Continued on draft #934. Local parent
51709758e8057c09baada1896ef97720e492f1f1; corresponding authenticated
remote ce6e8d6d1f7225826716be4e00c0bb7c739de35a (tree
156cab42bb49bd664b0ce13f60e5219f15c013ab).
Read-only donors [IT-01–07](../principia_stress_transport/MANUSCRIPT.md),
[LC-01–04](../../2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md),
[CC-03/05](../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md),
[OB-44–58](https://github.com/femboy2112/SUCC/tree/b80f9994628d516ad526d6f60eb47f75947f5eaf/research/2026-12-15/principia_objectivitatis),
[canonical TARGET PS](../../../docs/principia/PROOF_SPINE.md).
No new pi-normality, RH, Collatz or physical spacetime proof.

Steelman: phase ordering is a rotated representation of the actual
Chebyshev/radix dynamics with its authenticated initial condition.
We seek an exact mixed digit-rank covariance from the literal two
P/Q charts, then an independent selected-source coercive estimate.
Pass for this packet: native signed covariance/cycle decomposition,
compensating transport identity and a genuine rigidity theorem on
its limiting temporal mode; exact P/Q and hostile probes.
Ultimate pass (NOT achieved): strict selected-source net coercivity
or an equivalent upper bound on the actual rank displacement.
A neutral conservation identity by itself cannot imply dissipation.

## RR-01. Integer pair routing from the exact P/Q null (PROVED LOCAL)

Let b=16, h=2n-1, and retain the original signed poles:
    r_P=4/(8n-7)-1/(2h)-1/(8n-3)-1/[2(4n-1)],
    r_Q=2/(4n-3)+2/(8n-5)+1/(2h)-1/[2(8n-1)].
Both are 2-integral. Set E_P=lcm(h,4n-1,8n-7,8n-3),
E_Q=lcm(h,4n-3,8n-5,8n-1), g=gcd(E_P,E_Q), L=lcm(E_P,E_Q),
A=E_P/g, C=E_Q/g. LC-01/02 gives g=lcm(3,h) and the literal
null register s=L(r_P-r_Q) determines
    gamma_n=[s C^-1]_A/E_P.
Use gamma=0 if A=1, keep the inherited first-clock integer correction
r_P-gamma=3 at n=1, zero thereafter. This is exact complementary
null reconstruction, not an independent random second source.
H_n=lcm(g_1,...,g_n)=lcm(3,odd integers<=2n-1).
With V_n=b V_(n-1)+gamma_n, zero root, set
    a_n={H_n V_n}/H_n, c_n=H_n(b a_(n-1)+gamma_n-a_n) in Z,
    k_n=[b(H_n/H_(n-1)) k_(n-1)+c_n]_(H_n), v_n=k_n/H_n.
For n<l the genuine ordered pair register is
    R_(n,l)=[(b^(l-n)-1) (H_l/H_n)k_n
       +sum_(t=n+1)^l b^(l-t)(H_l/H_t)c_t]_(H_l).
By iteration its normalized value is {v_l-v_n}.

Declare the signed pair edge a(u)={u}-1/2 if {u}!=0, else 0.
Define A_ij=a(v_j-v_i), T_ij=a(b(v_j-v_i)), E=b A-T.
Because H_l odd, b is a unit on the pair conductor and creates
no new exact ties. For R=R_(n,l), h=H_l:
    A_(n,l)=R/h-1/2 if R!=0 else 0,
    E_(n,l)=floor(b R/h)-(b-1)/2 if R!=0 else 0.             (1)
Exchange endpoints reverses both signs. This is the exact centered
digit of the **relative** carry, not the difference of marginal
digits. On arbitrary even-denominator charts the tie correction
(b 1_{u=0}-1_{bu=0})/2 must be included. On the literal odd
cofactor chart it is absent except the zero-tie convention.
Thus the mixed routing observable can be constructed from P/Q
null forcing, its actual sequential integer carry and signed
modular pair differences, without sorting as a construction input.
Sorting remains an independent check. No assumption of random
residues or independence of the two charts.

## RR-02. Complete-graph Hodge compensator and triangle ordering (PROVED LOCAL)

For an N-clock marked cloud use inner products
    <A,B>_E=N^-2 sum_ij A_ij B_ij,
    <x,y>_V=N^-1 sum_i x_i y_i.
For an antisymmetric edge A set d_j=N^-1 sum_i A_ij and
G(d)_ij=d_j-d_i. Then A=G(d)+A_0, div A_0=0, <G(d),G(e)>_E
=2<d,e>_V. Orthogonality follows by summing the divergence.
For signed triangle curl C_A(i,j,k)=A_ij+A_jk+A_ki,
the average over all ordered triples satisfies
    E_ijk C_A C_B=3 <A_0,B_0>_E.                              (2)
Gradients curl to zero; expanding the 9 terms for divergence-free
flows leaves three diagonal terms and cross terms zero. Repeated
indices automatically contribute zero. With A=a(v_j-v_i),
d=rho as in IT-01. C_A equals +/-1/2 for a triple of distinct
phases (orientation), zero if any coincide. Same for T after radix.
Let p_A,p_T be the fractions of all ordered triples distinct in
the respective charts, p_both distinct in both, f the fraction
whose orientation flips. Then
    <A_0,T_0>_E=(p_both-2 f)/12,
    ||A_0||_E²=p_A/12,
    ||E_0||_E²=(b² p_A+p_T-2b(p_both-2 f))/12.              (3)
No probabilistic hypothesis: all frequencies are exact counts.
Distinct phases on an odd conductor imply p_A=p_T=p_both.
IT-01 tie floor is also recovered here: ||A||_E²=J+1/12-
(1/4)Pr(two phases coincide), p_A=1-3 sum c_g²/N²+
2 sum c_g³/N³. Subtract the cycle norm p_A/12.

The vertex projection of E is chi=b rho-tau where
tau=rank of the radix-pushed cloud, each label retained. The
native mixed covariance and self stress are now
    2<rho,chi>_V=<A,E>_E-(1/3)E C_A C_E,
    2||chi||_V²=||E||_E²-(1/3)E C_E².                       (4)
In the first formula the pair edges are the authentic P/Q
integers (1), and the second term is the actual triangular
orientation correction. Crucially, the orientation flip term
cancels EXACTLY from the compensated combination:
    2(2b<rho,chi>-||chi||²)
       =b²||A||_E²-||T||_E²-(b² p_A-p_T)/12
       =2(b²||rho||²-||tau||²).                              (5)
This is a genuine compensating interference law: the triangle
cycle contribution cannot be retained as extra positive
vertex damping. Counting many order flips is neither a lower
bound on signed net compensation nor evidence of normality.
It also clarifies what "rotated frame" means: A and T have
native signed triangle orientations, their routing cocycle E
has a cycle part and a distinct gradient (rank) part.

For example a cloud of all equal phases has rho=tau=0 even
though its Green energy is 1/6; an even-conductor 16-grid
may collapse under T. At the true odd-conductor finite
source ties are preserved by radix but proximity is not.
The cycle/vertex separation is algebraic, not a new
geometric entropy estimate.

## RR-03. Temporal compensation and the exact neutral budget (PROVED LOCAL)

For each B-window define
    V=||rho||², V_T=||tau||², M=||rho-tau||²,
    C=<rho,chi>, U=||chi||².
Expanding chi=b rho-tau gives exactly
    C=(b-1)V+(V-V_T+M)/2,
    U=(b-1)² V+(b-1)(V-V_T)+b M,
    2b C-U=(b²-1)V+(V-V_T).                                  (6)
M is the temporal rank mismatch, a distinct nonnegative
observable. Its coefficient cancels from the net combination.
It can be read directly from (1)-(4), not presumed to decay.

Actual raw and cofactor phases after b multiplication receive
the same oriented kicks as IT-04/05. On a single shell,
for each lag ell<B the number of downward seam events in at
most B clocks is O(B/log B) at m=1 (using the refractory
bound even at contacts). Sum over ell, use (IT-03) normalized
by B², including at most one unpaired arrival per lag:
    ||rho_next-tau||²=O(1/log B+ B^-2)                       (7)
uniformly on every sufficiently late length-B subwindow of
the B-by-B cone. This improves the aggregate statement
to a single-window rank-source transport bound. Rank norms
are bounded by 1/2 pointwise; source contribution to variance
difference is O(1/sqrt(log B)) by Cauchy-Schwarz.
Replacing one clock in a B-window changes midrank of every
retained observation by <=1/B and the mean phase by <=1/B.
Hence |V_(j+1)-V_j|=O(1/B), and the B-window sum telescopes:
    sum_(j<B) (V_j-V_T,j)=o(B).
Consequently the AUTHENTIC asymptotic net compensation is
    sum_(j<B)(2b C_j-U_j)=(b²-1) sum_(j<B)V_j+o(B).           (8)
It is neutral, not a strict uniform dissipative margin.
This is also valid on same-forcing wrong origins for which
the late kicks obey the same ordering, so cannot itself
prove normality. Treating the right-hand side as strictly
larger by delta sum V_j is precisely the missing theorem.
It is equivalent (up to the controlled remainder) to
the desired vanishing average of V.

**Temporal rotation.** Let S be the chronological label
shift on zero-extended vectors over the cone, with the
vertex norm using 1/B. It is an isometry on the ambient
bilateral sequence space. After shifting, S rho_next is
the rank vector of the next window on its actual labels.
The overlap bound just proved gives
||S rho_next-rho_j||²=O(1/B) for each j (two endpoint
contributions O(1/B)); by (7), S tau_j=rho_j+small error
in aggregate L² (sum squared error o(B)). Therefore
    S chi_j=(b S-I)rho_j + error_j,
    sum ||error_j||²=o(B).
The multiplier b e^(it)-1 has absolute value between
b-1 and b+1. Thus chronological phase routing is an
explicit temporal filter on retained rank history, with
no assumption of a physical time coordinate or normality.
Small M means that the rank field is nearly copied to
the successor, not that its amplitude is small.

## RR-04. Rank-frozen stationary quantile rigidity (PROVED LOCAL)

Here is a limiting theorem, independent of BBP. Let mu
be an invariant probability for the circle map T(x)=bx mod1,
integer b>=2 (a rotated affine version also works). Choose
a cut and let Q_mu:(0,1)->[0,1] be its left-continuous generalized
quantile, F its right-continuous cumulative law. A stationary
**rank joining** is a probability on (u,v) with both marginals
uniform on (0,1) and
    Q(v)=T(Q(u)) on the circle.
It is rank-frozen if g(v)=g(u) a.s., g(u)=Q(u)-u (adding any
global constant is immaterial). At atoms this deliberately
retains the full rank interval rather than replacing its
interior ranks by their midrank.

**Dichotomy.** If such a rank-frozen stationary joining exists,
then mu is Haar or purely atomic. No mixed atomic/nonatomic
law, and no non-Haar nonatomic law, admits one.

Proof (including nonergodic laws). Disintegrate the joining
over its first coordinate and form a stationary Markov path
with that transition and uniform marginal. This uses the
standard regular conditional distribution on a Borel interval;
shift of stationary path space preserves probability.
At every step g is constant and x=Q(u) advances by T.
Let E consist of ranks u for which Q(u) is not a mu-atom;
Leb(E) is the mass of the nonatomic part mu_c. At a.e. rank
the monotone Q has a finite derivative (Lebesgue's classical
monotone differentiation theorem). On E where g'=Q'-1!=0,
the ranks can be covered by countably many measurable sets
on each of which g is injective: at a point of nonzero finite
derivative, there are integers k,n such that
|g(z)-g(u)|>=|z-u|/k for all z with 0<|z-u|<1/n; intersect
with intervals of length <1/n. The sets can be chosen Borel
by taking rational z and using the one-sided-continuous
quantile representative, then restricting to derivative
existence. This gives the claimed countable cover.
Poincare recurrence on the stationary path shift implies
a.e. starting rank in each such set returns to it at some
positive time. (The subset never returning has disjoint
prior iterates and measure zero; apply after last return.)
Invariance of g and injectivity on the set force the same
rank u at return. Hence Q(u) is a periodic phase. T has
countably many periodic phases, so the non-atomic marginal
assigns them zero mass. Therefore Q'=1 a.e. on E.

This also implies mu_c absolutely continuous with respect to
Lebesgue: decompose E up to a null set into countably many
sets on which Q has a Lipschitz inverse (repeat the local
derivative argument with Q'=1). The preimage in each such set
of any Lebesgue-null set is null. Since T is finite-to-one,
the pushforward of the atomic part stays atomic and of the
nonatomic part stays nonatomic. Uniqueness of the decomposition
gives T_*mu_c=mu_c. By Fourier invariance and Riemann-Lebesgue
the only invariant absolutely continuous subprobability for T
is c Haar: for h!=0 its Fourier coefficient has magnitude
equal to that at b^n h, tending to zero. So if c>0,
F has increments at least c times length; Q is 1/c-Lipschitz
and reaches the two cut endpoints since c Haar has full support.
On E, Q'=1 a.e.; on each open atom-rank interval Q'=0.
Thus 1=Q(1)-Q(0)=integral_0^1 Q'=Leb(E)=c. This proves
the dichotomy without assuming ergodicity or absolute continuity
of mu at the outset. Haar admits the joining v=T(u), Q(u)=u.
All measure-theoretic inputs are classical (monotone
differentiation, stationary-path recurrence and
Riemann-Lebesgue); no external priority claim for this argument.

For pure atomic invariant mu, each atom is periodic (recurrence
on singleton); transitions between atoms are bijective on
the countable support, with equal weights along a cycle.
A rank-frozen joining exists iff for each atom x its quantile
interval I_x=(F(x-),F(x)) translates onto I_Tx by Tx-x
in the chosen cut. Necessity follows from g equality and
v-u=Tx-x, plus invariance and unique atom predecessor;
sufficiency uses these interval translations to preserve
Leb. Equivalently the *midrank* displacement is constant
along each atomic cycle. These are genuine countermodels, not
a measure zero exceptional case to be ignored.

**Ergodic atomic classification for b=16.** A single periodic
cycle of q points carries uniform weights; constancy of the
midrank displacement then forces it to be zero (mean zero),
hence the points form an equally spaced q-grid x_0+j/q.
Closure requires c=(b-1)q x_0 integer (choose x_0 in [0,1/q));
on grid indices T acts k->b k+c mod q. Transitivity requires
gcd(b,q)=1 and, for every prime p|q, b=1 mod p and c!=0 mod p:
otherwise the induced map on F_p has a fixed point or is the
identity, so cannot be one p-cycle. Conversely for p|15,
p odd, v_p((b^j-1)/(b-1))=v_p(j) by the binomial lifting
identity (expand the p-th power, and a power coprime to p).
Then F^j(k)-k=((b-1)k+c)(b^j-1)/(b-1) has valuation v_p(j)
when c is a unit, giving period p^e modulo each p^e.
CRT gives period q. Therefore the ergodic frozen atomic limits
are precisely fixed points or equally-spaced single cycles of
size q=3^a 5^d with gcd(c,q)=1 and the above closure condition.
Mixtures can have multiple cycles with compatible ranks;
do NOT assert all atomic invariant limits are ergodic.

## RR-05. A new selected-source criterion and a strict alternative (PROVED CONDITIONAL)

Return to true raw BBP shells I_B=[B,2B), or their completed phases.
The cofactor register computes pair routing exactly (RR-01/02),
but for the limiting proof use the raw odd-denominator grid
because IT-06 supplies its tie floor without assuming a cofactor
anti-proximity bound. For the literal zero origin each raw
exact tie class is contained in a prime-birth block in a
B-shell (IT-06 with classical PNT in AP for p=1 mod4).
Hence largest tie multiplicity=o(B). Radix b preserves ties
on the raw grid; successor has same birth-block bound.
For every B, choose split ranks u_i=(i-1/2)/B in sorted order
including arbitrary tie-break, and similarly w_i for the
actual successor cloud (labels transported along chronological
clock). Difference from the native midrank is <=max_tie/B=o(1).
The split rank marginals are both the uniform B-grid.

Declare M_B=||rho_B-tau_B||² for a single authentic raw shell.
If the sliding average B^-1 sum_(j<B) M_(B+j;B) tends to zero,
then M_B->0: after shifting a window by j, common-point ranks
and phase means change by O(j/B) in both charts; omitted and
added endpoints also give an O(j/B) change in the bounded
mean-square M. A fixed positive M at depth B persists for a
fixed proportion of the cone. Conversely if the raw orbit is
normal then all these cloud energies vanish uniformly in j by
differences of prefix averages, so M does too.

Suppose M_B->0 along chosen shells. By (7), actual successor
rank displacement differs in mean square from rho by o(1).
Take a weak subsequential limit mu of shell phase clouds.
It is invariant for T, since the next window differs by one
clock and raw forcing is O(B^-2). Choose a common cut that has
no mass under mu; rank displacement is circle intrinsic, so
this does not affect M or (7). At the new cut T is affine
x-> {bx+(b-1)a}, where a is cut coordinate. The previous
theorem works for this map too. The joint empirical measure
of the two labelled x coordinates (before and actual next)
and split rank coordinates has a weak limit after another
subsequence. Its two rank marginals are Lebesgue, phase marginals
mu, and the corresponding pair (x,u) has canonical quantile
law x=Q_mu(u). To verify the latter, replace each split midpoint
by uniform measure on its rank interval, moving u by <=1/(2B);
sorted phases are the empirical quantile. Weak phase convergence
implies empirical quantile convergence at each continuity
point of Q_mu (which is monotone), by the CDF inequalities
at nearby continuity points of F. The joint limit is thus
the quantile coupling. For actual x'=T x+o(1) on the circle,
the limit satisfies Q(v)=T(Q(u)). Since phase means at the
cut differ by O(1/B), small rank displacement mismatch implies
Q(v)-v=Q(u)-u a.s. in the limit. Therefore RR-04 applies.

**Selected rigidity frontier.** If the actual raw sequence has
M_B->0 and no purely atomic weak subsequential phase law,
every limit is Haar and pi is base-16 normal by the already
proved BBP/Weyl equivalence. Both premises are OPEN. In fact
normality implies both, so this is an exact criterion.
This reduces the possible obstruction under rank freezing
to atomic collapse, not all invariant biased laws.

One explicit weaker-than-maximal-entropy second gate is
    exists h0>0: for each fixed L, liminf_B H_(B,L)/L>=h0,
where H_(B,L) is Shannon entropy of the genuine COMPLETED
hexadecimal L-word empirical law at shell [B,2B). Any limit
of the symbolic empirical laws is shift invariant (one endpoint
cost); finite word entropy is continuous on the finite alphabet.
The symbolic-to-circle base-b expansion is continuous as a
circle map, with at most two codings per point. If phase limit
were purely atomic the symbolic limit would also be purely
atomic. Its entropy rate is zero: choose a finite set of
support sequences carrying 1-epsilon mass; split by membership,
bound entropy of L-words by log 2 + log(size of set) +
epsilon L log b, divide by L and let epsilon->0. This contradicts
h0. Thus positive entropy rate (not maximum entropy) plus
selected temporal rank freezing is sufficient. Neither bound
has been proved for literal pi. This is a separate entropy
gate from DI-04 maximum-entropy debt.

There is also a strict (ineffective) alternative: fix epsilon>0
and h0>0. Among invariant symbolic laws with entropy rate>=h0,
J(mu)>=epsilon, and stationary rank joinings, the infimum of
the temporal rank mismatch integral is strictly positive
(if the class is empty the assertion is vacuous). Otherwise
take a sequence with mismatch->0. Compact symbolic/probability
spaces give a limit, entropy lower threshold persists because
entropy rate is the infimum of continuous finite L entropy/L;
kernel K continuous gives J>=epsilon. Select a common cut
avoiding atoms of all measures in the sequence and their limit.
Changing a cut cyclically rotates the rank u by the rank mass
before the cut: both x and u wrap on the same event, so g
changes only by a constant and mismatch is preserved. Quantile
couplings converge as above and yield a rank-frozen joining
for the limit. RR-04 forces Haar (purely atomic excluded by
entropy), contradicting J. No effective rate or source guarantee
is asserted. This is a genuine rigidity gap under positive
entropy, not the previous tautological strict compensation.

## RR-06. Three coupled fields and constrained chronological axis (PROVED LOCAL; interpretation separated)

Combine IT-03 and RR-01. For the actual native clock update,
eta is the centered source impulse minus its signed half-winding
divergence. At each observed label
    rho_next=b rho-chi+eta.
The four field Gram matrix (rho,chi,eta,rho_next) is positive
semidefinite and annihilates (b,-1,1,-1). It has rank at most
three, with exact closure on the common temporal-label space.
This is a mathematically legitimate **three fields plus constrained
successor** architecture: the source/retained/compatibility
coordinates are not four independent degrees of freedom.
The orientation/cycle sector is distinct from their gradient
sector (RR-02). However the rank can be smaller, and the
positive Gram with a null constraint is not a Lorentzian
metric of signature (3,1). A constant cloud receiving a common impulse degenerates it
completely. No Einstein equations, spacetime dimension or
physical time are derived from an arithmetic rank identity.
A spacetime proposal would need an independently defined
metric, invertible transport and causal cones; one cannot
identify SUCC/FUCC/CUCC with orthogonal physical axes just
from the relation SUCC x FUCC ~ CUCC.

## RR-07. Hostile controls and exact source tests

The executable probe reconstructs both P/Q pole lanes and the
CRT gamma tape; integer common-conductor cofactor recurrence
and independent direct Fraction P/null replay agree. Pair
digits and triangle Hodge identities are compared against
direct rank reconstruction including odd/even conductors,
ties, orientation flips and uniform/irregular clouds.
At large finite B, exact sorted rank integers provide
covariance, self-stress, ordinary and successor mismatch, and
constrained Gram null; all enclosures are rational.

The finite same-forcing wrong-origin lock from IT-07 gives
small temporal mismatch and NONVANISHING rank variance
because a nearly coincident but almost entirely distinct
cloud can keep its relative order while moving toward a
delta. This falsifies M->0 alone as a normality criterion;
the quantile lift at the atomic limit supplies the missing
rank coordinates. Distinct narrow synthetic grids show the
same separation. A fixed-point atomic mixture provides a
literal invariant non-Haar rank-frozen law, and periodic
3^a5^d equal grids validate RR-04's ergodic atomic family.

Independent stationary nonatomic controls: for iid radix
digits A with probabilities p_a, P_a=sum_{j<a}p_j, X=(A+X')/b
and U=P_A+p_A U' are the phase and its quantile rank,
U' uniform, (X',U') independent of A. Compute E X from
E A/(b-1), Var X=Var A/(b²-1), and solve
    (b-E p_A) E(XU) = E(A P_A)+E(A p_A)/2+E(P_A) E X.
The mismatch equals E[(A/b-P_A -(1-1/b)X'
+(1-p_A)U')²]. All exact rational moments. Uniform digits
give zero rank stress/mismatch; both full-support bias and
singular two-digit Bernoulli give positive mismatch, consistent
with RR-04. For a delta_0 + (1-a) Haar law (weights a and
1-a), holding the atom rank interval fixed and using the
unique continuous pairing gives mismatch
(1-a)a²(b-1)/(6b)>0. This is not a proxy for a proof on pi.
Compare the exact tested controls and finite scope in VALIDATION.

## RR-08. Same-forcing reference temporal covariance (PROVED LOCAL reference)

As a comparator only, choose a uniform continuous origin s on the
circle, and advance the literal source offsets x_i^0 by
x_i(s)={b^i s+x_i^0}. This includes the same-force raw reference
(with zero actual seed distinguished), and does not alter the
selected computation. No independence of clocks assumed. For
nonzero integer A,B and fixed shifts alpha,beta, Fourier
expansion of the sawtooth gives the exact integral
    integral a(A s+alpha)a(B s+beta) ds
      =gcd(A,B)^2/(2 A B) K((B alpha-A beta)/gcd(A,B)).
Indeed the only surviving nonzero frequencies h,k satisfy
h A+k B=0 and Bernoulli K has coefficients 1/(2pi²h²).
The identity also follows by exact piecewise integration.
Thus each diagonal i=k!=j term in rank variance has mean 1/12,
the corresponding cross term of rank before/after radix 1/(12b).

For distinct i,j,k with ordered gaps a,c>=1, pair frequency
magnitudes are b^t(b^a-1), b^(t+a)(b^c-1), b^t(b^(a+c)-1).
Any pair of these has gcd b^t(b^gcd(a,c)-1). The product of
their magnitudes is >=(1-1/b)^2 b^(2t+2a+c), and
2a+c-2 gcd(a,c)>=max(a,c). Hence off-diagonal correlation
absolute value <=[12(1-1/b)^2]^-1 b^-max(a,c).
Multiplying one frequency by b costs at most a factor b
in this bound; both by b leave it unchanged. Sum over at most
6N translations of each pair of gaps and use
sum_(a,c>=1) b^-max(a,c)=(b+1)/(b-1)^2. Writing
    V0=(N-1)/(12N²), K_b=b²(b+1)/(2(b-1)^4),
we obtain uniform in the literal offsets
    | E_ref V-V0 |, | E_ref V_T-V0 | <=K_b/N²,
    | E_ref <rho,tau>-V0/b | <=b K_b/N²,
    E_ref M=2(1-1/b)V0+O_b(N^-2).
Then (6) gives mean routing covariance (b-1/b)V0+O_b(N^-2)
and mean routing self-stress (b²-1)V0+O_b(N^-2).
This is a source-preserving **reference** spectral benchmark,
not a randomization of the selected root. It predicts reference
M/V approaching 2(1-1/b)=15/8 at b=16, even though M itself
vanishes. The pure atomic frozen control can have M/V->0
instead. Independent exact piecewise integration and true
BBP offsets calibrate these formulas. The reference estimate
holds for arbitrary fixed offsets, so cannot select s=0.
## Ledger / dependency cut
| ID | Status | What remains |
|---|---|---|
| RR-01 | PROVED LOCAL | authenticated P/Q pair routing from LC; no new distribution inference |
| RR-02 | PROVED LOCAL | mixed rank covariance plus signed triangle contribution; exact cancellation in net stress |
| RR-03 | PROVED LOCAL | neutral compensation and temporal filter; strict selected margin OPEN |
| RR-04 | PROVED LOCAL | frozen stationary quantile joining Haar-or-atomic, 3/5 ergodic atomic classification |
| RR-05 | PROVED CONDITIONAL | actual rank mismatch decay + exclusion of purely atomic limits (positive entropy sufficient): both OPEN |
| RR-06 | PROVED LOCAL identity; interpretation only | constrained Gram not physical Lorentz metric |
| RR-07 | exact receipts and negative controls | finite scope, no asymptotic promotion |
| RR-08 | PROVED LOCAL reference | correlated same-force uniform-origin temporal covariance, not selection |

Next attack: bound the actual P/Q-derived row divergence of
E-(b-1)A=A-T over all shells (temporal rank mismatch), with
phase-preserving cross-block/interference estimates and the
code-preserving quantile extension. Separately seek a positive
entropy-density input weaker than full Haar, or an authenticated
exclusion of all purely atomic limiting laws. Same-forcing
wrong-root controls still pass the mismatch gate; count their
entropy/collapse distinctly. The new dichotomy removes every
non-Haar **nonatomic or mixed** frozen candidate, not the final
atomic branch nor the proof that the actual rank is frozen.
A strict net compensation theorem cannot be obtained just by
counting triangle flips, adding the local source work, or
asserting that the chronological constraint is Lorentzian.
