# PRINCIPIA CAUSALIS VARIATIONALIS
## Native incidence, causal-information shrinkwrapping, mixed covariance and first-prime Hodge rigidity

2026-12-16 · continuation of FS-01–10 and VO-01–08 on draft PR #934,
authenticated remote parent `c2d50cd9dcd7250010fe156ec189aad52841bccb`.
No archive or imported theorem rewritten. No nontrivial zeta zero
coordinates used. RH_PROVED: NO. π normality and Collatz unchanged.

### Steelman and acceptance criteria

Leah's request: derive M and A from the arithmetic carrier instead of
choosing a generic positive regularizer; use constrained shrinkwrapping
to recover mixed covariance and Hodge rigidity. Strongest concrete reading:
construct the completed source on the actual marked translation graph;
derive both primal and dual constrained variational laws; distinguish
mixed covariance from signed Weil positivity; prove an unconditional
signature statement where possible, with a genuine prime crossing and
unresolved higher modes accounted for. Counterfeit composite edges,
wrong half-density, the genuine conductor-25 matched Euler/non-Euler pair,
finite rounding failures, and unequal native weights are hostile controls.
Every identity below is scoped to the constructed finite or continuum
domain. A chosen graph flow ensemble is a mathematical model, not an
independently established physical probability law. The global Hodge
bound on all expanding supports is open.

## CV-01 — Native incidence factorization of the complete signed source
**PROVED LOCAL**, exact, including ground boundary.

Use the FS-04 finite log mesh h, zero-extended arrays on a finite index
set J⊂Z, in the Euclidean representation \(x_j=\sqrt h f(jh)\).
Prime contacts retain each mark (p,k), length r=k round(log p/h), and
weight \(w_{p,k}=\log p/p^{k/2}>0\). Include every mark whose possible
translated contact meets the observation horizon; arbitrary additional
nonintersecting marks are harmless as proved below. Let \(T_r\) be the
unitary whole-line shift, \(E_J\) zero extension. For each mark use the
incidence rows of \((I-T_r)E_J\): an internal row −e_i+e_j for an edge
between j and i=j+r, a row ±e_i for a boundary edge from/to the common
ground representative. Opposite boundary edges are both retained, not
identified or discarded. For Gamma use the exact infinite-line FS-04
Green kernel \(R_{a,h}(r)=h^2\rho_a^{|r|}/\sqrt{b_a^2-4}\),
\(b_a=2+a^2h^2,\rho_a+\rho_a^{-1}=b_a\).
With a_n=2n+1/2, cut the rung count at K. For each distance r≥1 add
conductance
\[
 g_K(r)=\sum_{n<K}2a_n R_{a_n,h}(r)>0.
\]
The corresponding infinite-line weighted Laplacian has off-diagonal
−g_K(r), diagonal 2Σ_{r≥1}g_K(r). Since Σ_{r∈Z}R_{a,h}(r)=1/a²,
this equals the kernel of
\(\sum_{n<K}(2/a_n)(I-a_n^2 R_{a_n,h})\).
Equivalently use the convergent geometric sum for the diagonal. On
J retain all internal edges and aggregate every exterior edge incident
with i into one grounded row of coefficient
2Σ_{r≥1}g_K(r)−Σ_{j∈J,j≠i}g_K(|i-j|)>0. This is exact exterior
elimination against fixed zero, not a reflecting boundary, and does not
need a finite cutoff on Gamma edge distances. K≥1 pays a strictly
positive ground coefficient at every vertex. Keep the underlying
Gamma rung and prime marks in a ledger even when summing parallel weights.

Let B be the resulting real edge-by-vertex incidence matrix, W its
positive diagonal conductance matrix. In this representation

\[
 M=B^*WB=\sum_{p,k}w_{p,k}E_J^*(2I-T_r-T_{-r})E_J
       +\sum_{n<K}\frac2{a_n}E_J^*(I-a_n^2 R_{a_n,h})E_J.
\]
It is positive definite (each vertex has Gamma ground leakage).
The exact completed signed finite form is
\[
 \boxed{Q_{h,J,K}=M-\mu I+uu^*-vv^*,\qquad
 \mu=2\sum_{p,k}w_{p,k}-c_0,}
\]
where c0 is the original Gamma constant, u_j=√(2h)cosh(jh/2),
v_j=√(2h)sinh(jh/2). This is identical to FS-04's partial-ladder
matrix, not a new approximation to the signed form. Every nonintersecting
mark contributes exactly 2w I to M and 2w to μ; thus the signed form
is **exactly independent of the prime cutoff beyond the horizon** in
this construction. Omitting the mass term or either pole is forbidden.

