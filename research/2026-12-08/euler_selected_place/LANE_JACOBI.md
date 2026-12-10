# A signed approximation with a sharp real exponent and exact binary depth

The four literal BBP lanes support a stronger filter than a single common polynomial applied to the summed register. The classical operation is Gaussian quadrature for a Stieltjes transform. Its BBP consequences below include the sign of the combined four-lane error, the exact binary valuation of the same rational output, and the chronological cost of the approximation.

Let $w_j=(4,-2,-1,-1)$ at $j=(1,4,5,6)$, let $U_{0,j}=0$, and let $U_{k+1,j}=16U_{k,j}+(8k+j)^{-1}$. Write $\alpha=j/8$, $d\mu_j(u)=u^{\alpha-1}\,du/8$ on $[0,1]$ and $x_j=\int d\mu_j/(16-u)$. Then $\sum w_jx_j=x=\pi/16$ and
$$
 U_{k,j}=16^kx_j-\int\frac{u^k}{16-u}\,d\mu_j(u).
$$
Fix $m\ge1$. The degree-m shifted Jacobi polynomial with value one at zero is
$$
 p_j(u)=\sum_{k=0}^m(-1)^k\binom mk\frac{(m+\alpha)_k}{(\alpha)_k}u^k.
$$
Here $(a)_k$ is the increasing factorial. Let $P_j(u)=p_j(u)/p_j(16)$ and define the rational output
$$
 C_{n,m}=16^n\sum_j w_j\sum_{k=0}^m [u^k]P_j(u)\,U_{k,j}.
$$
All register inputs end at clock m. The four different coefficient vectors require the separate native lanes; their values are precomputed directly from j and m. No measured injection after m or externally supplied digit of π enters the computation. Coefficient sizes matter: writing $\alpha=r/q$ in lowest terms, a common odd denominator for the coefficients of $p_j$ is $\prod_{i<m}(r+qi)$. After clearing it, both the coefficients and the evaluation at 16 have $O(m\log(m+2))$ bits. The number of clock positions is not a bit-operation count.

## The real error is positive and its rate is sharp

Write $A_m=T_m(31)$ and $\rho=31+\sqrt{960}$, so $A_m=(\rho^m+\rho^{-m})/2$. For all $n\ge0,m\ge1$,
$$
 \frac{15\,16^n}{131072\,m^4A_m^2}
 \ \le\ 16^nx-C_{n,m}\ \le\ \frac{4\,16^n}{15 A_m^2}.
$$
The true signed BBP error therefore has log magnitude $n\log16-2m\log\rho+O(\log(m+2))$. For the history grid $\log H_n=(2+o(1))n$, this gives the linear-ratio threshold
$$
 \frac{m}{n}=\frac{2+\log16}{2\log\rho}+o(1)=0.57823\ldots+o(1)
$$
for real error below one history cell. Strictly smaller limiting ratios fail; strictly larger limiting ratios suffice. No conclusion at the exact leading ratio follows from the $o(n)$ conductor bound. The guaranteed error at $m=n$ decays exponentially faster than the cell width with no future clocks. Locating a rounded fractional part across a nearby grid boundary also requires a seam decision.

**Proof.** Orthogonality $\int u^i p_j(u)\,d\mu_j=0$ for $0\le i<m$ follows by integrating the shifted Rodrigues formula
$$
 u^{\alpha-1}p_j(u)=\frac1{(\alpha)_m}
 \frac{d^m}{du^m}\!\left[u^{m+\alpha-1}(1-u)^m\right].
