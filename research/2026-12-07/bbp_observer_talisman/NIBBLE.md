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
