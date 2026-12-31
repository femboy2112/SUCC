# PRINCIPIA COERCIVITATIS VACUI
## Harmonic recharge, Euler finite part, source-specific zeta singular strength
2026-12-31 · child of #1212, de603c9c84ee66f19dc3f7da2a1ed4a538bdb605.

Author's prompt: the fixed-origin vacuum excitation budget is
Euler–Mascheroni / Oily-Macaroni shaped. Recover its genuine
discrete-to-continuous boundary from the N-encoded J*0 rail,
native Gamma frames, bipolar Ping-Pong and Riemann–Zappa.
Retain all carry. The result is a spectral characterization
of merger, escape and possible nontrivial periodicity, not a
proof excluding the latter two. Crucially the finite part is
proved finite even under the hypothetical nonmerging regime;
a finite Euler defect is not the sought charge budget.

## CV-01 — Authentic stopped charge and sharp linear envelope

Work on positive odd x with T(x)=(3x+1)/2^a, a=v2(3x+1).
Source marks and unprojected native PP/Gamma remain the
parent #1212 `native_relaxation` record. Let e=x-1.
For every *live* edge e,e'>0 the centered bipolar charge is
r=a+b'-b, b=v2(e). Its raw signed correction is
rho=2^a e'/(3e)=2^r 3^{-s}u'/u, with s=d+1-d',
d=v3(e) and u=e/(2^b3^d). Preserve the common-minimum PP
charge, skew, signed ternary loss and cofactor separately.

At the first merging arrow the raw rho is zero, no valuation
of zero is computed. The **derived charge stream** is zero
extended at this arrow and every later one, retaining all
terminal and steady events in the source tape. This convention
is explicit: not a claim that the terminal arrow is carry-free.
Natural labels distinguish occurrence, clock and weight. Let
r_{n-1} index the charge for the n-th arrow, n>=1, and
\[
 R_N=\sum_{n=1}^N r_{n-1}.
\]
For an all-live prefix A_N=sum a_i, the native telescope gives
R_N=A_N+b_N-b_0>=N+1-b_0. A new useful *upper* envelope is
source-specific. Exact absolute multiplicative Gamma:
\[
 2^{A_N} x_N/x_0=\prod_{i<N}(3+1/x_i).
\]
Since 2^{b_N}<=x_N-1<x_N, each factor <=4,
\[
 R_N<=2N+\log_2 x_0-b_0.
\]
The integer B=floor(log2 x_0)-b_0 is nonnegative and gives
R_N<=2N+B (all N, including zero extension). For x=1 put B=0;
charge is identically zero. On a never-merging path x>=3,
replace 2 asymptotically by log2(3+1/3), and by
log2(3+1/(H+2)) outside the parent certified odd basin H=4095.
These are unconditional upper envelopes for the respective
regimes, but linear, not sublinear. They do not contradict
the necessary live lower bound.

## CV-02 — Source-specific Euler boundary

Set h_N=sum_{n=1}^N 1/n; harmonic charge
D_N=sum r_{n-1}/n. Positive Abel summation:
\[
 D_N=R_N/N+\sum_{n=1}^{N-1}R_n/[n(n+1)].
\]
For an all-live prefix,
\[
 h_N+1-b_0<=D_N<=2h_N+B.
\]
The upper bound holds after merger as well; the lower bound
is not extrapolated across the terminal clock. Since
h_N-log N tends to gamma, every hypothetical survivor
has liminf(D_N-log N)>=gamma+1-b_0. Consequently
liminf D_N/log N>=1 for never-merging, whereas
D_N/log N->0 for any merged path. This is a genuinely
equivalent spectral budget criterion, not a proof of the
vanishing side for all origins.

