# Three BBP visits and a uniform Green momentum estimate

**Question.** Can unresolved interiors make a macroscopic fraction of the finite shell occupy *one* exponentially small arc, and can the fixed-shell ultraviolet asymptotic be made uniform? The original four taps give a restriction on three observation times. It controls the exceptionally fine scales, even for a hostile homogeneous seed. It leaves the one-digit signed count open.

**Provenance.** Main XXVIII [source contract](../../../docs/principia/PROOF_SPINE.md) at `129234acb83f00ba3f25647b67b89bcedcc143a2`, [#501 §2](../../2026-11-04/gamma_prybar/PROOFS.md) for stronger bounds at polynomial widths, [#513 PF-02](../../2026-11-05/pauli_fekete/PROOFS.md) for the determinant gate, [#759 selected pole residue](../../2026-12-08/basel_two_three/SELECTED_POLE_RESIDUE.md) for raw injectivity and [#870 IN-07](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/SOURCE.md) for the fixed-cloud primitive moment. The deductions below are local paper proofs. No priority or formal verification claim is intended.

## IA-1. Three visits force a rational separation (PROVED LOCAL)

Take $b=16$, any sufficiently large integer $B$, $I_B=[B,2B)\cap\mathbb Z$ and

$$
r(k)=\frac4{8k-7}-\frac2{8k-4}-\frac1{8k-3}-\frac1{8k-2},
\quad U_k=bU_{k-1}+r(k),\quad x_k=\{U_k\}.
$$

The selected source has $U_0=0$. For IA-1 and IA-2 any common real seed is allowed, even one chosen separately for each shell. Put $H_k=\operatorname{lcm}(3,1,3,5,\ldots,2k-1)$ and $v_k=\lfloor H_k x_k\rfloor/H_k$. Let $y_k$ be $x_k$ or $v_k$, consistently. Write $\|\cdot\|$ for circular distance to zero. All logs are natural.

There are absolute $C>0$, $0<\eta<1$ such that whenever $n,n+s,n+t\in I_B$ and $1\le s<t\le\eta B$,

$$
\max_{j\in\{s,t\}}\|y_{n+j}-y_n\|
\ \ge\ \exp[-C t\log(eB/t)] . \tag{1}
$$

**First eliminate the seed.** Write $F_j=\sum_{i=1}^j b^{j-i}r(n+i)$. Then

$$
A=(b^t-1)F_s-(b^s-1)F_t
=(b^t-1)(U_{n+s}-U_n)-(b^s-1)(U_{n+t}-U_n).
$$

This rational has zero coefficient on the incoming state $U_n$. The coefficient on $r(n+i)$ is $b^{s-i}(b^{t-s}-1)$ for $i\le s$ and $-b^{t-i}(b^s-1)$ otherwise. We prove $A\notin\mathbb Z$ uniformly in the indicated range.

**Short bounded spans.** $F_j/(b^j-1)$ is $1/(b-1)$ times the weighted average of $r(n+i)$ for $i\le j$ with weights proportional to $b^{-i}$. The positive partial fractions $r(k)=\sum_{(a,u)\in\{(6,4),(4,3),(5,2)\}}a/[(8k-7)(8k-u)]$ give strict decrease and $r(k)=O(k^{-2})$. Thus $A>0$ and for any fixed $T$ and $t<T$, $A=O_T(B^{-2})<1$ eventually.

**Longer spans.** Take the longer of $1,\ldots,s$ and $s+1,\ldots,t$ with length $m\ge t/2$. Write $d=t-m$. In this segment the coefficients are signed powers of $b$ times $b^d-1$. Form $P=\prod_i (8(n+i)-7)$ over these $m$ addresses. Let $P_{>}$ keep the full powers of primes $p>8t$ in $P$. Each such prime meets a single denominator among **all** $4t$ displayed taps, because the addresses are distinct integers in an interval of length $8t$. The numerator 4 and the radix are units there. If $A$ were integral, the prime power in that single tap would therefore have to divide $b^d-1$. Hence $P_{>}\mid b^d-1$.

In fact $P_{>} > b^d$. For any odd prime power $p^a\le16B$, at most $\lfloor m/p^a\rfloor+1$ of these consecutive indices have $p^a\mid 8(n+i)-7$. The part removed at primes $p\le8t$ has log at most $\log(m!)+\pi_{\rm primes}(8t)\log(16B)$ by summing the floors and the extra ones. Since $P\ge(8B)^m$,

$$
\log P_{>}\ \ge\ m\log(8B/m)-C_0 t\,\frac{\log(16B)}{\log(2t)}.
$$

Here the elementary estimate $\pi_{\rm primes}(x)\ll x/\log(2x)$ follows by bounding the log product on $(j,2j]$ by $\log\binom{2j}{j}\le2j\log 2$, summing over dyadic endpoints to get $\sum_{p\le x}\log p=O(x)$, then separating primes below $\sqrt x$. In the last display $\log(16B)=\log(16t)+\log(B/t)$. Choose $T$ large enough that $C_0/\log(2T)\le1/4$. For $t\ge T$ the lower bound is at least $t[\tfrac14\log(B/t)-4C_0]$. Choose $\eta$ so small that this exceeds $t\log b$ throughout $T\le t\le\eta B$. This contradicts the divisibility. The choices of $T$ and $\eta$ are independent of $B,s,n$.

**Bound the denominator.** Every tap denominator divides

$$
Q=\operatorname{lcm}(8n+1,\ldots,8(n+t)).
$$

Put $N=8(n+t),\ k=8t$ and $L(k)=\operatorname{lcm}(1,\ldots,k)$. Then $Q\mid\binom Nk L(k)$. For each prime, a maximal power $p^a$ in the interval contributes one factor $p$ to the binomial valuation for every $j\le a$ with $p^j>k$ by the factorial floor formula. The lower powers are covered by $L(k)$. The dyadic bound above gives $\log L(k)=\sum_{p^j\le k}\log p=O(k)$ since the higher powers contribute $O(\sqrt k\log(2k))$. Hence $\log Q\le k\log(eN/k)+O(k)=O(t\log(eB/t))$. We obtain

$$
1/Q\le\|A\|\le 2b^t\max_{j=s,t}\|x_{n+j}-x_n\|.
$$

For the cofactor versions, the change of a difference is at most $1/H_B$. In particular $H_B\ge e^{cB}$ eventually for some $c>0$, since $\binom{2B-1}{B-1}$ divides $L(2B-1)$ by the same factorial floors, the central coefficient is at least $2^{2B-1}/(2B)$, and removing the power of two costs at most $2B$. Decreasing $\eta$ so the exponent in the raw lower bound is $<cB/2$ at $t=\eta B$ absorbs rounding uniformly by monotonicity of $t\log(eB/t)$. Enlarging $C$ gives (1).

**Why three?** At any chosen pair of times one can prescribe $U_n=-F_s/(b^s-1)$ by an appropriate real seed, making $U_{n+s}=U_n$ exactly. The third reading overdetermines the same seed. With constant forcing $A=0$ identically and a fixed orbit repeats at every time.

## IA-2. Occupancy and entropy down to the grid (PROVED LOCAL)

For every circular center $a$ and real $D\ge1$, uniformly on the same shells,

$$
\frac1B\#\{n\in I_B:\|y_n-a\|\le e^{-D}\}
\ \ll\ \min\left(1,\ \frac1B+\frac{\log(e+B/D)}{D}\right). \tag{2}
$$

Indeed, take $R=\log(e+B/D)$ and $w=\lfloor\alpha\min(B,D/R)\rfloor$ with $\alpha$ a small absolute constant below $\eta$. If $w<2$ the right side pays for the full shell with an absolute constant. Otherwise $Cw\log(eB/w)<D/2$ upon taking $\alpha$ small. To see this, use monotonicity to drop the floor. When $D/R\le B$, $\log(eBR/(\alpha D))\le(3+\log(1/\alpha))R$. For $D/R>B$ use $B<D$. In either case $w\ge2$ implies $D\ge 2/\alpha$. Three visits in any block of $w$ consecutive clocks would contradict (1) since $2e^{-D}<e^{-D/2}$. At most two visits per block give (2). For $\|16y_n-a\|\le e^{-D}$ the same bound follows by covering the preimage with sixteen arcs.

In particular any one arc of radius $e^{-\lambda B}$ contains $O_\lambda(1)$ clocks for each fixed $\lambda>0$. For the equal-weight empirical measure $\mu_B$ on $y_n$, write $d_B=\sum_u\mu_B(\{u\})^2$ over distinct sites. Then

$$
1/B\le d_B\ll 1/B,\qquad -\log \max_u\mu_B(\{u\})=\log B-O(1).
$$

The same min-entropy bound holds for any partition into arcs of length at most $e^{-\lambda B}$, with the constant depending on $\lambda$. The entropy is for a uniformly chosen clock in the shell. The deterministic sequence need not supply a positive entropy **rate**. For the selected raw cloud $d_B=1/B$ eventually by [the distinct readings theorem](../../2026-12-08/basel_two_three/SELECTED_POLE_RESIDUE.md) with both extra exponents zero, since distinct $15x_n$ imply distinct $x_n$. We do not assume cofactor injectivity.

## IA-3. Uniform first-moment numerator (PROVED LOCAL)

[IS-1 through IS-4](SELECTION.md) improve this first estimate by a logarithmic factor using pairs of clock blocks. They retain the cosine reduction below.

Now require either the **literal zero seed** with $y=x$, or $y=v$ for **any** common real seed under the same forcing. In both cases $y_n$ is on a common odd grid of denominator $q\le e^{C_1B}$. For $v$ take $H_{2B-1}$ and for $x$ take the odd part of $L(16B)$, since $r(k)=4/(8k-7)-1/[2(2k-1)]-1/(8k-3)-1/[2(4k-1)]$ has odd reduced denominator. The lcm bound in IA-1 pays for both. Multiplication by $16$ permutes this grid. Set $\widehat\mu_B(k)=B^{-1}\sum_{n\in I_B}e^{2\pi i k y_n}$. For every integer $L\ge1$,

$$
\boxed{
\sum_{\substack{1\le k\le L\\16\nmid k}}
 \frac{|\widehat\mu_B(k)|^2}{k}
=\frac{15}{16}d_B\log L+O\big((\log B)^2\big).
} \tag{3}
$$

The implied constant is independent of $L,B$ and of the allowed seed. In particular the main term is a relative asymptotic on every schedule $\log L/(B\log^2 B)\to\infty$. This controls the **numerator** of the dimensionless first moment. For the normalized positive-frequency Green ket the denominator is $\sum_{k\le L,\ 16\nmid k}|\widehat\mu_B(k)|^2/k^2$. It cannot be dropped in a normality test.

**Proof.** For $c=1,16$ set $u_{ij}=\|c(y_i-y_j)\|$. Positive distances are at least $1/q$. Integrate (2) over $D$ to bound

$$
B^{-2}\!\sum_{u_{ij}>0}\log(1/u_{ij})
\ll 1+\int_1^{\max(1,\log q)}
 \left( B^{-1}+\frac{\log(e+B/D)}{D}\right)\,dD
\ll 1+\log^2 B .
$$

At $u>0$ the sum $\sum_{k\le L}\cos(2\pi ku)/k$ is $O(1+\log(1/u))$ uniformly by summing absolutely to $1/u$ and partial summation thereafter with geometric sums bounded by $O(1/u)$. The zero distances have mass $d_B$ for either multiplier. Thus the full harmonic sum is $d_B\log L+O(1+\log^2 B)$ for either cloud. Subtract $1/16$ times the multiplied cloud sum at $\lfloor L/16\rfloor$ (zero if $L<16$) to get (3).

The [IT-03 finite part](https://github.com/femboy2112/SUCC/blob/d03cda27656a4f357dfdbef1a32990fbf799df72/research/2026-12-11/principia_interioris/CONTACTS.md) subtracts $d_B(H_L-H_{\lfloor L/16\rfloor}/16)$ with $H$ here denoting harmonic numbers. Taking $L\to\infty$ at each shell in (3) bounds the absolute value of that signed finite part by $O(1+\log^2 B)$ uniformly over the indicated charts. This bound comes from the three-visit restriction and remains valid when the grid size is exponential in $B$.

For the selected raw cloud, the same integral gives a finite all-shell floor on the [PF-02](../../2026-11-05/pauli_fekete/PROOFS.md) normalized log squared Vandermonde,
$B^{-2}\log|\Delta_B|^2\ge -O(\log^2 B)$, since distinct sites have chord at least four times their circular distance. The sufficient Fekete target there would require a lower bound $-o(1)$.

## Crucible and remaining arithmetic debt

Take the same forcing and the comparison seed $-\pi/16$. The unwrapped states are $U_n=-T_n$, with $0<T_n=\sum_{j\ge1}16^{-j}r(n+j)\le(8n+1)^{-2}$. Thus the cofactor cloud, too, lies within $O(B^{-2})$ of zero. It obeys (1)–(3) but its unit Fourier mean tends to one and its translated one-digit energy tends to the maximum. Its off-site logarithmic distance average for $c=1$ is at least $(1-d_B)(2\log B-O(1))$. A seed-uniform $O(1)$ absolute log bound is impossible.

Even the **signed** estimate (3) needs a logarithmic error for some seeds. For this locked cofactor cloud $1-|\widehat\mu_B(k)|^2=O(k/B^2)$ by the Lipschitz bound on the exponential. Summing through $L=B^2$ gives $(15/8)\log B+O(1)$ on the left, whereas the diagonal term on the right tends to zero by IA-2. The gap between $\log B$ and $\log^2 B$ remains open for a uniform remainder. Complementing these controls with a signed comparison on every late zero-seeded shell is essential. The next discriminating estimate would separate the actual fixed-width cofactor tent from this locked trajectory using the incoming winding, which the determinant $A$ cancels exactly.

[Finite probe](arithmetic_probe.py) checks the two coefficient signs, the short-span determinant, the large-prime obstruction when certified, an engineered double return, the constant-forcing mutation, and the raw/cofactor counts. It tests finite identities and the implemented arithmetic. It does not determine the threshold $B_0$ or validate an asymptotic theorem from samples.
