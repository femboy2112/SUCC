# A linear energy estimate from one primary bit

**BT-1 to BT-3 · PROVED LOCAL.** We sharpen [PD-7](PRIMES.md). Its loss $8^k$ can be removed by subtracting the neighboring even entries **before** estimating the odd ones. This yields a bound with linear dependence on the measured information and a decaying resolution error.

Let $b=16$, $M=b^\ell$, $\ell\ge1$. In an actual CH-1 chart with phases $X_p,F_p$ read
$U=\lfloor M X_p\rfloor$, $H=[\lfloor 2M X_p\rfloor]_2$ and
$V=[\lfloor M F_p+1/2\rfloor]_M$. Put $\widehat P_8(M)$ equal to the median of $I(H;V\mid U)$ over the old primes. These are the same observations as PD-7. In fact only $2M\le B^\delta$ is needed, since CH-1 can be applied directly to the $2M$ bins.

For the completed dyadic shell of [CH-1](../principia_interferentiae/CHARTS.md) and $m=b^l$ with $1\le l\le\ell$ we obtain, with $\rho=9/10$,

$$
 \boxed{K_{m/b}(\mu_B)\ll_b
 \widehat P_8(M)+B^{-\xi}\log(2B)+\ell/B+\rho^{\ell-l}.} \tag{1}
$$

Summing across scales with the Green weights gives

$$
 J(\mu_B)\ll_b\widehat P_8(M)+B^{-\xi}\log(2B)+\ell/B+M^{-c},
 \qquad c=\frac{-\log\rho}{\log b}>0 . \tag{2}
$$

Constants in the transfer from observations also depend on the fixed CH-1 parameters. For an invariant law with the ideal chart use $P_8$ directly and delete the shell and chart errors. The exponent is small. The point is uniform linear control by one conditional bit measurement even as its conditioning alphabet grows. No speed of decay of that measurement on the zero seed is assumed or inferred.

## BT-1. What the bit controls exactly

For any circle law write at scale $n$ (all row indices cyclic)

$$
 e_j=s_{2n}(2j),\quad o_j=s_{2n}(2j+1),\quad
 a_j=(e_j+e_{j+1})/2,\quad d_j=o_j-a_j,\quad W_j=o_j+a_j,
$$
$$
 Z_n=\sum_j d_j^2/W_j,\qquad R_n=\sum_j(e_j-e_{j+1})^2/W_j .
$$

Use $0/0=0$. At $n=M$ the ideal conditional laws of $U+V$ given $H=0,1$ and $U$ are $X_j=e_j+o_j$ and $Y_j=o_j+e_{j+1}$. This follows by summing the two fine cells in the comparison law at $2M$, including its unit carry. Their average is $W$. Thus $P_8$ is the Jensen–Shannon divergence of $X,Y$, and

$$
 R_M=2\sum_j\frac{(X_j-Y_j)^2}{X_j+Y_j}\le8P_8(M).
$$

Apply the binary Pinsker inequality to the posterior bit at each outcome $j$, whose probability of zero is $X_j/(X_j+Y_j)$. Folding the $2M$ law modulo $2n$ for $n=b^{\ell-r}$ gives the $2n$ law of $T^r_*\mu_B$ and preserves parity. By Cauchy–Schwarz the displayed sum contracts on folding. The function $2(x-y)^2/(x+y)$ is 6-Lipschitz in each coordinate on the nonnegative quadrant by differentiation and continuity. Both $X,Y$ are deterministic lumpings, so shifting the shell back costs at most $24r/B$ in $R_n$. Hence at **all** these scales

$$
 R_n\le8P_8(M)+24\ell/B. \tag{3}
$$

## BT-2. The unmeasured row contracts after subtracting its interpolation

For every law and every $n\ge16$,

$$
 Z_n\le\rho Z_{16n}+C R_{16n} . \tag{4}
$$

