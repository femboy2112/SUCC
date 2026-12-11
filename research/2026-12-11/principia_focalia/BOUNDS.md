# The sparse score on actual BBP records

**IF-1 · Certified finite calculation.** These outward intervals enclose both the literal raw and cofactor values of $\mathcal E_j$ in [IR-1](RAIL.md), with $B=2^j$ and $L=\lfloor j/2\rfloor$. Each mode label includes $h,d,k$. There is no π-digit input. The mean column is the **raw** score averaged over a uniformly shifted homogeneous seed, shown rounded. Comparisons use its exact fraction. The snapped chart need not have this mean.

| $B$ | Labels | Selected score interval | Raw seed mean | Selected vs mean |
|---:|---:|---:|---:|---|
| 16 | 8 | 0.075994837 – 0.075994926 | 0.117187500 | below |
| 32 | 10 | 0.051732996 – 0.051733088 | 0.060546875 | below |
| 64 | 48 | 0.091424596 – 0.091424967 | 0.123046875 | below |
| 128 | 56 | 0.044708118 – 0.044708492 | 0.062011719 | below |
| 256 | 208 | 0.100350493 – 0.100351712 | 0.101165771 | below |
| 512 | 234 | 0.042829542 – 0.042830763 | 0.050682068 | below |
| 1024 | 800 | 0.078575681 – 0.078579440 | 0.078048706 | above |
| 2048 | 880 | 0.036436487 – 0.036440248 | 0.039043427 | below |
| 4096 | 2,904 | 0.058997935 – 0.059009315 | 0.059067607 | below |
| 8192 | 3,146 | 0.027647543 – 0.027658924 | 0.029537410 | below |
| 16384 | 10,192 | 0.044265876 – 0.044300114 | 0.044430882 | below |

The shell at 1024 **refutes** a termwise conjecture that the raw zero-seed score never exceeds its homogeneous seed average on these dyadic shells. It does not refute an eventual bound, a bound by a constant multiple, or the boundedness needed by IR-3. At 16384 a point lock has score $1490853/2048$ by exact mode counting. This comparison is one repeated point, distinct from the raw future-tail comparison. Nothing is inferred about late shells by fitting the table.

## Integer enclosure proof

Reproduce with [certify_banks.py](certify_banks.py) and compare [bank_bounds.json](bank_bounds.json). The script implements the following bounds. All transcendentals disappear from the computation of the endpoints.

1. **Source.** The odd part of $\operatorname{lcm}(1,\ldots,8\cdot32768)$ is built from the largest prime powers by a sieve. At every clock the combined reduced rational tap is checked against the four signed terms and its denominator is checked to divide this modulus. Iterating the scaled integer recurrence mod that integer gives the exact fractional raw value through clock 32767. The integer coordinate $X=\lfloor 2^{64}x\rfloor$ omits less than one mesh interval. For $n<64$ the code also computes the exact cofactor before taking this floor. Beyond that point $H_n\ge H_{64}\ge 2^{64}$ by direct integer test. The same raw coordinate is therefore within $2/2^{64}$ of either chart.

2. **Root tables.** Put $T=2^{192}$ and $S=2^{30}$. From $(0,1)$ at a quarter turn, halve angles using $\sqrt{(1\pm c)/2}$ with integer square root at scale $T$. The cosines stay in $[0,1]$. On this interval the positive cosine update is $1/2$-Lipschitz or better, so after flooring its error stays at most $2/T$. For sine use $|\sqrt a-\sqrt b|\le\sqrt{|a-b|}$ for error at most $1/\sqrt T+1/T$. Thus either table generator (for $2^{15}$ or $2^{30}$ divisions) is within $2^{-94}$ of the desired unit complex root. Repeated complex multiplication with flooring at scale $T$ has error recursion $e_{n+1}\le(1+2^{-94})e_n+2^{-94}+2/T$, $e_0=0$. Through $2^{15}$ products this is below $2^{-77}$. Flooring both components at scale $S$ gives complex error less than $2/S$ per entry.

3. **Angles.** Take $|k|$ since the power is sign invariant. Unsigned 64-bit multiplication and addition implement reduction modulo $2^{64}$. Rounding $kX/2^{64}$ to the nearest $1/S$ on the circle adds at most $1/(2S)$. Split its 30-bit index into two 15-bit addresses. The product of the two table entries has complex error less than $5/S$, since each exact factor has modulus one. Floor the product at scale $A=2^{34}$, adding at most $2/A$. The Euclidean error of **each** phasor, and hence of each empirical mean, is bounded by
$$
\epsilon=\frac5S+\frac2A+8\left(\frac1{2S}+\frac{2K}{2^{64}}\right),
\qquad K=14\cdot16^7 .
$$
Here $2\pi<8$ and every used $|k|<K$ is checked. The table integers have magnitude at most $S+1$ by direct test. Each component numerator is at most $2(S+1)^2$, and a sum after the signed right shift by 26 bits has magnitude at most $2^{14}(1+2(S+1)^2/2^{26})<2^{63}$. Thus products, differences and sums in signed 64-bit arithmetic cannot overflow. Only the unsigned turn reduction uses wraparound. Squares and subsequent weighted sums use unbounded integers.

4. **Power.** The true mean has modulus at most one. Each squared-modulus error is at most $2\epsilon+\epsilon^2$. Multiply by the sum of label weights and round the rational endpoints out to multiples of $10^{-9}$. Clip the lower bound at zero. For the first two shells take the hull of the two passes. The recorded seed mean is the weight sum divided by $B$ as proved in IR-4.

**Checks.** An additional floating implementation using direct fractional four-tap iteration, recursive balanced digits and complex exponentials gave raw values 0.07599488145, 0.09142478154, 0.10035110229 and 0.07857756042 at $B=16,64,256,1024$, respectively, inside the bounds. The first three also have separately computed joint 15/17 port comparisons in [rail_probe.py](rail_probe.py). The enclosures derive their authority from the integer calculation and error bound. Small controls include cardinal roots and a direct lcm check. Rerun the exact certificate after any change to the bank, source, mesh precision or moment normalization.
