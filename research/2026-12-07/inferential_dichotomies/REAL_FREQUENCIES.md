# A sparse family of Fourier estimates for the selected real returns

Let the original four BBP taps and zero seed give $U_n$, and fix a positive integer lag $d$. Write $V_n=U_{n+d}-U_n$. We use the latest [local rotation theorem, MV-05–08](../../2026-12-06/interferentia_mantissa_cocycle/ROTATION.md) and the [actual four-tap conductor theorem, CC-03/04](../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md). Their hypotheses include the proved source isometries and the bounded occupied-depth losses at 5, 37 and 73. We deduce estimates for integer Fourier frequencies of the **entire real rational return**. The multiplier, window and error are specified. This is a paper deduction from the two imported results.

## One frequency across a whole natural shell

For an integer shell $B\le n<2B$, fix $S=\{5,37,73\}$ and $\ell_p=\lfloor\theta\log_p B\rfloor$ with $\theta>0$. Write $K_p(m)=\lfloor\log_p(8m)\rfloor$. Put $E_B$ equal to the least common multiple of the odd lane envelope $L_P(2B+d)$ and the three $p^{K_p(2B+d)}$. It clears every $V_n$. Define
$$
 Q_B=\prod_{p\in S}p^{\ell_p},\qquad H_B=E_B/Q_B.
$$
Use all sufficiently large $B$ so each depth is positive. The complementary primary coordinates of $H_B V_n$ are zero. At $p\in S$ write $u_{p,B}=H_B/p^{K_p(2B+d)-\ell_p}$, a $p$-unit. Applying the finite rational primary decomposition gives the exact circle identity
$$
 [H_B V_n]=\sum_{p\in S}\big[u_{p,B}p^{K_p(2B+d)-K_p(n+d)} Z_{p,n}\big],\qquad
 Z_{p,n}=\frac{[p^{K_p(n+d)} V_n]_{p^{\ell_p}}}{p^{\ell_p}}.
$$
Indeed the $p$-primary fraction of $V_n$ is $a/p^{K_p(n+d)}$ with $a=[p^{K_p(n+d)}V_n]_{p^{K_p(n+d)}}$. Reducing $a$ modulo $p^{\ell_p}$ after multiplication gives the displayed formula. The scale difference is zero or one, since the ratio of largest to smallest address here is at most three. Thus one single common multiplier works on the whole shell, including prime-depth transitions.

