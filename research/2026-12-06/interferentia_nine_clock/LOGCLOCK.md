# The two prime clocks under logarithmic sampling

Use the unfiltered, literal zero-seeded rational state $U_n$ from [the finite boundary calculation](BOUNDARY.md), the original taps $W=(4,0,0,-2,-1,-1,0,0)$, and $p\in\{37,73\}$. Write $k_p=\lfloor\log_p(8n)\rfloor$, $m_p=\lfloor8n/p^{k_p}\rfloor$, so $1\le m_p<p$. Define the measurable residue

$$
 T_p(n)=16^{1-n}p^{k_p}U_n\pmod p .
$$

Here $p^{k_p}$ is the largest power of $p$ at any available denominator address. When $T_p(n)=0$ the reduced denominator has lost at least one power relative to that maximum.

## Exact reduction at every finite clock

**L1.** For all $n\ge1$, set $j(l)=1+((l-1)\bmod8)$ and $c_p(l)=W_{j(l)}16^{-\lfloor(l-1)/8\rfloor}\pmod p$. Then

$$
 T_p(n)=H_p(m_p),\qquad H_p(m)=\sum_{l=1}^m c_p(l)l^{-1}\pmod p .
$$

Indeed $16^{1-n}U_n=\sum_{a=1}^{8n}W_{j(a)}16^{-\lfloor(a-1)/8\rfloor}/a$. After multiplication by $p^{k_p}$, all addresses of smaller valuation vanish modulo $p$. The others are exactly $a=lp^{k_p}$, $1\le l\le m_p$. The term that remains still has numerator $c_p(lp^{k_p})$.

To verify the replacement by $c_p(l)$, first $16^9=1\pmod p$ at both primes, giving period 72 for $c_p$. At 73 one has $73^k\equiv1\pmod{72}$. At 37 the two possibilities are 1 and 37 modulo 72. Write $l=8h+j$. Multiplication by 37 changes the octave factor by $16^{-36h}=1\pmod{37}$. On $1\le j\le8$ the direct eight-entry comparison is

$$
 (c_{37}(37j))_{j=1}^8=(4,0,0,35,36,36,0,0)
                      =(c_{37}(j))_{j=1}^8 .
$$

This proves the equality for every address. Direct partial summation gives the exact fibers

| Output | $m$ at 37 | $m$ at 73 |
|---|---|---|
| 4 | 1, 2, 3 | 1, 2, 3 |
| 0 | 25, 26, 27 | 30, 31, 32 |

For any other output the finite sum defining $H_p$ determines the fiber, including possible disconnected sets. The probe enumerates and checks all fibers, all 72 numerator residues, and the formula against independent literal rational recurrences.

## Exact joint distribution in each time residue

**L2.** For a fixed class $a\bmod9$ use conditional logarithmic sampling, assigning $n\le X$, $n\equiv a\bmod9$ probability proportional to $1/n$. The pair $(T_{37},T_{73})$ has a limiting law for every $a$. For any residues $v,w$ it equals $L_{37}(v)L_{73}(w)$, where

$$
 L_p(v)=\frac1{\log p}\!
        \sum_{\substack{1\le m<p\\ H_p(m)=v}}\log(1+1/m).
$$

**Proof.** Set $t=\log(8x)$. The mantissa $m$ occupies the interval $[\log_p m,\log_p(m+1))$ in the fractional coordinate $\{t/\log p\}$. The continuous linear flow $t\mapsto(t/\log37,t/\log73)\bmod1$ is equidistributed on the unit two-torus: each nonconstant Fourier character has nonzero angular speed because $\log37/\log73$ is irrational by prime factorization. Its normalized time integral therefore tends to zero. Finite unions of the half-open rectangles above have boundary area zero, so their time averages are their areas. The additive constant $\log 8$ only changes the starting point.

To pass to integers in a single residue class, each constancy interval $[Y,Z)$ of the two readouts contributes $\tfrac19\int_Y^Z dx/x+O(1/Y)$ to the corresponding harmonic sum; this follows by partial summation from the bounded counting error of one arithmetical progression. All left endpoints belong to the initial interval or to one of the two sequences $m p^k/8$ ($1\le m<p$). The sum of their reciprocals above 1 is bounded by two finite sums over $m$ times geometric series over $k$. This also bounds the error from the last clipped interval. Consequently the total discretization error is $O(1)$ and the conditional normalizing mass is $(\log X)/9+O(1)$. The probability follows. This is a product law under a stated sampling measure for two deterministic observables of one path.

In particular the exact logarithmic mass of simultaneous value 4 is

$$
 \frac{(\log4)^2}{\log37\,\log73}=0.12404792296\ldots .
$$

The mass of simultaneous depth loss is $\log(28/25)\log(33/30)/(\log37\log73)=0.00069720055\ldots$. These are conditional probabilities within **each** of the nine time classes. For absolute logarithmic density of the intersection with one class, divide by nine.

## Ordinary natural density fails

**L3.** The joint event $J=\{T_{37}=T_{73}=4\}$ has conditional upper natural density at least $3/4$ and lower natural density at most $1/24$ in every time class. There is no ordinary natural density of $J$.

There exist $37^k,73^l\to\infty$ with ratio tending to 1, by rational approximation to $\log37/\log73$. On the real interval $[\max(37^k,73^l)/8,4\min(37^k,73^l)/8)$ each clock has mantissa 1, 2, or 3. The ratio of its length to its upper endpoint tends to $3/4$. Integer floors and restriction to one progression cost $O(1)$ clocks here. For the opposite extreme, at the cutoff just before $73^l/8$ the total eligible length for the 73-coordinate alone is at most $\sum_{j<l}3\cdot73^j/8$ over $j\ge0$. The at most $O(l)$ rounding error per progression is negligible. Dividing by the endpoint gives the bound $3/(73-1)=1/24$. The same arguments work on the full clock.

The actual leading-unit predicate $E$ in [B4](BOUNDARY.md) asks for $4\operatorname{lead}_p(U_n)=16^n$ simultaneously. A nonzero $T_p$ certifies $v_p(U_n)=-k_p$, and that equation then holds precisely at $T_p=4$. At $T_p=0$ the leading unit belongs to a lower layer. The literal recurrence at $n=119,p=37$ gives $T_{37}=0$ and nevertheless satisfies the 37-component of the leading-unit anchor. Thus $J\subseteq E\subseteq\{T_{37},T_{73}\in\{0,4\}\}$ (each membership is in its own field). These inclusions place the conditional lower and upper logarithmic densities of $E$ between $0.12404792296\ldots$ and $0.14341447584\ldots$ at this measurement depth. The upper endpoint is $(L_{37}(0)+L_{37}(4))(L_{73}(0)+L_{73}(4))$. For natural sampling the same 73-only argument admits six unit-length mantissa cells per prior scale, giving lower density of $E$ at most $6/72=1/12$, while the synchronized intervals give upper density at least $3/4$. None of these finite-field distributions determines the real fractional parts of the BBP orbit.