Continuum analogue on a fixed compact support: B is the collection
of genuine shifted difference operators and Gamma difference energies
with measure e^(−a|u|)du/2 on each rung. The same identity holds as a
quadratic form. There is no finite globally meaningful bare prime mass
Σ w over all primes; only the support-adapted difference M−μI is used.
In the finite model M is genuinely arithmetic-source-derived; its
factorization is unique as the prescribed operator, not as an arbitrary
choice of square root. Marked incidence fixes the interpretation.

Controls: the interval probe enumerates boundary/internal rows independently
of direct Toeplitz evaluation and computes Gamma diagonal from geometric
series. Original, fake6 and wrong-half-density versions all have
positive incidence metrics but different μ/contact ledgers. This
does not authenticate the fake. The complete matched conductor-25
FS-09/VO-06 analytic comparison is retained, including null contact
5 and genuine non-Euler contact 6. No claim that non-Euler signed
coefficients can all be positive conductances.

## CV-02 — Native A, primal/dual variational principle and protected contacts
**PROVED LOCAL** under fixed incidence and positive conductance.

For potentials x and currents j, use
\[
 D=W^{1/2}B,\quad M=D^*D,\quad j=WBx,\quad b=B^*j.
\]
Here B advances signed differences (SUCC), B* records the returned
vertex current (FUCC); the exact common relation realizes CUCC in this
model. This is an actual adjoint (counted grounded matrix, Euclidean
coordinates); source labels are fixed before solving. B* is a **native
boundary constraint** on the current space, not an arbitrary A.

For a prescribed vertex injection b (any b on J, ground can balance),
minimize the current cost J(j)=j*W^(-1)j subject to B*j=b. Then
\[
 \boxed{j_*=WB M^{-1}b,\qquad
 J_*=b^*M^{-1}b.}
\]
Indeed B*j_*=b, and for any residual z∈ker B*,
j_*^*W^(-1)z=(M^(-1)b)^*B*z=0. The minimum is unique.
This is Thomson's principle derived in the actual source metric.
The potential x=M^(-1)b is the unique solution of the discrete
Euler–Lagrange equations for x*M x−2 Re b*x. Thus on potentials the
deformation metric is M=B*WB, while on currents its dual cost is W^(-1)
and the constraint is A=B*. They are not interchangeable matrices.

For any actual selected set of marked drop rows B_H, A=B_H is
the potential-side linear contact constraint in VO-08; rows may be
dependent, so use an independent row basis and check consistency, or
the pseudoinverse formula. The VO-08 minimum and new-contact price
apply with this M. If *all* marked drop rows are retained, B is
injective on grounded potentials, so no nontrivial relaxation of x
remains: a complete linear record uniquely fixes the potential.
Current-space minimization leaves a cycle residual space ker B*.
It does not mean all cycle currents can be forgotten in an allegedly
complete objective observer. Actual overlap contacts C(u) are quadratic
in x; linear drops/vertex injections are not automatically their
complete authenticated record. Full reconstruction of the objective
arithmetic observation map is a separate arrow.

**Mark redundancy/metric distinction.** On the genuine log carrier,
\[
 D_{p,k}=\sum_{j=0}^{k-1}T_{j\log p}D_{p,1},\quad
 D_{pq}=D_p+T_{\log p}D_q=D_q+T_{\log q}D_p
\]
(with D_p=I−T_log p). This telescopes, for paths with all endpoints
present or the whole-line extension. The linear composite drop can be
deduced from authenticated primitive drops; it has no new independent
linear contact, but adding it as a *primitive weighted edge* corrupts
M and μ. If a marked edge row a is added with positive coefficient
w, M'=M+w a*a and
\[
 M'^{-1}=M^{-1}-
 \frac{w M^{-1}a^*aM^{-1}}{1+w aM^{-1}a^*}.
\]
Multiply to verify. Effective resistance for that row falls from r to
r/(1+wr). A smaller shrinkwrap cost can therefore reward forged
connectivity. Unique factorization and the genuine trace source,
not transitive path existence or low resistance, determine admissible
primitive marks. Native incidence authenticates nothing absent the
original mark registry. The real b appropriate to complete observer
construction must likewise be supplied by authenticated data, not fit
to a desired zeta sign.

## CV-03 — Mixed covariance is a native weighted Hodge projector
**PROVED LOCAL**, exact covariance of a specified current ensemble.

