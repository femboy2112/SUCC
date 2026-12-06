# Negative even poles of the actual maximum-loss clock series

Use the literal zero-seeded rational BBP state and write $E_p(n)=1$ when its denominator loses its sharp maximum (60 powers at 37, one at 73), and zero otherwise. The ordinary clock Dirichlet series is
$$
C_p(s)=\sum_{n\ge1} E_p(n)n^{-s}\qquad(\Re s>1).
$$
This directly measures a property of the selected state. The variable $s$ weights the physical clock index. It differs from the exponent on a denominator address in [SPECTRUM.md](SPECTRUM.md). The same odd characters of conductors four and eight occur in both computations through independently specified coefficient maps.

## Exact endpoints

At 73 the occupied clocks are the disjoint integer intervals $[L_k,U_k)$ for $k\ge1$, where
$$
L_k=(30/8)73^k+1/4,\qquad U_k=(33/8)73^k+7/8 .
$$
Indeed the maximum occurs for $30\le8n/73^k<33$ at $k=\lfloor\log_{73}(8n)\rfloor\ge1$. Since $73=1\bmod8$, the written offsets are the exact upward rounding at both boundaries. In particular $U_k$ is the first excluded integer.

At 37 let $i$ run over the two last unresolved indices in the [exact finite receipt](../interferentia_nine_clock/receipt.json). For every $t=k-59\ge1$ and either $i$ the exact clock interval is
$$
[\lceil i37^t/8\rceil,\lceil(i+1)37^t/8\rceil).
$$
Below this scale there are fewer than 60 powers available. Both $i$ are $5\bmod8$. The upper shift from the real endpoint is always $1/4$. The lower shift is $7/8$ for odd $t$ and $3/8$ for even $t$. These two facts about integer endpoints determine the negative even residues. The full indices still determine the positive-scale density.

## Meromorphic continuation and explicit residues