Condition on any one of the actual joint source addresses of MV-06, which fixes a time residue modulo $M=2^a 3^2 5^c$; set $a=\lfloor\alpha\log_2 B\rfloor$, $c=\lfloor\gamma\log_5 B\rfloor$, with $0\le\gamma<\theta$ and $\alpha+4\theta<1$. The average $\mathbb E_B$ below gives equal weight to every selected time in this class in the shell. On each of the source plateaus, MV-06 supplies a Cartesian product of translated cyclic grids on complete chronological cycles. Multiplying the individual $p$-coordinates by the displayed unit and possibly one power of $p$ preserves their translated-grid form. Write $m'_p$ for the reduced order, at least $m_p/p$ where $m_p$ is the order in MV-06. Since they are prime powers at distinct primes, addition maps their product bijectively onto a translated circle grid of order $P'=\prod m'_p$. If using the original complete cycle of length $\prod m_p$, every image point occurs equally often there. The grid translation and the order can vary by plateau. By the bounded depth losses and the complete-cycle error count of MV-07 there are constants uniform in the conditioned class such that
$$
 P'\gg_d B^{3\theta-\gamma},\qquad
 \eta_B=\frac{\#\{\text{uncovered starts}\}}{\#\{\text{all selected starts}\}}\ll B^{\alpha+4\theta-1}.
$$
The exponents in this display absorb the fixed loss of at most one digit per prime for the common-frequency convention. In particular $|\mathbb E_B e(jH_B V_n)|\le\eta_B$ for every integer $0<|j|<\min P'$ over completed plateaus, with $e(x)=\exp(2\pi i x)$. This statement about growing integer frequencies is uniform within the specified range.

## Arbitrary real modulation, with an exact exceptional-mode count

For any complex weights $|w_n|\le1$, any integer $J$, and $1\le T\le\min P'$, orthogonality gives
$$
 \left(\frac1T\sum_{j=J}^{J+T-1}|\mathbb E_B w_n e(jH_BV_n)|^2\right)^{1/2}
 \le T^{-1/2}+\eta_B .
$$
On one full grid cycle the $T$ tested characters are orthonormal for the empirical inner product, including repeated visits with equal multiplicity. Bessel's inequality bounds the unnormalized frequency energy of the $T$ averages there by one. Average the vectors from all complete cycles using their original chronological masses and use the Euclidean triangle inequality. Each uncovered term contributes at most $\sqrt T$ times its mass. This proves the estimate for any starting $J$. In particular when $w_n=e(hV_n)$, it controls **the actual Fourier transform** at the frequencies $h+jH_B$ for *every* integer offset $h$. At most $\delta^{-2}(1+\sqrt{T}\eta_B)^2$ modes in the interval can have magnitude at least $\delta>0$.

For example with fixed address depths ($\alpha=\gamma=0$) take $\theta=2/11$ and $T\asymp B^{6/11}$ with sufficiently small coefficient. Then $\eta_B=O(B^{-3/11})$, the root mean square is $O(B^{-3/11})$, and the number of modes of magnitude at least any fixed $\delta$ in each such interval is $O_d(\delta^{-2})$. The same estimate holds on the unconditioned shell by averaging the fixed classes. The unrestricted weight allows modulation by an actual completed-phase character as well, but the $jH_B$ factor in this theorem always samples the rational return.

## What the fixed-frequency target still costs

CC-04 gives $\log\operatorname{den}(V_{2B-1})=(12+o(1))B$, while $\log E_B=(12+o(1))B$. Stripping the three named primes changes these logarithms by at most $O_d(\log B)$. Consequently $\log H_B=(12+o(1))B$ is first-order optimal **among integer multipliers that annihilate the full complementary primary fraction at every shell time**. Even demanding this at just the last time forces divisibility by its complement denominator, since the complementary fraction is reduced. These are sparse high frequencies. The known $O_d(B^{-3})$ real return-tail bound, multiplied by $H_B$, supplies no vanishing absolute-error budget for replacing the rational character by its completed version.

There is also a source-specific obstruction to moving a fixed mode to these frequencies by a nearby chronological shift. Let $t=t_B\ge1$ be an integer with $t=o(B)$ and choose $n=2B-1-t$; both times are in the shell eventually. For any fixed $h\ne0$ and *every* integer $j$, the reduced denominator away from $S$ of
$$
 h V_{n+t}-(h+jH_B)V_n
$$
has log $(12+o(1))B$, uniformly in $j$. Indeed $V_{n+t}=16^t V_n+I$ where $I$ is a finite integral linear combination of the actual taps in the two transition windows. Their denominators divide the least common multiple of $w=8(t+d)+O(1)$ consecutive positive integers of size $O(B)$. For an interval ending at $m$ its lcm divides $\operatorname{lcm}(1,\ldots,w)\binom m w$: at each prime, all levels above $\lfloor\log_p w\rfloor$ hit by an interval denominator contribute one to the binomial valuation by the factorial floor formula. The elementary $\operatorname{lcm}(1,\ldots,w)\le4^w$ and $\binom m w\le(em/w)^w$ give $\log\operatorname{den}(I)=o(B)$. Since $\log|h(16^t-1)|=o(B)$, multiplication by this nonzero integer and addition of $hI$ can remove at most $o(B)$ in log denominator from $V_n$. Subtracting $jH_B V_n$ removes no additional complementary denominator; this number is integral at every omitted prime. CC-04 at $n\sim2B$ gives the lower bound, and $E_B$ gives the upper bound. This excludes exact identification even allowing a subexponential-denominator correction on the whole shell. A large denominator alone cannot bound real circle distance from below at a useful scale.

Finally the observation-level choice $V'_n=\{H_BV_n\}/H_B$ preserves the exact cyclic grids, all their nonzero-character cancellations, and the weighted Bessel bound, yet $|\mathbb E_B e(hV'_n)-1|\le 2\pi|h|/H_B$ for fixed $h$. The fixed mode $j=0$ may therefore be among the boundedly many exceptions at every scale. This construction changes the underlying path. It diagnoses the invalid implication for a proposed proof that uses the frequency estimate alone. A successful argument could exclude the exceptional fixed index through the *actual* forward injections and real phase transport. The present result supplies no such exclusion.

[Reproducible finite arithmetic and hostile controls](real_frequency_probe.py)
