# What one local nibble can certify

At clock $n$ the talisman can ask whether the raw return $Y_n=(U_{n+2}-U_n)/16$ falls in the middle half of the circle. Write $A_n=\lfloor16\{Y_n\}\rfloor$. The event $4\le A_n\le11$ is observable with the original zero-seeded rational source. Its occurrence guarantees a substantial difference between two authenticated circle phases. This gives a smaller target than four-bit saturation.

## A finite variance bound

Take $x=\pi/16$, $w_n=\exp(2\pi i\,16^{n-1}x)$, and let $W$ be the mean of $w_n$ over $B\le n<2B$. Write $p_B$ for the fraction of middle-half hits. The completed return is $Y_n^*=255\cdot16^{n-1}x$, so $w_{n+2}\overline{w_n}=\exp(2\pi iY_n^*)$. By the signed tail formula with one step of length two,

$$
0<Y_n-Y_n^*\le \frac{2}{(8n+1)(8n+2)(8n+3)}\le\delta_B,\qquad
\delta_B=\frac{2}{(8B+1)(8B+2)(8B+3)} .
$$

On a hit, $\cos(2\pi Y_n)\le0$. Thus the mean of $|w_{n+2}-w_n|^2$ is at least $2p_B(1-2\pi\delta_B)$. At the same time $|w_{n+2}-w_n|^2\le2|w_{n+2}-W|^2+2|w_n-W|^2$. The unshifted mean square is $1-|W|^2$. Shifting the shell by two ticks introduces at most $8/B$ into its mean square, since two new terms each cost at most four. This proves the finite bound

$$
1-|W|^2\ \ge\ \tfrac12p_B(1-2\pi\delta_B)-4/B.
$$

**Disclosed conditional implication.** If $\liminf_{B\to\infty}p_B>0$ on the genuine source, then the unit mode has $\limsup_B|W|<1$. Shifting the source clock one tick changes its mean by at most $2/B$. This yields the repository's R1 and hence R0. The lower density premise remains open. A periodic completed control with $x=1/7$ has nibble cycle $6,13,11$ and therefore hits on two of every three clocks. The stronger target of full normality still needs other information. [Signed source tail](../interferentia_mixed_history/MIXED_CLOCK.md) · [R0 and R1](../../../docs/PI_NORMALITY_FRONTIER.md)

## Original-source measurement

The shell starts $257,1025,4093,8191,32749$, half-open endpoints, threshold $4$ through $11$, and exact calibration clocks $1$ through $128$ were fixed before execution. The source interval is computed by flooring the four signed lanes of the first 65,538 BBP terms at scale $16^{65538+4}$, adding their summation and omitted-tail error, and propagating the resulting interval to each completed return. The positive raw tail bound above expands only its upper endpoint. The script compares both endpoints against the same nibble boundaries on a 48-bit grid. The independent calibration replays the four-lane rational recurrence with reduced fractions.

| Shell start $B$ | Certified hits | Clocks |
|---:|---:|---:|
| 257 | 133 | 257 |
| 1025 | 503 | 1025 |
| 4093 | 2066 | 4093 |
| 8191 | 4107 | 8191 |
| 32749 | 16255 | 32749 |

**Observed.** The enclosures resolve all 46,315 shell digits. The first 128 clocks agree with the separate exact rational computation. The receipt retains all sixteen bin counts per shell, the source interval charge and separation from cell boundaries. A future all-shell estimate would have to explain why a sequence of later shells cannot lose its middle nibbles. These five exact counts alone leave that possibility open.

Run `python nibble_probe.py` in this directory and compare its JSON output with the receipt. [Source](nibble_probe.py) · [Receipt](nibble_receipt.json)

## Which histories could make this specific compass go silent?

The following deduction moves the four-bit question from raw BBP readings to symbolic histories with a source-independent bound on the cost of crossing a threshold. It specializes the [earlier exceptional-set counting method](../../2026-11-15/three_count_hail_mary/EXCEPTIONAL_SET.md) to the compact-return observer.

