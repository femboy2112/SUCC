# The decimal principal fraction and its complementary real phase

Fix the original zero-seeded rational BBP state $U_n$ with radix 16. The decimal digits below the units position determine one part of the real phase. Retaining further digits, an odd cofactor and a winding register gives an exact recovery threshold.

## The principal fraction

For $b\ge2$ write $[x]_b$ for the least nonnegative modular representative of a rational with denominator prime to $b$. At modulus 1 use zero. Finite CRT identifies the inverse limit $\mathbb Z_{10}$ with $\mathbb Z_2\times\mathbb Z_5$. Inverting 10 permits finitely many places below the units position, giving $\mathbb Q_2\times\mathbb Q_5$. For a diagonal rational $u$ the decimal principal fraction is the unique $\theta\in\mathbb Z[1/10]\cap[0,1)$ for which $u-\theta$ is integral at 2 and 5. Take $[10^k u]_{10^k}/10^k$ once $10^ku$ is integral at both primes. Two such representatives differ by an integer and lie in the same half-open interval, proving uniqueness.

The combined BBP forcing is 2-integral since it equals
$$4/(8n-7)-1/(8n-3)-(3n-1)/((2n-1)(4n-1)).$$
At $n\ge1$ write $D=\operatorname{den}(U_n)=5^k d$, with $(d,10)=1$. The highest available 5-power calculation gives $k=\lfloor\log_5(8n)\rfloor$. Set $A=DU_n$ and $a=[A d^{-1}]_{5^k}$. Then
$$
\theta=a/5^k,\qquad S=U_n-\theta=J/d,\qquad J=(A-ad)/5^k,\qquad (J,d)=1.
$$
Every prime dividing $d$ divides neither $A$ nor $5^k$. The $k$ digits below the decimal units position are the zero-padded ordinary base-ten word for $2^k a$. The rational number $\theta$ has reduced denominator exactly $5^k$. The remaining primes contribute the single complementary phase $\{J/d\}$, where braces denote the real fractional part. Adding the two phases modulo one gives $\{U_n\}$. Equivalently the real character at integer frequency $h$ factors as $e^{2\pi i h\theta}e^{2\pi i hJ/d}$. The second factor is the product of the principal characters for the denominator primes other than 5 by finite CRT. [Earlier all-prime character identity](../../2026-10-27/PI_ODD_PRIME_ADELIC_CHARACTER_THREAD.md)

At $n=1$, $U_1=47/15$. Its digit below the decimal units position gives $8/10=4/5$. Its residual $S=7/3$ contributes $1/3$ modulo one. Adding and removing one integer gives $2/15$, the actual real fractional part.

## Every compatible real output from finite local digits

**Finite theorem.** Supply $\theta$, the exact reduced cofactor $d$, and the local observation $r=[S]_M$ for $M=2^A5^B$, $A,B\ge0$. With an unconstrained winding the complete set of compatible real phases is
$$
\bigl\{\{\theta+t/d\}: 0\le t<d,\ (t,d)=1\bigr\}.
$$
For $d=1$ the set consists of $\theta$. For each candidate choose an integer $z\equiv r-t/d\bmod M$. Then $u=\theta+z+t/d$ has every supplied observation and the exact prescribed reduced denominator. Conversely every compatible $S$ has this form. Every block of $M$ consecutive possible real windings contains a lift for each candidate, by shifting $z$ to account for the carry from adding $\theta$. Increasing any finite modulus with the real lift unconstrained leaves exactly $\varphi(d)$ possibilities. If the same two rational inputs agree to every precision, then they are equal.

Now also supply $C=\lfloor U_n\rfloor\bmod M$. Set $L=\lceil-d\theta\rceil$ and $q=[d(r-C)]_M$. The complete set of compatible real fractions consists of
$$
\boxed{\quad\theta+j/d,\qquad L\le j<L+d,\quad j\equiv q\bmod M,\quad (j,d)=1 .\quad}
$$
Indeed write $u=C_{\rm lift}+\theta+j/d$ with an integer lift of $C$. The interval for $j$ expresses $0\le\theta+j/d<1$. The congruence matches $S$, and the coprimality keeps the precise denominator. Each candidate can use the exact original winding as its lift. If $M\ge d$, recovery is unique, with $j=L+[q-L]_M$. A certified half-open real interval of width $\Delta$ for the fractional part restricts $j$ to an interval of width $d\Delta$, so $M\ge d\Delta$ suffices. This extends the dyadic winding decoder to a measured principal fraction, its exact residual denominator and independent binary/quinary register depths. [Earlier carry decoder RS-02](../../2026-11-06/adelic_return_bridge/THEOREMS.md)

## Resolution below the recovery threshold

