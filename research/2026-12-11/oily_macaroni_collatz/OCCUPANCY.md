# Prescribing the real window and both arithmetic marks

**O1–O3 · proof draft.** Every target prime to 3 has a definite share of each sufficiently large observation cell relative to its height. Compare [FIBRES](FIBRES.md), [Z5](FLUX.md) and the prior inverse counting work cited in [BRIDGE](BRIDGE.md).

## O1. A lower bound for actual predecessors

For $T(x)=(3^{x\bmod2}x+(x\bmod2))/2$, let $y$ be any positive integer prime to 3. Let $L=\log_2(X/y)$, $L^{-1/100}\le\eta\le1$, and $M=2^m3^r$. For each fixed $A$, uniformly for $m+r\le A\log_2 L$, all classes $b\bmod M$ and all sufficiently large $L$,

$$
 \boxed{\displaystyle
 \#\{X\le N<(1+\eta)X:N\equiv b\bmod M,\ \exists j\ge0,\ T^jN=y\}
 \gg_A \frac{\eta X}{M y}.} \tag{O1}
$$

Using [RT1–2](TRUNCATION.md) one may take $m+r\le L^{1-\epsilon}$ for any fixed $0<\epsilon<1$, with constants depending on $\epsilon$. Use extended B1–3 with a slightly smaller $\epsilon$ to absorb fixed factors. In both cases one can require $j=O(L)$.

