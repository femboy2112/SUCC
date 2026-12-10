# CR-07–08. Multi-conductor rotation: an actual cross-chart power saving

## Contract and retained source

Fix distinct prime address scales 1<p<q, harmonic h!=0, b=16, and the literal zero-seeded four-pole recurrence. Fix distinct auxiliary primes ell_1,ell_2>max(q,5). For each N and each ell separately choose D_ell=ell^k minimal >=8qN and the first literal lane birth T_ell of D_ell (BF-05). In particular qN<T_ell=O_ell,q(N), v_ell(U_T)=-k. Do not replace the selected numerator by Haar. Put U_T=A/H reduced, E=H/D, c=[A E^-1]_D, z=floor(U_T-c/D), f=U_T-z-c/D in [0,1). The marked exact split for m<=T is

\[
P_m=[c b^{-(T-m)}]_D/D,\quad
F_m=[z+cD^{-1}]_{b^{T-m}}/b^{T-m}.
\]

Inverses are taken in the indicated coprime modulus. Then P_m+F_m=(z+c/D)b^{-(T-m)} mod 1 by CRT. At the two address scales define A_ell(n)=e(h(P_pn-P_qn)), B_ell(n)=e(h(F_pn-F_qn)). Define common selected tape f_N(n)=e(h(U_pn-U_qn)). In normalized counting measure on [1,N],

\[
\mathbb E|f_N-A_\ell B_\ell|\ll_{h,p,q,\ell}N^{-1}.
\]

Indeed each phase error is bounded by the original tail T_m=O((m+1)^-2) plus b^{-(T-m)}(f+T_T), whose sum along each ray is bounded geometrically; use |e(x)-e(y)|<=2pi dist(x-y,Z). Distinguish source tail T_m from the terminal clock T_ell. This retains real winding, the numerator, original seed and signed phases. Exactly,

\[
A_\ell(n)=e(a_\ell(b^{pn}-b^{qn})/D_\ell),\quad a_\ell=[hc b^{-T_\ell}]_{D_\ell}.
\]

For fixed h and large N cancel ell^v_ell(h) to obtain modulus M_ell asymp_ell,h,q N and a unit coefficient. No coupling between different terminal birth clocks is presumed.

## CR-07 — Two-prime primary orthogonality on every prefix

**Theorem.** For the above fixed bank, uniformly over real theta and consecutive intervals I subset [1,N],

\[
\left|\sum_{n\in I}A_{\ell_1}(n)\overline{A_{\ell_2}(n)}e(-\theta n)\right|
\ll_{\ell_1,\ell_2,p,q,h}N^{13/14}\sqrt{\log(2N)}.
\]

We give the complete elementary completion/differencing argument. It does not solve the selected winding cancellation.

### Lemma 1: general two-monomial local completion

For lambda a fixed prime >max(q,5), M=lambda^k, G(X)=u X^p+v X^q with at least one coefficient a lambda-unit, every multiplicative character chi modulo M satisfies

\[
|\sum_{x\bmod M,\lambda\nmid x}\chi(x)e(G(x)/M)|\ll_{\lambda,p,q} M^{3/4}.
\]

For k=1 the trivial bound is absorbed in the constant. For k>=2 write s=ceil(k/2), d=floor(k/2), x=y+lambda^s t with y unit mod lambda^s. On the subgroup 1+lambda^s z the multiplicative character is additive in z mod lambda^d. Taylor expansion mod M and the finite additive character sum over t force g(y)=p u y^p+q v y^q+c=0 mod lambda^d for some fixed c. Any simple unit root modulo lambda lifts uniquely. If exactly one coefficient is a unit, every unit root is simple since p,q<lambda. If both are units, a multiple unit root has g'=0 mod lambda and g''=p²(p-q)u y^(p-2) mod lambda, a unit. There are at most q residue roots (nonconstant polynomial of degree <=q with a nonzero leading term mod lambda).