Let $\omega(d)$ count distinct prime divisors. For any half-open real interval $I\subseteq[0,1)$ the number $N_I$ of the winding-compatible fractions in $I$ satisfies
$$
\left|N_I-|I|\frac{\varphi(d)}M\right|\le 2^{\omega(d)}.
$$
The allowable integers $j$ lie in $d(I-\theta)$. Insert $\sum_{l\mid(j,d)}\mu(l)$ as the unit indicator. The two congruences $j=0\bmod l$ and $j=q\bmod M$ specify one class modulo $lM$. Its count differs from $d|I|/(lM)$ by at most one. The main terms sum to $|I|\varphi(d)/M$, and there are $2^{\omega(d)}$ squarefree divisors.

**Actual-clock consequence in the stated rational observation model.** The inherited conductor theorem for the four taps gives $\log D_n=(6+o(1))n$, using the prime number theorem in the two odd classes modulo 4. Since $5^{k_n}\le8n$, the exponent is also 6 for $d_n$. One has $\omega(d_n)=o(n)$ since $d_n\ge(\omega(d_n)+1)!$. Ordering its distinct primes gives $\varphi(d_n)/d_n\ge1/(\omega(d_n)+1)$. Hence $\log\varphi(d_n)=(6+o(1))n$. [Conductor proof CC-03/04](../interferentia_complementary_conductor/CONDUCTOR.md)

Fix $\epsilon>0$ and suppose $\log M_n\le(6-\epsilon)n$ eventually. At every sufficiently large clock the candidate count is $(1+o(1))\varphi(d_n)/M_n$. For any target in $[0,1)$ choose a half-open subinterval of length $2M_n2^{\omega(d_n)}/\varphi(d_n)$ next to or containing that target. Its main count is twice the error bound, so it contains a candidate. The absolute approximation error is at most $\exp(-\epsilon n+o(n))$.

This constructs alternative rational state sequences. Prescribe a target at each clock, choose such an admissible $j$ and use the **exact original integer winding** in the lift. Take $V_0=0$ and keep the source values at finitely many early clocks when necessary. The resulting states have the original reduced denominators, decimal principal fractions, full integer windings, binary/quinary observations and integer carry increments $C_n-16C_{n-1}$. From $|V_n-U_n|<1$ they share the normalized real endpoint $16^{-n}V_n\to\pi/16$. Their fractional parts can approach zero at every late clock or track $\{n\sqrt2\}$ and become equidistributed. Their rational forces $V_n-16V_{n-1}$ can differ from the physical forces; the two lists of forces agree locally modulo $\gcd(M_n,M_{n-1})$, by subtracting the paired state congruences. The four exact signed taps single out the original recurrence and its original future real tail.

Conversely, if $\log M_n\ge(6+\epsilon)n$ eventually, then $M_n\ge d_n$ eventually and the real readout is unique. For equal binary/quinary depth $M_n=10^{K_n}$ the first-order dividing rate for **this observation model** is $K_n/n=6/\log 10$. At the boundary use the actual $d_n$ and the exact candidate formula. A decoder supplied with the chronological index and exact forcing has additional data. This calculation measures what is identifiable when the local observations, winding and denominator are specified. The conditional all-clock asymptotics use the inherited paper conductor result; the tests check exact finite calculations. [Executable checks](principal_probe.py)

## A sufficient real forcing constraint

Suppose $V_n$ and $U_n$ have the same normalized real endpoint and put $\Delta_n=V_n-U_n$, $F_n=\Delta_n-16\Delta_{n-1}$. If $F_n$ is bounded, exact iteration and $16^{-n}\Delta_n\to0$ give
$$
\Delta_n=-\sum_{j\ge1}16^{-j} F_{n+j},\qquad
15|\Delta_n|\le\sup_{m>n}|F_m|.
$$
These hypotheses hold for the alternatives just constructed, since $|\Delta_n|<1$ implies $|F_n|<17$. Consequently a persistent displacement in real phase requires a persistent real discrepancy in the forcing. A constraint $F_n\to0$ suffices to make $\Delta_n\to0$.

There is also a mean criterion. By summing the bound for $|\Delta_n|$ and shifting a sum of $N$ nonnegative terms by $j$,
$$
\frac1N\sum_{n=1}^N|\Delta_n|
\le\frac1{15N}\sum_{n=1}^N|F_n|+
\frac{16\|F\|_\infty}{225N}.
$$
Here $\sum_{j\ge1}j16^{-j}=16/225$. At any fixed integer frequency $h$, the difference between the two real Weyl averages is bounded by $2\pi|h|$ times the left-hand side. Thus vanishing Cesàro mean of the absolute real forcing discrepancy transfers any asymptotic Weyl averages between these two specified orbits. This condition concerns the real magnitude of the discrepancy and gives no value for the selected orbit's Weyl average on its own.