Here $C=480$. In this proof primes denote coarse quantities at $n$ and plain letters fine quantities at $16n$. The interpolation hat on fine indices is $f(a)=(1-|a|/16)_+$. The coarse nodes $e'_j,o'_j,e'_{j+1}$ use hats centered at $32j,32j+16,32j+32$. In $d'_j$ take their coefficients $-1/2,1,-1/2$ and in $W'_j$ take $1/2,1,1/2$. Write $L_{jk},v_{jk}$ for the resulting signed and unsigned coefficients of the fine odd mass $o_k$, evaluated at $2k+1$. Define the local index set $I_j=\{16j-8,\ldots,16j+23\}$, interpreted modulo $16n$. It covers all the contributing odd indices. The even entries needed lie from the first index through one beyond the last.

* $|L_{jk}|\le v_{jk}$ and $v_{jk}\ge1/32$ on $I_j$. The unsigned coefficients on odds sum to 16 and those on evens also sum to 16, since each individual hat has parity sums 8 and 8. The signed coefficients have zero sum separately on each parity.
* $\sum_j |L_{jk}|\le15/16$ at every fixed $k$. An odd input interpolates to a coarse odd node with weight $u$ and one adjacent even node with weight $1-u$, where $u\in\{1,3,\ldots,15\}/16$. The two absolute contributions sum to $|u-(1-u)/2|+(1-u)/2=\max(u,1-2u)$.
* Each fine index belongs to two sets $I_j$.

Fix a row $j$ and abbreviate $P=\sum_{k\in I_j}v_{jk}W_k$, $D=\sum_{k\in I_j}L_{jk}d_k$. For $P>0$,

$$
 \frac{|d'_j|}{\sqrt{W'_j}}\le
 \frac{|D|+|d'_j-D|+|W'_j-P|}{\sqrt P}.
$$

For $W'_j\ge P$ this is the triangle inequality. Otherwise use $|d'_j|\le W'_j$ to pay for the change of denominator. A zero numerator with zero denominator is scored zero, and $P=0$ forces the whole local patch zero.

After subtraction both errors $d'_j-D,W'_j-P$ are linear forms in even entries alone, vanishing on constants. Write $c_t$ for the sum of the absolute values of their two cumulative coefficients through offset $t=k-16j$. Explicitly, with $s=-1,+1$, set
$H_s(x)=f(x-16)+s(f(x)+f(x-32))/2$. Then

$$
 c_t=\sum_{s=\pm1}\left|\sum_{u=-8}^t
 \left(H_s(2u)-s\frac{H_s(2u-1)+H_s(2u+1)}2\right)\right|.
$$

Summation by parts bounds the two absolute errors together by $\sum_{k\in I_j} c_{k-16j}|e_{k+1}-e_k|$. Apply weighted Cauchy–Schwarz using $P$ to get

