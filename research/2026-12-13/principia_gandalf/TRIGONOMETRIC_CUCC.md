# PRINCIPIA GANDALF V — trigonometric CUCC, oriented area and logarithmic action

2026-12-13. Additive continuation of [GA-19–24](CUCC_RESONANCE.md), [GA-14–18](CUCC_PRIMITIVE_COUPLING.md), [GA-08–13](OILY_MACARONI_ACTION.md) and [GA-01–07](README.md). Parent 5290f9dd5c926741067d1133c9ec32e482a7051d; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408; PR #921 open draft at discovery. Author requests using trigonometry as the natural language shared by line and circle. Steelman: exploit exact half-angle, addition and product-to-sum identities to derive an actual signed source-conditioned coupling criterion, and use source-specific arithmetic to constrain the surviving resonant sector. Do not mistake a change of coordinates, formal energy conservation, or whitened reference law for cancellation of that sector.

Read-only donors: [source passport](../../../docs/principia/SOURCE_PASSPORT.md), [proof spine](../../../docs/principia/PROOF_SPINE.md), [normality frontier](../../../docs/PI_NORMALITY_FRONTIER.md), [PIN1–5](../../2026-12-11/principia_strepitus/PIN.md), [PE-04–07](../../2026-12-11/principia_periodorum/README.md). The GA-19–21 selected multi-prime theorem is inherited under its stated Bourgain–Chang short-sum hypotheses, not independently reproved in this packet. Attempted re-open of the prior primary PDF URL in this session returned inaccessible; the pinned parent states its theorem and conditions. For the independent Diophantine input in GA-29, use D. Zeilberger and W. Zudilin, [The irrationality measure of pi is at most 7.103205334137...](https://doi.org/10.2140/moscow.2020.9.407), Moscow J. Comb. Number Theory 9 (2020), 407–419, [author version](https://arxiv.org/abs/1912.06345), revised Jan 2020. The author's abstract and manuscript state this bound. We use the older, conservative exponent 7.2, not a claim of the current best bound and not any 2026 exponent-two claim. These imported results carry their own provenance. AGENTS.md and METHOD.md govern; no main, core, frozen imports, canonical ledger or open-problem statuses changed. Trigonometric identities, Chebyshev maps, the elementary shift-averaging inequality, irrationality measures and Bernoulli kernel are classical. The signed CUCC application and combination of instruments is the research contribution, not a priority claim.

Notation: b=16 unless stated; e(t)=exp(2pi i t), t in T=R/Z. For the literal BBP source use U_0=0, U_n=b U_(n-1)+r(n) with its four signed fractions, x_n={U_n}, z_n={U_n+T_n}={b^n pi/16}, 0<T_n<=(8n+1)^(-2). For the alternative Gaussian source use PE-04's V_0=0, V_j=(1-i)V_(j-1)+1/j, y_N=Im V_(8N), Y_N={4y_N}; |4y_N-16^N pi|<=12/(8N+1). Pay the one-clock shift from Y_N to z_(N+1). All shell averages use the marked chronological I_B=[B,2B) with 1/B weights. On that Gaussian source use actual p-primary A_(p,N) and C_(p,N)=Y_N-A_(p,N) mod1 as in GA-17/19, and good primes P_B in (4B,8B] with ord_p(16)>=p^(1/3). Never drop the common clock.

## GA-25 — real trigonometric CUCC splits into conformal and anticonformal blocks [PROVED LOCAL]

For fixed integer h!=0, let a_N=(cos(2pi h A_N),sin(2pi h A_N))^T and c_N=(cos(2pi h C_N),sin(2pi h C_N))^T. Define the uncentered marked quadrature matrix

$$
Q_{B,p}(h)=\mathbb E_N[|a_N\rangle\langle c_N|],\quad
W=\mathbb E_N e(hY_N),\quad V_p=\mathbb E_N e(h(A_N-C_N)).
$$

These real vectors have unit norm. The product-to-sum identities give the exact formula

$$
Q=\frac12\begin{pmatrix}\Re W&\Im W\\\Im W&-\Re W\end{pmatrix}
+\frac12\begin{pmatrix}\Re V_p&-\Im V_p\\\Im V_p&\Re V_p\end{pmatrix}.
$$

For example cos A cos C=(cos(A+C)+cos(A-C))/2, cos A sin C=(sin(A+C)-sin(A-C))/2, with analogous other entries. The two blocks are orthogonal in Frobenius inner product. The second acts as multiplication by V_p/2 on the complex coordinate of the input vector; the first as multiplication by W/2 after complex conjugation. Thus

$$
4\det Q=|V_p|^2-|W|^2,\qquad
2\|Q\|_F^2=|V_p|^2+|W|^2.
$$

Its singular values are (|W|+|V_p|)/2 and ||W|-|V_p||/2, as follows from these determinant and Frobenius identities (or direct rotation of the input). The actual source may have either sign of the determinant on finite shells. This is not a positivity theorem. The orientation convention is fixed by the same increasing phase in both rails. Reversing one rail exchanges sum and difference and reverses the determinant sign; it changes the stated target and is a mutation, not a free choice.

There is a direct oriented-pair expression, by expanding the two-by-two determinant:

$$
\det Q=\frac1{2B^2}\sum_{N,M\in I_B}
\sin(2\pi h(A_M-A_N))\sin(2\pi h(C_M-C_N)).
$$

It measures the signed average of the product of two oriented unit-circle areas, not a metric or physical curvature. This is a marked CUCC joint observable with no shuffled clock or randomized complement.

A centered covariance Q_c subtracts the outer product of the two means. By GA-19 and GA-21 the marginal means vanish in the appropriate good-prime average (prime rail uniformly, complement on average); their bounded norm and the determinant's polynomial continuity give the same asymptotic criterion. Use the uncentered Q for exact identities and retain both marginals if comparing to Q_c.

## GA-26 — primitive Green orientation criterion [PROVED LOCAL conditional on inherited GA-19/20]

Since A-C=2A-Y, the inherited Gram bound GA-20 with common tape e(-hY) and prime character 2h gives

$$
\operatorname{Avg}_{p\in P_B}|V_p(h)|^2\le \eta_B,\qquad
\eta_B=O(|P_B|^{-1}+B^{-c_2}),
$$

uniformly for 1<=|h|<=B. Indeed 0<|2h|<=2B<min p. For fixed h this implies

$$
4\operatorname{Avg}_p\det Q_{B,p}(h)=-|W_B(h)|^2+o(1).
$$

Here W_B(h) refers to the Gaussian Y clock; its difference from the completed BBP shell amplitude is O_h(B^-1), by the above shift/tail. Consequently pi base-16 normality is equivalent to liminf_B Avg_p det Q(h)>=0 for every fixed b-primitive h (b does not divide h); necessity and sufficiency follow from GA-13/PS and the inherited orbit shift for divisible h. It is not necessary to demand pointwise positivity for every prime or finite B. The stronger assertion is false on measured literal finite shells below.

For a single signed weighted criterion use w_h=1/(2pi^2 h^2) on b-nondivisible harmonics, and write E_b(rho)=sum w_h |rhohat(h)|^2 as in GA-14. Define

$$
D_{B,p}=\sum_{b\nmid h}w_h\det Q_{B,p}(h),\qquad
\mu_{Y,B}=B^{-1}\sum_N\delta_{Y_N},\quad
\nu_{p,B}=B^{-1}\sum_N\delta_{2A_{p,N}-Y_N}.
$$

Absolute convergence follows from |det Q|<=1/4. The identity

$$
4D_{B,p}=\mathcal E_b(\nu_{p,B})-\mathcal E_b(\mu_{Y,B})
$$

is exact, without centering, for every prime and shell. Summing GA-20 up to |h|<=B and bounding the rest by sum_(|h|>B)w_h<=1/(pi^2 B) gives

$$
0\le\operatorname{Avg}_p\mathcal E_b(\nu_{p,B})
\le ((1-b^{-2})/6)\eta_B+1/(\pi^2 B).
$$

Hence E_b(mu_Y)=-4 Avg_p D_(B,p)+O(eta_B+B^-1). The completed-source primitive energy differs by O(B^-1) using the Lipschitz kernel and the one endpoint exchange (GA-15/17). Thus the single one-sided target

$$
\liminf_{B\to\infty}\operatorname{Avg}_p D_{B,p}\ge0
$$

is equivalent to the canonical selected normality question. The already-paid transverse term is quantified. This is another equivalent proof target, not its resolution.

Why chirality is important: in the ideal GA-21 Haar-on-fibers law at fixed Y, V=0 for h!=0, and Q is purely anticonformal. A locked Y=0 with A Haar and C=-A has Q=diag(1/2,-1/2), determinant -1/4. Conversely A=C Haar has W=0, V=1, Q=I/2, determinant +1/4. The latter is NOT a model of the actual paid transverse theorem. Both controls obey identical individual Haar marginals. For GA-24's rational shell-dependent locked mutation with preserved primes, the transverse estimate still holds (common Y tape), so 4 Avg D -> -255/1536 at b=16. No assertion that physically lawful transport requires det>=0: that would assume away the negative orientation which is precisely the load-bearing unknown.

## GA-27 — exact linearithmic real-line evaluator [PROVED LOCAL]

The trigonometric weighted determinant can be evaluated without any trigonometric numerical approximation. Define the full Green J(mu)=sum_(h!=0) |muhat(h)|^2/(2pi^2 h^2)=intint B_2({x-y})dmu(x)dmu(y), with B_2(t)=t^2-t+1/6 (GA-15). For an empirical probability on N points, sort their representatives 0<=u_0<=...<=u_(N-1)<1, retaining multiplicities. Since B_2(t)=B_2(1-t),

$$
J(\mu)=\frac16+\frac2{N^2}\left[
 N\sum_i u_i^2-(\sum_i u_i)^2
 -\sum_{i=0}^{N-1}(2i-N+1)u_i
\right].
$$

Proof: the pairwise squared differences for i<j sum to N sum u_i^2-(sum u_i)^2; the pairwise positive differences sum to sum_i (2i-N+1)u_i. Add the N diagonal B_2(0) and both orientations of every pair. Then E_b(mu)=J(mu)-b^-2 J(T_b*mu), exactly by frequency subdivision. So each D_(B,p) in GA-26 is evaluable with two sorts per cloud and linear power sums, O(N log N) comparisons/rational operations. On a rational common denominator d use integer u_i d and exact integer power sums, divide only at the end. This is an arithmetic-operation count, not a bit-complexity or storage bound; large denominators remain costly. It works for any empirical cloud, including duplicates and wraps. The direct piecewise-linear K_b pair kernel from GA-15 provides a distinct O(N^2) integer-grid evaluator for regression (implemented). No claim that this sorting identity or Green kernel is new in classical mathematics.

## GA-28 — the circle/line chart and one-sided cosine return gate [PROVED LOCAL]

On a circle phase t in turns let G(t)=cot(pi t)=sin(2pi t)/(1-cos(2pi t)), chi(t)=1/(1-cos(2pi t))=(1+G^2)/2. Retain the real projective point [cos(pi t):sin(pi t)], not a finite slope at a pole. The real homogeneous doubling map is

$$
[X:Y]\mapsto[X^2-Y^2:2XY],\quad G(2t)=\frac{G(t)^2-1}{2G(t)}
$$

where affine denominators are nonzero. Four doublings give the exact base-16 rational map; on the cosine coordinate C=cos(2pi t), iterate C->2C^2-1 four times (Chebyshev T_16). A forced BBP successor then rotates by r(n+1) in turns, via the homogeneous matrix with rows (cos(pi r),-sin(pi r)) and (sin(pi r),cos(pi r)). Equivalently G(x_(n+1))=M_H(D^4(G(x_n))) with H=cot(pi r(n+1)), M_H(g)=(Hg-1)/(H+g), where defined. Integer/seam rotations and every pole are handled projectively, not with infinite floating values. The sign/winding of the original circle history is retained separately. The projective chord distance is |sin(pi(t-s))|, so raw-to-completed error <=pi T_n in that metric even near a slope pole. This is stable transport; it does not imply a globally Lipschitz affine Cayley chart. Away from poles the derivative of t->b t+r transported to G is b chi(bt+r)/chi(t), so the L-step derivative is b^L chi(t_end)/chi(t_start) when initial and final charts are finite; the homogeneous map also handles intervening seams.

Use the following one-sided return estimate (elementary van der Corput shift averaging; PIN4 already uses difference frequencies). Write W_B^z(h)=B^-1 sum_N e(hz_N). For any integer m>=1 and fixed h,

$$
|W_B^z(h)|^2\le \frac1m+
\frac2{m^2}\sum_{d=1}^{m-1}(m-d)\Re W_B^z(h(b^d-1))+
\frac{3(m-1)}B .
$$

Proof: average the m shifted tapes f_(n+j)=e(h z_(n+j)) before squaring. Difference of their mean from W costs <=(m-1)/B in absolute value and <=2(m-1)/B for the squares. Cauchy gives the mean square of the inner average. Expand with the cosine difference identity; a pair (i,j) with j>i and d=j-i equals e(h(b^d-1) z_(n+i)), whose mean differs from the unshifted shell by <=2i/B. The remaining error is (4/(m^2 B)) sum_(i<j) i = 2(m-1)(m-2)/(3m B) for m>=2, below the spare (m-1)/B. m=1 is immediate.

Thus it suffices, for each fixed primitive h, to prove the one-sided upper bound limsup_B Re W_B^z(h(b^d-1))<=0 for every fixed d>=1. Then first B->infinity at fixed m and then m->infinity. Normality conversely gives these fixed-frequency bounds. Only the real cosines of this lacunary return family are required, and h(b^d-1) stays primitive when h is primitive. This is a variant of the inherited fixed-lag van der Corput route, with one-sided signs and explicit endpoint budgets, not a proof of those bounds.

To avoid an oracle for the completed phase, define the exact raw forcing drift

$$
F_{n,d}=\sum_{j=1}^{d}b^{d-j}r(n+j),\quad
(b^d-1)x_n\equiv x_{n+d}-x_n-F_{n,d}\pmod1.
$$

The real test at each d can use the cosine of this marked, drift-corrected raw return. Replacing its average by the corresponding completed cosine costs <=2pi |h|(b^d-1)/(8B+1)^2. In the displayed inequality, the weighted total of these costs is <=2pi |h| b^{m-1}/(8B+1)^2. For m=floor(log_b B)+1, this is O_h(B^-1), and the other endpoint cost is O(log B/B). Hence an upper estimate o(m^2) on the signed weighted sum of raw cosines for this moving lag range is a sufficient route. Necessity is not claimed for a moving range under normality; the double-limit fixed-lag criterion avoids that quantifier error. Keep the actual source and known drift; neither a positive average nor a synthetically randomized phase is the required upper estimate.

## GA-29 — trigonometric product, logarithmic susceptibility and a source-sensitive height bound [PROVED LOCAL with external irrationality theorem]

For any integer b>=2 put g_b(t)=|sum_(j=0)^(b-1)e(jt)|/b, equivalently |sin(pi b t)/(b sin(pi t))| at noninteger t, extended by 1 at integers. Thus 0<=g_b<=1. For b=16 the repeated double-angle identity gives

$$
g_{16}(t)=|\cos(\pi t)\cos(2\pi t)\cos(4\pi t)\cos(8\pi t)|.
$$

This is the multiplicative four-binary-aperture counterpart of GA-16's additive Green decomposition. For a completed irrational radix orbit t_n={h b^n(alpha+s)}, alpha=pi/16, fixed nonzero integer h and rational seed s, all t_n are irrational. No zeros/poles occur. Set ell(t)=-log|sin(pi t)|=1/2 log(2 chi(t)), L_b(t)=-log g_b(t)>=0. The exact telescope is

$$
\prod_{n=B}^{B+L-1}g_b(t_n)=b^{-L}\frac{|\sin(\pi t_{B+L})|}{|\sin(\pi t_B)|},\qquad
\mathcal A_{B,L}=\sum_{n=B}^{B+L-1}L_b(t_n)
=L\log b+\ell(t_{B+L})-\ell(t_B).
$$

Here L is a number of steps and L_b is a scalar loss (nats), not the operator L used for a lift in earlier packets. At finite affine endpoints it also equals (1/2) log(b^L |dG(t_(B+L))/dG(t_B)|). The physical interpretation of an action is only a declared analogy; the identity measures coordinate susceptibility and multiplicative aperture. For an arbitrary forced raw tape the endpoint ratio with t_(n+1) in the numerator also telescopes, but its per-step negative log may have either sign. Do NOT use raw unforced g_b(x_n) as though it telescoped. If both raw harmonic endpoints are at least delta from the integers and their harmonic completion errors are <=delta/2, the difference between raw/completed endpoint log potentials is bounded by pi |h| (T_B+T_(B+L))/delta (differentiate ell=-log|sin|, use distance>=delta/2 and |sin pi t|>=2||t||). Near seam retain certified tails or return unresolved; no uniform O(B^-2) bound on the unbounded log follows merely from the phase bound.

Use the published Zeilberger–Zudilin upper bound on mu(pi), stated in the introduction. For nu=36/5=7.2, there exists c_nu>0 such that |alpha-a/q|>=c_nu q^-nu for all integers a,q>=1 (numerator can have either sign; alpha rational rescaling of pi, and absorb finitely many small denominators using irrationality). For any rational seed s=a/d in reduced form, d>=1, compare alpha with k/(h b^B)-s where k is the nearest integer to h b^B(alpha+s). Its reduced denominator is <=|h|d b^B. It follows uniformly even in a shell-dependent rational seed that

$$
\|t_B\|_{\mathbb T}\ge c_\nu |h|^{1-\nu}d^{-\nu}b^{-(\nu-1)B},\quad
\ell(t_B)\le(\nu-1)B\log b+\nu\log d+O_h(1).
$$

Since ell>=0, the action lower bound is

$$
\mathcal A_{B,L}\ge[L-(\nu-1)B]\log b-\nu\log d-O_h(1).
$$

In particular for authentic s=0,d=1,L=7B,b=16 this is >=(4/5)B log16-O_h(1). For seeds with log d=o(B) the same leading lower bound survives. This is actual Diophantine information about the identified pi period; it does not use synthetic heat or prime-rail decorrelation. It does not say anything similar for the wrong irrational exact locked seed, nor rule out long locks for seeds of exponential denominator. The result is independent of the imported Bourgain–Chang theorem.

A further explicit seed-height obstruction follows: take fixed 0<delta<1/(b+1). If ||t_n||<=delta for every n=B,...,B+L, the signed centered representatives satisfy t_(n+1)=b t_n as real numbers: the potential integer wrap has absolute value <=(b+1)delta<1 and is therefore zero. Thus ||t_B||<=delta b^-L. Combine with the Diophantine bound to get

$$
d^\nu\ge(c_\nu |h|^{1-\nu}/\delta)b^{L-(\nu-1)B}.
$$

For L=7B this forces d>=c_(h,delta)16^(B/9). For literal seed d=1, every sufficiently late [B,8B) contains a tick with ||h z_n||>delta (use L=7B-1 and absorb a constant). By disjoint geometric windows B=8^k this gives an unconditional unnormalized lower bound c_(h,delta) log N on sum_(n<N) (1-Re e(hz_n)), for all large N. This is a weak selected excursion result; it is not R0, which asks positive density on every dyadic shell. The wide-window bound does not exclude GA-24's high-height rational control or claim to exclude locks over a single dyadic shell, for which the exponent in the height inequality is negative.

## GA-30 — the precise tail-integrability gap toward R0/R1 [PROVED LOCAL conditional]

A linear log-action lower bound does NOT imply linear number of large phase deviations: individual L_b can be arbitrarily large close to the nonzero roots j/b. There is a useful sufficient condition exposing exactly the missing bound. For a fixed nonzero h on the actual irrational completed orbit, assume the following *uniform integrability in the actual dyadic shells*:

$$
\lim_{M\to\infty}\limsup_{B\to\infty}
\frac1B\sum_{n=B}^{2B-1} L_b(hz_n)\mathbf1_{L_b(hz_n)>M}=0.\tag{UI-h}
$$

First UI-h implies L_b(hz_n)=o(n), taking B=n and using the nonnegative tail. It also implies ell(hz_n)=o(n). To prove the latter, suppose along n_k->infinity ell(t_(n_k))>=epsilon n_k. Fix delta in (0,1/(b+1)), also delta<1/2. Trace backwards from n_k through the maximal run of ticks with ||t_i||<=delta, starting at j. Within this run the signed distance grows exactly by b each tick, so ell(t_j)>=ell(t_(n_k)). The entry j tends to infinity along the chosen subsequence: a fixed nonzero t_j cannot remain in this run for arbitrarily many multiplications. In particular j>0 eventually. The preceding tick has ||t_(j-1)||>delta, so ell(t_(j-1))<=-log(sin(pi delta)). The exact identity gives L_b(t_(j-1))>=epsilon n_k+log b+log(sin(pi delta)), contradicting L_b(t_(j-1))=o(j-1) since j<=n_k. This uses a fixed irrational source, not a triangular family with arbitrarily chosen initial state.

The ledger then gives liminf_B B^-1 A_(B,B)>=log b. If limsup_B Re W_B^z(h)=1, along a subsequence the mean of 1-cos(2pi t_n) tends to zero. For each fixed M the bounded clipped loss min(L_b(t),M) has value zero and is continuous at the seam t=0 (g_b(0)=1). Therefore its average tends to zero along that subsequence: bound it by an arbitrarily small constant in a seam neighborhood and by M times the vanishing fraction of ticks outside. UI-h pays the unbounded tail, contradicting the log-action lower bound. Hence UI-h implies limsup Re W_B^z(h)<1. For h=1 this is the repository's R0. Conversely, failure of this R0 criterion on some sequence of shells forces failure of UI-1 (no converse claimed).

There is also a conditional gate to R1: apply UI-h with h=b-1. For f_n=e(z_n), m=W_B^z(1), the actual adjacent difference gives

$$
2(1-\Re W_B^z(b-1))=\mathbb E|f_{n+1}-f_n|^2
\le4(1-|m|^2)+O(B^{-1}),
$$

by |f_(n+1)-f_n|^2<=2|f_(n+1)-m|^2+2|f_n-m|^2 and a one-endpoint shift of the bounded first mean. Thus UI_(b-1) would imply R1. No proof of either UI for pi is supplied. The GA-29 Diophantine bound by itself is only O(n) for the seam potential and does not pay uniform integrability. Even normality (weak convergence on bounded continuous tests) should not be assumed to pay a particular unbounded logarithmic moment.

Counterexample to obtaining R0 from linear log action and even a linear endpoint bound: take the irrational lacunary base-b tape alpha_* = sum_(k>=1)b^(-2^k), b=16. Its one-digits occur at powers of two; for every n>=1 the distance d_n to the next such position is <=n (except harmless initial indexing). The phase lies between b^-d_n and b^-d_n/(1-b^-1), so ell({b^n alpha_*})<=n log b+O(1). The same product ledger therefore has A_(B,7B)>=6B log b-O(1). Yet outside K ticks before each one-digit the phase is <=b^-K/(1-b^-1), and the number of one-digits up to 2B+K is O(log B). Thus for each fixed K the exceptional fraction on I_B tends to zero, and letting K grow yields Re W_B(1)->1. The loss concentrates in rare entry events of long seam runs. This is a non-BBP source, not an alternative literal pi orbit. It explicitly falsifies the inference from the linear endpoint/action bounds to R0, while illustrating the UI target.

Next quantitative probe for UI: write the singular events at nonzero preimages j/b of the seam, not at the seam itself. If ||t_(n+1)|| is very small and t_n stays away from zero, L_b(t_n)=log b+ell(t_(n+1))-ell(t_n) differs from ell(t_(n+1)) by a bounded constant on that domain. Entry into a long seam run carries almost the full future run length times log b. An actual source-specific tail estimate on the total lengths of such long runs, including boundary runs and arithmetic carries, would pay UI. A finite irrationality exponent bounds the length of any run by O(n), not their total tail mass at density scale. The lock control and the lacunary control must fail any proposed universal tail bound. The goal remains actual pi normality; even the conditional R0/R1 criteria are strictly weaker.

## Exact executed validation and receipts

[verify_trigonometric.py](verify_trigonometric.py) and [raw receipt](trigonometric_receipt.txt). Standalone script, Python 3.13.5, standard library only. Final local blob hash 6157ed0011234b6bbbb8e290085cb495e9fc8423 was compared to the remote blob at f3c3c47e676acd64559331d3c8af1e08a2d95d3a and matched. Initial version hit a timeout on large Fraction pair loops; optimized to an independent integer-grid direct evaluator, shorter Taylor expansion and cached phase intervals. The final run completed, no failed assertions. No invented CI. No full local repository checkout available (git ls-remote from the execution container could not resolve GitHub); write path via GitHub connector. AGENTS-required full provenance/unittest/observer-foundations/ordinal-report commands not run.

The exact sort and direct Green evaluators agree on 20 synthetic clouds over bases 2,3,4,8,16, including translation checks; ten grid/lock controls pass. Twelve groups check the exact rational-circle quadrature matrix, determinant, oriented pair formula, Frobenius norm, Chebyshev four doublings and Cayley susceptibility. Thirty exact complex-rational geometric products verify the algebra underlying the sine telescope (no numerical logarithm or irrationality proof). Literal four-pole recurrence cross-checks the simplified forcing at 400 ticks, and 900 exact drift-corrected return identities for B=31,67,127,d=1..4. Six interval-certified completed-shell cosine inequalities (B=31,h=1,3,m=2,3,4) use depth-eight positive BBP completion bounds; these are finite inequalities, not evidence of the missing upper estimate.

The interval engine uses Machin's classical pi formula with exact alternating arctangent remainder at 24 terms, a 2^-40 mesh for turns and pi, and exact rational Taylor polynomial (cos degree 30, sin degree 31). |argument error|< (pi+1)/2^40, Taylor remainder bounded by 4^31/31! or 4^32/32! and the final rounding error <=2^-41. Hence the component enclosures of radius 8/2^40 are rigorous. Twelve certified determinant comparisons for B=32, three fixed sample primes (131,191,251), h=1,3, and actual/locked source, use the independent quadrature entries and the sum/difference formula, whose enclosures intersect as expected. Exact rational algebra controls prove identities; interval comparisons only calibrate the finite implementation.

On the alternative Gaussian source, all good primes on disjoint predeclared shells B=32,80,192 (22,49,107 primes) were tested. Each p-primary phase was checked by exact denominator extraction both in the actual source and in GA-24's shell-dependent 3-power wrong-seed mutation: respectively 704,3920,20544 cases, total 25168, both sources checked per case. On each shell exact direct vs sort checks cover both sum clouds and six difference clouds (first/middle/last prime, two sources). No supplied digit file or floating-point tolerance.

The following are exact outward-rounded intervals in units 10^-9; each integer v denotes [v,v+1]. The last column is 4 Avg D, not det at a single frequency.

| B | source | primitive E(Y) | mean primitive E(A-C) | 4 mean D |
|---:|---|---:|---:|---:|
|32|actual|3892448|5508795|1616346|
|32|locked|163624431|5043078|-158581353|
|80|actual|2728165|2054963|-673203|
|80|locked|165073475|1990631|-163082845|
|192|actual|719573|895695|176121|
|192|locked|165625790|1054121|-164571670|

Actual finite orientation changes sign (so a proposed pointwise positive theorem fails). Locked values approach -255/1536=-0.166015625 analytically by GA-24/26; the observed separation is finite and not a proof of actual convergence. The alternative Gaussian clock must not be silently substituted for the precise completed BBP shell energy at these small B; its analytic transport is only O(B^-1).

## Verdict and next attack

| Claim | Status | Boundary |
|---|---|---|
| GA-25 | PROVED LOCAL / DISCLOSED | real quadrature, signed wedge and conformal/anticonformal split |
| GA-26 | PROVED LOCAL under inherited GA-19/20 | one-sided oriented area criterion; actual lower bound OPEN |
| GA-27 | PROVED LOCAL | exact sorted real-line Green evaluator |
| GA-28 | PROVED LOCAL | projective forced map, finite cosine return inequality; selected signed upper bound OPEN |
| GA-29 | PROVED LOCAL with imported Zeilberger–Zudilin | actual pi wide-window action and rational-seed height; no dyadic-density estimate |
| GA-30 | PROVED LOCAL conditional | UI implies R0/R1 at specified harmonics; actual UI OPEN |
| finite receipts | OBSERVED | declared fixtures and controls only |
| pi normality, TARGET PS, R0, R1 | OPEN | no status promotion |

The circle-line trig proposal SURVIVES as a concrete source-conditioned signed orientation observable, a stable projective map and a logarithmic endpoint action. The stronger inference from the trig identities or the linear action alone to normality FAILS (locked and lacunary receipts). PRODUCTIVE FAILURE: the transverse direction is already paid by prior arithmetic short-sum/Gram estimates; the primitive signed orientation lower bound and the true log-loss tail mass now isolate the remaining problems. Prioritize two discriminators: (i) use actual signed prime/complement pair carries and zero-origin winding to bound the signed sine-area average from below, compare with GA-24's unchanged-prime lock and retain both marginal and mixed reports; (ii) on literal rational BBP, certify actual near-nonzero-root losses with tail intervals, compare their long-run contributions across predeclared disjoint and held-out shells, and derive a source-specific uniform-integrability or weaker excursion-density bound. Neither finite separation nor a convenient fitted regularization pays the asymptotic estimate. Treat source-map inadequacy, inaccessible probe, and actual mixed coherence separately. No claim of physical relativity, RH or universal Collatz implication. Main untouched; draft-only integration.