For a scale $q$, put $x=a q^k$ and write its integer endpoint as $x+\delta$. Each window contributes $\zeta(s,L_k)-\zeta(s,U_k)$. In a fixed endpoint parity class, the large-$x$ expansion of its Hurwitz endpoint has leading term $x^{1-s}/(s-1)$. Its term indexed by $r\ge1$ is
$$
\frac{(-1)^r B_r(\delta)(s)_{r-1}}{r!}x^{1-s-r},
$$
where $(s)_j$ is the rising factorial. To get this shifted form, Taylor-expand the standard Euler–Maclaurin expansion of $\zeta(s,x+\delta)$ in $\delta/x$ and use the Bernoulli polynomial addition formula. After retaining $r\le R$ the remainder on each compact set away from $s=1$ is $O_K(x^{-\Re s-R})$. This follows by taking one extra Euler–Maclaurin order before expansion. The leading singularities at 1 cancel within each difference. The remainder summed over geometric scales is locally uniformly convergent when $\Re s>-R$. Each retained term sums geometrically (with separate odd and even scales at 37), giving meromorphic continuation to the whole plane. The only candidate real parts of poles are $1,0,-1,-2,\ldots$. The series is regular at every negative strict half-integer. [Hurwitz asymptotic](https://dlmf.nist.gov/25.11.E43) · [Euler–Maclaurin](https://dlmf.nist.gov/2.10.i)

At $s=1-r$, only the term with that $r$ has a geometric pole on the real axis. Its coefficient before the geometric sum at a lower endpoint is $-B_r(\delta)/r$. The summation contributes residue $1/\log q$, or $1/(2\log q)$ for each scale parity. The leading pole at 1 instead returns the logarithmic fraction of occupied clocks from [MEASUREMENT.md](MEASUREMENT.md). For $r=2m+1$ with $m\ge0$ the remaining formulas are
$$
\begin{aligned}
(\log73)\operatorname{Res}_{s=-2m} C_{73}
 &= \frac{B_r(7/8)-B_r(1/4)}{r}
 =-\frac{B_r(1/8)+B_r(1/4)}{r},\\
(\log37)\operatorname{Res}_{s=-2m} C_{37}
 &=\frac{2B_r(1/4)-B_r(7/8)-B_r(3/8)}r
 =\frac{(2+2^{1-r})B_r(1/4)}r .
\end{aligned}
$$
The last equality follows by Bernoulli duplication and reflection. The lower two 37 shifts each occur half the time at each of two windows. Thus the amount of cancellation and the scale of its logarithmic frequency enter the pole at 1 and the negative poles differently.

| $s$ | $(\log37)\operatorname{Res} C_{37}$ | $(\log73)\operatorname{Res} C_{73}$ |
|---:|---:|---:|
| 0 | $-3/4$ | $5/8$ |
| $-2$ | $9/256$ | $-15/512$ |

For $m\ge1$ define $L_{-4}(r)$ and $L_{-8}(r)$ using the primitive real odd characters of the indicated discriminants. Bernoulli's Fourier formula gives a positive-order readout of each pole. Setting $K_m=2(-1)^m(2m)!/(2\pi)^{2m+1}$, one has
$$
\begin{aligned}
(\log73)\operatorname{Res}_{s=-2m} C_{73}
 &=K_m\{2^{-1/2}L_{-8}(2m+1)+(1+2^{-2m-1})L_{-4}(2m+1)\},\\
(\log37)\operatorname{Res}_{s=-2m} C_{37}
 &=-K_m(2+2^{-2m})L_{-4}(2m+1).
\end{aligned}
$$
For the first identity, $\sin(\pi n/4)+\sin(\pi n/2)$ on odd $n$ equals $\chi_{-8}(n)/\sqrt2+\chi_{-4}(n)$. On even $n$ only the valuation-one addresses contribute, with value $\chi_{-4}(n/2)$. The second identity uses just $\sin(\pi n/2)$. The two $L$-values are positive at $r>1$ by their absolutely convergent Euler products. Thus the poles are simple, all displayed residues are nonzero, and the two signs oppose at every negative even integer. The separate rational row covers $m=0$. [Bernoulli Fourier expansion](https://dlmf.nist.gov/24.8.E2)

**Discriminators.** If one integrates the same real windows against $x^{-s}\,dx$, the resulting geometric series has poles only on $\Re s=1$. The infinite sequence of negative poles comes from sampling integer clocks with their particular endpoint offsets. Omitting the ceils or admitting the upper endpoint changes the answer. A second check at $s=-2m$ expands the literal polynomial $\sum_{L_k\le n<U_k}n^{2m}$ as a polynomial in $q^k$ on each scale parity. Its constant term equals the proposed residue times $\log q$ after averaging across parity and summing the windows. The executable uses polynomial interpolation of exact sums-of-powers evaluations to extract this independent constant and compares it against the Bernoulli formulas. It also cross-checks some reflected sums through a convergent series with an explicit tail bound. [Clock probe](clock_probe.py)

The auxiliary half-centered field from [the reflected-source theorem](../interferentia_reflected_half_density/REFLECTION.md) has its own variable and functional equation. The pole calculation above requires only the original selected states' certified loss intervals. A functional equation centered at $1/2$ for $C_p$ has not been derived.

## Eliminating one clock recovers the angular BBP samples

Write $R_p=(\log p)\operatorname{Res}_{s=-2m}C_p$, $b_m=2+2^{-2m}$ and $r=2m+1$. In the source convention of [SL-06](../interferentia_sparse_lane_gamma/THEOREMS.md),
$$
F_A(r,1)=4\sqrt2 L_{-8}(r)+8\,2^{-r}L_{-4}(r),\qquad A=P+Q.
$$
The $1/8$ sine field in the 73 residue is exactly $F_A(r,1)/8$, with no adjustable scale. The extra $1/4$ sine field in that residue is exactly what 37 measures. Eliminating it gives
$$
F_A(2m+1,1)=\frac8{K_m}\left(R_{73}+\frac{R_{37}}{b_m}\right).
$$
For $m=0$ the Fourier series converge conditionally at both interior arguments by the Dirichlet test, and the formula gives $3\pi$ in the source normalization. For $m=1$ it gives $7\pi^3/32$. These constants include the classical Fourier normalization.

There is a rational second route that recovers both primitive values at the **negative** even points. Write $u_m=L_{-4}(-2m)$ and $v_m=L_{-8}(-2m)$. The Hurwitz special value in the four and eight individual residue classes, followed by Bernoulli reflection and duplication, gives
$$
B_r(1/4)/r=-u_m/(2\cdot4^{r-1}),\qquad
B_r(1/8)/r=-(u_m+v_m)/(4\cdot8^{r-1}).
$$
Thus the dipole of measured residues determines the two primitive values by
$$
u_m=-2\cdot4^{2m}R_{37}/b_m,\qquad
v_m=4\cdot8^{2m}R_{73}-(1+2^{2m+1})u_m .
$$
The angular boundary coefficient is $F_A(-2m,1)=4\sqrt2\,v_m+8\,2^{2m}u_m$. The parent endpoint theorem then gives the convergent reconstruction $\pi=\sum_{m\ge0}F_A(-2m,1)(\log\sqrt2)^{2m+1}/(2m+1)!$. Both transfers use the complete source identities and the certified cutoff geometry. They compare different Dirichlet fields. No functional equation for either individual clock series is presumed. [Hurwitz special values](https://dlmf.nist.gov/25.11.E14) · [Parent endpoint and Taylor error](../interferentia_reciprocal_descent/GAMMA.md)

In fact the full sequence of paired residues determines all normalized angular coefficients within the class of bounded sequences on the positive integers. For $m\ge1$ the recovered positive odd sample is the $(m-1)$-th moment of the finite signed measure $\sum_{j\ge1}v_A(j)j^{-3}\delta_{1/j^2}$ on $[0,1]$. Equality of all these moments gives equality against polynomials and, by uniform polynomial approximation, against continuous functions. Each isolated atom then determines $v_A(j)$. This uniqueness uses the whole infinite sequence, exact values and the stated arithmetic support; it gives no stability claim for a finite-precision reconstruction.

## Negative odd orders recover the complementary channel

For every $r\ge1$, $w=1-r$, the rescaled clock residues equal
$$
\begin{aligned}
G_{37}(w)&=\zeta(w,7/8)+\zeta(w,3/8)-2\zeta(w,1/4),\\
G_{73}(w)&=\zeta(w,1/4)-\zeta(w,7/8).
\end{aligned}
$$
This follows directly from $\zeta(1-r,x)=-B_r(x)/r$. Write $O(s)=(1-2^{-s})\zeta(s)$, $u=L_{-4}$, $v=L_{-8}$, $e=L_{8}$, and extend $G$ by the displayed Hurwitz combinations. The decomposition into primitive residue characters yields
$$
G_{37}=\tfrac{4^s}{2}[(2^s-2)O-(2^s+2)u],\qquad
G_{73}=\tfrac{4^s}{2}(O+u)-\tfrac{8^s}{4}(O-u+e-v).
$$
These functions interpolate the rescaled residues; the clock series themselves have poles there. For even $r\ge2$, $u(w)=v(w)=0$ by character parity. Thus the first equation recovers $O(w)$, the second recovers $e(w)$, and the original formula $F_Y(w,1)=4\sqrt2\,e(w)-(8\cdot2^{-w}+16\cdot 2^{-2w})O(w)$ determines the surviving radial channel. At $s=-1$ the two rescaled residues, in the order 37,73, are $-1/64,5/128$. Combined with the even-order result, the paired chronological residues recover the surviving source channel at every nonpositive integer. [Parity decomposition](../interferentia_sparse_lane_gamma/THEOREMS.md)

### From the clock poles to the 73-adic order variable

The spectral integers in [SPECTRUM.md](SPECTRUM.md) are exactly $X_m=2\cdot4^m u_m$ and $Y_m=v_m$. Thus the above rational two-by-two calculation constructs them from the negative even residues of the **two actual maximum-loss predicates**. On the progression $m=36c>0$ it recovers integers with
$$
v_{37}(X_m^2-2Y_m^2)=0,\qquad v_{73}(X_m^2-2Y_m^2)=2(1+v_{73}(c)).
$$
This connects a pair of chronological observables, continued in their complex clock exponent, to an order-indexed 73-adic interpolation problem for the original angular coefficients. It uses the endpoint classes modulo eight. For example, translating both endpoints of the 73 mantissa interval by eight changes the measured clocks and their logarithmic density but preserves all the rescaled nonpositive-integer residues. Likewise translating the two 37 indices by eight preserves their rounding offsets. This supplies an explicit control on the inverse claim: the poles carry exactly enough information for the stated source reconstruction, while the depth of the underlying search tree requires its arithmetic certificate.