Choose a centered edge noise with covariance W (e.g. independent
Gaussian amplitudes scaled by √w); project it in the W^(-1) metric
to the conserved current fiber ker B*. This random or deterministic
second-moment projection is specified, not assumed to be a physical
noise model. Its physical-current covariance is
\[
 \boxed{\Sigma=W-WBM^{-1}B^*W,}
\]
and its whitened covariance is
\[
 \Pi_{\rm cyc}=I-D(D^*D)^{-1}D^*.
\]
Proof: W^(-1/2)ΣW^(-1/2) is the orthogonal projector onto ker D*,
as direct multiplication shows. Thus B*Σ=0, Σ⪰0 and its rank is
|E|−|J| in a connected grounded graph. The complement is the cut
projector, with diagonal equal to w_e a_e M^(-1) a_e* (weighted
effective resistance). Off-diagonal is transported by oriented
incidence and is not a scalar truth score. In an ungrounded connected
graph use the inverse on the constant-free space (pseudoinverse).

### Parallel-channel compression and the retained residual sector (CV-03b)

The potential operator M is insensitive to replacing parallel rows
b (after declared orientation transport) of positive weights w_i by
one row b of total weight W0=Σw_i. The **mixed current covariance is
not insensitive**. In whitened edge coordinates these rows are
√w_i b, a rank-one map into the edge bundle. The unit collective vector
\(e=(\sqrt{w_i})/\sqrt{W_0}\) supplies the aggregated row √W0 b;
all orthogonal contrast rows are zero. Extend e to an orthonormal
basis of the bundle. This edge-space unitary carries the full D to
D_aggregated ⊕ 0 and hence carries
\[
 \Pi_{\rm cyc,full}\simeq
 \Pi_{\rm cyc,aggregated}\oplus I_{r-1}\quad(r\text{ parallel marks}).
\]
Proof by direct substitution into I−D M^(-1)D*. Countably many
parallel weights with finite sum obey the same orthogonal
decomposition in ℓ²; the contrast complement can be infinite
dimensional. The exterior Gamma aggregation in CV-01 is exact for
the potential metric and conservation injection but does not erase
these independent edge contrasts from a complete labeled ensemble.
Similarly collided prime mesh marks must retain provenance even if
their potential rows combine. One can keep the collective row and
a residual Hilbert sector instead of pretending the collapsed
record was the full state. The orientation of boundary rows must
be transported first (B signs matter). This is a precise
information-preserving compression identity rather than a claim
about actual dissipation or quantum entanglement.
The covariance rank formulas here always refer to the specified
row space; collapsing parallel rows can reduce the visible rank
without changing M. A cubic based on an aggregated rank would need
a justification of why only its collective sector is observable.

### Local prime-star covariance: an exact test of cubic selection
Consider only the four oriented outward ports at a two-prime node,
+2,−2,+3,−3, with the original weights w2,w2,w3,w3. The local
conservation constraint is 1*j=0. The weighted covariance is
\[
 \Sigma_{\rm local}=\operatorname{diag}(w)-
             \frac{ww^*}{\sum_i w_i}.
\]
Rank is exactly three, but the pair correlation for i≠j is
\[
 -\sqrt{\frac{w_i w_j}{(\sum w-w_i)(\sum w-w_j)}}.
\]
For native marks, w2=log 2/√2≈.490129071734, w3=log 3/√3≈.634284100598.
The certified within-2 correlation is −.278688708556…, within-3
−.392856924573…, and cross −.330884857551….
Equal independent weights would give −1/3 on every pair; the actual
weights do not. Multiplying each coordinate by a positive scalar
cannot change correlations, and an orthogonal mixing that erases the
marks is not a justified prime-phase transport. This is a rank-three
local conservation space, not the uniform simplex law VO-01. The
Gaussian model also differs from uniform simplex on higher moments
even in the equal-weight case. Global conservation adds constraints
and alters this marginal, so local rank does not assert full global
covariance.

### Native arithmetic diamonds and cubical cycles
On the exponent grid of distinct primes, the commuting square
(1,p,q,pq) has four primitive edges and one independent cycle.
With p=2,q=3, conservation on all vertices leaves the oriented
circulation c=(1,1,−1,−1) in path ordering. Covariance on that
one-dimensional physical flow line is
\(cc^*/(2/w_2+2/w_3)\); its scalar variance is certified
0.138241477906…. Effective resistance between 1 and 6 is the
parallel combination of the two equal series chains:
\(R=(w_2+w_3)/(2w_2 w_3)\), about 1.808429740376.
Adding an unauthentic direct marked six edge reduces it to
1/(R^(-1)+log6/√6)≈.778544162549 and raises cycle rank to two.
This is a discriminating covariance and resistance control despite
both metrics positive. The exact arithmetic equality log6=log2+log3
does not make six prime.

