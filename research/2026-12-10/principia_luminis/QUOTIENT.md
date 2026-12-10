# The quantity left after sorting the carrier

## L1 · Two registers on one causal history — PROVED LOCAL

All clocks below start at the literal zero seed. Each finite calculation uses rational arithmetic. Probabilities at stage $N$ mean a uniformly sampled index $1\le n\le N$ from this **one** history. No random seed, ensemble of Galois embeddings or resampling of inverse branches enters the proofs. Use natural logarithms.

Let $b=16$, $\alpha=15\pi/16$, $X_n=b^n\alpha$, and

$$
R_0=0,\qquad R_n=b R_{n-1}+g(n),\qquad
g(n)=15\left(\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}\right).
$$

By the [BBP formula](https://www.experimentalmath.info/bbp-codes/bbp-alg.pdf) we have $X_n=R_n+\epsilon_n$. Writing $d=8n$ gives
$g(n)=90/((d-7)(d-4))+60/((d-7)(d-3))+75/((d-7)(d-2))$.
Summing the remaining geometric weights gives $0<\epsilon_n\le15/((8n+1)(8n+2))=:\tau_n$. This comparison is used in the proof only.

For $k\ge1$, $M=16^k$, let $[\,\cdot\,]_M$ reduce an odd-denominator rational using modular inversion. Set

$$
m_n=\lfloor R_n+1/2\rfloor,\quad z_n=R_n-m_n,\quad
F_k=[R_n]_M,\quad W_k=[z_n]_M,\quad A_k=[m_n]_M=F_k-W_k\pmod M.
$$

$F_k$ is the forced clock, $W_k$ the winding of the centered real remainder read at the binary place. $A_k$ uses the **same** integer in the real and binary coordinates. These are ordinary finite registers. Four bits per observed symbol below do not bound the cost of computing $z_n$.

The clock law extends [IF-02](../../2026-12-09/operation_causal_vacuum/INTERFERENTIA.md). In reduced or unreduced form

$$
g(n)=\frac{15(120n^2-89n+16)}{(2n-1)(4n-1)(8n-7)(8n-3)} .
$$

Its numerator is $n$ and denominator $1$ as polynomials modulo two. In the cross difference for $g(n)-g(m)$ the quotient of the numerator by $n-m$ is therefore an odd polynomial value (reduce the polynomial identity modulo two). The denominators are odd for every integer input. For $n\ge k$,

$$
F_k(n)=\left[\sum_{i=0}^{k-1}16^i g(n-i)\right]_M .
$$

The first term preserves the exact 2-adic valuation of differences, and every later difference has strictly larger valuation. The sum induces a permutation of $n\bmod M$, compatible under reduction. In particular $F_1(n)=[n/(5(2n+1))]_{16}$ by reducing the displayed rational at integer inputs. Every fixed clock is asymptotically uniform. Its entire time evolution at fixed depth is periodic after startup.

**Finite same-forcing control.** Fix any horizon $H\ge K\ge1$. Choose an odd integer $q>4\cdot16^{H+K}$, let $a$ be a nearest integer to $-q\alpha/16^K$, and change the initial seed to $s=16^K a/q$. Then $|s+\alpha|\le16^K/(2q)$, so for $1\le n\le H$ the new state $R_n+16^n s$ lies within $1/8+\tau_1<1/2$ of zero. All its centered integers vanish. Its $F_k$ are unchanged for $k\le K$ and $W_k=F_k$ there. The control keeps the rational recurrence but uses privileged data to change the seed and pays a growing denominator. It blocks a finite estimate based solely on those clock labels. A different seed for every horizon is not one infinite trajectory. The fixed comparison $W_k=F_k$ below is an abstract compatible register lock, distinct from this finite control and from [CVL-01's reverse lock](../principia_circuitus_vacui/THEOREMS.md).

## L2 · The entire entropy deficit goes into shared information — PROVED LOCAL

Let $d_n$ be the ordinary $n$th hexadecimal digit of $\alpha$ after the point. Use the terminating convention at ties. Sample its two-sided window about $n$ together with the compatible clock $n\in\mathbb Z_2$, padding nonexistent early digits arbitrarily. Pass to any simultaneous subsequential limit of the empirical measures as $N\to\infty$ in the compact product. All fixed cylinders converge there. The law is stationary for digit shift and clock addition by one, by telescoping. Its clock is Haar. Denote its digit entropy rate by $h=\lim_k H(d_1,\ldots,d_k)/k$, which exists by subadditivity. This is an empirical process entropy, not algorithmic randomness of a computable number.

**Seam lemma.** The true integer $m_n^*=\lfloor X_n+1/2\rfloor$ can disagree with $m_n$ only if $\{X_n\}\in[1/2,1/2+\tau_n]$. In $B\le n<2B$ a hit forces $\{X_{n+s}\}\le16^s\tau_B<1/2$ for $1\le s\le\lfloor\log_{16}(1/(4\tau_B))\rfloor$. Thus at most $O(B/\log B)$ clocks disagree in such a shell, a zero-density set in prefixes. The same exceptional indices work simultaneously at every depth. In any limit, with $D_k$ the conventional last $k$ digits ending at the sampled clock as a single integer, and $e$ the indicator that the next digit is at least eight,

$$
A_k=D_k+e\bmod M,\qquad W_k=F_k-A_k\bmod M .
$$

No assumption about the frequency of near-integer returns is needed. The half-integer seam maps to zero under the next radix operation, which is why this rounding convention works.

**Clock conditioning.** For any finite cyclic clock $J=n\bmod 16^r$ and any length $l$, $l h\le H(D_l\mid J)\le H(D_l)$. Indeed, split $tl$ successive digits into $t$ blocks. Adjoining the first clock costs at most $\log(16^r)$, and the clocks of later blocks are known bijective shifts. Conditional subadditivity and stationarity bound the remaining entropy by $t H(D_l\mid J)$. Divide by $t$ and send $t$ to infinity with $l,r$ fixed. This rederives the relevant [GO-05](../../2026-12-07/interferentia_global_observer/OBJECTIVE_CLOCK.md) mechanism. The inequality holds separately for every pair, including $r=l=k$.

Since $F_k$ relabels that clock and a single carry bit resolves $D_k\leftrightarrow A_k$ in either direction, both $H(A_k)/k$ and $H(A_k\mid F_k)/k$ tend to $h$. Consequently $I(A_k;F_k)=o(k)$. Now use the invertible subtraction at fixed $A_k$ as well as at fixed $F_k$:

$$
\begin{aligned}
H(W_k\mid F_k)&=H(A_k\mid F_k),\\
H(W_k)&\ge H(W_k\mid A_k)=H(F_k\mid A_k)=k\log16-I(A_k;F_k).
\end{aligned}
$$

Thus, in **every** such stationary limit,

$$
\boxed{\quad H(W_k)/k\longrightarrow\log16,\qquad
I(W_k;F_k)/k\longrightarrow\log16-h.\quad}
$$

This is stronger than identifying the total conditional deficit. Even the worst digit rate leaves maximal marginal entropy **rate** in the winding. The information that distinguishes a persistent loss of digit entropy is extensive mutual information with the carrier clock. At finite depth the exact identity is

$$
k\log16-H(A_k\mid F_k)=D_{\rm KL}(W_k\Vert U_M)+I(W_k;F_k).
$$

The marginal divergence is sublinear in the stated order of limits. An illustrative stationary comparison takes alternating digits $d_n=n\bmod 2$ with uniform clock phase and the extended L1 clock. The next high bit vanishes. Since $F_k$ and $A_k$ have the same parity, $W_k$ is even at every depth. Its marginal loses at least one bit despite the maximal rate. This comparison is outside the selected source. Conversely the compatible lock $W_k=F_k$ has precisely uniform marginals in the limit, $I=k\log16$, and zero output. This is the rigorous false friend.

## L3 · A dependence test that never needs a uniform winding reference — PROVED LOCAL

For the original source, the following conditions are equivalent.

1. $\pi$ is normal in base 16.
2. At every fixed $k$, the empirical joint law of $(F_k,W_k)$ approaches the product of its own marginals in total variation.
3. Every stationary limit above has $I(W_k;F_k)=o(k)$ as $k\to\infty$.
4. The single causal symbol stream $W_1(n)$ is normal in base 16.

**Proof.** Normality of $\pi$ is equivalent to that of $\alpha$. Dropping one digit is immaterial. Multiplication by 15 pushes Haar to Haar. In the reverse direction every limiting orbit measure before multiplication is invariant under multiplication by 16 and maps to Haar under the finite cover $x\mapsto15x$. Such a measure is absolutely continuous because the cover maps null sets to null sets. Its Fourier coefficients at $m$ equal those at $16^j m$ and therefore vanish for $m\ne0$ by Riemann–Lebesgue. Haar orbit limits and uniform finite blocks are equivalent by radix intervals with null boundaries and step approximation.

Uniform digits give $h=\log16$ in every limit. The conditioning inequality forces even $k+1$ consecutive digits uniform given $F_k$. Adding the next high bit preserves conditional uniformity of $A_k$ and $W_k$. Compactness now gives 2 on full prefixes. Condition 2 gives 3 by continuity at fixed depth. By L2, condition 3 forces $h=\log16$ in every limit. Subadditivity then forces every fixed block entropy maximal, proving 1. Equivalently, independent $W_k$ subtracted from uniform $F_k$ makes $A_k$ uniform, regardless of the marginal of $W_k$.

For 4, let $C_n=[m_n]_{16}$. In stationary limits $C_n=d_n+1_{d_{n+1}\ge8}\bmod16$. A word of $l$ such symbols and one final high bit recover the original word by backward substitution. The forward map also costs at most that bit. Given $n\bmod16$, converting $C$ to the word of $W_1$ is a known time-dependent permutation by L1. Hence the two length-$l$ entropies for $W_1$ and $d$ differ by at most $\log 2+\log16$ (adjoin the clock and bit in either direction). Their rates coincide. All subsequences have further joint limits, and maximal rate forces uniform blocks. This proves the equivalence. In particular the clock alone can look perfectly balanced while failing already at word length two.

**Quantifiers and limits.** Do not reveal the entire index at finite $N$. For $N\ge k$, restricting to $k\le n\le N$ gives $H(W_k\mid F_k)\le\log\lceil(N-k+1)/16^k\rceil$. Near-maximal conditional entropy per digit at growing $k$ requires $k\le(1/2+o(1))\log_{16}N$. Even normality supplies no universal rate at this scale. At $k=2$, a sharp sampling control for conventional words consists of 256 rows indexed by $a=0,\ldots,255$, each the two-digit word for $a$ repeated 128 times, read cyclically. At every column the ending two-digit blocks permute all words. At a seam the low digit of the previous row fixes the carry into the next high digit. This fixture checks capacity only. Repeating the entire fixture gives a periodic stream.

**What remains.** L2 proves an unconditional rate identity, without bounding the value of $h$ for this $\pi$. One must rule out positive-rate sharing on every actual stationary subsequence. The next file gives signed, finite, causal tests and the physical cost of one specified realization.