For a multiple root residue class, at most two distinct classes modulo lambda^ceil(d/2) can contain roots modulo lambda^d. Otherwise take three such distinct representatives. Their second divided difference of g is an integral polynomial in these representatives and reduces to g''/2 mod lambda, a unit. In the Lagrange formula each summand has numerator divisible by lambda^d and denominator valuation <=2(ceil(d/2)-1)<d, contradiction. Thus at most 2q lambda^floor(d/2) roots mod lambda^d. Counting y above these and multiplying by lambda^d gives <=2q lambda^(s+floor(d/2))=O_lambda,q(M^(3/4)). This generalizes BF-06 to unequal coefficients, including one nonunit. The case u=v=0 after reduction is a trivial conductor-one factor, not subject to the lemma.

### Lemma 2: product conductor completion with arbitrary temporal tilt

For a fixed finite prime bank as above, pairwise coprime prime-power conductors M_i (some 1), and a primitive local polynomial G_i of Lemma 1 at each nontrivial factor, the combined sequence

\[
g(n)=\prod_i e(G_i(b^n)/M_i)
\]

has period J=ord_M(b) asymp_bank,b M, M=prod M_i. For each prime lambda, if j0=ord_lambda(b) and c0=v_lambda(b^j0-1), binomial expansion gives ord_(lambda^k)(b)=j0 lambda^max(0,k-c0). The lcm over the bank is comparable to the product: its prime-power components contain the varying powers at all distinct primes, with constants depending only on the fixed bank. A multiplicative character of the cyclic subgroup <b> of (Z/M)^* extends to the full group (finite abelian character extension). Expand the subgroup indicator by annihilator characters. Each unnormalized temporal DFT coefficient over J is then an average of full-group character sums, each a product of local sums by CRT. Lemma 1 bounds it by O_bank,p,q(M^(3/4)). Fourier inversion plus the geometric sum estimate for an interval of length H bounds any real-tilted sum by

\[
\ll M^{3/4}(H/J+\log(2J))\ll H M^{-1/4}+M^{3/4}\log(2M).
\]

For the nearest temporal frequency use length H; sum inverse circular spacings for all others. Constants are uniform in the local unit coefficients and tilt. For M=1 use the trivial H bound, consistent with the formula.

### Differencing

Write M_i for the reduced chart conductors (M_i asymp N), a_i units, and g(n)=A_ell1(n) conjugate(A_ell2(n)). Let L=j0 ell_1^floor((6/7)log_(ell_1) N), j0=ord_ell1(b), and K=floor(N^(1/7)), at least 1. For 1<=j<K put r=jL. Then g(n+r) conjugate(g(n)) has at each prime local polynomial

\[
a_i(b^{pr}-1)X^p-a_i(b^{qr}-1)X^q
\]

with opposite overall sign at the second prime. Reduce each modulus by the common coefficient valuation, capped at its exponent. At ell_1 both factors are divisible by ell_1^floor((6/7)log_ell1 N) by the binomial valuation identity, so remaining conductor M_1' <=C N^(1/7) (possibly 1). At ell_2, for either exponent s in {p,q}, if j02 does not divide sr the valuation is zero; otherwise v_ell2(b^(sr)-1)=c02+v_ell2(sr/j02) <=C+log_ell2 j. Here ell_2 differs from ell_1, p,q are smaller, and j0 is fixed. Therefore M_2'>=c N^(6/7), and M_2'<=C N. Hence c N^(6/7)<=M'=M_1'M_2'<=C N^(8/7). The reduced local polynomials have at least one unit coefficient unless the modulus is 1. Lemma 2 on any consecutive interval of length <=N gives

\[
|\sum g(n+r)\overline{g(n)}|\ll N^{11/14}+N^{6/7}\log(2N)\ll N^{6/7}\log(2N).
\]

The extra temporal tilt in the original sequence cancels to the constant e(-theta r). Zero-extend the tilted tape outside I. Average its K translates at offsets jL; their union has length O(N+KL)=O(N). Cauchy-Schwarz on the union, expanding the squared inner sum, gives