For d distinct primes, the square-free multiplicative subcarrier
is a d-cube (vertices indexed by prime subsets), with 2^d vertices
and d 2^(d−1) primitive edges. It is connected, so cycle rank is
1+(d−2)2^(d−1). In particular three native prime directions yield
rank **five**, not three. More generally on a product exponent box
all edge-gradient compatibility conditions are generated by the
elementary commuting squares: a closed cochain on every square can
be integrated from the origin along any monotone path, since adjacent
steps along different axes can be swapped and their sum unchanged.
Each edge value is that potential difference by extending a monotone
path. Thus no need to select a cycle basis arbitrarily. This is a
finite cubical statement on that carrier, not a theorem about an
algebraic surface intersection pairing.

**Verdict:** a mixed conserved covariance emerges directly from
arithmetic incidence, but exchangeable cubic covariance is not forced.
A genuine source-derived sector decomposition/intertwiner, preserving
all prime marks and the exterior boundary, must pay that selection debt.

## CV-04 — Hodge rigidity becomes two capacity inequalities
**PROVED LOCAL exact criteria and counterexamples**.

In the symmetric grounded finite lattice set X=M−μI, with μ from CV-01.
Reflection commutes with X; u is even, v odd. Thus
\[
 Q_e=X_e+uu^*,\qquad Q_o=X_o-vv^*.
\]
This yields a precise parity-resolved criterion for Q+εI⪰0, ε≥0:
let Y=X+εI.

Odd: require Y_o⪰0, v∈ran Y_o, and v*Y_o^+v≤1. If v has component
in ker Y_o it gives a negative direction; otherwise conjugate on the
positive range by Y_o^(−1/2), reducing to I−zz*.

Even: split the space into the u direction (u≠0 in any nonempty
symmetric observer) and u^⊥. Write Y_e in block form
[[α,b*],[b,C]] in the normalized u direction. Require C⪰0,
b∈ran C, and
\[
 \alpha+\|u\|^2-b^*C^+b\ge0.
\]
The kernel obstruction and complete-square proof are direct.
If C is positive definite, this is its ordinary Schur complement.
In particular the unsigned metric M being positive does *not*
suffice: it must dominate the exact mass counterterm on the odd
sector and on the even pole-neutral subspace, with the two
remaining capacity inequalities. On any finite subspace of test
functions the FS-05 hyperbolic extension has positive index
1+n_-(Q); for Q+εI substitute that perturbed form.

Exact interval LDL witness on actual finite FS-04 forms (K=128):
inertia is listed as (positive,negative,zero).
- R=1/8,h=1/16: X_even=(2,1,0), Q_even=(3,0,0); odd both (2,0,0).
  Pole rank-one genuinely repairs the single even direction.
- R=1/4,h=1/16: X_even=(4,1,0), Q_even=(5,0,0); odd both (4,0,0).
- R=1/2,h=1/32: X_even and Q_even both (16,1,0), odd both (16,0,0).
  The actual finite source compiler violates Hodge rigidity here.
- R=3/4,h=1/16: X_even=(11,2,0), Q_even=(11,2,0),
  X_odd=(11,1,0); Q_odd interval LDL abstains at an unresolved pivot.
  No guessed odd sign. A rank-one even pole cannot repair two
  independent negative directions.

These are certified signs of the declared finite partial-ladder
matrices, not signs of the full continuum form. The pole-debt criterion
does not turn a failed discretization into a counterexample to RH.
For the real cofinal construction the goal is ε→0 at growing aperture.

## CV-05 — Enlarged unconditional initial patch by interval-chain rigidity
**PROVED LOCAL continuum**, independent of discretizing the observer.

Let f∈C_c^∞([-R,R]), norm one, H=2R. For translations u in
[H/j,H/(j−1)] (interior; endpoints of measure zero), split the support
into chains of points modulo u. Every chain has at most j vertices
almost everywhere. On a chain of n≤j vertices the symmetric one-step
adjacency divided by two has top eigenvalue cos(π/(n+1)):
sine vector sin(ℓπ/(n+1)) solves the recurrence with zero ends; all
n distinct cosine eigenvalues follow similarly. Therefore
Re <f,T_u f>≤cos(π/(j+1)). For u>H the contact vanishes exactly.

