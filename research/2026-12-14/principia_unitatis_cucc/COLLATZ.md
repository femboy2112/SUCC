# The selected Collatz pressure at the first logarithmic window

**UC-J1–4 · DISCLOSED / local proofs.** A floor of height $H$ and an odd clock of length $m=\lceil\log_3 H\rceil+O(1)$ interact in a particularly stringent way. Even when one retains only the *least positive representative* of each actual word, the survivors have a calculable order of mass. At this scale one can even measure the exponential rate of the **full** inverse pressure on their actual terminal addresses. Those addresses pay precisely the exponential density cost of RO-23, up to subexponential fluctuations in conditional probability. A filter which regards that cost alone as fatal would reject legitimate positive prefixes.

This analysis moves the **floor and the time together**. It leaves survival from a fixed low floor at unbounded time open. No independence assumption is made about arithmetic gaps.

## Coordinates and inputs

Based on [Main XXIX](../../../docs/COLLATZ_FRONTIER.md), in particular [SV-1–4](../../2026-12-11/oily_macaroni_collatz/SURVIVORS.md), [F1–3](../../2026-12-11/oily_macaroni_collatz/FLOOR.md) and [ST-05](../../2026-12-11/principia_superstitum/SOURCE.md). Read with the following pinned manuscripts.

