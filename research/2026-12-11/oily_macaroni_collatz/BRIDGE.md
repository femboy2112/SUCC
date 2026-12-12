# The joint law beyond the usual conductor

**B1–B3, B5 · proof draft.** The target is a lower bound at a specified integer, with both a real clock and an extra ternary mark on the distant ancestor. We will need simultaneous control for many alternative beginnings of the inverse word. A separate absolute error for each beginning could cost exponentially much. This file proves a summed error estimate at a single residue. [O1](OCCUPANCY.md) converts it to counts of integers.

## Conventions and provenance

Write $G_q=\mathbb Z/3^q$. Densities on it use normalized Haar measure, clock variables use counting measure. A lift from $G_m$ to $G_q$ repeats the density, distributing each atom equally among its lifts. Write $P_m$ for averaging onto that subspace. All norms below on joint densities include the clock unless a clock value is fixed.

In **inverse order**, for $w=(e_1,\ldots,e_n)$ of positive integers set

$$
 S_i=\sum_{j\le i}e_j,\qquad
 \beta_w=\sum_{i=1}^n3^{i-1}2^{-S_i},\qquad
 \omega_w=3^n2^{-S_n}.
$$

Thus $\beta_{wv}=\beta_w+\omega_w\beta_v$. The inverse step on an odd positive target $y$ sends it to $(2^e y-1)/3$ if this is integral. It then gives a positive odd integer whose accelerated odd successor is $y$. Induct on $n$ to see that a word is legal precisely for $y\equiv\beta_w\bmod 3^n$. Reduction modulo 3 pays for its first step and division by 3 leaves the next condition. Its output $z$ satisfies $y=\beta_w+\omega_w z$, so an extra mark $z\equiv c\bmod 3^r$ is precisely

$$
 y\equiv\beta_w+3^n2^{-S_n}c\pmod {3^{n+r}}. \tag{B0}
$$

At fixed length and clock, $2^{S_n}\beta_w$ determines the word. Subtract $3^{n-1}$ and take the binary valuation to recover $e_n$ for $n>1$, divide it out and recurse. The last unknown comes from the clock.

