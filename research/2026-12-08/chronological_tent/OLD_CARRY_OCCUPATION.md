# How one withheld chronological carry changes occupation

**Comparison law.** On $I_B=[B,2B)$ use the Main XXVII selected rational cofactor $v_n=k_n/H_n$ and completed phase $z_n=\{16^n\pi/16\}$. Fix all future original four-pole injections and anchors. Vary one integer $q\bmod H_B$ uniformly at the starting clock. Every later phase, cofactor and completion shifts by $16^{n-B}q/H_B$ on the circle. The actual source has $q=0$. An integer lift of the offset allows any prescribed finite binary precision for the unwrapped change. Reaching other offsets from clock zero uses a changed earlier history outside the strictly small original forcing contract. This experiment tests the resolving power of a withheld old register. It conditions on all original shell forcing.

## Exact mean and sign on the wider tent

For a lag $h>0$ write $N_h=H_B/\gcd(H_B,16^h-1)$. Variation of $q$ sweeps the gap $t=v_{n+h}-v_n$ across one translated complete $N_h$-grid. This follows since $16$ is a unit on $H_B$. The [order bound](SELECTED_NUMERATOR.md) gives $N_h=\exp(2B+o(B))$ uniformly for $h<B$. A width-$2\epsilon$ tube around *any* moving center fixed before the offset therefore receives probability $2\epsilon+O(1/N_h)$, with absolute error at most $2/N_h$ even with inclusive endpoints.

For the fixed signed tent $K(t)=16(1-16\|t\|)_+-1$, the grid mean retains its exact sign:
$$
 \frac1N\sum_{j=0}^{N-1}K(t+j/N)
 =\frac{256}{N^2}\left[(a-\|Nt\|)_+-a^2\right],
 \qquad a=\|N/16\| .
$$
Here $\|x\|$ is circle distance to zero. Indeed the nonconstant Fourier coefficients of $K$ are $256\sin^2(\pi k/16)/(\pi^2k^2)$ and its mean is zero. Grid averaging keeps exactly the multiples of $N$. The unit-period tent $(a-\|x\|)_+$ has coefficients $\sin^2(\pi ka)/(\pi^2 k^2)$ and mean $a^2$, by convolving interval indicators of length $a$. Absolute convergence justifies substitution at the endpoints. In this experiment $N=N_h$ is odd, hence $a\in\{1,3,5,7\}/16$, so the result lies between $-49/N_h^2$ and $63/N_h^2$.

It follows that on **any fixed ordered-pair mask excluding the diagonal**, the absolute expected signed sum divided by $B^2$ is at most $63/\min_{h<B}N_h^2=\exp(-4B+o(B))$. On the full cloud the exact diagonal contributes $15/B$. All pairs use the same $q$; the argument uses linearity of expectation. On the SP2 tube of radius $h/(B^3W)$, with $W=1+\lfloor\log_2 B\rfloor$, the expected number of ordered pairs over the entire shell is
$$
 \frac{4}{B^3W}\sum_{h=1}^{B-1}(B-h)h
       +O(B^2/\min N_h)
 = \frac{2(1-B^{-2})}{3W}+O(B^2/\min N_h).
$$
Thus *any* one such tube hit anywhere on this shell already restricts the withheld old carry to an $O(1/\log B)$ fraction of its grid, by Markov. For a fixed positive proportion of hits the fraction is $O(1/(B^2\log B))$. These are cardinality bounds on candidate old carries. They assign no prior to the authentic zero-seeded value.

## Exponential scarcity of macroscopic signed occupation

**Paper theorem.** For every fixed $\eta>0$, the probability over the one common offset that the PS-03 fixed far-mask signed energy exceeds $\eta$ is at most $O_\eta(\exp(-c_\eta B))$ for some $c_\eta>0$ and all large $B$. This also holds on the full shell. For the actual PS mask the removed fraction is $o(1)$ by PS-03, and $K$ is bounded. The full energy using raw cofactors differs from that of the corresponding completed orbit uniformly in $q$ by $O(B^{-2}+H_B^{-1})$ by the Lipschitz transport. It suffices to bound the latter.

The kernel has Lipschitz constant 256 and mean zero. If the empirical orbit histogram on a fixed $16^k$-cell radix grid has total variation at most $\gamma$ from the uniform histogram, then
$$
 \left|\iint K(x-y)\,d\mu(x)d\mu(y)\right|
 \le 1024\,16^{-k}+32\gamma .
$$
Replace both draws from each law by their bin endpoints (cost at most $512\,16^{-k}$ per law). Couple each rounded draw to a uniform rounded draw with disagreement probability $\gamma$ and use the range length 16 of $K$. Choose fixed $k$ sufficiently large and fixed $\gamma$ sufficiently small in terms of $\eta$.

Split the $B$ consecutive observations into two consecutive pieces of lengths $L=\lfloor B/2\rfloor$ and $\lceil B/2\rceil$. Each piece's completed starting phase runs across a translate of the same uniform $H_B$-grid, since 16 is invertible modulo $H_B$. For its first $L+k-1$ radix digits, the total variation distance from Haar's independent digit law is at most $16^{L+k-1}/(2H_B)$ by counting each cylinder to within one grid point. This decays exponentially since $\log H_B/B\to2>\frac12\log16$. Under Haar, for each of the $16^k$ words and each starting offset modulo $k$, the indicators of that word on the disjoint $k$-blocks are independent Bernoulli variables of mean $16^{-k}$. A Hoeffding bound (or the elementary exponential-moment bound for a bounded Bernoulli average) and the union bound give probability $O_{k,\gamma}(\exp(-c_{k,\gamma}L))$ that the $k$-word histogram differs by TV more than $\gamma$. For instance require each word's absolute deviation at most $2\gamma/16^k$ on each of $k$ progressions. The two pieces need no independence; the full histogram is their convex combination. This proves the theorem.

**Exponential order is attainable.** Fix $1/4<\theta<2/\log16$ and a small constant $0<\lambda<1/32$. At least $H_B\lambda16^{-\lfloor\theta B\rfloor}-1$ offsets put $z_B+q/H_B$ in $[0,\lambda16^{-\lfloor\theta B\rfloor})$ modulo one. Their first $\lfloor\theta B\rfloor$ completed phases all lie in $[0,\lambda]$. Their internal pairs have $K\ge15-256\lambda$. All remaining pairs have $K\ge-1$. Consequently the full signed sum divided by $B^2$ is at least $(16-256\lambda)\theta^2-1-o(1)$, also on the actual far mask and cofactors up to $o(1)$. For each $\eta$ strictly below $16(2/\log16)^2-1$, appropriate fixed $\theta,\lambda$ therefore give at least an $\exp(-O_\eta(B))$ fraction of offsets with energy exceeding $\eta$ (for a positive $\eta$). These comparisons share the original future forcing and can share any prescribed finite binary precision. They demonstrate the limit of old-carry typicality as an argument on the original source. Each offset for a fixed $B$ also comes from a rational initial displacement with the original forcing at every clock: choose a rational lift $z$ of the prescribed offset phase, and take initial displacement $16^{-B}z$. Rational translation preserves base-16 normality (Wall's theorem, as used in LC-03). Thus these exceptional finite shells are available among comparison orbits with the same eventual normality verdict as the authentic orbit, regardless of that unknown verdict. The offset may depend on $B$. The actual selected cofactor's signed asymptotic occupation remains open.

[Main XXVII fixed-width far mask](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md) · [LC-09/10 prime-birth comparison](../../2026-12-07/principia_talisman_conductor/SELECTION.md) · [Exact controls](selected_numerator_probe.py)
