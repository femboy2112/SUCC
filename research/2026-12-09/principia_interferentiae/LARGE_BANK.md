# A prime bank with positive limiting mass

**AR-4. PROVED LOCAL.** [AR-3](ARITHMETIC.md) gains a power on the classical-size old bank, where even the crude absolute bound tends to zero. Here is a range in which that crude bound stays separated from zero. The gain now changes the limiting conclusion of the estimate. Only the terminal denominator is calibrated in this polynomial. Requiring all intermediate denominators, as in [O1](OBSTRUCTION.md), would change the local comparison laws.

## A wider set of actual source primes

Use the notation of AR-3 and $N=2B+1$. Admit every prime $p>B^{2/3}$ activated by $B$ and still in the denominator of $R_N$. Remove $p\mid\ell$ to define the active bank $\mathcal A$. As before $\ell=h(16^d-1)$ or $\ell=h$. Allow $1\le |h|,d\le B^C$ for any fixed $C$. The claim concerns the coefficient bound, independently of whether CM-05's transport is useful at those lags. For all sufficiently large $B$, every prime in this bank has depth one since $p^2>8N$.

Uniformly over this range,

$$
 M=\sum_{p\in\mathcal A}\frac1{p-1}\longrightarrow\log(3/2),
 \qquad
 \sum_{S\subsetneq\mathcal A}|C_S|\ll B^{-c}
 \quad\text{for some }c>0. \tag{9}
$$

This holds for every tape of modulus at most one, including the original CM product. It requires no uncharged average over the selected numerator.

**Mass proof.** Every prime $B^{2/3}<p\le B$ is born by $B$ for large $B$ by [OR-02](../principia_originis/ORIGIN_ACTION.md). Primes between $B$ and $8B$ have reciprocal mass $O(1/\log B)$. For the lower band use the quantitative denominator loss [Europa Weyl (3)](../../2026-11-04/europa_weyl/primal/PRIME_LAYERS.md) at $N$. The total log of the missing primes is $O(B^{2/3})$. The factor 15 does not affect these primes. Thus the missing reciprocal mass is $O(1/\log B)$ even at the stated endpoint.

The log mass of primes up to $8B$ dividing $16^d-1$ is $O(B^{1/2+o(1)})$ uniformly for polynomial $d$. Indeed for each order $u\mid d$ their product divides $16^u-1$ and each is $1\bmod u$, giving the smaller of $u\log16$ and $(1+8B/u)\log(8B)$ as a log bound. Split at $\sqrt B$ and use the $B^{o(1)}$ divisor bound. For the latter, given any $\epsilon>0$, bound $a+1\le 2^a\le p^{\epsilon a}$ for all large primes, absorbing $\sup_{a\ge0}(a+1)p^{-\epsilon a}$ for the finitely many others. The additional log mass from $h$ is $O_C(\log B)$. Thus removing all resonances also costs $o(1)$ reciprocal mass. Partial summation of the prime number theorem on $[B^{2/3},B]$ gives $\int_{B^{2/3}}^B dt/(t\log t)+o(1)=\log(3/2)+o(1)$. Replacing $1/p$ by $1/(p-1)$ costs $O(B^{-2/3})$ by summing over integers.

**Cancellation proof.** Split off orders below $B^{1/4}$. The product argument of OR-02 bounds their total prime log mass by $O(B^{1/2})$, hence their total weight is $O(B^{-1/6}/\log B)$. On the remaining bank, use AR-1 with $\gamma=1/4$, $k=2$ and $\lambda=1$. In that proof replace $B<m$ by $B^{2/3}<m$. The upper bound on $m$ and the fiber condition are unchanged. The saving $m^{-\eta}$ is still at most $B^{-2\eta/3}$. Thus $\mu\ll B^{-c_0}$ for some fixed $c_0>0$. Since $M=O(1)$, $w_*=O(B^{-2/3})$ and $s_2\le w_* M$, AR-3 (5) saves a power. Restore the low orders by its polynomial norm argument, replacing their factors temporarily by $z_p$ and paying $O(B^{-1/6}/\log B)$ to undo the replacements. This proves (9).

## A uniform response law, including hostile choices of coordinates

The inherited unsigned bound for proper coefficients on this enlarged bank is

$$
 \prod_p(1+2w_p)-\prod_p(1+w_p)
 \longrightarrow (3/2)^2-3/2=3/4.
$$

This is the limit of an upper bound, with no asserted lower bound on the actual coefficients. The new estimate gives, on the whole complex unit polydisc,

$$
 \sup_{|z_p|\le1}
 \left|G(z)-(\mathbb E a_n)\prod_{p\in\mathcal A} z_p\right|
 \le 2\sum_{S\subsetneq\mathcal A}|C_S|=O(B^{-c}). \tag{10}
$$

Expand and use $G(1)=\mathbb E a_n$. This includes choices of which sites to disclose made after seeing the full tape. For example, if any one active variable is set to zero, the comparison mean is power-small. If every variable is $e^{-x/|\mathcal A|}$ for $x\ge0$, the response is $e^{-x}\mathbb E a_n+O(B^{-c})$, uniformly in $x$. Real settings in $[0,1]$ are the comparison probabilities of NO-08. General complex arguments only evaluate a polynomial.

The sharp limitation is visible at $z=\mathbf 1$. The identity retains exactly the amplitude that has to be bounded. For $a_n=1$ it is one, and (10) holds just as well. Active variables must be specified after removing resonances. With an inactive variable left in the product, setting it to zero could appear to predict cancellation although the actual polynomial is independent of it. No estimate here allows exchanging the literal root for a comparison in which even one coordinate has been averaged away.