* [RO-19–24](https://github.com/femboy2112/SUCC/blob/ec8a50cd03ac6363c2a5f7f6d405eed163b000bd/research/2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md) supplies the cylinder, the pressure and the original half-cell source. The same cut's README RO-01–05, CHEBYSHEV_FM RO-13–18 and CYCLOTOMIC_CLOSURE RO-07–12 specify the continuum, winding and integer gates.
* [MD-01–04](https://github.com/femboy2112/SUCC/blob/75666b5b387e74ad40cff807497a024f7afaae4b/research/2026-12-13/principia_modulationis/README.md), RADICIS RD-07–08, NEXUUM NX-01 and CALORIS RELATIONALIS CRL-07 retain the source, phase current, wrong-anchor control and moving clocks. [NV-01–05](https://github.com/femboy2112/SUCC/blob/b2399a22413275bf34ce52d4c78df7d7f55ba4f1/research/2026-12-13/principia_negativorum/README.md) and NV-08–10 distinguish signed rational counts from positive sources.
* [GA-33](https://github.com/femboy2112/SUCC/blob/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf/CHEBYSHEV_COLLATZ.md) and [R4-01](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/RADIX_FOUR_KERNEL.md) respectively give the curvature and the harmonic transfer normalization. Compare [Tao](https://doi.org/10.1017/fmp.2022.8) on orbit minima and [Weaver, paper 28 v3](https://rstation.ai/problems/collatz/papers/28) on longer-window compression and halving. Neither external estimate is used. The latter's power improvement for a different, longer test is one reason to specify the window precisely. No priority claim.

Use $w_n=8/[\pi^2(2n-1)^2]$, $x=\operatorname{oddpart}(n)$, $\omega(x)=\sum_{a\ge0} w_{2^a x}\asymp x^{-2}$. Write $y_0=x$, $2^{a_i}y_i=3y_{i-1}+1$ with all $y_i$ odd, $K_i=\sum_{l\le i}a_l$, $K_0=0$. A word $w$ of $m$ such gaps has
$$
 C=\sum_{i<m}3^{m-1-i}2^{K_i},\quad
 2^{K_m}y_m=3^m x+C,\quad
 Z=2^{-K_m}C\bmod3^m.
$$
Its odd sources form exactly one progression modulo $2^{K_m+1}$ by RO-19. The minimal source is the unique one below this modulus. The word in shortened ticks has ones at $K_i$, $i<m$. Thus $C$ is precisely GA-33's Chebyshev derivative at 1 for multiplier 3. The same word determines the lifted modulation
$$
 \log_2(y_i/x)=h_i+\sum_{l<i}\log_2(1+1/(3y_l)),\qquad
 h_i=\theta i-K_i,\quad \theta=\log_2 3.
$$
In particular no replacement of the $+1$ law by its homogeneous part occurs in the tests. The RO-03 entire function of the defect $d_j=1_{b_j=b_{j+1}}$ on shortened parities is $\sum d_j z^j/j!$ at an integer. RO-04's $1/7$ lower density on nonhitters and the literal quadratic phase detuning of RO-15 still apply. The density and detuning summaries alone are not used to recover winding. On a genuine positive odd lap $p$, $\sum_{i<p}\log_2(1+1/(3y_i))=K_p-p\theta$. A rational returned word must separately pass the divisibility and sign tests below.

Use base-two entropy and define
$$
 t=\log_2\frac{\theta}{\theta-1}\in(1,2),\qquad
 h=H_2(1/\theta),\qquad E=\theta h=t\theta-\log_2(2^t-1).
$$
The reference used for tilting is the probability $q(a)=(2^t-1)2^{-ta}$ on positive gaps. Its mean is $\theta$ and $q^m(w)=2^{-Em+t h_m}$. Its increments $\theta-a$ have zero mean and exponential tails. It is an auxiliary law.

## UC-J1 · A sharp selected source mass

Let $H\ge3$ be an integer. Define two events
$$
 A_m(H)=\{y_i\ge H,\ 0\le i\le m\},
 \qquad B_m(H)=\{x\ge H,\ H^{i+1}2^{K_i}\le x(3H+1)^i,\ 1\le i\le m\}.
$$
Write a superscript $0$ for restriction to the minimal representatives at depth $m$. Then $A_m\subset B_m$ by the literal product above. For every sufficiently large **fixed** integer $L$ and $m=\lceil\log_3 H\rceil+L$,
$$
 \boxed{\Pr(A_m^0)\asymp\Pr(B_m^0)\asymp\Pr(A_m)\asymp\Pr(B_m)
 \asymp H^{h-2}(1+\log H)^{-3/2}.} \tag{1}
$$
All probabilities use $\omega$. Constants may depend on $L$. The upper bound works for every fixed offset and every later depth, even when the minimal representatives change, by inclusion in the earlier **unrestricted** gate. RO-20's unrestricted nonminimal error $\asymp3^{-m}$ alone would be larger than the whole right side.

**Uniform barrier estimate.** In the shell $2^dH\le x<2^{d+1}H$, $d\ge0$, the gate requires $h_i\ge-B$ with $B=d+2$ for large $H$, since $m\log_2(1+1/(3H))<1$. Write $D_m(B)$ for these words and $Z_u(B)=\sum_{D_m(B)}2^{-uK_m}$. For $u=0,1$,
$$
 Z_u(B)\ll (1+B)2^{(E-u\theta)m+(t-u)B}(m+1)^{-3/2}. \tag{2}
$$
Indeed for $v=B+h_m\ge0$ the surviving critical probability at that exact endpoint is at most $C(1+B)(1+v)(m+1)^{-3/2}$ by SV-1 (4). The constant is uniform in the starting and ending heights. The proof there splits into thirds, paying a survival probability from each end and a largest free atom in the middle. Multiply by $2^{(E-u\theta)m+(t-u)(B-v)}$ and sum over the endpoint lattice of spacing one. Centering fixes $t$ here. The inverse-square law has mean gap $4/3$ and fails that centering.

Each progression contributes at most $1+2^dH2^{-K_m}$ labels to its shell. Multiplying (2) by $O(H^{-2}2^{-2d})$ with the appropriate progression factor bounds the shell mass by
$$
 C H^{-2}2^{Em}(m+1)^{-3/2}(1+d)2^{-(2-t)d}. \tag{3}
$$
This sums since $t<2$.

**Lower bound on the minimal sector itself.** Take $K_m=\lfloor\theta m\rfloor$ and $h_i\ge0$ throughout. At least $c2^{Em}(m+1)^{-3/2}$ words qualify. There are $\binom{K_m-1}{m-1}$ positive compositions, of order $2^{Em}/\sqrt{m+1}$ by Stirling, and rotating after a minimum yields a surviving composition with at most $m$ preimages. Each word has a different minimal positive representative below $2\cdot3^m$. Every such representative stays at or above itself through time $m$ by the exact positive offset.

Discard representatives below $H$. Their first $r=m-L=\lceil\log_3 H\rceil$ gaps survive the zero barrier. By (2) at length $r$ there are at most
$$
 Z_0(0)+H Z_1(0)\ll 2^{Er}(r+1)^{-3/2}
$$
such **labels**, using disjoint progressions and determinism of the continuation. Choosing a fixed large $L$ makes this less than half the lower count for all large $H$. Each remaining label carries weight $\gg_L H^{-2}$. This proves (1) without assuming a uniform distribution of the least residues.

## UC-J2 · How much of the actual history survives projection?

Condition $\omega$ on either $A_m^0$ or $B_m^0$ in (1), and call the resulting word law $\nu$. The source is determined by its word. Then
$$
 \boxed{H_\nu(Z)=Em-\tfrac32\log_2(m+1)+O(1),\qquad H_\nu(w\mid Z)=O(1).} \tag{4}
$$
These are averages for a random source under the specified conditional law. Individual decoding need not be unique.

Indeed (3) gives bounded mean and entropy of $d$. Minimality gives $h_m\le \theta m-\log_2 H+1=O_L(1)$, while $h_m\ge-d-2$. Thus the integer $K_m-\lfloor\theta m\rfloor$ has bounded absolute first moment and entropy. Every word has conditional probability at most $C(m+1)^{3/2}2^{-Em}$ by minimality and (1). This gives the lower bound on word entropy. For the upper bound condition on $d$ and use the logarithm of (2) at $u=0$.

It remains to bound the real carry $J=C/3^m=\frac13\sum_{i<m}2^{-h_i}$. In (2) for $u=0$ we can insert the factor $J2^{-B}$ without changing the bound up to a constant. For a mark at $i$ split the killed walk there and apply SV-1 (4) twice. Summing the intermediate height $z$ costs at most $C\sum_z(1+z)^2 2^{-z}$ on its nonnegative translated lattice. The endpoint sum is as before. Finally
$\sum_{i=0}^{m-1}(1+i)^{-3/2}(1+m-i)^{-3/2}\ll(1+m)^{-3/2}$
by splitting at halfway. Multiplying by the maximal shell weight, summing (3) and dividing by (1) gives $\mathbb E_\nu[J2^{-d}]\ll1$. Hence $\mathbb E_\nu\log_2(1+J)\ll1$, and $\lfloor J\rfloor$ has bounded entropy by comparison with probabilities proportional to $(1+j)^{-2}$.

Given $Z,K_m,\lfloor J\rfloor$, the congruence $C\equiv 2^{K_m}Z\bmod3^m$ fixes $C$. Subtract its leading term $3^{m-1}$, read the binary valuation of the remainder to recover $K_1$, subtract that term and iterate until $K_{m-1}$ is known. This is the SV-2 decoder. The transfer to the actual conditional law proves (4). Only the odd part of $n$ is reconstructed this way. The initial power of two remains a separate tag.

## UC-J3 · The full inverse pressure at a genuinely selected endpoint

Keep the actual conditioning of UC-J2. For $1\le s\le2$ use the **unrestricted** inverse kernel on $\mathbb Z/3^m$
$$
 P_{m,s}(z)=\sum_{w:Z(w)=z} 2^{s h_m(w)},\quad
 F(s)=3^{s-1}/(2^s-1),\quad D_{m,s}=P_{m,s}/F(s)^m.
$$
Set $P_{0,s}=1$. All positive gap words, including arbitrarily large gaps, contribute to the kernel. It measures the homogeneous slope of actual inverse branches. RO-21 accounts separately for the $+1$ weight correction. The following estimate concerns the real arithmetic choice of the **argument**.

For every $A>0$, there is a $C_A$ such that, with conditional probability at least $1-O_A(m^{-A})$,
$$
 \boxed{\sup_{1\le s\le2}
 \left|\log_2 D_{m,s}(Z)+m\log_2 F(s)\right|
 \le C_A\sqrt{m\log(m+1)}.} \tag{5}
$$
In particular the normalized pressure typically increases exponentially at every fixed $1<s<2$ even on these finite selected prefixes. This proves an upper and lower rate at the moving window. Uniformity in $s$ does not extend to uniformity in source.

**Step 1. Split every rival at its minimum.** Write a rival word as $uv$ at the first minimum of $h_i$, including $h_0=0$. Set $i=|u|$, $r=m-i$. Its prefix has all $h_l\ge h_i$ and $h_i\le0$. Its suffix has nonnegative relative partial heights. A given suffix must have $Z(v)=z\bmod3^r$ and determines the required prefix residue modulo $3^i$ by
$$
 Z(u)=(2^{K(v)}z-C(v))/3^r\pmod{3^i}.
$$
This is well defined by choosing any integer lift of $z$. For $i>0$ and a fixed prefix total $k$, the carry bound $C(u)\le i2^k/3$ follows by summing $2^{-h_l}\le 2^{-h_i}$. At most $1+i2^k/3^{i+1}$ prefixes give the required residue by the decoder. Multiplying by $2^{s h_i}\le 3^i2^{-k}$ costs at most $1+i/3$ at each $k$. Sum up through $10i$. Beyond this, even dropping the residue constraint, the sum is bounded by
$$
 3^i(3/4)^{10i}\left[\sum_{a\ge1}(2/3)^a\right]^i
 =[6(3/4)^{10}]^i\le1.
$$
This gives a total prefix cost $O((1+i)^2)$. For the suffix the slopes are at least one. Bounding its contribution by critical powers for $s\le t$, and by the squared $\ell^t$ norm for $s>t$, gives the deterministic inequality
$$
 \sup_{1\le s\le2}P_{m,s}(z)
 \le C(m+1)^2\sum_{r=0}^m
 \left(P_{r,t}(z\bmod3^r)+P_{r,t}(z\bmod3^r)^{2/t}\right). \tag{6}
$$
For $s>t$ the inequality uses $a^s\le a^2$ for $a\ge1$ and $\sum a^2\le(\sum a^t)^{2/t}$. No correlation of different cuts is discarded as independence.

**Step 2. Dominate the selected word law.** By the shell weight and (1),
$$
 \frac{\nu(w)}{q^m(w)}
 \le C(m+1)^{3/2}2^{-2d-t h_m}
 \le C'(m+1)^{3/2},
$$
where $h_m\ge-d-2$. Thus even the relative entropy in bits is at most $\frac32\log_2(m+1)+O(1)$. This comparison uses both the floor event and the reciprocal-height prior. It does not replace a fixed seed by a geometric word.

Let $G_R$ require $|h_i|\le R$ at all cuts. The critical centered increment has moment generating function bounded by $\exp(Cu^2)$ for $|u|$ small by Taylor expansion. Apply Markov's inequality at $\pm c R/m$ for small $c$, then a union bound and the density comparison. For $1\le R\le m$,
$$
 \nu(G_R^c)\le C(m+1)^{5/2}\exp(-c' R^2/m).
$$

**Step 3. Control all projected terminal addresses.** On $G_R$ every suffix has its own partial heights in $[-2R,2R]$. For a given residue modulo $3^r$, the suffix has $O(m+1)$ clock choices and at most $1+r2^{2R}/3$ offsets per clock, by the same decoder. Each such suffix has $q^r$ mass at most $2^{-Er+2tR}$. The unrestricted earlier letters have $q$ mass one. Hence
$$
 \nu(G_R,\ Z\bmod3^r=z)\le C(m+1)^{7/2}2^{-Er+(2+2t)R}.
$$
On the other hand $\sum_z P_{r,t}(z)=2^{Er}$ exactly by the geometric sum. Multiplying and summing over residues and $0\le r\le m$ gives
$$
 \mathbb E_\nu\left[1_{G_R}\sum_{r=0}^mP_{r,t}(Z\bmod3^r)\right]
 \le C(m+1)^{9/2}2^{(2+2t)R}.
$$
Choose $R=C'_A\sqrt{m\log(m+1)}$ and apply Markov at $(m+1)^A$ times this bound. Equation (6) gives the upper half of (5). The actual word alone contributes $2^{s h_m}\ge2^{-2R}$ on $G_R$, giving the lower half. Finitely many small $m$ may be absorbed by the probability constant.

**Stronger bound above the critical exponent.** For $t\le s\le2$ replace the square root in (5) by $\log(m+1)$ with the same tail quantifier. Indeed within shell $d$ minimality and the winding gate give
$$
 \log_2 H+d-1 < K_m\le\theta m+d+2.
$$
This leaves $O_L(1)$ clocks. At a specified terminal residue there are at most $1+m2^{d+2}/3$ possible offsets per clock since $J\le m2^{d+2}/3$. Each word has conditional probability at most $C(m+1)^{3/2}2^{-Em-2d}$. Summing over shells shows that the largest terminal atom is $O((m+1)^{5/2}2^{-Em})$. Therefore
$$
 \mathbb E_\nu P_{m,t}(Z)\ll(m+1)^{5/2},\qquad
 P_{m,s}(Z)\le P_{m,t}(Z)^{s/t}.
$$
The first estimate is an actual selected **moment** of the full pressure. The second uses monotonicity of sequence norms. Markov gives a polynomial upper bound outside conditional probability $O_A(m^{-A})$. The selected word contributes at least $2^{-2(d+2)}$, and (3) gives $d=O_A(\log(m+1))$ with the same tail. For $s<t$ the norm monotonicity goes in the wrong direction, which is why (6) is useful.

**Information cost of using the wrong aperture.** Combining (4) with $E=\theta+\log_2 F(t)$, the relative entropy of the selected terminal distribution to uniform ternary counting is
$$
 -m\log_2 F(t)+\tfrac32\log_2(m+1)+O(1).
$$
So the exceptional direction of maximal exponential density in (5) is already paid for by the selected conditional distribution's entropy deficit. This result quantifies why a reference contraction alone cannot be reused as a selected estimate. It does not require a physical entropy interpretation.

## UC-J4 · A usable bound after a finite authenticated head

If all positive odd labels below $H$ are certified, every nonhitter passes $A_j(H)$ at every depth. Consequently
$$
 W_{\rm bad}\le\Pr(B_m(H)),\qquad
 V_j(H)=\Pr(B_j^0(H))\le\Pr(B_m(H))\quad(j\ge m).
$$
The first bound is conditional on the head certificate. The second is unconditional. Equation (1) gives a savings factor of order $H^{h-1}(1+\log H)^{-3/2}$ against a raw reciprocal-square tail. Letting $H$ increase without a corresponding proof of its head would assume the unresolved claim. Also $B_j^0$ itself need not be nested.

**Finite arithmetic.** [Executable](probes/collatz_pressure.py) and [raw output](probes/collatz_pressure.json) use Python integers and fractions. For $H=8192$ all 4,096 odd labels below the floor hit 1 within 96 odd steps. To certify the remaining mass split into 36 shells $[X,2X)$ with $X=2^d H$. At cut $i$ use the largest $k$ with $H^{i+1}2^k\le 2X(3H+1)^i$. Starting with a single empty word at total zero, update counts at $k$ by summing the previous counts at all smaller totals and dropping totals above this cap. This relaxes only the dependence on $x$ *within* the shell. Each final word supplies at most $\lceil X/2^{k+1}\rceil$ labels there. Cap the sum by the odd label count and multiply by $8/[27(X-1/2)^2]$, using RO-20 and $\pi>3$. At $Y=2^{36}H$ the remaining tail is at most $8/[27(Y-3/2)]$ by integrating over all integers. Taking the best of the valid bounds at depths 1–15 (attained at 7) gives
$$
 W_{\rm bad}<0.000013121757.
$$
This improves on RO-24's quoted $0.000024787765$ at the same finite head. The tests differ. Here the small head is directly authenticated, the omitted infinite tail is estimated by a winding count, and the bound applies to bad mass. It is not a claim about the finite Abel observable in RO-24 or a verification record.

**Crucible and scope.**

* **OBSERVED.** At $m=2,\ldots,8$, $H=3^{m-1}$, on $[H,8H)$ a composition bank and a separate forward oracle agreed for each selected label, terminal, clock, gate and minimality. The displayed raw weight floors use $2^{64}\sum_x(2x-1)^{-2}$ rounded down on minimal odd floor survivors only. No factors for the initial even lifts enter that diagnostic. These tests do not validate an asymptotic onset for $L$.
* **OBSERVED.** 46,147 words through length six with $K\le3m+2$ tested against the minimum split, inverse congruences, affine labels and unrestricted harmonic pressure, the latter summed by geometric series modulo the order $2\cdot3^{m-1}$ of 2 (by $v_3(4^n-1)=1+v_3(n)$). These are related arithmetic implementations, not blind witnesses.
* **REFUTED.** Uniform subexponential pressure on all minimal prefixes. For $x=2^{m+1}-1$ all gaps through $m$ equal one, $y_m=2\cdot3^m-1$ and $P_{m,s}(-1)\ge(3/2)^{sm}$. The source changes with $m$ and eventually lies below the moving floor in (1). The signed anchor $-1$ consumes one binary valuation per shared shortened tick. More generally a shared branch scales the difference by $3^b/2$, its 2-adic norm by 2 and its 3-adic norm by $3^{-b}$, with product one and every other place unchanged.
* **REFUTED.** A periodic word certifies a positive integer lap. The affine anchor $C/(2^{K_m}-3^m)$ requires both positivity and divisibility. Gap 3 closes at $1/5$; $-1,-5,-17$ are signed integral controls. The positive $5x+1$ mutation at 13 has odd lap $13,33,83,13$ and cannot inherit the multiplier-3 critical tilt. The positive root 1 has gap 2. The probe covers these and the long-prefix construction up to 128 gaps.
* **OPEN.** The next discriminator is a bound on nested **continuations** after the first window. Under the conditional law on $A_m^0(H)$ the integer source is fixed by its word. Granting fresh iid suffixes at that point would erase exactly the relation under test. A fixed-floor estimate $\Pr(B_j^0(3))\to0$ would settle the survivor question with RO-20. No such conclusion follows from (1) or (5).
