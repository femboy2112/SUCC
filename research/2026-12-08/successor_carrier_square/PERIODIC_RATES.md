# Periodic seeds with arbitrarily close linear rates

Keep precisely the four-lane forcing and set the initial state to $\xi-\pi/16$. Its completed radix phases are $z_n=\{16^n\xi\}$ and its raw phases are $p_n=z_n-T_n\pmod1$. If the completed orbit is periodic with empirical law $\eta$, the anchored deficit in the [selected divergence calculation](SELECTED_DIVERGENCE.md) obeys

$$
 D_N\longrightarrow \frac16-J(\eta-m),\qquad
 \frac{G(X)}{X}\longrightarrow\frac16-J(\eta-m).
$$

Indeed, for each fixed interior $u$, the binomial clock $K$ modulo the period $P$ tends to the uniform law. Each nonconstant cyclic Fourier coefficient is $(1-u+u e^{2\pi i l/P})^N\to0$. The initial offset $1+K$ permutes the residues. The raw tail error tends to zero in mean since $K\to\infty$ in probability. The bounded continuous Bernoulli kernel permits integration over the original Oily $u$ density. This proves the limit on the same raw instrument used for the selected zero seed.

**An explicit integer family.** Take $\xi_j=1/17^j$ for $j\ge1$ and $q=17^{j-1}$. The order of 16 modulo $17^j$ is $2q$. In detail, 16 reduces to $-1$ modulo 17 and $16^2-1=255$ has 17-adic order one. Expanding $(1+17^a w)^{17}$ with $17\nmid w$ raises the order of its difference from one from $a$ to $a+1$. A further positive power coprime to 17 preserves that order. The orbit is therefore exactly all $2q$ residue classes reducing to $+1$ or $-1$ modulo 17. In turns this is the uniform inverse image of $\{1/17,16/17\}$ under multiplication by $q$. Its Fourier coefficients vanish away from multiples of $q$ and agree at $qh$ with the two-point coefficient at $h$. This gives an exact $q^{-2}$ factor in the Green discrepancy. At $j=1$ the circular distance of the two points is $2/17$, so the limiting dispersion is $(2/17)(15/17)/2=15/289$. Consequently every $j$ gives

$$
 \lim_{X\to\infty}G(X)/X
 =\frac16-\frac{199}{1734\,17^{2(j-1)}}.
$$

All these completions are periodic. They attain linear growth, and their limiting slopes approach $1/6$ arbitrarily closely from below. Each individual rate has a strictly positive deficit. Thus a proof using a universal positive tolerance below $1/6$ would accept an explicit rival with the same forcing.

**The same obstruction survives exact finite word balance.** For any $L\ge1$, repeat cyclically a hexadecimal de Bruijn word of order $L$. Every length-$L$ hexadecimal block occurs once cyclically. Such a word follows by taking an Euler circuit in the directed graph of length-$(L-1)$ strings with shift-and-append edges. The graph is connected with equal in- and out-degrees. Its period $P=16^L$ gives a rational completion. Its orbit occupies each interval $[i/P,(i+1)/P)$ with exactly one point $x_i=(i+\theta_i)/P$. For every such stratified equal-weight law the Bernoulli kernel gives the exact identity

$$
 J(\eta-m)=\frac{1/6+2\operatorname{Var}_i(\theta_i)}{P^2}.
$$

To verify it, use $B_2(\{x-y\})=(x-y)^2-|x-y|+1/6$ on $[0,1]^2$. After sorting, the sum of absolute pair distances is $2\sum_i(2i-P+1)x_i$. Substituting the cell coordinates cancels the linear terms in $\theta_i$; the constant is the uniform-grid energy $1/(6P^2)$, obtained from the ordinary power sums. In this de Bruijn orbit, $\theta_i=\{16^L x_i\}$ is another permutation of the same points. Their variance differs from $1/12$ by $O(1/P)$, for example by coupling to a uniform point in the same cell and using the Lipschitz first two powers. Hence $J=(1/3+O(1/P))/P^2$, with the explicit bounds $1/(6P^2)\le J\le2/(3P^2)$. This periodic family matches *every* length-$L$ block frequency and gives a rate within $2/(3\cdot16^{2L})$ of the target. Its exact persistence across all larger word lengths would require a different theorem.

The [integer probe](periodic_rate_probe.py) checks the order, exact energy and slope for $j=1,2,3$. It also constructs and verifies the first two hexadecimal de Bruijn fixtures and checks their exact variances against the sorted Bernoulli energy. [Receipt](periodic_rate_receipt.json)
