# The first modulus at which a folded BBP observer detects an odd prime

Take the exact rational cylinder masses from [RG-06–08 in #757](https://github.com/femboy2112/SUCC/blob/91e1b3c703deeb0063978cbd335c5774f132c393/research/2026-12-08/interferentia_reflected_adelic_germ/ALL_PLACE_MEASURES.md). The clock is n≥0, the four addresses j are 1,4,5,6 and their weights are 4,−2,−1,−1. For L≥1 define m(a) for a modulo L by
$$
m_{L,n}(a)=\frac{1}{16^L-1}\sum_{r=0}^{L-1}16^{L-1-r}
                  \sum_j w_j\,\mathbf{1}_{8(n+r)+j\equiv a\bmod L}.
$$
This is a folded **signed** sum. Refinement of L is compatible under adding the fine cells. At each finite forward truncation all masses belong to the ring of dyadic rationals. Summing the repeated radial cycle is the operation which introduces the odd denominator.

## A single threshold for each odd prime

Let p be odd. In an unramified splitting field over the p-adics take the four poles α of
$$
G(y)=\frac{y(1-y)}{D(y)},\qquad D(y)=(2-y^2)(y^2-2y+2).
$$
Thus α ranges over ±√2 and 1±i. Let e=ord_p(16) and let d_p be the smallest multiplicative order of their reductions in the residue field. Then d_p=e u with u in {1,2,4,8}, and p does not divide d_p. For every clock n and every integer L≥2,
$$
\max_{a\bmod L}|m_{L,n}(a)|_p=
\begin{cases}
1 & d_p\nmid L,\\
p^{v_p(16^L-1)}& d_p\mid L .
\end{cases}
$$
At a multiple of d_p the exponent is v_p(16^e−1)+v_p(L). The formula concerns the largest norm across all cells. Individual cells can vanish. At L=1 the single mass is zero.

**Proof.** All four roots are p-adic units with pairwise distinct reductions at odd p. Indeed each quadratic is separable modulo p, and a common root would satisfy y²=2 and 2y=4, forcing 2=0. Also D(1)=1. Reduction and Hensel lifting therefore give an unramified splitting field and each partial fraction coefficient in G(y)=Σ c_α/(1−y/α) is a p-adic unit. Modulo y^L−1 the inverse of 1−y/α is the length-L geometric polynomial divided by 1−α^(−L). The coefficients of G in this quotient are the cylinder masses at n=0; the factor y^(8n) only permutes them. Their norms are at most p^A, A=max_α v_p(α^L−1).

For the opposite inequality write M(y)=Σ_{a=0}^{L−1}m_{L,0}(a)y^a. The exact quotient relation D(y)M(y)−y(1−y)=(y^L−1)Q(y) follows by folding the original series. If the denominators of M have p-depth at most t≥0, monic division shows that Q has the same bound. Evaluate at any pole α with v_p(α^L−1)=A. Since α(1−α) is a unit, t≥A. When A=0 and L≥2, reducing D M=y(1−y) modulo p and y^L−1 shows that not all masses are zero modulo p. This proves equality.

Finally each α⁸=16. All four residue orders are e times a divisor of eight and these divisors form a chain. At least one reduction has order dividing L exactly when d_p divides L. In that case v_p(α^L−1)=v_p(α^(8L)−1)=v_p(16^L−1) on every resonant root, as 8 is a p-unit. For other roots the valuation is zero. The displayed valuation at multiples of d_p follows by the elementary odd-prime lifting rule.

**Births without an algebraic-number calculation.** For each candidate L=e,2e,4e,8e check the integer
$$
A_L B_L,\quad A_L=
\begin{cases}1-2^L,&L\text{ odd},\\ (1-2^{L/2})^2,&L\text{ even},\end{cases}
\qquad B_L=1-2\operatorname{Re}((1+i)^L)+2^L .
$$
These are the products of 1−α^L over the two quadratic pairs. The first candidate with p dividing the product is d_p. This finite test only uses the source pole polynomial. In particular

| p | 3 | 5 | 7 | 17 | 37 | 43 | 73 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| ord_p(16) | 1 | 1 | 3 | 2 | 9 | 7 | 9 |
| first failing modulus d_p | 4 | 2 | 3 | 16 | 9 | 28 | 9 |

For any nested observer schedule L_r dividing L_(r+1), the p-norms are bounded exactly when the schedule never reaches a multiple of d_p or its p-depth stays bounded. This gives a criterion for a reasonable choice to preserve a specified boundedness property. A cofinal schedule eventually producing both the transverse threshold and arbitrarily high p-depth cannot preserve it. On the family 2·5^k, parity already sees masses ±1/5 at L=2; L=10 is the first increase to depth two. On 2·3^k all the 3-adic norms remain one. On the base-six schedule 6^k, the first 3-adic failure is at 36, already of depth three. On the ordinary integer list 3 is visited before 10. Every modulus 2·5^k is 2 modulo 8 and consequently never occurs as an active BBP denominator address; the first active multiple of 3 is 6. These statements use three different observations: successors, lane addresses and cylinder refinements.

## Why the parity chart splits 3 from 5

For p=3 or 5 let ρ_p be the unique principal p-adic unit with ρ_p⁸=16. Let d divide 8 and Q=p^k. For any coherent residue on the d-chart and any p-adic address a on it (CRT coordinates are independent), there is a uniformly defined limit of Q m_(dQ,n) on its shrinking p-adic cells. With b the residue modulo d the formula for the limit is
$$
H_{p,n,b}(a)=\frac{16^{n-1}\rho_p^{-a}}{\log_p16}
              \sum_{j\equiv b\bmod d} w_j\rho_p^j.
$$
Here ρ_p^a is defined by the principal-unit power series. The difference between Q times the exact cell and this expression has p-adic valuation at least k.

Indeed, for each permitted j let r_j∈[0,Q) solve r_j≡(a−j)/8−n modulo Q. The exact folded mass is Σ_j w_j16^(−1−r_j)/(1−16^(−Q)). In the principal-unit group, replacing r_j by the p-adic address lift costs at least k+1 in valuation. Writing l=log_p16, the series for exp gives Q/(1−exp(−Ql))=1/l+O_p(p^k), where the error has valuation ≥k (v_p(l)=1). This proves the formula, including k=0 by the same odd-prime expansion. Thus when H vanishes identically on a chart its unscaled masses are integral there.

For parity the two lane sums are ρ_p(4−ρ_p⁴) on odd addresses and −ρ_p⁴(2+ρ_p²) on even addresses. At 3, ρ₃²=−2: both are principal fourth roots of 16 and uniqueness follows from the unit derivative. Both chart amplitudes vanish exactly. At 5 their reductions are 3 and −3, respectively, so both H have valuation −1. Every 2·5^k cylinder therefore has depth k+1. This is actual arithmetic cancellation at the third place and persistence at the fifth, among the same four lanes. It does not give an orbit distribution on the real circle.

## Choosing natural succession on one lane

At modulus 8Q each selected lane has one cell per chronological class r=0,…,Q−1. Its mass equals w_j16^(−1−r)/(1−16^(−Q)). To give each successor tick equal effective weight via one multiplicative reweight per r, the weights must be proportional to 16^r. After normalization the observer therefore gets exactly Q⁻¹Σ_{r=0}^{Q−1} f(r) on such clock labels. Counts of refined residue cylinders sum compatibly. This derived observer uses a declared change of weighting; its probabilities are distinct from the original signed masses.

If each successor cell [r,r+1] contributes one evaluation and the observer is to integrate constants and affine functions on that cell exactly, the evaluation point must be r+1/2. Its quadratic test and the user's literal triangular history S_r=1+⋯+r obey
$$
\frac1Q\sum_{r=0}^{Q-1}(r+\tfrac12)^2=\frac{Q^2}{3}-\frac1{12},\qquad
\frac1{2Q}\sum_{r=0}^{Q-1} S_r=\frac{Q^2}{12}-\frac1{12}.
$$
These follow from ordinary finite power sums. The first constant is also the error per unit cell against the continuum quadratic integral. Taking the real constant after subtraction, or letting Q=p^k tend p-adically to zero, gives the same rational −1/12=ζ(−1). The two displayed calculations are algebraically linked by (r+1/2)²=2S_r+1/4. The real natural sum itself grows without bound. Allowing two symmetric evaluation points r+1/2±u preserves affine exactness while changing the quadratic error by +u². Thus the precision and uniqueness of the observer choice depend on its stated one-node interface. [Zeta integer values](https://dlmf.nist.gov/25.6) · [Volkenborn integration and Bernoulli numbers](https://doi.org/10.1007/s40687-025-00559-x)

**Scope.** The modulus norm, parity density and finite quadrature are exact. A shifted homogeneous seed leaves this folded forcing unchanged and can make the physical completed orbit identically zero. Full compatibility of the observer, its natural-sum calibration and the differing 3/5 chart amplitudes consequently leave a real occupation estimate for the distinguished zero seed unpaid. The [stdlib probe](observer_modulus.py) compares the pole threshold with direct signed arithmetic and tests the two calibrated observation rules.