**Rotation estimate.** Write $\theta=\log_2 3,\ \mu=2-\theta$. For any $H$ consecutive integers the points $n\theta\bmod 1$ have interval discrepancy $O(H^{-1/15})$ uniformly in the initial phase. Indeed $\|h\theta\|\gg h^{-13.3}$ by [Lagarias, Lemma 2.2, (2.4)](https://arxiv.org/pdf/math/0512006#page=10) applied to $h/k$ approximating $1/\theta$ for $k$ nearest to $h\theta$. Take the last continued-fraction denominator $q\le H^{14/15}$. The next is $O(q^{13.3})$ by this inequality, so $q\gg H^{1/15}$. Each full block of $q$ points differs from a translated permutation of the $q$-grid by at most $1/q$ by the convergent estimate. Partition into full blocks and one remainder. The error is $O(1/q+q/H)$.

**Put the target in the good cylinder.** Use $B,Q_J,a_0$ from B2. Write $y=2^v u$ with $u$ odd. Choose $e$ with $e-v\ge1$ bounded by a constant for the fixed parameters such that

$$
 a=(2^e u-1)/3\equiv a_0\bmod 3^{Q_J},\qquad a>10(B+1).
$$

The order of 2 modulo $3^k$ is $2\cdot3^{k-1}$ since $v_3(4^{3^i}-1)=1+i$ by cubing. Thus one can hit $1+3a_0\bmod 3^{Q_J+1}$, a unit, with two sufficiently large exponents by adding periods. These are distinct odd predecessors of $u$ for the accelerated map. At most one can be periodic, because a cycle through $u$ has only one such predecessor on it. Choose a nonperiodic $a$. It is comparable to $y$ and reaches $y$ in $e-v$ shortened steps. No decision procedure for periodicity is used.

**Pay the binary mark first.** The class $b\bmod 2^m$ fixes the first $m$ parity bits and hence $T^m N=(3^h N+c)/2^m$ there, $h$ its odd count and $0\le c<3^h2^m$ by the affine formula. Set

$$
 Y=X3^h/2^m,\quad L'=\log_2(Y/a)=L+O(m+1),\quad
 c'=(3^h b+c)/2^m\bmod3^{h+r}
$$

using an integer representative of $b$. It suffices to count odd $z$ in $[Y(1+\eta/4),Y(1+3\eta/4)]$ congruent to $c'$ that reach $a$. Indeed $N=(2^m z-c)/3^h$ then differs from $b$ by a multiple of $M$, and the discarded shift $c/3^h<2^m=o(\eta X)$ keeps $N$ inside the interval.

**Align the real clock.** Use all integers $n$ in $|n-L'/\mu|\le\sqrt L$. In (B4) take the same $i=\lfloor L^{1/(5(P+1))}\rfloor$ throughout and surplus $h+r$. For each $p\in\Gamma_i$ ask for the integer $s$ in

$$
 n\theta+\log_2\frac{Y}{a-\beta_p}
 +[\log_2(1+\eta/3),\log_2(1+2\eta/3)]. \tag{O2}
$$

There is at most one. Over **all** $p$ at a fixed $n$ the number of candidate clocks is bounded by an absolute constant since $a>10(B+1)$. All are central, $s=2n+O(\sqrt n)$. For each fixed $p$ at least $c_1\eta\sqrt L$ dates work by the rotation estimate since $L^{-1/30}=o(\eta)$. Any word counted by $F_p$ differs in offset from $\beta_p$ by $O(e^{-c_2 d_i})=o(\eta)$. Thus its output $z=2^{s-n\theta}(a-\beta_w)$ has the required real size.

**Select the residues.** For each candidate $(n,s)$ evaluate (B4) at the single residue

$$
 y_{n,s}=a-3^n2^{-s}c'\pmod{3^{n+h+r}} .
$$

It reduces to $a$ at precision $Q_i$. By (B0), exactly the legal words with the stated ternary mark are retained. Sum over those $p$ for which (O2) chose this clock, then sum over clocks and dates. The error is $O(L^{-1/6})=o(\eta)$ because there are only $O(\sqrt L)$ date-clock pairs and $\pi_n(s)\asymp L^{-1/2}$. The main term, interchanging the prefix and date sums, is at least

$$
 c_3\sum_p g_{i,p}(a)\,\eta\sqrt L\,L^{-1/2}
 =c_3\eta g_i(a)\gg\eta
$$

by (B3). Each word contributes density $3^{n+h+r}2^{-s}\asymp 3^{h+r}a/Y$. Distinct words give distinct $z$ by uniqueness of the forward accelerated gaps at a fixed length and nonperiodicity of $a$ across lengths. There are therefore $\gg\eta Y/(3^{h+r}a)\gg\eta X/(My)$ distinct inputs. The shortened time is $m+s+e-v=O(L)$. This proves (O1).

## O2. Antichains and the observer

For a finite set of pairwise unreachable targets prime to 3 the sets counted in (O1) are disjoint. Hence $\sum_y 1/y\ll 1$ for **every** such antichain by taking $X$ sufficiently large and then finite exhaustion. A weak component consists of the labels whose forward paths eventually meet that of any representative. It contains a unit $y$ at most twice its least label, since an odd multiple of 3 has a unit successor after stripping any even factors. Thus (O1) gives a lower bound in every observation cell for every fixed component.

If two components exist, their membership cannot be separated with vanishing conditional error by a rule using only the stated window and the two marks. For uniform input on the cell each has probability bounded below by a positive constant depending on its representative. Even an optimal binary rule for membership in the first component has error at least the smaller lower bound. This is a counting consequence for the observer of [#885](https://github.com/femboy2112/SUCC/pull/885). See [TRANSFER](TRANSFER.md) for the asymptotic independence statement.

## O3. Hostile regimes

* For $3\mid y$ the only preimages are on the doubling ray. No positive fraction is possible. For a periodic target, counting all words at every length without the detour can count one point repeatedly.
* A fixed parity prefix can force $3\mid z$. Restricting the final output in B3 to units would lose these cells. Conversely a plain estimate without $h$ surplus ternary digits cannot guarantee divisibility in the binary pullback.
* A countably infinite list of positive densities with a summable lower envelope is compatible with these inequalities. A next test is to exploit the component's own records to strengthen that envelope. [Finite checks](bridge.json) exercise the arithmetic correspondences, not the asymptotic constants.