The original Oily-Macaroni comparison uses a continuous
logarithmic amount, not arbitrary subtraction of gamma.
On the same marked charge stream form the exact rational
positive multiplicative ledger
\[
 L_N=\prod_{n=1}^N ((n+1)/n)^{r_{n-1}},\qquad
 \mathcal O_N=D_N-\log L_N.
\]
This is a finite temporal clock reweighting, not a new physical
carrier. Both clocks use every actual charge with its mark.
By integrating t/(n(n+t)) over t∈[0,1],
\[
 \frac1{2n(n+1)}<=\frac1n-\log(1+1/n)<=\frac1{2n^2}.
\]
Hence O_N is nondecreasing. For M>=1 use the exact positive
tail integral (t is real, R_floor(t) cumulative):
\[
 \sum_{n>M} r_{n-1}/n^2
 =\int_M^\infty 2t^{-3}(R_{\lfloor t\rfloor}-R_M)dt
 <=4/M+(B-R_M)/M^2.
\]
Therefore
\[
 0<=\mathcal O_\infty-\mathcal O_M
 <= 2/M+(B-R_M)/(2M^2)
\]
for **every fixed source**, whether it merges or not.
Once the merger has been observed the tail is identically zero.
This is a legitimate Oily-Macaroni finite-part theorem with a
fully source-dependent enclosure, and a hard obstruction:
finite discrete/continuous defect gives no discrimination by
convergence alone. The envelope-admissible reference below refutes
inferring absolute exhaustion from this instrument plus the linear
envelope; the corresponding universal implication restricted to
actual fixed native origins remains equivalent to Collatz. Its tail bound explicitly depends on the
fixed source B. For the reference r=1 each clock,
O_N=h_N-ln(N+1)->gamma. Its cumulative recharge is N, not
o(N). This reference is an instrument, not an infinite Collatz
orbit. Finite exact log intervals are obtained by range reduction
to [1,2], 18-term rational atanh series with geometric remainder,
then outward dyadic rounding. Independently evaluate log L_N
as a single rational ratio and compare with the sum of the
individual log increments. H_N-ln(N+1)<=gamma<=H_N-ln N
gives outward rational reference brackets.

Actual fixed origins already show the defect isn't a universal
gamma or golden difference: x=1 gives O=0; x=3 has charge
(2,0,0,...) and O=2(1-ln 2)>gamma, proven by the n=128
gamma enclosure and exact log interval. These are actual
merging histories, so O>gamma is not a nonmerger criterion.
Fibonacci cutoffs merely reparameterize the logarithmic
clock by ln F_m=m ln phi-(ln5)/2+o(1); do not make
phi^{-1} a native cancellation coefficient.

## CV-03 — The recharge Dirichlet series and Mellin source

For Re(s)>1 define
\[
 Z_x(s)=\sum_{n>=1} r_{n-1} n^{-s}.
\]
The linear envelope ensures absolute and locally uniform
convergence in this domain via partial summation. Real s>1:
\[
 \text{survivor: }\zeta(s)+1-b_0<=Z_x(s)<=2\zeta(s)+B.
\]
The upper bound is unconditional. If merger occurs Z_x is a
Dirichlet polynomial. Thus define the normalized singular
strength via lower and upper limits of (s-1)Z_x(s), s↓1:
\[
 \text{merger iff }\liminf (s-1)Z_x(s)<1
 \text{ iff }\lim (s-1)Z_x(s)=0.
\]
Every survivor has lower strength >=1 and upper strength <=2.
No analyticity across 1 or existence of a simple pole is claimed.
Use the actual N rail exponential response
\[
 G_x(t)=\sum_{n>=1}r_{n-1}e^{-nt}.
\]
The same envelope bounds it by 2/(e^t-1)+B e^{-t}.
For Re(s)>1 termwise integration justified by absolute
convergence gives
\[
 \Gamma(s)Z_x(s)=\int_0^\infty t^{s-1}G_x(t)dt.
\]
This is a constructed Mellin observable of native charge,
not the BBP Gamma carrier or classical Riemann zeta itself.
The two Gammas have distinct meanings. All coefficients are
native charge marks, not zeta zeros as inputs.

Separate ordinary Abel instrument 0<z<1:
\[
 A_x(z)=(1-z)\sum_{n>=1}r_{n-1}z^{n-1}
       =(1-z)^2\sum_{n>=1}R_n z^{n-1}.
\]
For all sources A<=2+(1-z)B. Survivor A>=1-(1-z)(b_0-1)
(and >=0). Vanishing normalized Abel limit is again equivalent
to merger. For finite prefix M with observed R_M, the unseen
tail of the first series after normalization is bounded above by
\[
 z^M[(1-z)(2(M+1)+B-R_M)+2z].
\]
This follows by replacing future cumulative increments by the
linear envelope, summing the geometric and arithmetic-geometric
series. The analogous unnormalized Dirichlet tail for real s>1
is bounded by 2s M^{1-s}/(s-1)+(B-R_M)M^{-s} by the positive
tail integral. Exact integer exponents 2 and 3, and rational z
have executable interval receipts. Tail zero only for already
observed merger; a survivor lower bound is a conditional test,
not an oracle. Actual convergent paths can exceed a finite z
normalized value of 1 (e.g. long transients), so a one-point
spectral measurement cannot establish nonmerger.