We use iid exponents with mass $2^{-e}$ **only to count words**. No independence for a selected positive orbit is postulated. The main analytic input below is [Tao, §7, especially (7.4)–(7.10) in the arXiv version](https://arxiv.org/pdf/1909.03562#page=34), [published paper](https://doi.org/10.1017/fmp.2022.8). In particular we use his positive majorant, stronger for this purpose than the conclusion about a single Fourier coefficient. Compare the prior joint-clock smoothing and inverse counting arguments in [Research Station 5](https://rstation.ai/problems/collatz/papers/5) and [10 v3](https://rstation.ai/problems/collatz/papers/10/v3), and [Petojević–Tamura](https://arxiv.org/abs/2611.39424) for progressions. We take no theorem from those manuscripts. The distinctions to check here are surplus conductor, a sum of **absolute** prefix errors evaluated at one moving centre, and simultaneous real and congruence localization. No priority claim.

The main statements hold for every fixed $A$ with $0\le r\le A\log_2(2n)$. We spell out separately how to use the [extended renewal argument](TRUNCATION.md) for $r\le n^{1-\epsilon}$ with fixed $0<\epsilon<1$. All constants may depend on the fixed parameters. None of the logarithmic-range proofs needs this extension.

## B1. Joint smoothing

Let $D_{n,q}$ denote the joint density of $(S_n,\beta_w\bmod 3^q)$, $q=n+r$. For every $D>0$ and $1\le m\le n$,

$$
 \|(I-P_m)D_{n,q}\|_1\ll_{A,D} m^{-D}. \tag{B1}
$$

**Tail cancellation with a clock.** Write $\chi$ for a primitive character at precision $k$. For a word of length $t$, $k\asymp t$ and $k\le t+A'\log_2(2t)$,

$$
 \sup_{|g|\le1}\left|\mathbb E\,g(S_t)\chi(\beta_w)\right|\ll_{A',D} t^{-D}.
$$

For $t=k$ condition on the adjacent pair sums and any last singleton. The multiplier $g$ is fixed, and the absolute conditional expectation is bounded by Tao's product of white-point factors. Specifically for pair $j$ of total 3, putting $l=S_{2j}$, the two possible contributions are $5$ or $7$ times $3^{2j-2}2^{-l}$. Later contributions do not change. A white pair of that total gives the saving $\exp(-\varepsilon^3)$ of Lemma 7.2. All other pairs cost at most 1. Average using Proposition 7.3. For $t>k$ condition first on the exponents after $k$, invisible to the character. For $t<k$ append $k-t$ independent exponents **to the positive majorant only**. For all retained full pairs the white test is identical, using the same conductor $k$. The ratio between the shortened product and the full one is at most $\exp(\varepsilon^3(k-t+1))$, polynomial here. This calculation does not pad or condition the actual affine offset. For the power range use RT1–RT2 in place of this last comparison, with a smaller fixed $\epsilon$ if necessary.

**High digits.** First take $m\ge .95 n$ and set $d=\lfloor .84 n\rfloor$. Restrict the first $d$ letters to $1.63n\le S_d\le3n$ and $\beta_{[1,d]}\le n^B$. The removed mass is exponentially small plus $O(n^{1-B})$ by exponential moments of the geometric law and $\mathbb E\beta_{[1,d]}=d/3$. Choose $B>D+3$. On a fixed prefix clock $l$ the numerator lies in $[0,2^l n^B]$ and is injective there. Thus each residue has subprobability at most $2^{-l}+n^B3^{-q}$. The density has squared $L^2$ norm at most $3^q2^{-l}+n^B\ll 1+n^B$ because $q=n+o(n)$ and $1.63>\log_2 3$.

Fix also the final clock $s$. We now have a convolution of this submeasure and the independent tail at clock $s-l$ dilated by $3^d2^{-l}$. Every frequency removed by $P_m$ has tail conductor exponent $k$ with $m-d<k\le q-d$. Hence $k\asymp n-d$, and the tail multiplier is smaller than any inverse power of $n$ by the preceding estimate with an indicator for $g$. Plancherel bounds the $L^2$ error, hence the $L^1$ error, by this saving times $O(1+n^{B/2})$. Sum over $l$ and $s\le3n$ at polynomial cost. The remaining $s$ cost exponentially little in total, including after projection. We have used submeasures throughout, so there is no division by a small clock probability.

**Lower digits.** First go down to $n$, then telescope from $j=n$ to $m+1$. At precision $j$ only the first $j$ letters affect $\beta$. Convolution in the clock coordinate with the independent remaining sum contracts $L^1$. Apply the high-digit proof with length $j$, $r=0$, precision $j-1$ and exponent $D+2$, increasing the constant for bounded $j$. Sum to obtain (B1).

## B2. From a mean estimate to a positive cylinder

Take block lengths $b_i=i^P$ with $P=1$ in the logarithmic case. For the extension take an integer $P$ with $P/(P+1)>1-\epsilon$. Put $d_j=\sum_{i<j} b_i$, $Q_j=d_j+b_j$. Accept a block of length $b$ when its clock lies in $[1.9b,2.1b]$. Let $\Gamma_j$ be the words of length $d_j$ with every block accepted. The product probability of all these tests is bounded below by $p_*>0$ because the rejection probabilities are summable by Chernoff and the all-2 word always passes.

Write $\rho=3/2^{1.9}<1$. Every such prefix has $\omega\le\rho^{d_j}$ and $\beta\le B_0=\sum_{i\ge1}2^{b_i}\rho^{d_i}<\infty$ since any block of length $b$ has offset $\le 2^b$. If the final unrestricted block has length $t\le b_j+b_{j+1}$, its additional contribution is at most $\rho^{d_j}2^t$. Fix a finite $B$ bounding the whole offset for all these possibilities. Truncation after any $d_i$ with $i\le j$ changes it by $O(\exp(-c d_i))$ by the same summation.

For a prefix $w\in\Gamma_j$ of clock $l$, its weighted pushforward sends a tail density $f$ on $G_q$ to

$$
 (\mathcal T_w f)(y)=
 {\bf1}_{y=\beta_w\bmod 3^{d_j}}\ \omega_w
 f\left(2^l(y-\beta_w)/3^{d_j}\bmod 3^q\right)
 \quad(y\in G_{d_j+q}).
$$

The factor is $3^{d_j}$ times its probability. With $q=O(b_j+b_{j+1})$, uniformly for each $l,y$,

$$
 \sum_{w\in\Gamma_j:S_{d_j}=l}|\mathcal T_w f(y)|
 \le (B+3^q\rho^{d_j})\|f\|_1\ll 1\cdot\|f\|_1. \tag{B2}
$$

Indeed choose an integer representative $M$ of $y$. The contributing $(M-\beta_w)/\omega_w$ are distinct integers in an interval of length $B/\omega_w$. Each residue occurs at most $1+B/(3^q\omega_w)$ times. This is the real-place input that makes the argument pointwise, even with absolute values **inside** the sum.

Let $g_j$ be the marginal density of $\beta\bmod 3^{Q_j}$ with first $d_j$ letters restricted to $\Gamma_j$ and last $b_j$ letters unrestricted. Then

$$
 \|g_{j+1}-g_j^\uparrow\|_\infty\ll_D j^{-D}.
$$

After each prefix of length $d_j$ the local change is from the lift of the unrestricted $b_j$-letter marginal to the $b_j+b_{j+1}$ marginal with block $j$ accepted. Its $L^1$ cost is $O_D(b_j^{-D})+O(e^{-c b_j})$ by (B1) and the rejection probability. Transport by (B2) and sum over $O(1+d_j)$ clock values, increasing $D$ as needed. Choose $J$ large enough that the tail of these bounds is below $p_*/2$. Since $g_J$ has mean at least $p_*$, some residue $a_0\bmod 3^{Q_J}$ has

$$
 g_i(a)\ge p_*/2\quad(i\ge J,\ a\equiv a_0\bmod 3^{Q_J}). \tag{B3}
$$

It is a unit since every offset is a unit. All the $g_i$ have uniformly bounded supremum by the summable increments.

## B3. The real clock and many moving offsets

Put $j_*=\max\{j:Q_j\le n\}$. Take $i\asymp n^{1/(5(P+1))}$ integral, so $Q_i=O(n^{1/5})$. For $p\in\Gamma_i$ let $g_{i,p}$ denote the part of $g_i$ with that prefix. Let $F_p(s,y)$ be the joint density at $(s,y)\in\mathbb Z\times G_{n+r}$ with the same prefix, first $d_{j_*}$ letters restricted to $\Gamma_{j_*}$, and remaining letters unrestricted. Put $\pi_n(s)=2^{-s}\binom{s-1}{n-1}$ on $s\ge n$ and zero otherwise. For fixed $C$, uniformly in $|s-2n|\le C\sqrt n$ and all $y$,

$$
 \boxed{\displaystyle\sum_{p\in\Gamma_i}
 |F_p(s,y)-\pi_n(s)g_{i,p}(y\bmod 3^{Q_i})|
 \ll_C n^{-1/6}\pi_n(s).} \tag{B4}
$$

**Proof.** For each stage $i\le j\le j_*$ keep the full clock $S_n=s$ but restrict only the blocks before $j$ and observe the offset at precision $Q_j$. Lift to common precision. Between consecutive stages the local change after $d_j$ has the same two sources as in B2, now retaining the local joint clock of $b_j+b_{j+1}$ letters. The marginal at precision $b_j$ is exactly the earlier one with the extra clock added independently. Convolution with any remaining clock contracts the summed norm. At the final stage extend the local length to $t=n-d_{j_*}\in[b_{j_*},b_{j_*}+b_{j_*+1})$, observing precision $t+r$ instead of $b_{j_*}$. Apply (B1) again, since $r=O_A(\log(2t))$ or $r\le t^{1-\epsilon'}$ for some $\epsilon'>0$ by the choice of $P$. This also ensures the precision condition in (B2).

At fixed prefix clock $l$, the local error function at remaining clock $s-l$ is identical for every allowed prefix of that clock. In taking the sum of absolute errors over $p$, bound each by the sum over its extensions $w$ **before** applying (B2). Each $w$ is then counted once. The bound at stage $j$ is $O_D(j^{-D})$, including the polynomial cost for $l$. Thus the final joint density differs from the lifted stage $i$ by $O_D(i^{-D})$ in the displayed summed norm, uniformly in $y,s$.

At stage $i$, only $Q_i$ letters are visible. A word with clock $u$ contributes its marginal weight times $\pi_{n-Q_i}(s-u)$. For $u\le n^{3/10}$ this factor is $\pi_n(s)(1+O_C(n^{-1/5}))$. Indeed Stirling on the central range gives
$\pi_N(2N+v)=(4\pi N)^{-1/2}\exp(-v^2/(4N))(1+O_C(N^{-1/2}))$ for $|v|\le(C+1)\sqrt N$. The change in the exponent is $O_C(n^{-1/5})$. Larger $u$ cost at most $3^{Q_i}O(\exp(-c n^{3/10}))$ in the summed density by exponential moments. Now use the uniform bound on $g_i$ and choose $D$ large. This proves (B4) with room to spare.

**Crucible.** One cannot prescribe a different high residue for each prefix from (B4). In O1, only a bounded number of clocks occur at a fixed length, with one residue per clock. We cannot replace the joint estimate by marginal mixing, or infer that the actual forward journal has a typical clock. [Finite tests](bridge.json) include wrong signs, wrong conductor, and distinct clocks over the same residue. The next test is to remove the sublinear surplus restriction. The above fixed-clock proof must eventually fail since there are only $\binom{s-1}{n-1}$ possible words. At $s=2n$ this is already $o(3^{n+r})$ when $r\ge(2/\log_2 3-1)n$.

## B5. Linear extra precision via RT4

**Separate strengthening using [LINEAR](LINEAR.md).** The high-digit proof of B1 works without any change to the splitting point when $r\le .02n$. Indeed $1.02\log_2 3<1.63$ pays for the fixed-clock prefix, and $.18\log_2 3<.32$ pays for the tail of length $.16n+O(1)$ by RT4, using the ordinary bound when the reduced precision is smaller than the tail length. The same telescope gives (B1) with arbitrary power saving. This use of the Subspace Theorem has no effective onset here.

For (B4) take $r\le .0008n$ and $b_i=\lceil1.05^i\rceil$. Now $b_j/d_j\to .05$, $Q_j/d_j\to1.05$, and $n/d_{j_*}\le 1.103$ eventually. In particular $t=n-d_{j_*}\ge .046 n$ eventually, so $r\le .02t$. At (B2) we only require $q\le b_j+b_{j+1}+.001d_j$ locally, hence $q/d_j<.11$ eventually. The transport cost is bounded because $.11\log_2 3<1.9-\log_2 3$. The same inequality controls the tail of the offset sum, even with $2^{b_j+b_{j+1}}$. Rejection probabilities still sum. In B2–3 sum errors $O_D(b_j^{-D})$ after absorbing $O(d_j+1)$ clocks by increasing $D$. These errors are geometric in $j$. Choose $i$ with $Q_i\asymp n^{1/5}$, giving arbitrary inverse powers of $n$ for the error from stages $j\ge i$. The short initial clock approximation is unchanged. The same $i$ suffices throughout any fixed comparable range of $n$.

Two consequences with deliberately conservative constants follow.

* [O1](OCCUPANCY.md) holds for $m+r\le .001 L$. In that argument $L'/L$ is between $.998$ and $1.002$ eventually, so $n>2L$ and $h+r\le .0008n$. Choose $i$ by $Q_i\asymp L^{1/5}$.
* [V1](TRANSFER.md) holds for $m+r\le .0001L$. After removing the binary mark, $h_0+r\le .0001L\le .02n$ in V2. The starting log scale is now within $.0002L$ of $L$ after the small-valuation reduction, still within the tolerance of V3, also across the $1.005$ comparison. The other estimates there use only these numerical inequalities. At the initial count, $3^R\le2^{.0002L}$ is harmless. In particular even prescribed polynomial-size moduli are allowed.

This does not allow specifying the full binary journal through descent. In O1 the diagonal $3^{h+r}$ price and the factor $3^h$ in $Y$ cancel exactly. Missing either would change the cell count exponentially.