$$
 \frac{(d'_j)^2}{W'_j}\le
 \sum_{k\in I_j}\frac{(|L_{jk}||d_k|+c_{k-16j}|e_{k+1}-e_k|)^2}{v_{jk} W_k}.
$$

For a fixed $k$ put $A=\sum_j L_{jk}^2/v_{jk}$ and $B_*=\sum_j c_{k-16j}^2/v_{jk}$ over the two incident rows. The finite coefficient bound is

$$
 \max_{k\bmod16} \left(\frac{A}{9/10}+\frac{B_*}{480}\right)
 =\frac{122369}{122400}<1 .
$$

For reproducibility the values of $32L,32v,32c$ in increasing order $t=-8,\ldots,7$ are respectively

$$
 \begin{aligned}
 &(-1,-3,-5,-7,-9,-11,-13,-15,-13,-7,-1,5,11,17,23,29),\\
 &(1,3,5,7,9,11,13,15,17,19,21,23,25,27,29,31),\\
 &(1,5,13,25,41,61,85,113,143,163,171,167,151,123,83,31).
 \end{aligned}
$$

Reverse each list for $t=8,\ldots,23$ and pair offsets differing by 16. The maximum occurs for the pairs starting at $-1,0$. Cauchy–Schwarz in the two coordinates with weights $9/10,480$ now proves (4) on summing. The sign matters. Unsigned interpolation alone has column sum one.

## BT-3. Recovering the branch and energy

Iteration of (4) with (3) and $Z_M\le\sum_j W_j=1$ gives

$$
 Z_m\le \rho^{\ell-l}+\frac{C}{1-\rho}(8P_8(M)+24\ell/B).
$$

At scale $m$, comparison of $\sqrt{e_j},\sqrt{o_j},\sqrt{e_{j+1}}$ with $\sqrt{W_j/2}$ gives

$$
 (\sqrt{e_j}-\sqrt{o_j})^2+(\sqrt{e_{j+1}}-\sqrt{o_j})^2
 \le (2(e_j-e_{j+1})^2+4d_j^2)/W_j.
$$

Indeed split each difference at the common reference and use $(\sqrt x-\sqrt y)^2\le(x-y)^2/y$ there. Thus the squared square-root gradient of $s_{2m}$ is at most $2R_m+4Z_m$. Coarsening to $s_m$ contracts the distance from a two-step shift, itself at most four times the one-step squared distance. Apply the entropy bound of [MX-4](MIXED.md) at $m/b$ and the endpoint identity in [CH-5](../principia_interferentiae/INCREMENTS.md). The endpoint $h_2(1/B)+(\log m)/B$ is absorbed by the chart error, decreasing $\xi$ below 1 if necessary. Entropy continuity for the median as in PD-1 proves (1). To prove (2) without sacrificing half the exponent, let $D_n=\log n-H(s_n)$ and $\Delta_n=D_{bn}-D_n$. Up to the same right hand side as (1) we have just bounded $\Delta_{m/b}$ directly. For the mean-zero primitive $f$ from CH-3, the fine cell means on a coarse cell of length $1/n$ have oscillation at most $\sum_{i=1}^{b-1}|s_{bn}(bk+i)-1/(bn)|$, since the jumps are exactly these signed differences. Thus

$$
 \|(P_{bn}-P_n)f\|_2^2
 \le \frac1n\|s_{bn}-\operatorname{Unif}_{bn}\|_1^2
 \le \frac{2D_{bn}}n .
$$

Here $P_n$ denotes cell averaging, separate from the bit information. Sum orthogonal increments using CH-3 with $P_1 f=0$ and pay its tail at $M$. This gives
$J\le 1/(2M)+4\sum_{l=1}^\ell b^{1-l}D_{b^l}$.
Insert $D_{b^l}=\sum_{i=1}^l\Delta_{b^{i-1}}$ and sum the geometric series. Since $b\rho>1$ the accumulated last term is $O_b(\rho^\ell)$, proving (2).

**With two offsets the level loss disappears.** For $P_0$ the two laws are $Y,\sigma X$ where $\sigma$ denotes unit shift. Squared square-root distance between either pair is at most four times its Jensen–Shannon divergence, by splitting at the midpoint. Thus each of $X,Y$ differs from its shift in squared distance by at most $8(P_8+P_0)$. Since $s_M=(X+\sigma^{-1}Y)/2$, convexity gives the same bound on its gradient. MX-4 at $M/b$ again supplies the entropy bound. This version uses an extra reading and avoids recursion.

**Controls and boundary.** [bit_probe.py](bit_probe.py) checks the signed stencil and local estimates, with its [receipt](bit_receipt.json). PD-5 and PD-7 give an exact locked atom invisible at offset zero and visible at offset eight. Vanishing at **some** increasing aperture still needs to be proved for the actual shifted bit. A sufficient direct arithmetic estimate is $R_{M_B}=o(1)$ on such a schedule. In fact the reverse implication for the ideal information follows from $\operatorname{KL}\le\chi^2$, giving $P_8\le R_M/4$. Thus the only needed numerator is the difference of two consecutive even hats, normalized by their common output mass.