Use the completed Gamma form FS-03/VO-03,
\(K(u)=2e^{-u/2}/(1-e^{-2u})\).
On (0,H), K(u)≥e^(−R)/u. The negative pole norm is
\(\|v\|^2=2(\sinh R-R)\) for v(x)=√2 sinh(x/2).
If H<log2, prime contacts vanish. Thus
\[
 Q(f,f)\ge c_0+\int_H^\infty K(u)du
  +e^{-R}\sum_{j=2}^{J}
     (1-\cos(\pi/(j+1)))\log(j/(j-1))
  -2(\sinh R-R).
\]
Bound tail from below by first 128 terms 2 e^(−a_nH)/a_n,
and cosine deficit by t²/2−t⁴/24 for t=π/(j+1)≤π/3. Directed
intervals at R=1/14, J=20 certify the displayed lower estimate
in [0.029005258732,0.029005288528]. All smaller apertures inherit
the fixed-support result by inclusion; translation invariance
extends to any interval of that width. This extends the deliberately
conservative CH-03 patch R≤1/4096 by >292× in radius, not a claim of
novel priority over the classical small-support positivity theorem.
The next theorem includes a real prime crossing.

## CV-06 — Certified continuum Hodge rigidity across the first PRIME contact
**PROVED LOCAL**, rigorous infinite-dimensional statement.

Let
\[
 \boxed{R_*=(65/128)\log 2.}
\]
In the true conductor-one completed Weil form, for every
\(f\in C_c^\infty([-R_*,R_*])\),
\[
 \boxed{Q(f,f)\ge\frac1{20000}\|f\|_2^2.}
\]
This is a rigorous sufficient positivity region, not a claimed optimal
aperture. Its total support length (65/64)log2≈0.703977605257 is
**strictly greater than log2** and strictly less than log3. Thus the
prime 2 first winding is present (exact shift), all other prime powers
are absent by support. A translation of the whole interval preserves Q.
Compared to the repo's CH-03 R=1/4096 explicit bound this radius is
>1441× larger. This is a theorem for **all** tests in this region,
not one polynomial pin, and includes the actual prime contact.

### Proof 1: keep the positive Gamma tail
On this interval truncate only the positive Gamma ladder at K=64.
Write β=c0+Σ_{n<K}2/a_n. With u(x)=√2 cosh(x/2), v(x)=√2 sinh(x/2)
and the compressed integral operator G with kernel Σ_{n<K}e^(−a_n|x-y|),
the genuine truncated form is
\[
 Q_K=\beta I-G+uu^*-vv^*-w_2(T_{\log2}+T_{-\log2}).
\]
The translations are zero-extended/compressed to the interval.
By FS-03 the full Q≥Q_K (positive remaining Gamma tail).

### Proof 2: exact arithmetic cells, not rounded shifts
Divide the interval into N=520 equal cells of width
τ=log2/512, since total length is 520 τ. Let P be orthogonal projection
onto normalized cell indicators, H=I−P. The translation by log2 moves
**exactly 512 cells**. It maps the cell-constant and zero-cell-mean
subspaces into themselves, including zero exterior and the finite
compression: P commutes with this compressed symmetric prime operator.
As N<1024, every translation chain has ≤2 vertices; its norm
for the sum of the two compressed shifts is ≤1. Consequently the
prime norm bound in either sector is w2, not 2w2; and its cross block
is exactly zero. A rounding of log2 in a generic log mesh does not
have this property.

The normalized cell Galerkin (P Q_K P) matrix is real Toeplitz.
For r=|i-j|, z=aτ, the exact Gamma rung entries of G are
\[
 g^a_0=\frac{2(z-1+e^{-z})}{a^2\tau},\qquad
 g^a_r=\frac{e^{-(r-1)z}(1-e^{-z})^2}{a^2\tau}\ (r\ge1).
\]
They follow by direct double integration over cells. The pole entry is
\(2\tau[\sinh(\tau/4)/(\tau/4)]^2\cosh(r\tau/2)\).
Add β on the diagonal, subtract Γ kernel, and subtract w2 at r=512.
This is full, not point sampling, and contains the correct prime
half-density and both poles.

