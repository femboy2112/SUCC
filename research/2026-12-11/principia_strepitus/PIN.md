# Near-maximal entropy and a hidden phase in the actual BBP remainders

**Question.** Can we prove that readings of the literal rational source look like independent noise, then use their correlations to test the digits of $\pi$? We can prove a near-maximal entropy theorem on every sufficiently large shell. One extra hex digit per reading exposes a correlation hidden by that result. Its phase is the selected $15$-times orbit.

**Scope and dependencies.** PIN1–5 are PROVED LOCAL, with elementary proofs below. The only random choice in the source law is a uniform index in the actual shell. The extra continuous variable in the proof is a coupling removed before the conclusion. Use the [literal recurrence and its classical completion](../../../docs/principia/PROOF_SPINE.md), [#888 SO-07](https://github.com/femboy2112/SUCC/blob/03794e2046758c1f80345df7743491fc922dff61/research/2026-12-11/principia_societatis/NORMALITY.md) for the conditional character score and [#892 IN-08](https://github.com/femboy2112/SUCC/blob/3df283b2d9ef12e1faed5d2c1b5c9eaf664c00a6/research/2026-12-11/principia_instructionis/ABEL_BBP.md) for the primitive Green comparison. Entropies are in bits. No priority claim.

## PIN1. A deterministic estimate on the selected clocks

Put $b=16$, $s=8n-7$ and
$$
 r(n)=\frac6{s(s+3)}+\frac4{s(s+4)}+\frac5{s(s+5)},\qquad
 U_0=0,\quad U_n=bU_{n-1}+r(n),\quad
 T_n=\sum_{k\ge1} b^{-k}r(n+k).
$$
Then $z_t=\{U_t+T_t\}=\{b^t\pi/16\}$. For each sufficiently large positive integer $B$ let $t$ be uniform on $B,\ldots,2B-1$, $L=\lfloor\log_b B\rfloor$, $j_0=2L+2$. At the same endpoint $t$ read one digit from each of $L$ different earlier rational states,
$$
 V_{t,j}=\{b^jU_{t-j}\}=\{z_t-b^j T_{t-j}\},\qquad
 A_i(t)=\lfloor bV_{t,j_0+i}\rfloor,\qquad 0\le i<L .
$$
The second equality follows by multiplying the completed earlier state by $b^j$. The index $j$ specifies both the age of the stored state and the number of fractional hex digits skipped. This can be read from exact integer numerators and denominators by shifts, modular reduction and division.

For all sufficiently large $B$,
$$
 \boxed{4L-O(\log L)\le H(A_0,\ldots,A_{L-1})\le 4L\le \log_2 B.}
$$
In particular the word leaves only $O(\log\log B)$ bits of uncertainty about $t$. The lower bound holds even if **any** circle value $y_t$ chosen separately for every clock replaces $z_t$ in the second formula for $V$. This robustness will also pinpoint a false inference.

### Proof

For $B/2\le n\le2B$,
$$
 0<T_n\le(8n+1)^{-2},\qquad
 \frac{3}{17^3 B^3}\le T_n-T_{n+1}\le B^{-3}
$$
for $B\ge 9$. Indeed in $r(n+k)$ the initial denominator $u=8(n+k)-7$ is at least $4B$. Shifting by 8 decreases $1/[u(u+c)]$ by at most $16/u^3$ by differentiation. Sum the weights and the geometric series. For the lower bound retain only $k=1$ and only the change of the first factor in $6/[u(u+3)]$. This gives $48/[16u(u+8)(u+3)]$, with each denominator factor after the 16 at most $17B$.

Set $K=\lceil\log_b L\rceil$, $J=L-4K-2$ and assume $J\ge1$, $3L+2<B/2$. Keep the first $J$ observations. The real numbers $w_t=b^{j_0}T_t$ lie in $[0,4]$, since $B\ge b^L$. They are separated by more than $1/(2048B)$ since $b^{j_0}\ge B^2$. Add to each $w_t$ a uniform offset in $[0,1/(2048B))$ and reduce modulo 1 to get $W$. Disjoint intervals before reduction and at most five translates after reduction give density at most $D=10240$ with respect to uniform circle measure. This bounds probabilities even when $y_t$ is chosen adversarially.

Round $y_t$ down to $q_t$ on the mesh $1/L^3$. Compare $A_i$ with
$$
 C_i=\lfloor b\{q_t-b^iW\}\rfloor, \quad 0\le i<J.
$$
Before taking digits the two circle readings differ by at most $2/L^3$. Indeed $j=j_0+i\le3L-4K-1$ so $b^j\le B^3/(16L^4)$. Replacing $T_{t-j}$ by $T_t$ costs at most $3L b^j/B^3$. Smearing costs $b^i/(2048B)$ and rounding costs $1/L^3$.

For each **fixed** offset $q$, the $J$ digits defined as for $C$ with $q$ in place of $q_t$ are exactly uniform on $b^J$ words under uniform $W$. The readings obey $x_{i+1}=\{b x_i-15q\}$ and each of the $b$ standard digit bins maps once onto the full circle with slope $b$. Pulling back one bin at a time gives measure $b^{-J}$ per word. Under our actual coupling take the union over the $L^3$ possible offsets. Thus
$$
 \max_c \Pr(C=c)\le D L^3 b^{-J},\qquad H(C)\ge4J-\log_2(DL^3).
$$
This union bound pays for choosing the offset *after* knowing the clock.

It remains to pay for digit boundaries. If positions $i<k$ both disagree between $A$ and $C$, both comparison readings lie within $2/L^3$ of a bin edge. Subtraction eliminates the unknown offset and forces
$$
 \|b(b^i-b^k)W\|_{\mathbb R/\mathbb Z}\le 4b/L^3.
$$
A nonzero integer multiple of a uniform circle variable is uniform. Density domination gives probability at most $8bD/L^3$ per pair. If $M$ is the Hamming error count then $M\le1+\binom M2$, so $\mathbb E M\le1+4bD/L$. Given $A$, specifying $M$, its positions and the replacements recovers $C$. Consequently
$$
 H(C\mid A)\le\log_2(J+1)+(1+4bD/L)\log_2(15J).
$$
Combining $H(A)\ge H(C)-H(C\mid A)$ with $L-J=O(\log L)$ proves the claim. For the upper bound and clock recovery use the alphabet size, $H(t)=\log_2 B$ and determinism of $A$ given $t$.

## PIN2. Paid conditioning and sparse extraction

Let $R$ be any finite report on the selected clocks, even a report about the completed digits. For $F_i=(R,A_{i+1},\ldots,A_{L-1})$ and $p_i(a)=\Pr(A_i=a\mid F_i)$, the SO-07 budget obeys
$$
 \sum_{i<L}\mathbb E\left[b\sum_a p_i(a)^2-1\right]
 \le 2b\ln(2)\,[4L-H(A)+H(R)] .
$$
Indeed $x\ln x$ has second derivative at least 1 on $(0,1]$, giving the squared-distance bound by expansion around $1/b$ and continuity at zero. Sum the resulting entropy deficits by the chain rule. The left side sums the conditional nonconstant character energies by finite Parseval. Thus the average score tends to zero for every report of entropy $o(L)$, even with the full suffix of the observed word supplied.

More generally, average over all $d$-element subsets $S$ of the $L$ coordinates. With $u_S$ the uniform word law,
$$
 \mathbb E_{S,R}\operatorname{TV}(\mathcal L(A_S\mid R),u_S)^2
 \le \frac{\ln 2}{2}\frac dL [4L-H(A)+H(R)].
$$
To see this, condition each coordinate in the reverse chain rule on only the later coordinates in $S$ and $R$, increasing its conditional entropy. Each position is included a fraction $d/L$ of the time. Apply the elementary Pinsker bound to each conditional word law. For completeness, grouping the positive and negative probability deviations by convexity reduces the divergence in nats to a lower bound by a binary divergence, whose second derivative in the first probability is at least 4. For bounded-entropy $R$ the displayed estimate gives vanishing mean squared TV even for $d=o(L/\log L)$. A hand-picked subset might be exceptional.

## PIN3. One more digit exposes the shared orbit

The exact subtraction with orientation $(+b,-1)$ gives the circle identity
$$
 D_{t,j}=\{bV_{t,j}-V_{t,j+1}\}
 =\{15z_t+b^{j+1}(T_{t-j-1}-T_{t-j})\}.
$$
For $j_0\le j<j_0+J-1$ the residual is positive and at most $b^{j+1}/B^3\le L^{-4}$. To measure $D$ to any fixed resolution $b^{-q}$ retain $q+1$ digits of the first reading and $q$ of the second. Subtracting the two truncated values with the stated orientation costs less than $b^{-q}$ on the circle since the two dropped parts after scaling are both in $[0,b^{-q})$. In particular the **second** hex digit of one reading and first of the next already locate $15z_t$ to within $1/16+L^{-4}$.

For any such column pair, even selected separately for every clock, write $\widehat D_t$ for the measured value. For every integer $h$,
$$
 \left|\mathbb E_t e^{2\pi ih\widehat D_t}-\mathbb E_t e^{2\pi ih15 z_t}\right|
 \le 2\pi |h|(b^{-q}+L^{-4}).
$$
This also bounds the error in the primitive Green **norm** of IN-08 by $O(\sqrt{b^{-q}+L^{-4}})$ for the ordinary shell measures. Apply the triangle inequality in weighted $\ell^2$, bounding the character difference by the lesser of 2 and the displayed bound and splitting at $|h|=(b^{-q}+L^{-4})^{-1}$.

## PIN4. What remains selected

For $q=q(B)\to\infty$, vanishing primitive Green norm of the measured subtraction on every growing shell is equivalent to normality of $\pi$ in base $16$. Indeed the norm comparison gives the same vanishing for $15z_t$. Each fixed frequency divisible by $b$ can be stripped to its primitive part by shifting the shell, costing at most $2/B$ per shift. In the reverse direction dominated summation works since $\sum_{h\ne0} h^{-2}<\infty$.

To return from $15z_t$ to $z_t$, write $f_t=\exp(2\pi ihz_t)$ for fixed nonzero $h$. Replacing $f_t$ in its shell average by $m^{-1}\sum_{u<m} f_{t+u}$ costs at most $(m-1)/B$. By Cauchy the squared modulus of this new average is bounded by the average squared modulus of the inner sum normalized by $m$. Its diagonal contributes $1/m$ and each off-diagonal term has nonzero frequency $h(b^u-b^v)$ divisible by 15. First let $B$ grow with $m$ fixed, then let $m$ grow. This proves vanishing for each $h$. The converse is immediate. Character convergence to uniform gives uniformity on every fixed digit interval by trigonometric approximation of continuous upper and lower bounds. Prefixes and shells are interchangeable by subtraction or dyadic decomposition with bounded rounding error per piece. The initial shift from $\pi/16$ to $\pi$ costs one position.

**Crucible and verdict.** The inference from PIN1–2 alone to PIN4 is REFUTED for the family with free initial seed. Take $U_0=-\pi/16$ with exactly the same forcing. Then $U_n=-T_n$, $z_t=0$ identically and PIN1–2 still hold. Every fixed measured subtraction character tends to 1 as resolution increases. This hostile real seed violates the literal zero-seed hypothesis, so it leaves the selected question OPEN. The high entropy here is generated by resolving the changing Green remainder across clocks. It supplies neither fresh physical randomness nor a proof of normal digits.

**Next falsifier.** Any proposed cancellation estimate must split these two seeds at the oriented subtraction while preserving the proof of PIN1. Changing the sign or pairing different endpoints should break the finite calibration. The [integer and rational probe](pin.py) and [receipt](pin.json) check these distinctions at finite resolution. The small windows below test the exact formulas directly, outside the asymptotic entropy schedule.

## PIN5. A character estimate with the desired mode inside the family

**PROVED LOCAL.** There is a much larger test than checking a few columns. We can place the exact orientation of PIN3 inside a family of at least $c B$ raw character products and prove their **average squared** shell bias is $O(1/B)$. In a slightly shorter band their **total squared** bias is at most $1+O(1/L^4)$. The singled-out member can still take essentially the entire budget. Here are the indexing, proof and a sharp obstruction.

Take any integers $a\ge j_0$, $d\ge2$, $a+d\le3L$. Put $R=b^{a+d}/B^3$, $Q=B^2/b^a$. Write $X_i=V_{t,a+i}$ for $0\le i<d$ and $e(x)=\exp(2\pi i x)$. For any finite family $\mathcal H$ of integer vectors with
$$
 \max_i |h_i|\le P,\qquad
 \sum_i h_i=H\text{ common},\qquad
 m_h=\sum_i b^i h_i\text{ pairwise distinct},
$$
and any complex report $g(t)$ we have
$$
 \boxed{\displaystyle
 \sum_{h\in\mathcal H}|\mathbb E_t g(t)e(h\cdot X)|^2
 \le (1+2DQ)\exp(4\pi P R b/15^2)\,\mathbb E_t|g(t)|^2.}
$$
The constant is uniform in $H$, in the size of the family and in the common offsets $z_t$, including arbitrary substitutions $y_t$ as in PIN1. The choice $g=1$ tests the literal shell.

**Proof.** Use a different coupling. Anchor the mask at the **oldest** column $j_*=a+d-1$. Given $t$, take $w$ uniform on the real interval between $b^aT_{t+1-j_*}$ and $b^aT_{t-j_*}$. Their union tiles one interval. The unconditional density $f$ there equals $1/[B b^a(T_{t-j_*}-T_{t+1-j_*})]$ on each piece. This is monotone as a function of $w$, since every summand in the positive split of $T$ is convex decreasing (differentiate twice). Its maximum is bounded by $17^3 B^2/(3b^a)\le DQ$. Extended by zero it has total variation at most $2DQ$. Therefore the circle density of $w$ differs from 1 by at most $2DQ$ almost everywhere. Indeed compare $\sum_{k\in\mathbb Z}f(k+x)$ with the integral of $f$ cell by cell, bounding each error by the variation on that cell.

Modulo 1 we have $X_i=z_t-b^iw+\delta_i$ with $\delta_i=b^i(w-b^aT_{t-a-i})$. By PIN1 and telescoping,
$$
 \sum_{i<d}\|\delta_i\|_\infty
 \le \sum_{i<d}(d-i)b^{a+i}/B^3
 \le R\sum_{v\ge1} v b^{-v}= Rb/15^2.
$$
For any complex $G$ on this coupled space, the vector $(\mathbb E G e(-m_h w))_h$ has Euclidean norm at most $\sqrt{1+2DQ}\|G\|_2$. Indeed test against arbitrary unit coefficients, apply Cauchy, dominate the circle density and use orthogonality of distinct integer frequencies. Now expand $e(h\cdot\delta)$ in powers of $2\pi i\,h\cdot\delta$. Each ordered tuple $i_1,\ldots,i_k$ gives this same bound with $G=g e(H z_t)\prod_{r=1}^k\delta_{i_r}$, multiplied coordinatewise by factors $\prod_r h_{i_r}$ of modulus at most $P^k$. The norm triangle inequality and the exponential series give the stated bound after squaring. This argument pays **no factor for the number of characters** in the perturbation. A pointwise error bound followed by summation would lose the result.

**Family and obstruction.** Fix a nonzero integer $u$. Let $e_i$ denote coordinate vectors and $v_i=b e_i-e_{i+1}$ for $0\le i<d-1$. Each such carry adds 15 to the ordinary sum and zero to the weighted sum. For **every** multiple $m$ of 15 in $0\le m<b^d-1$, let $s=(s_0,\ldots,s_{d-1})$ be its little-endian hex digits. Then $\sum s_i=15k$ with $0\le k\le d-1$. Take
$$
 h(m)=u v_0+s-\sum_{i=0}^{k-1}v_i .
$$
The total is $15u$, $P=16|u|+16$ suffices and $m_{h(m)}=m$. The family has $(b^d-1)/15$ members. At $m=0$ the product is precisely $e(uD_{t,a})$.

* **Linear size.** Set $a=j_0$, $d=L-2$. Then $Q,R\le1$, the count is $\gg B$ and the **average squared bias** of these actual rational products is $O_u(1/B)$. Only $O_u(1/\eta^2)$ products can have bias of modulus at least $\eta>0$. The choice of the oldest anchor removes a factor of $L$ from the phase error at the high end.
* **Near unit budget.** Set $a=j_0+4K$, $d=J-4K$ for sufficiently large $L$. Then $Q,R\le L^{-4}$, and $d=L-8K-2$, giving at least $c B/L^8$ members with total squared bias at most $1+O_u(L^{-4})$. PIN3 compares the $m=0$ member with $e(15u z_t)$. For the locked seed the bias there tends to 1 and all other squared biases sum to $O_u(L^{-4})$. This proves sharpness of the leading constant. The missing estimate is exclusion of concentration at this **specified** member for the zero seed.

## Finite calibration · TESTED MODEL

From this directory run `python pin.py | diff -u pin.json -`. The script uses exact fractions and directed integer rounding. A forward signed recurrence and backward positive split are cross-checked against an independent arctangent enclosure at every required clock. The latter uses $\pi=16\arctan(1/5)-4\arctan(1/239)$, obtained by tangent doubling twice and subtracting the small angle (the difference lies in $(0,\pi/2)$ with tangent 1). Each series term is rounded outwards and the alternating remainder is bounded by the first omitted term. The locked seed is enclosed by backward summation alone. The tests use the actual drift enclosure in PIN3 and $q=2$. A miss requires separation beyond both the drift and measurement budget including interval uncertainty.

| Shell | Ages | Literal misses | Locked misses | Wrong sign | Second endpoint shifted by one | Literal tested as locked |
|---|---|---:|---:|---:|---:|---:|
| $[256,512)$ | 5, 6, 7 | 0 | 0 | 243 | 252 | 249 |
| $[557,1114)$ | 6, 7, 8 | 0 | 0 | 534 | 534 | 531 |

The three ages form the entropy word and the first two supply the subtraction. The second window is disjoint from the first. The receipt includes word multiplicities, chronological digests and exact floors of millibit entropies via integer products. On the second window the locked control even has higher empirical entropy (9.110 versus 8.990 bits truncated). Four exact interval partitions test the uniform-offset step in PIN1 including seams. The probe also exhausts the carry indexing for dimensions 2 through 5 with signed test modes. These are finite algebra and mutation checks. The asymptotic inequalities use the proofs.