**Uniform seam cost.** For any completed phase orbit $v_{n+1}=16v_n\pmod1$, the middle-half predicate can disagree with a reading displaced by at most $\delta_B$ only within distance $\delta_B$ of $F=\{1/4,3/4\}$. Both endpoints map to zero in one tick. If two such visits are $j$ ticks apart, then $1/4\le(16^j+1)\delta_B$ by circular distance to zero. With the genuine tail bound above, $\delta_B<1/(256B^3)$. Thus $K_B=1+\lfloor3\log_{16}B\rfloor$ obeys $(16^{K_B}+1)\delta_B<1/4$. Consecutive visits are separated by at least $K_B+1$ ticks. The discrepancy between raw and completed middle-half **frequencies** is at most

$$
\frac{1}{K_B+1}+\frac{1}{B}.
$$

This estimate holds even for an orbit spending almost all its time near zero. It uses the two specific thresholds and has no equidistribution premise. It applies uniformly to varying initial phases with the same tail bound.

**Consequence of a vanishing lower hit density.** On a subsequence of shells where $p_B\to0$, take a weak limit $\mu$ of the completed return laws. It is $T$-invariant for $T(v)=16v\bmod1$ because moving a length-$B$ shell by one changes only its endpoints. The open middle half has zero mass by the seam estimate and weak convergence. Also $\mu(F)=0$ since $T^{-1}\{0\}$ contains both $F$ and $\{0\}$, and has mass $\mu(\{0\})$. Stationarity therefore makes the middle digit set null at every later tick. Except on a null set, the entire one-sided history uses the eight hex digits $0,1,2,3,c,d,e,f$. Its compact coding image is the deleted-digit Cantor set $K$; hence $\operatorname{supp}\mu\subset K$. Conversely any shell limit supported there gives a subsequence with vanishing completed hit fraction since the interval boundary is $\mu$-null. The uniform seam bound transfers this conclusion to the raw port.

At depth $m$, $K$ is covered by $8^m$ cylinders of length $16^{-m}$ and uniform independent allowed digits attain the matching lower dimension. Thus $\dim_H K=3/4$, and the Shannon entropy rate of any such digit process is at most three bits per hex tick. For a shell word with at most $pB$ hits, $0\le p\le1/2$, there are at most $8^B\sum_{j\le pB}\binom Bj\le 2^{B(3+H_2(p))}$ possibilities, where $H_2$ is binary entropy in bits. The last inequality follows by weighting the binomial sum with Bernoulli parameter $p$ (at $p=0$ use continuity). This counts the deficit in the observed symbolic language. It makes no assertion about the program length of a computable real. For the primary rather than return phase, take the pullback of $K$ by multiplication by 255. Its finite collection of scaled copies has the same Hausdorff dimension.

**Which dimension describes the exceptional seed set?** In the enlarged class of all completed starting phases, the set having a subsequence of bad doubling shells has Hausdorff dimension $7/8$. For $v_1$ the first digit tested at clock $B$ is digit $B$, leaving $B-1$ free digits. Cover the low-hit event by cylinders of length $2B-1$ consisting of those free digits followed by the restricted $B$-word. The previous count bounds the number by $16^{B-1}2^{B(3+H_2(p))}$. For dimension exponent $s>(7+H_2(p))/8$ the covering cost summed over all large $B$ is a convergent geometric tail. Send $p$ down to zero for the upper bound. For sharpness choose separated $B_j$ with $\sum_{i<j} B_i=o(B_j)$ and restrict the digits in $[B_j,2B_j)$ to the eight allowed choices, allowing all sixteen elsewhere. Under independent uniform choices on these alphabets, the smallest asymptotic information per prefix digit is at the ends of the restricted shells and tends to $7/2$ bits. More precisely every sufficiently long length-$m$ cylinder has mass at most $2^{-(7/2-o(1))m}$ uniformly; between restricted shells the free choices only raise the rate. A length-$16^{-m}$ interval meets at most two positive-mass cylinder interiors. The mass bound yields dimension at least $7/8$. The null countable ambiguity of terminating expansions does not affect the construction. The same dimension holds after pulling back through the finite covering by 255. The $3/4$ support calculation and $7/8$ initial-phase calculation concern different objects.

**Arithmetic test that would change the verdict.** Exclude a selected shell law supported on $K$, or exhibit a sequence converging to one. The first outcome proves a positive lower density and hence R1. A sufficient stronger result would be a source-derived entropy rate greater than three bits for every subsequential completed-return law. The second outcome defeats this particular four-bit route; it does not settle every R1 route. Cardinality and dimension bounds in the ambient seed space cannot locate the authenticated π seed.
