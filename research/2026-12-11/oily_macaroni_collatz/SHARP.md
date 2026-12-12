# A quadratic Hardy estimate up to logarithms

**SH1–SH4 · DISCLOSED / local proof using Tao §7.** With [Z1–Z4](FLUX.md) conventions, either with or without the pins, we obtain
$$
 \boxed{\frac{(1-b)^2}{(1+\log(1/(1-b)))^3}
 \ll\lambda_0(b)\ll(1-b)^2\quad (1/2\le b<1).} \tag{SH1}
$$
Consequently $\lim_{b\uparrow1}\log\lambda_0(b)/\log(1-b)=2$. For $a>1$, $L=\log(1/\lambda)$, $\sigma=1/a+1/(a-1)$, the limiting exterior-charged pinned box law obeys
$$
 \nu_a([0,\lambda])\ll_a
 \lambda^\sigma L^{2/(a-1)}(1+\log L)^{3/(a-1)}
 \quad(\lambda\downarrow0). \tag{SH2}
$$
This improves the logarithmic loss in (Z31). The claim concerns the bottom and the limiting law, respectively. It does not settle the box inverse moment at the critical exponent.

The argument uses **one additional input** beyond Z1–Z4, the positive cancellation majorant of [Tao, §7, especially (7.10)](https://doi.org/10.1017/fmp.2022.8), with the [B1](BRIDGE.md) high-digit proof. It does not need surplus ternary precision or [RT1](TRUNCATION.md). We show why an observable on a short interior segment survives evaluation at a single residue. That permits charging an edge by the reciprocal of a large **real suffix offset**. Removing this charge from the path length estimate would miss a genuine cost.

## SH1. A short observable at large depth

Write $D_q$ for the unconditioned density from Z2 on $G_q$. Take $m\ge .95 q$ with $m\le q$, and $h$ any nonnegative function of at most $C\log(2q)$ consecutive commands **after** the first $m$ in a word of length $q$, with $0\le h\le Cq^C$. Let $D_q^h$ denote the density obtained by multiplying command probabilities by $h$, without renormalization. Then for every $A$,
$$
 \|D_q^h-(\mathbb Eh)D_q\|_1\ll_{A,C} q^{-A}. \tag{SH3}
$$
The first $m$ digits agree exactly by independence in the auxiliary law. It suffices to apply the B1 high-digit argument to both densities, with an explanation for the weighted case.

Specifically, truncate the first $d=\lfloor .84q\rfloor$ letters as in B1, taking $\beta\le q^B$ and $1.63q\le S_d\le 3q$. Choose $B>A+C+4$ to pay the discarded mass even after multiplication by $h$. At each prefix clock $l$ the subdensity has squared $L^2$ norm $O(1+q^B)$ by the numerator injection. For a character outside the first $m$ digits the tail character has conductor exponent $m-d<k\le q-d$ after scaling by $3^d 2^{-l}$. On the independent tail, condition on pair sums among the first $k$ letters, a possible last singleton and all letters beyond $k$. Reveal also the internal choices of the pairs touching the support interval of $h$. The weight is now fixed. The remaining pairs are independently split with the original conditional law. Their white-point tests are unchanged, since these tests use only pair sums. Bound the omitted factors in Tao's **positive majorant** by a loss of $\exp(O_C(\epsilon^3\log(2q)))$, with Tao's fixed small $\epsilon$. Indeed each such factor is at least $\exp(-\epsilon^3)$. This comparison holds pointwise in the pair sums, even when the weight depends on the revealed choices. Taking expectations costs at most an additional $Cq^C$. Equation (7.10) thus still gives arbitrary power savings for this tail Fourier coefficient. Plancherel followed by $L^1\le L^2$, summation over prefix clocks and an arbitrary increase of the saving exponent prove (SH3). No division by $\mathbb E h$ is necessary.

## SH2. Evaluation at one selected root

For fixed large $B_1$ let $\mathcal A_p$ consist of words of length $p$ all of whose initial segments of length $t\le p$ satisfy
$$
 1.8t-B_1\le S_t\le3t+B_1,\qquad \beta_{[1,t]}\le B_1.
$$
For $q\le p/10$, (Z25) gives
$$
 \|\mathcal T_{\mathcal A_p}f\|_\infty\ll (p+1)\|f\|_1 \tag{SH4}
$$
because $3^{1/10}(3/2^{1.8})<1$. Put $t_p=\lfloor p/10000\rfloor$ and
$H_p=\mathcal T_{\mathcal A_p}D_{t_p}$, with $D_0=1$. These densities are uniformly bounded. Indeed, on lifting to the same group, prefix closure gives
$$
 H_{p+1}-H_p\le \mathcal T_{\mathcal A_p}(D_{1+t_{p+1}}-D_{t_p}).
$$
The right side is $O_A(p^{-A})$ in sup norm for large $p$, by (SH4) and (Z26) with a larger exponent. The finitely many initial terms are bounded. Summing the one-sided inequalities proves the bound. Similarly $\|\mathcal T_{\mathcal A_p}D_q\|_\infty\ll 1$ if $p/20000\le q\le p/10$, by a single comparison with $H_p$.

Let $n\ge d+k$, $1\le k\le C\log(2d)$, and let $h$ depend on commands $d+1,\ldots,d+k$, with $0\le h\le C d^C$. For $d$ large, uniformly in $n$ and in the actual root $y$,
$$
 \boxed{\sum_{\substack{w\in\mathcal A_n\\ \beta_w\equiv y\bmod3^n}}
        \omega_w h(w)
   \ll_C \mathbb Eh + O_{A,C}(d^{-A}).} \tag{SH5}
$$
The implied constants also allow the fixed $B_1$. Here and below the expectation uses only the auxiliary geometric commands.

To see the role of the distance from the root, write $l_0=d+k$. If $n\ge l_0+t_{l_0}$, let $l$ be largest with $l+t_l\le n$. Relax restrictions beyond $l$ to bound the left side by $\mathcal T_{\mathcal A_l}^h D_{n-l}(y)$, where the superscript multiplies each prefix contribution by $h$. All shorter densities here are lifted when needed. Replacing $n-l$ by $t_l$ costs $O_{A,C}(l^{-A})$ by (SH4), (Z26) and $h\ll_C l^C$. Telescope down to $l_0$ by the preceding one-sided inequality with the same weight, which is fixed by every prefix in this range. The summed error is $O_{A,C}(d^{-A})$ after increasing the saving. If $n<l_0+t_{l_0}$, simply relax restrictions beyond $l_0$. In either case the remaining upper bound is
$$
 \mathcal T_{\mathcal A_{l_0}}^h D_t(y),\qquad 0\le t\le t_{l_0}.
$$
Take $m=\lfloor d/100\rfloor$, $p=d-m$, $q=m+k+t$. Ignore all tests after $p$. The displayed quantity is at most $\mathcal T_{\mathcal A_p}D_q^h(y)$ where $h$ acts after the first $m$ tail commands. For large $d$, $m\ge .95q$ and $p/20000\le q\le p/10$. Use (SH3) with (SH4) and the bounded unweighted estimate to get (SH5). For $h=1$ the same unweighted telescoping shows the sum is bounded at every length, including small ones, by taking $l$ largest with $l+t_l\le n$.

## SH3. Paying for long offsets in the path length

Strengthen the block tests in Z2 by requiring, in block $j$, **every** consecutive subword of length $t\ge C_0\log(2j)$ to have clock in $[1.9t,2.1t]$. Failure costs $O(j^{-4})$ by exponential moments at a small fixed tilt and a union over at most $j^2$ subwords, for $C_0$ large. The all-2 word passes. Thus Z2 through (Z28) still holds with adjusted constants. Keep the same notation $\mathcal P_y$ and take $n=Q_j$ as in Z3, choosing the fixed $A_0$ there sufficiently large. Every such word is in $\mathcal A_n$ for some fixed $B_1$. A whole-block prefix has bounded offset and linear clock as in Z2. An incomplete last block indexed by $i$ adds at most $2.1i$ to the clock at a position of order $i^2$ and contributes at most $\rho^{d_i}i^6$ to the offset. Indeed its initial segment has no larger offset than that entire block. The single bounded leading command is absorbed in the constants.

Set $K=\lceil C_2\log(2n)\rceil$, with $C_2$ large. Every subword of these paths of length $r\ge K$ has clock in $[1.8r,3r]$, and every shorter one has clock $O(K)$. To check this, split into whole blocks and at most two partial ones, treating the single leading command separately. A partial block too short for its test has length $O(\log(2n))$ and clock $O(\log(2n))$, by extending inside its block to the test length or using the whole block when shorter. Increase $C_2$ to absorb the two errors and the bounded leading command. In particular on any suffix $s$, its initial multiplier at length $r\ge K$ is at most $\theta^r$, $\theta=3/2^{1.8}<1$. Shorter multipliers are at most $(3/2)^K$, so every $\beta_s$ grows at most polynomially in $n$.

For each command $i$ let $s_i$ denote the suffix **after** that command, and set $R_i=1+\beta_{s_i}$. We claim
$$
 \sup_y \sum_{w\in\mathcal P_y}\omega_w
       \sum_{i=1}^n e_i R_i \ll n\log(2n). \tag{SH6}
$$
For $i\le 2n^{1/10}$ use a deterministic bound $\beta_{s_i}\ll(i+1)^6$. Indeed a suffix starting in block $r$ begins with offset at most $r^6$ and multiplier at most $3r^6$ in its partial block. All subsequent blocks together have offset at most
$\sum_{l>r}l^6\rho^{d_l-d_{r+1}}\ll (r+1)^6$ by geometric decay. Here $r\ll\sqrt{i+1}$, and shortening at the far end only lowers the offset. The total early cost is $O(n^{7/10}K)$ since $e_i\ll K$ and the unweighted row is bounded by SH2.

For later $i$, expand $\beta_{s_i}$ as one third the sum of its initial multipliers. Terms of length $r\ge K$ sum to $O(\theta^K)$, so their total cost is $O(nK\theta^K)$. For each $0\le r<K$ with $i+r\le n$, apply (SH5) at $d=i-1$ to
$$
 h=\min(e_i,C_3 K)\,\omega_{[i+1,i+r]} .
$$
The interval is empty at $r=0$, accounting for the constant term in $R_i$. Choose $C_3$ so the cutoff never changes a retained command. This weight depends on $O(\log(2d))$ consecutive coordinates and is bounded polynomially in $d$ since $d\ge n^{1/10}$. Its expectation is at most 2 by independence in the auxiliary law and $\mathbb E(3\cdot2^{-e})=1$. The contribution per pair $i,r$ is therefore uniformly bounded at the actual root, proving (SH6). Using the unconditioned expectation without (SH5) would leave this step open.

## SH4. Edge congestion and conclusion

For each fixed suffix length $t\le n$ and odd unit $u$ we need
$$
 \sum_s \frac{\omega_s}{1+\beta_s}\ll K^2, \tag{SH7}
$$
over distinct compatible suffix words at $u$ obeying the subword restrictions from SH3. Include the empty suffix when $t=0$. To prove this, first restrict to $1+\beta_s\le R$ with $R\ge1$. For each $p\le t$, enlarge to the family $\mathcal C_p$ of prefixes satisfying $1+\beta\le R$, with clock at most $C_4 K$ on every initial segment shorter than $K$ and in $[1.8j,3j]$ on every initial segment of length $j\ge K$. This family is prefix closed, and $C_4$ may be chosen independently of $n$.

If $t<K$, (Z25) at precision zero gives $\mathcal T_{\mathcal C_t}1\ll KR$, since there are $O(K)$ totals and $\omega\le3\beta$ for nonempty words. If $p\ge K$, the associated kernel on tails of precision $q\le p/10$ costs $O(pR)$ by (Z25) since $\omega\le\theta^p$. Thus $\mathcal T_{\mathcal C_K}D_{t_K}\ll KR$, with $t_p=\lfloor p/10000\rfloor$ as in SH2. Repeat the one-sided telescope of SH2 starting at $K$ with error $O_A(Rp^{-A})$. For $t\ge K+t_K$ cut at the largest $p$ with $p+t_p\le t$ and compare $D_{t-p}$ with $D_{t_p}$ as before. For $K\le t<K+t_K$ use (Z25) at zero directly. In all cases the unweighted sum of compatible multipliers with $1+\beta_s\le R$ is $\ll KR$. Summing over dyadic bins for $1+\beta_s$ gives (SH7), since the polynomial bound in SH3 gives $O(K)$ bins. The estimate remains true with $\omega_s^b$ in the numerator because $\omega_s^{b-1}\le2^{3n(1-b)}$ is bounded for the choice of $n$.

Repeat the endpoint averaging in Z3 with $p_y(w)=\omega_w^b/Z_y$ and $Z_y\ge4$. Use Cauchy–Schwarz with weight $R_i$ on every shortened edge of command $i$. Averaging over the paths **before squaring** gives
$$
 |f(y)-Pf(y)|^2
 \le \left(\sum_w p_y(w)\sum_i e_i R_i\right)
      \left(\sum_w p_y(w)\sum_i
           \sum_{x\text{ a source in command }i}
           \frac{|f(x)-f(Tx)|^2}{R_i}\right).
$$
The first factor is $O(nK)$ by (SH6) and $\omega_w^{b-1}\le2^{3n(1-b)}$. Sum the second factor against $y^{-b}$ over roots. At a given command slot the odd source fixes the root and prefix through that command. For an even source $2^l u$ the odd part fixes the root and prefix through the preceding command, then sum over exponents $e\ge l+1$ exactly as in Z3. In each case the remaining sum over compatible suffixes is $O(K^2)$ by (SH7) because the divisor is precisely $1+\beta_s$. Thus the second factor costs $O(nK^2) E_b(f)$ after summation. Every edge is counted with multiplicity. The contraction $\|P\|\le1/2$ on odd units and [I1](INVERSE.md) on the other labels give
$$
 \|f\|_b^2\ll n^2 K^3 E_b(f).
$$
Since $n\asymp(1-b)^{-1}$, the opposite inequality for the bottom in Z4 proves (SH1). Substituting (SH1) into I3 with $b=1-1/L$ gives (SH2) just as in Z4.

**Scope and falsifiers.** The averaging in this Cauchy–Schwarz step is essential. A single exceptional path need not have a small weighted length. The suffix alone does not determine the root, and the terminal letter must still be dropped as in Z2. The proof needs position-specific mixing for bounded polynomial weights on logarithmically many consecutive letters. No bound uniform over arbitrary weights of an entire path is claimed. Whether all three logarithms can be removed remains open here.