\[
|S|²\ll N²/K+(N/K²)\sum_{j=1}^{K-1}(K-j)O(N^{6/7}\log(2N))
\ll N^{13/7}\log(2N).
\]

Intersections of the shifted I are consecutive intervals, so the cited bound applies. Taking square roots proves CR-07. All constants are for fixed auxiliary primes, address scales and harmonic; no uniform infinite prime-bank theorem is asserted. The finite exact mixed-coefficient root counts and shifted CRT identities in the probes are calibration of the algebra, not substitutes for this proof.

## CR-08 — Coherent return and the unavoidable high-dimensional complement

In H_N with normalized counting measure write |P_i>=conjugate(A_i) and |B_i>=B_i, unit tapes. Let U_f be pointwise multiplication by the common selected f_N (unitary). The paid error yields ||B_i-U_f P_i||_2=O(N^-1/2) and ||B_i-U_f P_i||_1=O(N^-1). Thus the primaries and complements both have off-diagonal Gram entries O(N^-1/14 sqrt(log(2N))) for any fixed auxiliary bank of size m, including their actual source phase orientations. The complementary cross Gram is the primary cross Gram plus O(N^-1), since all entries have modulus-one representatives and L¹ comparison suffices. Coherent chart transport B_i -> A_i B_i returns the same selected tape up to its paid error; it is not m independent samples of f_N. In particular the Gram-magnitude observation is insensitive to replacing f_N by any shared unit tape.

Let epsilon_N bound the fixed-bank off-diagonal Gram magnitudes. The operator norm of each Gram matrix is <=1+(m-1)epsilon_N, by the row-sum estimate. If Q is ANY common orthogonal projection of rank r (even selected after seeing the data), Bessel/frame inequality gives

\[
\sum_{i=1}^m\|Q B_i\|²=\operatorname{tr}(Q T T^*)\le r(1+(m-1)\epsilon_N),
\]

where T maps the canonical basis of C^m to the B_i. Thus to capture mean energy at least 1-delta requires r>=m(1-delta)/(1+(m-1)epsilon_N). This is a fixed-bank rank/capacity bound on a shared reference-clock knowledge subspace, not a lower bound on circuit complexity of BBP. For each fixed m let N go large, then increase m; a nonuniform diagonal choice yields growing m with small Gram error, not an explicit uniform rate in m. The same holds for the primaries. The categorical return circuit exposes many coherent, mutually near-orthogonal coordinate directions whose common source phase is still retained.

There is also a single-chart spectral sparsity obstruction directly from BF-06. In the reference-clock DFT basis on [1,N], every normalized Fourier coefficient of P_i is O(N^-1/4 log(2N)). For any K-mode subset (even chosen from the data), ||Q_K P_i||<=C sqrt K N^-1/4 log(2N). Therefore a fixed positive diagonal overlap |<P_i,B_i>|>=eta needs a high-mode residual if K=o(N^1/2/log² N). Equivalently the l1 norm of the Fourier coefficients of B_i must be >=c eta N^1/4/log(2N). This is a necessary spectral-support diagnostic, not a sufficient proof of cancellation.

### The remaining diagonal is not controlled

The joint cross matrix <P_i,B_j> has diagonal E f_N+O(N^-1), precisely the original selected correlation. Its off-diagonal entries involve the unknown f_N. Small off-diagonals in the *separate* Gram matrices cannot bound that common diagonal. The constant-tape countermodel f_N=1 has B_i=P_i, separate Gram matrices approach identity and the cross diagonal stays exactly one. It is matched by the same-forcing moving terminal lock of BF-07: it preserves odd principal parts but is not the admissible zero seed. This refutes inferring normality merely from a large number of reoriented nearly orthogonal charts or from completeness of their spectral coordinates. Do not confuse independent conductors with independent selected histories.

Next use original zero-seed and regular integer-winding constraints to control the diagonal, or BF-04's weaker signed collective sum. The adjacent seam equivalence CR-04 is another direct route. A legitimate rotation/fractal tomography proof must bound the actual joint signed observable rather than erase it by coarse observation. No base-16 normality claim.