$$
All boundary terms vanish against these monomials. Expansion of the differential recovers the displayed coefficients. Classical Jacobi orthogonality and Rodrigues formulas are collected in [NIST DLMF §18.3](https://dlmf.nist.gov/18.3) and [§18.5](https://dlmf.nist.gov/18.5).

For each lane the normalized residual $E_j$ is $\int P_j\,d\mu_j/(16-u)$. Since $(1-P_j)/(16-u)$ has degree at most $m-1$, orthogonality also gives $E_j=\int P_j^2\,d\mu_j/(16-u)$. Among polynomials $Q$ of degree at most m satisfying $Q(16)=1$, $P_j$ minimizes that squared integral: the cross term between $P_j$ and $Q-P_j$ vanishes by the same division. In particular $E_j$ strictly decreases as j increases, since the weight decreases pointwise. Taking the competitor $T_m(2u-1)/A_m$ gives $E_1\le1/(15A_m^2)$. This proves the upper bound on the weighted residual $4E_1-2E_4-E_5-E_6$.

For the lower bound, use $P_1$ as candidate in each other lane's variational problem. The weighted residual is at least the integral of $P_1^2$ against $(4d\mu_1-2d\mu_4-d\mu_5-d\mu_6)/(16-u)$. Its density dominates $15(1-u)/1024$: factor $u^{-7/8}/[8(16-u)]$ and use $1-u^\delta\ge\delta(1-u)$ for $\delta=3/8,1/2,5/8$. Every normalized $Q$ has sup norm $M\ge1/A_m$ by Chebyshev alternation. By the classical Markov inequality $\|Q'\|_\infty\le2m^2M$ on the unit interval, there is a subinterval of length $1/(4m^2)$ on which $|Q|\ge M/2$. The integral of $1-u$ there is at least half the square of its length. This proves the lower bound, including the stated constant. [Markov's inequality](https://encyclopediaofmath.org/wiki/Markov-Bernstein-type_inequalities) · [DA-08 common-register Chebyshev comparison](https://github.com/femboy2112/SUCC/blob/957a2edd10d1564aaa8ec402e361a5a383130c44/research/2026-12-08/interferentia_dilation_atom/SIGNED_FILTER.md)

## Binary valuation of the same output

For every $m\ge1$ on the authentic zero seed,
$$
 v_2(C_{n,m})=4n+2m+2v_2(m!)-1=4n+4m-2\,\operatorname{popcount}(m)-1.
$$

**Proof.** Write $\alpha=r/q$ in lowest terms and put $t=v_2(q)=3-v_2(j)>0$. Every ratio $(m+\alpha)_k/(\alpha)_k$ is a binary unit. Hence the Jacobi polynomial is 2-integral and $p_j(16)$ is an odd unit, justifying normalization. Lift each lane to its binary convergent Green sum
$$
 F_j(k)=\sum_{h\ge0}16^h/[8(k-h-1)+j].
$$
The recurrence gives $U_{k,j}=F_j(k)-16^kF_j(0)$. The previously proved zero-seed binary anchor of the genuine four-pole source is $\sum w_jF_j(0)=0$. The lane traces separately need not vanish at zero. [Original binary source and HG-02](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/HARMONIC_GREEN.md)

If $p_j(u)=\sum c_k u^k$, the rational function $\sum c_k/(k+z)$ has possible simple poles at $0,-1,\ldots,-m$, zeros at $\alpha,\ldots,\alpha+m-1$ by orthogonality, and residue 1 at zero. Its numerator degree is at most m, so
$$
 \sum_{k=0}^m\frac{c_k}{k+z}
 =\frac{m!(\alpha-z)_m}{(\alpha)_m(z)_{m+1}}.
$$
At $z=\alpha-h-1$, each factor in either denominator factorial has valuation $-t$, while $(\alpha-z)_m=(h+1)_m=m!\binom{h+m}{m}$. After division by $8p_j(16)$ the valuation is
$$
 B_j+v_2\binom{h+m}{m},\qquad B_j=2tm+2v_2(m!)-v_2(j).
$$
The factor $16^h$ makes the $h=0$ term uniquely minimal. The weighted lane contribution to the Green sum thus has order $B_j+v_2(w_j)$. The j=4 lane is uniquely minimal at $2m+2v_2(m!)-1$. The j=6 lane costs another 2m bits. The j=5 and j=1 lanes cost at least another 4m bits. The initial anchor cancels the four homogeneous subtractions exactly, proving the formula. This locates the particular lane responsible for the surviving binary signal.

At a newest P-active prime $p=8(m-1)+j$ with $j=1$ or $5$, $p>4m$ and $m\ge2$, the selected j lane still has $v_p(\sum [u^k]P_j\,U_{k,j})=-1$. Only the coefficient of degree m in $p_j$ has p in its denominator. Its numerator factors at $8(m+i)+j$, $0\le i<m$, are all greater than p and less than 3p and cannot equal 2p by their odd residues. Thus $v_p(p_j(16))=-1$, the normalized leading coefficient is a unit and all earlier normalized coefficients are divisible by p. Exactly the latest injection in that lane carries p. Other lanes' normalizers require checking before making a corresponding assertion about the signed scalar.

## Size of the actual rational register

The reduced denominator $q_m$ of $C_{0,m}$ is odd and has $\Theta(m)$ bits. Multiplying by $16^n$ leaves it unchanged. In particular the chronological saving does not require a superlinear number of bits in the final scalar per paid clock. Runtime and the size of intermediates depend on the arithmetic implementation.

For the lower bound $0<C_{0,m}<x$ by the real estimate (already at $m=1$ its upper error is less than $x$). Its positive integer numerator is at least $2^{4m-2\operatorname{popcount}(m)-1}$ by the exact valuation. Thus $q_m>2^{4m-2\operatorname{popcount}(m)-1}/x$.

For the upper bound, write $\alpha=r/q$ as above. For every odd prime power $p^a$, the numerator and denominator products defining $(m+\alpha)_k/(\alpha)_k$ each count one residue class in an interval of length k. Their counts differ by at most one because q is a power of two. No product entry exceeds $16m+8$. Therefore a single common denominator for all these ratios divides $\operatorname{lcm}(1,\ldots,16m+8)$, whose log is $O(m)$ by Chebyshev's estimate. In absolute value the ratios are increasing with k and at $k=m$ they are at most $(m+1)4^m/\alpha$, by isolating the first factor and bounding the remaining product by $\binom{2m}{m-1}$. The binomial factor in $p_j$ costs at most $2^m$. Clearing denominators gives integers of $O(m)$ bits, as does the integer obtained by evaluating at 16. That evaluation is a common denominator for the normalized coefficients. On each lane the raw $U_{k,j}$ for $k\le m$ also have common denominator dividing $\operatorname{lcm}(1,\ldots,8m)$ and absolute size $O(16^m)$. There are four lanes, so the final reduced denominator has $O(m)$ bits.

## Calibration and boundary

The [exact probe](lane_jacobi_probe.py) verifies 364 orthogonality moments, 52 polynomial-quotient identities and 240 delayed binary-pole orders. It brackets the true signed four-lane error at orders 1 through 32 using a separately evaluated BBP prefix with a rigorous positive tail bound. For targets 64, 97, 160 and 257, the first certified subcell degrees are 36, 56, 92 and 148. At n=257 the sufficient uniform bound also selects m=148. The binary order there is $4\cdot257+585$, compared with a 734-bit history grid. [Exact receipt](lane_jacobi_receipt.json)

The minimization statement is lane-wise for the stated measure and polynomial class. It does not optimize over different ways of combining the four lanes. Sharp real approximation and exact binary accuracy settle the price of this readout. The frequency of exceptional windings in the signed normality criterion remains open.
