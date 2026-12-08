# Reading the real phase at a chosen radix cut

Fix an integer radix $b\ge2$, with $b=2,10$ for the proposed observation. A radix cut of depth $K$ uses $M=b^K$. For a rational whose reduced denominator is coprime to $b$, write $[x]_M$ for its least nonnegative residue. In a residue word written with exactly $K$ ordinary base-$b$ digits, the real number $[x]_M/M$ places the radix point before the displayed word. This normalization reads the highest retained position first. In the decimal case the integer $[x]_{10^K}$ can be assembled from $[x]_{2^K}$ and $[x]_{5^K}$ by CRT.

## Exact phase transport at every depth

Let $x=a/d$ be any reduced rational with $d>0$. Factor $d=ce$, with all prime factors of $c$ dividing $b$ and $e$ coprime to $b$. Choose $j=[a e^{-1}]_c$, setting $j=0$ for $c=1$. Put
$$
t=j/c,\qquad y=x-t=A/e .
$$
Here $A=(a-je)/c$ is an integer and $(A,e)=1$. The quantity $t\in[0,1)$ is the principal fraction supported on the primes dividing $b$. The remainder $y$ is integral at all of those primes. For the original BBP states $d$ is odd, so $t=0$ at radix two, while radix ten may require a genuine 5-primary fraction.

Set $r_K=[-y]_M$ and $w_K\equiv M\pmod e$. For $e=1$ we can take $w_K=0$. In the circle $\mathbb T=\mathbb R/\mathbb Z$ the exact observation equation is
$$
 [x]-[t+w_K r_K/M]=[w_K y/M].
$$
Indeed $J=e(y+r_K)/M\in\mathbb Z$ by the cut congruence. Then $MJ\equiv A\pmod e$ and $w_K J/e\equiv A/e\pmod1$. This simultaneously accounts for sign, integer wrap, and the location of the cut. Among integer multipliers that send $J/e$ back to $A/e$ for every $A$, the requirement $w_K\equiv M\pmod e$ is necessary by taking $A=1$. The centered residue minimizes the absolute amplification of the unknown correction. In particular
$$
 \big\|x-t-w_Kr_K/M\big\|_{\mathbb T}\le |w_K|\,|y|/M\le e |y|/(2M).
$$
These statements continue to hold with a known multiple $E$ of $e$ coprime to $b$, and $w_K$ centered modulo $E$, with $E$ in the error bound. This choice can use a source denominator envelope.

## A block that reads the fraction word for word

For $e>1$ put $\ell=\operatorname{ord}_e(b)$. At depths divisible by $\ell$, the ordinary multiplier $w=1$ already works. More generally $B_K=[A M^{-1}]_e$ determines the cut phase. In the circle,
$$
 [r_K/M]=[B_K/e-y/M].
$$
For fixed $x$, as $K\to\infty$ along each residue class modulo $\ell$, $r_K/M\to B_K/e$ in the real line. The limit belongs to $(0,1)$ because $A$ is a unit modulo $e$. There are exactly $\ell$ such limit values. In particular, changing the sign of the adic lift interchanges the phase and its negative. An arbitrary sequence of cut depths can visit several limits. For $y=1/7$ in radix ten the numerators at residues $K=0,1,2,3,4,5\pmod6$ are $1,5,4,6,2,3$.

There is an exact finite word parser. If $b^K>e|y|$, the two interior representatives stay within $(0,1)$ after the error, so $r_K=M B_K/e-y$ as an equality of rationals. With $P=b^\ell$, $B_{K+\ell}=B_K$, so subtraction eliminates the error exactly.
$$
 C=(r_{K+\ell}-r_K)/b^K=(P-1)B_K/e .
$$
Thus the next $\ell$ digits, read as an ordinary block $C$ with leading zeroes retained, give the exact rational $B_K/e=C/(P-1)$. At a cut aligned to the order, the real phase is $\{t+C/(P-1)\}$. Off that phase, it is $\{t+w_K C/(P-1)\}$. For $e=1$ the phase of $y$ is already zero. Classical eventual periodicity of rational local expansions supplies useful context for this direct block calculation. [Conrad, The p-adic Expansion of Rational Numbers](https://kconrad.math.uconn.edu/blurbs/gradnumthy/rationalsinQp.pdf)

For the first original BBP state $x=47/15$, the decimal principal fraction is $t=4/5$ and $y=7/3$. The two negative local cuts at depths 2 and 3 are 31 and 331. Their new digit is 3, so that $\{x\}=\{4/5+3/9\}=2/15$ exactly. At depth 2 the single-cut approximate phase is $\{4/5+31/100\}=11/100$, with signed error $7/300$. This also illustrates why a 5-primary fraction must be paid when changing from binary to decimal.

## A moving cut for the literal selected orbit

Take the original $U_0=0$, $U_n=16U_{n-1}+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$. The forcing is positive and at most four, so $H_n=1+4(16^n-1)/15$ bounds $|U_n-t_n|$. The combined even-denominator taps have odd denominator, since their sum is $-(3n-1)/((2n-1)(4n-1))$. Each state's reduced denominator divides $L_n=\operatorname{lcm}(1,\ldots,8n)$, by the original individual taps and the integral radix update. The part of $L_n$ coprime to $b$ is a usable $E_n$. The local principal part can itself be known from the source or from negative-place digits.

Choose the first cut $K_n$ satisfying $b^{K_n}\ge E_nH_n(n+1)^2$, and let $P_n=[t_n+w_{K_n}r_{K_n}/b^{K_n}]$. For all integers $h$ and all $N$,
$$
 \left|\sum_{n=1}^N\big( e^{2\pi i h U_n}-e^{2\pi i h P_n}\big)\right|
 \le \pi |h|\sum_{n=1}^N (n+1)^{-2}
 \le \pi |h|(\pi^2/6-1).
$$
This is an unconditional, signed-character transport for the selected source with explicit information retained. It yields equivalence of the corresponding Weyl cancellation questions. It leaves the common cancellation question open.

The number of radix positions at the required cut is $O(n)$. For integer $m\ge2$, $L(m)=\operatorname{lcm}(1,\ldots,m)$ divides $L(\lceil m/2\rceil){m\choose\lfloor m/2\rfloor}$. Passing from the upper half-size to $m$ introduces at most one higher power of each prime, and a power in this interval contributes a carry to the binomial valuation by the factorial floor formula. For even $m=2a$ use ${2a\choose a}\le4^a$. For odd $m=2a+1$ the two equal central coefficients give ${2a+1\choose a}\le4^a$. Induction gives $L(m)\le4^m$. Thus there is no need to store an entire period to obtain the moving approximate phase. This bounds the number of radix positions at a specified clock. Producing those digits, the envelope and the principal part have their own computational costs.

The older RETURN SEAM theorem recovers the exact phase using the carry residue $\lfloor U_n\rfloor\bmod 2^K$ at the cheaper depth $2^K\ge d_n$. It also proves a fixed-precision dyadic-only decoder repeatedly misses the selected real phase. The present cut trades the carry input for sufficient depth, the local principal fraction, and the denominator-phase multiplier. [RETURN SEAM, RS-02/03](../../2026-11-06/adelic_return_bridge/THEOREMS.md)

**Reproduction.** The accompanying [probe](signed_cut_probe.py) checks exact congruences and integer block identities, including partial cuts, both signs, an incorrect phase multiplier, missing local components and a decimal carry through zero. The selected-orbit error checks use exact rational circle distance.