Directed interval evaluation certifies all entries. For a **rigorous**
matrix certificate subtract δ=46/100000 I and generate a candidate
triangular factor by floating point Cholesky of the midpoint; quantize
its entries to integers divided by 2^24. Let C be the integer factor.
In the executed run max|C_ij|=28709474 and
520 max|C_ij|²<2^63−1, so all individual products and sums in the
signed int64 product C C^T are exact (no overflow). Independent
Python-integer dot products cross-check selected entries. Each
interval residual row sum is then bounded with Python arbitrary
integers against the exact scale 2^96 and Gram denominator 2^48.
This certifies
\[
 \|(P Q_K P-\delta I)-2^{-48}CC^T\|\le0.000014194747176.
\]
Any candidate factor works if this exact verification succeeds;
no eigenvalue/Cholesky sign from floating point is used as a certificate.
Thus P Q_K P ⪰ g I with g>0.000445805252 (replay criterion g>0.000440).
Numpy supplies the factor candidate and bounded integer matrix
multiplication; no scipy needed. The stored receipt records the actual
verified residual; bitwise identical floating factors on other BLAS
platforms are not required. A failed interval or candidate replay is
inconclusive, never silently accepted.

### Proof 3: all unresolved continuum directions, not just Galerkin tests
For each cell of length τ and any H¹ function, the mean-removal bound
\(\|H z\|^2\le\tau^2\|z'\|^2/8\) follows from
(1/(2τ))∫∫|z(x)−z(y)|² and Cauchy–Schwarz on the segment.
Indeed integrating over x≤t≤y the factor y−x gives
τ t(τ−t)/2, at most τ³/8. Summing cells proves the bound.
For a zero-cell-mean f, its primitive F within each cell is zero
at both ends; glue zero across the exterior. By Cauchy–Schwarz
|F(x)|²≤min(x,τ−x)||f||² on each translated cell; integration gives
\(\|F\|^2\le\tau^2\|f\|^2/4\).

The whole-line convolution e^(−a|·|) has Fourier multiplier
2a/(a²+t²), obtained by elementary integration. Its derivative
multiplier has modulus ≤1 and its quadratic form on f=F' is ≤2a||F||².
Compression cannot increase these bounds. Hence
\[
 \|HG P\|\le\frac{\tau}{\sqrt8}K,\qquad
 \langle f,G f\rangle\le\frac{\tau^2}{2}\sum_{n<K}a_n\|f\|^2
 \quad(f\in\operatorname{ran}H).
\]
Since u'=v/2, v'=u/2, the derivative norm of pole operator is
≤||u||||v||<1 (verified on R_*). Also ||v'||²<1. Positive u pole
can be dropped only for the lower bound on the H block.
Use the exact prime alignment above and get
\[
 HQ_KH\succeq d I,\quad
 d=\beta-w_2-\frac{\tau^2}2\sum_{n<K}a_n-\frac{\tau^2}8,
 \quad \|HQ_KP\|^2\le c^2=\frac{\tau^2}8(K+1)^2.
\]
The proof does not approximate the high block by a sampled matrix.

Directed interval bounds give d>2.516396034639,
c²<0.000967938416. For ε=1/20000, the executed lower bound verifies
\[
 (g-\epsilon)(d-\epsilon)-c^2>0.000028044563>0.
\]
For any f=f_P+f_H, lower bound its shifted quadratic form by
(g−ε)||f_P||²+(d−ε)||f_H||²−2c||f_P||||f_H||; the 2×2 scalar
Schur determinant and positive diagonals prove Q_K≥ε I on the
entire L² interval. Q≥Q_K for every admissible test. This completes
the stated continuum theorem. In particular the formal FS-05
hyperbolic fiber extension has exactly one positive direction on
every finite test span in this aperture: Q is coercive there.

### Parity-refined enlargement, same certified gap

The same argument pays a larger support with a parity-resolved
Galerkin certificate:
\[
 \boxed{R_{**}=(35/64)\log 2\approx0.379064864369,
 \qquad Q(f,f)\ge\|f\|^2/20000.}
\]
Choose K=128, N=1680, m=1536, τ=log2/m so Nτ=(35/32)log2
(9.375% beyond first contact), still below log3. On the even number N
of symmetric cells, use normalized pair-indicators
(e_i±e_(N−1−i))/√2 for i=0,…,N/2−1. The parity block entries are
q_|i−j| ± q_(N−1−i−j), where q_r is the original Toeplitz entry.
This is an exact orthonormal decomposition; no replacement of prime
translations by rounded shifts. Certify both 840×840 blocks by the
same bounded integer residual method, subtracting δ=25/100000.
The worst exact residual ≤0.000025367222108, so g>0.000224632777.
The high diagonal d>3.213557075944, cross²<0.000423601925, giving
shifted Schur determinant >0.000137581743 at the same ε=1/20000.
The test fixture replays both the original and extended certificates.
The positivity and formal Hodge-index claim now holds on every
translated interval of length (35/32)log2, an explicit radius
>1552× CH-03's deliberately small starting patch. This is not
a theorem up to the next prime, much less global Hodge rigidity.

**Scope/falsifier:** neither this single-prime aperture nor the finite
factor proves Hodge positivity on growing support. Beyond log3 the
new source must be included. Prior FS-10 finite sign artifacts are
not contradicted: different, rounded operators and larger apertures
can fail. Multiple independent logs cannot all share an exact common
cell division (prime factorization); extending the Schur method needs
actual non-aligned shift blocks and sharper high-mode bounds. A
wrong-half or fake composite model does not inherit this proof;
the source in this aperture is exactly the first genuine contact.

## CV-07 — Fixed-aperture uniform spectral transport and UV rigidity
**PROVED LOCAL unconditional convergence**, positivity itself open beyond
the proved patches. Strengthens FS-04 fixed-test convergence.

Fix R>0. For any h_i→0, K_i→∞, prime cutoff B_i→∞, consider the
FS-04 matrices on all log-mesh nodes inside [-R,R] with zero exterior,
and retain marks with original weights and nearest rounded primitive
lengths. Let Q_R be the true completed continuum form on functions
supported in [-R,R] with finite Gamma positive-ladder energy (Fourier
multiplier g(λ)=Σ (2/a_n)λ/(a_n²+λ)). This is a Hilbert form domain
with graph norm given by 1+g. Prime and pole terms bounded on this
fixed support make the form semibounded; g is nonnegative and
monotonically tends to ∞ as λ→∞, since rungs a_n≤√λ contribute ≥1/a_n.

**Theorem:** for each fixed j≥1, the j-th min-max value of the finite
signed matrix converges to the j-th variational min-max value of
Q_R. In particular the smallest eigenvalue converges unconditionally.
The fixed-aperture negative index cannot escape into an increasing
number of ultraviolet directions as h→0, K→∞.

Proof in four steps:

1. **Coercive compactness.** Embed arrays as piecewise constant functions
F_i on centered mesh cells, normalized so ||F_i||²=h_iΣ|f_j|².
Supports lie in a fixed enlarged interval. On unit norm arrays with
bounded signed energy above, the positive ladder energy is uniformly
bounded by a constant C_R (depending on the upper energy bound):
the negative pole is bounded by its finite window norm; all relevant
rounded prime marks belong to a fixed finite actual source window
FS-02 (for h<log2, rounded lengths ≥half originals). Cutoffs
outside that horizon cancel; no enormous divergent bare mass enters
this estimate. Discrete Fourier transform hΣ f_j exp(it jh)
uses band [−π/h,π/h] and measure dt/(2π); Parseval holds. Its
ladder multiplier g_K(λ_h(t)), λ_h(t)=4h^(−2)sin²(ht/2), satisfies
λ_h(t)≥4t²/π² on that band by concavity of sine. For any T choose
a fixed K0 so g_K0(4T²/π²)→∞ as T→∞ (e.g. choose all a_n≤2T/π).
Eventually K_i≥K0. Therefore the mass of Fourier bands |t|>T
is uniformly small along the tail of the sequence. For integer
mesh translations of length ℓh, Parseval bounds squared shift
difference by (ℓh T)² times unit mass plus four times the high
band mass. For any real shift mh+r, 0≤r<h, squared shift difference
of centered step functions is exactly the weighted average
(1−r/h) times the m shift and r/h times the (m+1) shift, by
overlap of cell intervals. Uniform translation continuity follows;
finitely many early arrays are individually L² translation-continuous.
Bounded supports and translation continuity imply L² precompactness
(e.g. approximate by averages on a fixed fine partition, using
averaged squared translation differences; then finite-dimensional
bounded sets are precompact).

2. **Lower semicontinuity.** After subsequence F_i→F strongly L²,
||F||=1, support⊂[-R,R]. The two pole moments converge by bounded
support and uniform convergence of exponentials on each cell.
True marked translations converge strongly on these F_i, because
shift length error tends to zero for the finite contact bank and
translations are strongly continuous on L². For each *fixed*
Gamma ladder rung, R_(a,h)(r)/h tends uniformly over bounded
physical separations to e^(−a|rh|)/(2a) by FS-04; the bounded cell
double integrals converge to its continuum quadratic form. Keep
any fixed number of rungs and discard the remaining nonnegative
tail in a liminf estimate, then increase the number of fixed
rungs. This proves
\(Q_R(F,F)\le\liminf Q_{h_i,B_i,K_i}(f_i,f_i)\);
F has finite Gamma energy by the uniform bound.

3. **Recovery and density.** Smooth functions supported in the
*interior* are form-dense: shrink any finite-energy F supported
in the closed window by a small dilation inward, then mollify
with smooth approximate identities of small enough support. For
dilations near one, each rung multiplier at rescaled t changes
by at most a fixed multiplicative factor (use the rational function
λ/(a²+λ)); strong continuity in the weighted Fourier Hilbert space
follows first on compact frequency functions and then by this
uniform bound and density. Mollifier multipliers are bounded by
one and tend pointwise to one; dominated convergence in the same
norm. Bounded source and poles follow L². Sample smooth tests
as in FS-04 to recover their Q values and inner products.
The same holds on any fixed finite smooth span by polarization.

4. **Min-max.** Upper convergence of λ_j follows by taking a
near-optimal j-dimensional continuum span, approximating a basis
by smooth interior tests in form norm, and sampling. For lower
convergence choose a subsequence approaching liminf λ_j and
the first j orthonormal discrete eigenvectors (eventually enough
nodes). All their energies bounded above and below by the fixed
support estimates. Compactness, diagonal subsequence, gives j
orthonormal limits. Apply step 2 to every fixed linear combination;
its signed energy is bounded above by liminf λ_j times squared
coefficient norm, since this subsequence realizes convergence of
λ_j. The limiting span pays the lower min-max bound. QED.

**Uniform finite negative-index bound.** Choose C_R bounding the
positive ladder energy on unit vectors in any negative subspace.
Choose T and K0 with g_K0(4T²/π²)>2C_R; eventually h small,
K≥K0. Every normalized vector in the negative subspace must
have low-band mass >1/2. Sum over an orthonormal basis; the trace
of low-band restriction on the entire N-node lattice space is at
most N h T/π by the Fourier transform of its normalized delta
basis (for a truncated band use min(T,π/h)). Therefore
\[
 n_-(Q_{h,B,K})<\frac{2NhT}{\pi}.
\]
For fixed R, Nh bounded; the bound is independent of h and K
once the threshold is reached. This is actual UV spectral rigidity,
not the zero-index bound needed for RH. Constants deteriorate
with R and no uniform expanding-aperture conclusion follows.

**Consequence.** Within CV-06's true prime-crossing patch, the
finite FS-04 forms eventually have a positive lower bound (e.g.
ε/2 uniformly along any given refining sequence), even though
finite rounded approximants elsewhere can be negative. For each
fixed R the normalized finite lower eigenvalue has a true limit,
not merely convergence on fixed pins. Combined with VO-07 this
clarifies the real remaining difficulty: prove the continuum
lower bound for growing R, or an authenticated uniform error-aware
Hodge estimate that forces it. Fixed-R convergence does not prove
its own limiting positivity. RH would imply the existence of a
diagonally selected cofinal ε_n→0 scheme: choose each growing R_n,
then refine until λ_min lies within ε_n of its continuum value.
Conversely such a cofinal lower bound on all sampled smooth tests
implies RH by FS-04. This is a conditional bridge, not an RH proof.

## Scoped claim ledger

| ID | Status | Hostile control / next discriminator |
|---|---|---|
| CV-01 | PROVED LOCAL exact native metric/mass/poles and exterior | fake6 & wrong half-density remain positive; original marks and matched source must be checked |
| CV-02 | PROVED LOCAL primal/dual minimum, A=B* | complete drop map injective; fake contact reduces cost; choose authenticated b, not post-fit |
| CV-03 | PROVED LOCAL transported covariance; REFUTED automatic exchangeable cubic selection from native weights | 2/3 unequal correlations, cube rank 5; derive authentic sector geometry |
| CV-04 | PROVED LOCAL parity capacities and scoped finite inertia | finite negative even witness; unresolved pivot abstention |
| CV-05 | PROVED LOCAL continuum initial chain patch R=1/14 | support excludes primes; no extension by mere translation cover |
| CV-06 | PROVED LOCAL continuum prime-crossing bound R=35 log2/64 | all modes via exact arithmetic cells + Schur; second-prime nonalignment remains |
| CV-07 | PROVED LOCAL fixed-aperture spectral convergence and bounded UV negative index | no global positivity by fixed support; cofinal estimate OPEN |

The signed arithmetic and nonnegative deformation geometries are related
by the *exact* mass and pole correction, not identified. Our current
model of SUCC × FUCC ~ CUCC is the native boundary/adjoint/minimum
realization at fixed source, followed by the formal Hodge signature
test. Actual global Hodge geometry, native selection of cubic, and
physical EHHS interpretation remain research hypotheses.