## CV-04 — New source-specific decomposition: the stripped-height lane

This is stronger than a reformulation of the lower envelope.
For every live state define the positive rational stripped
state v_i=x_i/2^{b_i}, and w_i=log2 v_i. The native cofactor
split is retained exactly:
\[
 v_i=3^{d_i}u_i+2^{-b_i}>1.
\]
The authentic multiplicative identity per edge is
\[
 2^{r_i}\frac{v_{i+1}}{v_i}=3+1/x_i,
 \qquad
 r_i=\lambda+\eta_i+w_i-w_{i+1},
 \quad\lambda=\log_2 3,\quad\eta_i=\log_2(1+1/(3x_i)).
\]
The *positive reciprocal injection* eta is derived from the
original integer arrow, not from a statistical renewal process.
This equation also exposes the signed primitive transport:
w_i=d_i log2 3+log2 u_i+log2(x_i/(x_i-1)).
The exact rational products verify the log identity without
rounding, all original signed rho operands remain available.

Finite all-live telescopes:
\[
 R_N=\lambda N+\sum_{i<N}\eta_i+w_0-w_N,
\]
\[
 D_N=\lambda h_N+\sum_{n=1}^N\eta_{n-1}/n+w_0
       -w_N/N-\sum_{n=1}^{N-1}w_n/[n(n+1)].
\]
The final w_N/N term and all interior weights are required.
Retain the cofactor, real log and all original integer marks.
Under never-merging, 0<w_n<=log2 x_n=O(n) from x'<=2x.
Consequently for Re(s)>1 (complex powers use real ln n):
\[
 Z_x(s)=\lambda\zeta(s)+E_x(s)+w_0-W_x(s),
\]
\[
 E_x(s)=\sum_{n>=1}\eta_{n-1}n^{-s},\qquad
 W_x(s)=\sum_{n>=1}w_n(n^{-s}-(n+1)^{-s}).
\]
Both series converge absolutely in the stated domain; obtain
by finite summation by parts with vanishing boundary
w_N/N^s. In the finite merging regime use the stopped stream
and finite identities only; do not invent w=log of zero or
apply this live infinite decomposition past merger.

## CV-05 — A spectral trichotomy, reciprocal pressure is regular on escape

For a never-repeating orbit the positive odd integers x_i are
pairwise distinct and tend to infinity. The bound
0<eta_i<=1/(3 ln2 x_i) gives an unexpectedly strong estimate:
rearrange any finite set of live distinct odd states increasing,
the j-th is >=2j+1 for j>=1. Rearrangement against decreasing
weights n^{-sigma} therefore majorizes E_x(s) by the convergent
series (3 ln2)^{-1} sum n^{-sigma}/(2n+1) for any sigma>0.
Thus E_x is holomorphic on Re(s)>0 in this hypothetical regime.
For the real harmonic value at 1:
\[
 0<E_x(1)<=\frac{2-2\ln 2}{3\ln 2}.
\]
Indeed sum_{n>=1}1/[n(2n+1)]=2-2ln2. For the tail after M,
rearrange the tail itself and bound each denominator 2j+1 by
2j:
\[
 \sum_{n>M}\eta_{n-1}/n
 <= H_M/(6M\ln2).
\]
Use 1/2<=ln2<=1 for a rational relaxed upper bound. The
unweighted sum of eta for N distinct states is O(log N).
All estimates assume no repetition of the relevant states;
finite tests may confirm distinct finite prefixes but do not
certify an infinite escape.

Since w_N>=0, for never-repeating
R_N<=lambda N+O(log N)+w_0. Thus lower/upper spectral
strength lie in [1,lambda], both for Dirichlet and ordinary
Abel instruments and also for D_N/log N (weighted logarithmic
averages). E_x is regular; the possible nontrivial singular
strength lies specifically in lambda*zeta minus the
stripped-height contribution W_x. A sharper identity:
R_N/N=lambda-w_N/N+O(log N/N).
For escape the signed budget to cancel the lambda pole would
need (s-1)W_x(s)->lambda, but the live lower bound implies
limsup(s-1)W_x(s)<=lambda-1=log2(3/2).
The remaining mathematical target is therefore not a bound
on reciprocal injections: those are already regular.
We need a new native relation forcing escape's *assumption*
to fail, not an inconsistent demand that w_N violates a
proved growth envelope.

