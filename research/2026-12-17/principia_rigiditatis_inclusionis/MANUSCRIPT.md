# Principia Rigiditatis Inclusionis
## Native sparse-pole Fourier-bin contraction and reflected known/undetermined support

2026-12-18. Additive child of Pascal–von Mangoldt rigidity (#966),
0dbc701b573584945c75aeee614155e3e86c1479.
Direct donors: MG, RW, AR, VC, CR, OC, DU, and the typed reciprocal
and Mellin reflection packets. All donor and archival files read-only.

**Verdict.** The actual BBP active-unit sequence admits an exact
future-support recursion at every finite ternary precision: between
sparse native pole locations the unit is a rigid rotation by 16.
This yields a uniform occupancy bound for signed harmonic bins on
fixed legal Collatz cohorts, including every conditioned coarse
embedding cell. Consequently normalized raw work contracts in L2
even when an arbitrarily large fixed fraction of the conductor
digits is held fixed at the identity. This is strictly stronger
than the parent trace theorem. The final single embedding still
requires controlling the remaining identity-evaluation residual;
a uniform bin bound or reflection alone cannot do that.

## 1. Literal objects and source map

Keep the original four poles
\[
r_N=4/(8N-7)-2/(8N-4)-1/(8N-3)-1/(8N-2),
\quad U_N=16U_{N-1}+r_N,\quad U_0=0.
\]
The active depth and unit from AR are
\(d_N=v_3(\operatorname{den} U_N)\ge1\) and
\(b_N=3^{d_N}U_N\bmod3^{d_N}\), with \(3\nmid b_N\).
The four AR active segment types fix d and the leading unit.
In historical depth a their length is at most \(3^a\le3^{d+1}\),
and their lower endpoint and length are comparable as a grows.
The MG bound \(3^{d_N}\ge(4N-1)/9\) and historical birth
formula \(3^{d_N}\le8N-5\) will be used below.

The Pascal-derived common conductor \(K_n=\operatorname{odd}
(\operatorname{lcm}(1,\ldots,8n-3))\) contains all denominators
through n. The MG spectral group fixes every prime-to-3 component
and acts at 3 by \(a_t\equiv1+3t\bmod3^{E_{\rm full}}\).
Here let \(E=\max d_N\) over all source and first-successor
addresses in a finite cohort. It suffices to use the effective
quotient \(t\bmod Q=3^{E-1}\): extra digits in the full Pascal
group act trivially on this list. Thus
\[
a_t U_N\equiv U_N+t b_N/3^{d_N-1}\pmod1.
\]
This is the same single common-group action, not independent
rotations for different source addresses.

The native legal gap word \(\mathbf h=(h_0,\ldots,h_{\ell-1})\)
has \(H=\sum h_i,\ s_0=H-h_0,\ w=2^{s_0}-1\).
Its cohort over one AR window segment has B source members
\(N_i=n_0+A i,\ A=2^H\); their first successors are
\(M_i=m_0+C i,\ C=3\cdot2^{s_0}\). These are the exact RW
progressions, with \(v_3(A)=0,\ v_3(C)=1\).
For a fixed word and an expanding sequence of native segments,
\(B\asymp_{\mathbf h}L\), where L is the lower endpoint; every
source and image is comparable to L with constants depending
only on the word. This follows from the segment endpoints in
AR, fixed A and the affine first step. In particular
\[
3^{d_N},3^{d_M},3^E\asymp_{\mathbf h}B
\]
uniformly for all sufficiently large nonempty cohorts. The image
progression intersects only O_word(1) genuine active segments:
the historical exponent of an address of size comparable to
L differs from \(\log_3 L\) by a bounded amount, and there are
at most three segments per exponent. No random marking hypothesis.

## 2. Exact forward coarse support from an authenticated past mark

**Theorem I1 (disclosed).** Fix one active segment of depth d,
a starting address n in it and precision \(1\le k\le d\).
A later address m in the same segment satisfies
\[
b_m\equiv16^{m-n}b_n+
\sum_{j\in\mathcal E_{d,k}\cap(n,m]}
16^{m-j}3^d r_j\pmod{3^k},
\]
where the event calendar consists exactly of the union of the
four congruence classes
\[
8j-7,\quad8j-3,\quad2j-1,\quad4j-1
\equiv0\bmod3^{d-k+1}
\]
(take the union, not simultaneous membership).
Each class has a single residue because the slopes are units at 3.
The event set is a sufficient support calendar: some individual
events may cancel. It is fixed by the arithmetic support and
resolution, not by any observed future phase.

*Proof.* Scale the original recurrence by \(3^d\) on the active
segment. The scaled force is 3-integral whenever both adjacent
clocks have depth d. A pole outside the calendar has valuation
at most \(d-k\), so its scaled contribution vanishes mod \(3^k\).
Iterate the resulting exact finite congruence. The event count
over any entire segment is at most \(4(1+3^k)\), because its
length is at most \(3^{d+1}\) and the residue period is
\(3^{d-k+1}\). QED.

This is a literal causal forward reconstruction at finite precision
from an authenticated past mark and a calendar derived from the
already specified carrier. It is not inference of the unknown
exact rational clock from a finite noisy observation; the actual
pole coefficients and zero-origin authentication remain essential.
The event-free update is the native 16-rotation, with
\[
\operatorname{ord}_{3^k}(16)=3^{k-1}.
\]
Indeed \(v_3(16^t-1)=1+v_3(t)\) for positive integer t:
binomial expansion gives valuation one for exponents prime
to 3, and cubing a unit congruent to 1 mod3 raises the valuation
by one. Thus knowing b at one clock and the arithmetic event
support suffices to propagate the future coarse marks exactly.

## 3. Known/undetermined conductor support and signed Fourier bins

Let \(0\le r\le E-1\) be the number of fixed ternary digits
of the group parameter. Fix any \(t_0\bmod3^r\), particularly
\(t_0=0\) for the cell containing the selected embedding.
Set
\[
t=t_0+3^r z,\quad z\bmod R,\quad
R=3^{E-1-r},\quad 3^rR=Q.
\]
This is an exact conditional group observation. It preserves the
chosen digits but averages only the as-yet unresolved group support.
We do not posit random future BBP digits: the values on this cell
all come from the fixed original list under the stated character
action. Conditional observations and bare Collatz dynamics are
different typed objects.

Let \(v\ne0\) be an integer harmonic, \(\nu=v_3(|v|)\). Define
the signed edge current on this cell by
\[
J_v(t)=w\sum_{i=0}^{B-1}
(e^{2\pi iv a_t U_{M_i}}-e^{2\pi iv a_t U_{N_i}}).
\]
As a Fourier polynomial in z its exact coefficient at bin m
mod R is
\[
\widehat J_{v,t_0,r}(m)=w\sum_i[
 e^{2\pi iv a_{t_0}U_{M_i}}\mathbf1_{m=m(M_i)}
 -e^{2\pi iv a_{t_0}U_{N_i}}\mathbf1_{m=m(N_i)}],
\]
where
\[
m(N)=v b_N3^{E-d_N}\bmod R.
\]
This follows immediately from the native phase label in section 1.
This is additive Fourier analysis in the parameter z, not a claim
that the principal-unit multiplicative group is additive.

## 4. Native occupancy bound (disclosed)

**Theorem I2.** In one active segment with fixed depth d containing
B' consecutive sample points of an affine progression of step A'
(\(v_3(A')=0\) or 1 for our two legs), any one conditional bin
contains at most
\[
\min\{B',\ B'/3^{\max(0,k-1-v_3(A'))}+5+4\cdot3^k\}
\]
points, for each integer \(1\le k\le d-1-r-\nu\).
If no such k exists, use B'. More precisely replace the last
\(5+4\cdot3^k\) by one plus the number of native events in the
actual sampled address span.

*Proof.* Equality of bin labels at constant d implies equality
of the units mod \(3^{d-1-r-\nu}\), and hence mod \(3^k\).
Divide the address span at the sparse pole calendar I1.
Within any event-free block, the unit is exactly a 16-rotation.
On the progression it has period
\(3^{\max(0,k-1-v_3(A'))}\) since b is a unit. For a given
residue, occupancy is at most number of samples divided by
that period plus one, even if the residue is never visited.
Summing over at most \(1+4(1+3^k)\) blocks proves the bound.
This counts actual source information; neither the real phase
nor its complement was assumed independently distributed. QED.

**Corollary I3.** For a fixed legal word in expanding native
segments, the total bin occupancy of the source AND image lists
(including any overlap) is bounded by
\[
\boxed{\max_m n_m\ll_{\mathbf h}\sqrt B+3^{r+\nu}.}
\]
The bound is uniform in v, r and t0. To prove it, in each active
segment choose
\(k=\min(\lfloor\log_3\sqrt B\rfloor,d-1-r-\nu)\)
if positive. Then \(3^k\le\sqrt B\) and
\(B/3^k\ll\sqrt B+3^{r+\nu}\), since \(3^d\gg_{\mathbf h}B\).
The period contributes at most an extra factor 9. If k<=0,
then either B is bounded (absorb in the constant) or
\(3^{r+\nu}\gg_{\mathbf h}B\) and use the trivial count.
There are only O_word(1) native segments across both lists.
This proves the uniform corollary including large harmonic valuations.

## 5. Signed-bin contraction on conditional embedding cells (disclosed)

Parseval over the uniform, finite conditional z-support gives
\[
\frac1R\sum_z |J_v(t_0+3^r z)|^2
=\sum_m|\widehat J_{v,t_0,r}(m)|^2
\le w^2\sum_m n_m^2
\le 2 w^2 B\max_m n_m.
\]
We used the signs and complex unit phases in the exact coefficient
formula, but the inequality is conservative: no internal
signed cancellation of a bin is assumed. Thus the universal
conditional normalized harmonic bound for fixed word is
\[
\boxed{
\left\|J_v/B\right\|_{L^2(t_0,r)}
\ll_{\mathbf h}
w\left(B^{-1/4}+\frac{3^{(r+\nu)/2}}{\sqrt B}\right).
}
\]

**Theorem I4 (disclosed, reflected-support work).** The genuine
raw payload \(P=4-2\sum_{j\in D}d_{\mathbb T}(jz,0)\)
has the exact absolutely convergent RW harmonic expansion.
For the signed raw work on the common group
\[
f(t)=w\sum_i[P(a_t U_{M_i})-P(a_t U_{N_i})]
\]
we obtain uniformly in all t0 and r
\[
\boxed{
\big\|f/B\big\|_{L^2(t_0,r)}
\ll_{\mathbf h}w\left(B^{-1/4}+R^{-1/2}\right).
}
\]
Proof: insert all harmonics \(v=jn\) with n positive odd, and
use Minkowski in the finite conditional L2 space. The weighted
sum of \(3^{\nu(jn)/2}/n^2\) converges, since
\(3^{\nu(jn)/2}\le\sqrt{jn}\). The other term is also summable.
Finally \(3^r/B\asymp_{\mathbf h}1/R\) since \(Q\asymp B\).
This uses no harmonic cutoff fitted to data. QED.
For ell=1 the weight vanishes identically.

The conditional mean itself satisfies the stronger direct MG
selection estimate \(|\mathbb E_{t_0,r}f/B|\ll_{\mathbf h}w/R^2\).
Indeed the surviving harmonics at each address have
\(3^{\max(0,d_N-1-r)}\mid v\), independent of t0, and the
exact damped triangle-wave formula of MG with this new local
modulus applies. Because \(3^{d_N}\asymp B\), the bound follows
from the sum of the two marginal radii. I4 controls fluctuation,
not just that mean.

For fixed lookahead word, B tending to infinity and any sequence
of conditional cells whose unresolved support R tends to infinity,
normalized work converges to zero in conditional L2. In particular
for every fixed \(0\le\sigma<1\) choose
\(r=\lfloor\sigma(E-1)\rfloor\). Then
\[
\|f/B\|_{L^2(t_0,r)}
\ll_{\mathbf h}w(B^{-1/4}+B^{-(1-\sigma)/2}).
\]
The bound is genuinely native and works even when almost all
known digits are held at zero. Chebyshev's inequality gives
a vanishing fraction of large-work embeddings in each such cell.
This is about conditional group embeddings, not a density theorem
for the single literal pi history or a change of observation law.

## 6. The reflected support and evaluation dual

The finite representation of known versus undetermined support
has exact reflection at logarithmic depth. Let
\(s=r/(E-1)\) for E>1, and keep the notation s0 of the
gap suffix distinct. The support factors are
\[
Q^s=3^r,\quad Q^{1-s}=R,\quad Q^sQ^{1-s}=Q.
\]
The remaining factor is constructed from the already authenticated
total conductor and resolved prefix; future coarse arithmetic
marks in any current active segment are supplied by I1.
The inverse half is not an independently selected conductor.

There is a precise dual pairing behind this reflection.
With normalized counting measure over the full Q embeddings,
a fixed prefix cell C has mass \(3^{-r}\), so its normalized
conditional-mean representer is \(3^r\mathbf1_C\) and has
L2 norm \(3^{r/2}\). Within C, identity evaluation has
representer \(R\mathbf1_{\{0\}}\) (for the identity cell)
and L2 norm \(\sqrt R\). Their costs multiply:
\[
\|3^r\mathbf1_C\|_{L^2(Q)}\,
\|R\mathbf1_{\{0\}}\|_{L^2(C)}
=Q^{s/2}Q^{(1-s)/2}=\sqrt Q.
\]
This is the finite precision analogue of paired complementary
half-density weights: reflection swaps the amount already resolved
and remaining in the same carrier. It is not an assertion that
the analytic map \(s\mapsto1-s\) of the completed zeta function
acts on these group labels. The latter requires separate Mellin
completion and boundary data (see TA and AR); not imported as
a proof of the identity estimate.

Multiplying I4 by the identity evaluation norm \(\sqrt R\)
does not force literal convergence: the second term becomes
O_word(1). That is the exact missing arrow, rather than an illicit
exchange of full resolution with the infinite-window limit.

An exact hostile Fourier example at any Q is
\(g(t)=Q^{-1}\sum_{m\bmod Q}e^{2\pi i mt/Q}=\mathbf1_{\{0\}}(t)\).
Every bin has equal tiny coefficient; in every prefix identity
cell its RMS is \(R^{-1/2}\), yet \(g(0)=1\) identically.
Thus even complete frequency spreading and all growing-cell
contraction are compatible with a persistent single spike.
A second finite control perturbs the rational prime-to-six
complement on a disjoint actual source/image cohort, preserving
its full active ternary unit and a finite binary residue while
changing signed work. This perturbs the literal recurrence,
so it refutes inference from local labels alone, not the
BBP–Collatz conjecture.

## 7. Relative-angle rotor classification

On paired source and image event-free blocks, normalize their
units to D=max(d,e), where d=source depth and e=image depth.
For two sample positions separated by t, the relative unit
difference is, modulo the common precision,
\[
3^{D-e}c(16^{Ct}-1)-3^{D-d}b(16^{At}-1).
\]
The two term valuations are \(D-e+2+v_3(t)\) and
\(D-d+1+v_3(t)\). If distinct, the valuation of their difference
is the smaller one. They coincide only when e=d+1.
In that critical case their leading units differ precisely when
\(c\,2^{s_0}\not\equiv b\,2^H\bmod3\); if so the valuation
is \(2+v_3(t)\). This follows by the same binomial valuation
proof as I1, whose normalized leading unit is
\(5(t/3^{v_3(t)})\) times the unit part of the sample step.
At finite precision the statement applies when the predicted
valuation is below the available common precision; otherwise
it asserts divisibility only. This verifies a nonresonant
relative-angle bin separation rule, including all native long
gaps h0>=6 by MG's d>e theorem. The resonant depth step e=d+1
with matching leading units requires a higher difference. It
can in fact be covered by an exact curvature argument.

**Theorem I5 (disclosed, resonant quadratic rigidity).** On a
paired event-free block with e=d+1, restrict the sample index
to any of its three residue classes mod3. Moving the block
origin only changes the unit coefficients. The normalized
relative unit becomes the two-exponential polynomial modulo
the common precision
\[
F(j)=c' Z^j-3b' X^j,\quad
X=16^{3A},\quad Z=16^{3C}.
\]
Here b',c' are 3-units, \(v_3(X-1)=2,\ v_3(Z-1)=3\).
At three distinct nonnegative integer indices \(j_0,j_1,j_2\)
the second divided difference of \(F\) has valuation EXACTLY 5.
To see this, expand each \(X^j=(1+(X-1))^j\) by the finite
binomial theorem. The divided differences of constants and
linear terms vanish. The quadratic binomial has divided
difference 1/2. For m>=3 the divided difference of
\({j\choose m}\) is an integer divided by m!: the numerator
is an integer polynomial and the second divided differences
of monomials are complete homogeneous polynomials in the
three nodes with integer coefficients. As
\(v_3(m!)\le(m-1)/2\), all m>=3 contributions have valuation
strictly greater than \(2v_3(X-1)\) (and similarly for Z).
Hence the source term's divided difference has valuation
\(1+2\cdot2=5\), the target term valuation \(2\cdot3=6\).
No cancellation is possible. QED. This is a rational
divided-difference calculation, not a p-adic numerical fit.

If three F values coincide modulo \(3^k\) at indices in
three distinct residue classes mod \(3^u\), each pairwise
index difference has valuation at most u-1. Subtracting
the common residue before computing the divided difference
gives valuation at least \(k-2(u-1)\). Choose
\(u=\lfloor(k-4)/2\rfloor\) for k>=6; this lower bound
is at least 6, a contradiction. Thus each relative value
class contains at most two residue classes of these subindices.
At k<=5 the trivial bound suffices. This controls the worst
resonance, even with arbitrary leading units.

**Corollary I6 (disclosed, relative-angle overlap also contracts
conditionally).** For the normalized raw relative phasor overlap
\[
A_v(t)=B^{-1}\sum_i e^{2\pi iv a_t(U_{M_i}-U_{N_i})},
\]
the conditional frequency is
\(v(3^{E-e}c-3^{E-d}b)\bmod R\). Partition the paired
progressions into the O_word(1) combinations of actual active
segments. For each pair of depths let \(D=\max(d,e)\), and
choose \(k\le\min(d,e,D-1-r-\nu)\). Equality of conditional
bins implies equality of the relative normalized units mod
\(3^k\). I1 on both legs cuts the pair segment into O(3^k)
event-free blocks. Nonresonant rate separation implies
occupancy at most block-size divided by \(3^{\max(0,k-2)}\)
plus one. In the resonant case I5 gives at most two classes
per each of the three mod3 subindices, with subindex period
\(3^{\lfloor(k-4)/2\rfloor}\) for k>=6. Summing yields
\[
\max_m n_m^{\rm rel}\ll_{\mathbf h}
B/3^{k/2}+3^k
\]
for each segment pair (trivial when k is too small).
Choose k as the floor of \((2/3)\log_3 B\) capped by
the stated available precision. Since each segment depth
has \(3^d,3^e\asymp_{\mathbf h}B\), this yields
\[
\max_m n_m^{\rm rel}\ll_{\mathbf h}
B^{2/3}+\sqrt{B3^{r+\nu}} .
\]
When no positive k is available, the trivial B bound
fits the RHS. Finite conditional Parseval, exactly as
in I4 but with one list of B unit phasors, gives
\[
\boxed{\|A_v\|_{L^2(t_0,r)}\ll_{\mathbf h}
B^{-1/6}+3^{\nu/4}R^{-1/4}.}
\]
Thus for fixed harmonic v and any expanding unresolved
support R, both signed work AND the relative spectral
overlap contract in conditional RMS. The angle between
normalized phasor vectors approaches orthogonality in
this averaged sense, not alignment of literal individual
phases. At R=1 the bound again does not force decay.

## 8. Claim ledger and next discriminating lamp

- Disclosed: I1 exact sparse-pole future support/16-rotor
  order, I2/I3 native conditional occupancy bound, I4 uniform
  conditional signed-work RMS contraction, exact conditional
  mean and evaluation dual, nonresonant angle valuation rule,
  I5 exact resonant second divided-difference valuation and I6
  conditional relative-overlap contraction.
- Observed: finite native bin tables, conditional moments
  and relative rates in receipt. Exact integer/rational
  checks, no floating phase oracle.
- Refuted: vanishing conditional L2 on all growing future
  support cells, or balanced harmonic occupancy, by itself
  forces identity-embedding cancellation.
- Dark: bound on the signed sum at identity after full
  contraction of the unknown-support factor to R=1.
  The next lamp is phase-sensitive control of the elevated
  signed Fourier coefficients using the actual real BBP
  recurrence and phase complement. The relative-angle
  resonance is paid at the conditional L2 level by I5/I6,
  but evaluation at the identity remains. The finite complementary
  support pairing does not pay these remaining arrows.
- RW transports a *literal* raw signed bound to the folded
  source with bounded unweighted error. Its transfer does
  not identify projected work with selected work. No proof
  of pi normality, Collatz descent, RH or physical damping
  of an actual observer is claimed.
