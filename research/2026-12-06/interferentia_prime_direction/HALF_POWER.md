# Recovering the finite state from even powers and orientation

**HP1.** Fix the original four taps $P=(4,0,0,-2,-1,-1,0,0)$, zero initial state and $n\ge1$. Write $c(a)=16^{-\lfloor(a-1)/8\rfloor}P_{1+((a-1)\bmod8)}$. Then $16^{1-n}U_n=\sum_{a\le8n}c(a)/a$. The complex half-power of the squared address has a direct finite physical realization. For $K_n(t)=\sum_{a=1}^{8n}c(a)e^{-a^2t}$ one has
$$
(-1)^mK_n^{(m)}(0)=\sum_{a\le8n}c(a)a^{2m},\qquad
\frac1{\sqrt\pi}\int_0^\infty t^{-1/2}K_n(t)\,dt=16^{1-n}U_n .
$$
The second identity is the Gamma integral on each positive address. The finite sum permits termwise integration. More generally the kernel $t^{z-1}/\Gamma(z)$ evaluates the moment $\sum c(a)a^{-2z}$ for $\Re z>0$. The finite sum extends that moment to all $z$. The integer samples at $z=-m$ correspond to exponent $s=-2m$ and the state to $z=1/2$, or $s=1$. All addresses here are positive, so there is a specified real square root. A local residue measurement loses that choice.

**HP2.** For an odd prime $p$ and precision $M\ge1$, write
$$
N_M=\varphi(p^M)=2^d w_M,\qquad w_M\ \text{odd},\qquad
\theta_M(u)=u^{-w_M}\pmod{p^M}\quad (p\nmid u).
$$
The character $\theta_M$ takes every value in the cyclic group of $2^d$-th roots of unity modulo $p^M$. It distinguishes $u$ from $-u$, and
$$
u^{-1}=\theta_M(u)(u^2)^{(w_M-1)/2}\pmod{p^M}.
$$
This factorization follows by multiplying the exponents. Its particular choice is useful because the character image is minimal and is compatible across precisions. Units modulo an odd prime power form a cyclic group of order $N_M$, so the order of the image is exactly $2^d$. Moreover $w_{M+1}-w_M=(p-1)w_M$ is divisible by $N_M$. Thus reducing the higher character recovers the lower one.

**Minimality within the stated measurement class.** Allow any function of $u^2$ along with one finite multiplicative character of the full unit group. To recover the inverse for every unit, the character must distinguish $1$ and $-1$. If $g$ generates the group, $-1=g^{N_M/2}$. The image of $g$ has order dividing $N_M$. Its order must contain the full factor $2^d$ to keep $\chi(g)^{N_M/2}$ different from 1. Conversely, $\theta_M$ achieves this bound. At fixed square, exactly two inputs are possible: $(u-v)(u+v)=0\bmod p^M$ forces $u=v$ or $u=-v$, since $p$ cannot divide both factors for units. With uniform units, specifying the sign once the square is known therefore supplies exactly **one conditional bit at either prime**. The minimum size of a multiplicative label defined on the entire group is a different question. This is a memory claim only for this observation rule.

| Prime | $N_1$ | $w_1$ | Smallest character alphabet | $\theta_1(2),\theta_1(3),\theta_1(5)$ |
|---:|---:|---:|---:|---|
| 37 | $4\cdot9$ | 9 | 4 | $6,36,31$ |
| 73 | $8\cdot9$ | 9 | 8 | $1,27,22$ |

At first precision both formulas use the identical even moment $u^8$. At 37, 2 already generates all 36 units. At 73, 2 has order 9 and 3 has order 12. Together they generate the subgroup of order 36, the squares. The retained BBP address **5** has order 72 and $\theta_1(5)=22$ has order 8. Thus 5 supplies the missing orientation in the same source whose active lanes are 1, 4, 5 and 6. The order of 16 is nine at both primes. In particular a label built only from powers of the native radix cannot itself realize the full orientation alphabet. This comparison concerns unit groups and multiplicative character images; it does not assert that the recurrence sequentially visits all units.

**HP3.** The local factorization applies to the complete selected state at every cutoff and precision, including terminal partial layers. Let $k=\lfloor\log_p(8n)\rfloor$. For $0\le h\le\min(k,L-1)$ let $M=L-h$, write $a=p^{k-h}u$ with $p\nmid u$, and retain exactly $u\le8n/p^{k-h}$. Then in $\mathbb Z/p^L$,
$$
p^k16^{1-n}U_n=
\sum_h p^h\sum_u c(p^{k-h}u)\,\theta_M(u)u^{w_M-1}.
$$
Terms with $h\ge L$ vanish and multiplying the local congruence by $p^h$ supplies the required precision. All tap denominators are powers of two and hence units. This is an exact route from twisted even powers to the **same** residues used in the all-clock loss certificate. It does not improve the search complexity of that certificate. The source sum uses its original taps, chronological weights and cutoff. A valuation with no record of these coefficients cannot be inverted by this identity. [Forward residue certificate](../interferentia_nine_clock/UNITS.md)

The executable checks the group image, sign loss under squaring, coherent lifting, and the reconstructed full residue against literal rational updates. It also removes the character on purpose, tests a fourth-order label at 73 and compares the first-prime zero cells. [Exact probe](half_power_probe.py)