If instead a never-merging orbit eventually repeats, it
becomes genuinely periodic. On its cycle of length p,
w is bounded and mean charge c=(sum a)/p; exact telescope:
\[
 c=\lambda+\frac1p\sum_{i\in\mathrm{cycle}}\eta_i>\lambda.
\]
Then R_N=cN+O(1), so the normalized Dirichlet and Abel limits,
and D_N/log N, all equal c. Proof via bounded prefix error
and summation by parts, no analytic continuation required.
A nontrivial cycle cannot enter the certified basin, hence
c<=log2(3+1/4097). This c is rational, positive; the
existence of such a cycle is not asserted.

**Trichotomy (for every positive odd origin):**
- merger: all three normalized strengths converge to zero;
- nonrepeating escape: all their liminf/limsup values lie
  in [1,log2 3];
- nontrivial eventual periodicity: all three limits equal
  the same c strictly above log2 3.

No fourth regime exists: finite repeated state forces an
eventual cycle by determinism; distinct infinite states
leave every finite set. Classification is exact, not a proof
that only the first regime occurs. In particular *an actual
upper limiting strength above log2 3 implies a nontrivial
cycle*, not escape. Sublinear cumulative recharge, sublog
D_N, or subunit lower limiting strength would suffice for
merger. No nontrivial such fixed-origin upper budget is
derived here.

## CV-06 — Invariance under causal rebasing

At clock m before or after merger rebase to x_m and retain
absolute original labels separately. The actual charge suffix
equals the re-evaluated source, since charge is state-local
and the stop convention is absorbing at 1. Its local harmonic
weight at suffix clock j is 1/j; the global weight is 1/(m+j).
Their exact signed debt is
\[
 r_{m+j-1}(1/j-1/(m+j))=mr_{m+j-1}/[j(m+j)].
\]
It is summable under the local fixed-origin linear envelope;
tail controlled by m(4/M+(B'-R'_M)/M^2). No arbitrary
reassignment of clock count. More generally the difference
between local and global Dirichlet weights extends holomorphically
to Re(s)>0: on each compact subdomain use derivative integral
n^{-s}-(n+m)^{-s}=s integral_n^{n+m}t^{-s-1}dt and the local
linear bound. The finite prefix is entire. Therefore the
normalized singular strengths are invariant under each fixed
finite causal cut, even if a limit does not exist. Abel exact
decomposition A_x(z)=A_prefix(z)+z^m A_{x_m}(z).
Cut compositions preserve absolute marks and telescope the
shift debt. These are fixed-cut identities, not a uniform
moving-cut estimate or a bound on decoder cost. They descend
from composition of actual temporal paths on the N rail,
with both clock representations transported; no quotient
of distinct origins.

## CV-07 — Riemann–Zappa weighted carry, and hostile controls

Use original marked report motion from #1212 at aperture
Q=2^d3^c. Each occurrence i has absolute mass
m_i=r_i/(i+1), W=sum m_i. For before and after separately,
bucket mass M(z)=sum_{i: report_i=z}m_i; raw collision
C=sum_z M(z)^2 equals sum over all ordered pairs
m_i m_j 1_{reports equal}, diagonal included. Keep exact
neutral contrast C-W^2/Q. If W>0, normalized purity C/W^2;
if W=0, normalized charge purity is undefined rather than
fabricated. Parent unweighted native RZ still defined.
The chronology-excluded pair contribution and signed lags
are evaluated by multiplying *each* actual marked pair event
from parent by m_i m_j. Mass is invariant across the two
reports on this fixed cohort, so change of raw collision
is exact sum of signed mergers minus splits; no diagonal
change. The weighted RZ temporal Dirichlet polynomial is
\[\mathcal J(s)=\sum_{h\neq0} J_h |h|^{-s}\]
where J_h is the sum of marked signed pair weights at original
lag h. Excluded and remaining polynomials are formed separately
from the respective ledgers and add exactly to the complete one.
This is finite and distinct from the positive one-clock Z_x(s). This is a lawful weighted occurrence measure, not
a claim about EPR entropy or a zeta residue recovered from
normalized purity. The actual anchored report lane, full
signed carry and terminal marks are retained.

Countercontrol to "spectrally silent geometry implies no
recharge": for any n,d,c>=1 construct the moving seed
\[
 x_0=2^{n+d+2}3^c-1.
\]
Then for i<=n, x_i+1=2^{n+d+2-i}3^{c+i}, all arrows a=1,
all b_i=1 and every recharge r_i=1. Every gap e_i≡-2 mod Q.
All temporal pair reports coincide before and after; no RZ
pair merger/split/current. The parent zero-drive vacuum alias
x_0=1+2^{2n+d+1}3^c has e_i≡0 mod Q, all a=2, zero recharge
and the exact same unweighted pair purity/current. Their
anchored reports distinguish them (Q>=6); raw weighted mass
distinguishes them; normalized charge purity alone throws away
that mass. The growth control has absolute D_N=H_N with
O_N=H_N-ln(N+1)->gamma as N grows over this family. Thus
neither finite-part fitting to gamma nor no pair motion
imposes a uniform charge upper bound. These are actual
arbitrarily long finite histories with changing origins, not
a claimed infinite nonmerging arithmetic orbit.

There is even an exact unit-charge run lifetime: a=1 iff
v2(x+1)>=2; on this letter x'+1=3(x+1)/2 and the depth falls
by 1. Charge r=1 iff a=1 AND b'=1, equivalently the next
state remains 3 mod 4. For any x>1 the maximal consecutive
r=1 run is max(0,v2(x+1)-2). For x=1 none. So our constant
unit reference is impossible on an infinite fixed source;
vacuum constant r=0 is also impossible away from 1. This
does not exclude adaptive alternation of charge bursts and
silent intervals. All 2048 odd origins through 4095 tested
for exact run and exit; no uniform improving lower rate
from just b0 or finite windows.

## CV-08 — The authentic older Oily-Macaroni carrier

Read the exact #307 dossier, source commit
c41af6b0a1e96a7758cbf891cd56014be743beb0,
blob 814499504cbf30f397bcae51e0dd83053e5ba9b2:
[Oily positive field Gamma cocycle](https://github.com/femboy2112/SUCC/blob/c41af6b0a1e96a7758cbf891cd56014be743beb0/research/2026-10-26/OILY_POSITIVE_FIELD_GAMMA_COCYCLE.md).
Its exact four-pole forcing r_BBP(n) has r_BBP(1)=47/15 and
n^2 r_BBP(n)->15/64; multiplicative cocycle telescopes:
sum_{n<N} log(r_BBP(n)/r_BBP(n+1))=log(r_BBP(1)/r_BBP(N)).
Subtracting 2 H_{N-1} gives limit log(3008/225)-2 gamma.
We execute the exact original four-pole rational ratios and
enclose finite log comparison, separately from every native
Collatz history. This is the authentic structural analogy:
both are logarithmic normalization versus summed harmonic
steps; no shared source-specific golden normalization.
Original Oily-Macaroni Omega=phi^{-1}-gamma was a selected
exponential-Laplace fixed-point comparison, not a constant
forced by the BBP generator or by the new PP recharge.

The distinction matters: the older source's free energy
has known logarithmic coefficient 2, while the PP finite
part compares a general variable positive charge to its own
log clock. Neither finite part guarantees cancellation of a
signed selected arithmetic mode. Importing the golden coefficient
would be a new assumption. No pi-normality or RH proof.

## CV-09 — Next falsification campaign

The decisive missing inequality is a **source-identifying
upper bound** contradicting the positive normalized strength in
both hypothetical survivor types. The reciprocal-pressure
route is exhausted for nonrepeat: it already has finite energy
at s=1. The relative Euler defect is finite regardless of
the survivor type and cannot discriminate by convergence alone.
Weighted RZ identifies which mass and lag measures are missing
in a projected report, not a hidden universal suppression.
One candidate next probe: compare the stripped-height log lane
w=d log2 3+log2 u+log2(x/e) against the actual signed marked
2/3 completion transport, preserving the primitive cofactor
and fixed origin. Seek a genuinely new signed constraint that
excludes sustained charge without contradicting the necessary
live equations; explicitly rule out cyclic mean charge and
use cut-invariant spectral residual on escaping paths. Retain
exact normalized carry mass versus normalized collision,
large changing-source aliases, delayed authentic PP pulses,
hard longer source windows, and unmarked/cofactor-erasure
mutations. No physical ER=EPR, gravity, independent fresh EPR,
Collatz, RZ-R/RO-R/OT-08 or pi-normality closure inferred.
