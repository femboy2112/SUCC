# The four BBP taps force a primitive rational circle

Use the time parameter $t$ recovered on the projective four-lane curve by dividing lane 5 by lane 4. The signed differential in the BBP summation convention is
$$
 f(t)\,dt=16\frac{4-2t^3-t^4-t^5}{16-t^8}\,dt,\qquad 0\le t\le1.
$$
The shared neutral reading is at $t=1$. Earlier work constructs an amplitude $F$ and a rational circle coordinate $C$ and proves the forward identity below. The inverse question is what choices an observer fitting the *source differential* can make. [Normalized lane coordinate and quarter turn](../../2026-12-06/interferentia_complementary_conductor/GEOMETRY.md) · [Cayley and Gamma zero germ, SL-07](../../2026-12-06/interferentia_sparse_lane_gamma/THEOREMS.md)

## Inverse theorem in the rational amplitude and phase class

Fit a positive real rational amplitude $A(t)$ and a rational function $W(t)$ of unit modulus on the real interval, both regular there and normalized by $A(1)=W(1)=1$. Allow nonzero real readout coefficients $a,b$. Require the identity of differentials
$$
                 f(t)\,dt=a\,d\log A+b\,d\arg W .
$$
Here $d\arg W=d\log W/i$ on the interval. Then **every fit** is
$$
\begin{aligned}
 F(t)&=(2-t^2)/((t-1)^2+1), & A&=F^m, & a&=2/m,\\
 C(t)&=(1+i(t-1))/(1-i(t-1)), & W&=C^n, & b&=2/n
\end{aligned}
$$
for nonzero signed integers $m,n$. Choosing positive coefficient conventions gives $m,n>0$. Requiring primitive factors, meaning that the orders of their zeros and poles have greatest common divisor one, then gives $m=n=1$. This uniqueness permits two scalar channels with real gains. Allowing additional phases, arbitrary functions or different unobserved source differentials enlarges the model class.

To prove it, partial fractions at the simple roots give
$$
 f(t)=4t/(t^2-2)-4(t-2)/(t^2-2t+2).
$$
The residues are 2 at both real points $\pm\sqrt2$, and $-2-2i,-2+2i$ at $1+i,1-i$, respectively. At any finite point $z$ the residue of the proposed fit is $a\,\mathrm{ord}_z A-i b\,\mathrm{ord}_z W$. A rational logarithmic derivative has integer residue because a local factor $(t-z)^k$ contributes $k/(t-z)$. Analytic continuation of the interval identity gives the residues of both rational functions. The real and imaginary parts give $m=2/a,n=2/b$ and every order, including zero at all other points. The rational functions with these divisors differ from $F^m,C^n$ only by constants, fixed at $t=1$. Conversely direct differentiation gives $f=2F'/F+2C'/(iC)$.

The primitive phase has $C(1)=1,C'(1)=2i,C(0)=-i$; its continuous phase rises through a quarter turn. The radial contribution integrates to zero since $F(0)=F(1)=1$. Thus the primitive angular readout is twice the quarter turn, giving $\int_0^1 f(t)dt=\pi$. Every covered fit has the same calibrated integral. The neutral value by itself allows all covers, the conjugate orientation and the constant map. Even enforcing $W(0)=-i$ leaves all covers $n\equiv1\pmod4$. For example $C^5$ records one extra complete turn and uses gain $2/5$. Keeping all four signed source residues and the primitive convention forces the chosen circle and its orientation within the stipulated class. Digit normality of this period remains open.

## One rational trial and two local readings recover the entire fit

Pack the two normalized outputs into $H(t)=A(t)W(t)=F(t)^m C(t)^n$. At a reduced rational trial $t=s/q$ with $0<s<q$, put $u=q-s,\ M=2q^2-s^2,\ N=q^2+u^2$. Then
$$
           F=M/N,\qquad C=(q-iu)/(q+iu).
$$
Every such trial has an odd prime $p\mid N$. Indeed $q,u$ are coprime, $q>u>0$, and $N$ is odd or is $2\pmod8$ and larger than two. An odd prime dividing $N$ satisfies $(q/u)^2=-1\pmod p$. It splits as two conjugate Gaussian primes, exactly one dividing $q-iu$ because the two Gaussian factors share no odd prime. Also $M\equiv2us\pmod p$, and $p$ cannot divide $u$ or $s$. Write $e=v_p(N)$, choosing the first Gaussian prime above $p$ to divide $q-iu$. The two orders of the **one packed output** are
$$
        v_+(H)=e(-m+n),\qquad v_-(H)=e(-m-n).
$$
The sum and difference recover signed $m,n$. A single one of these two integer readings permits infinitely many pairs. Knowing only the rational norm sees $m$ and loses $n$. At the neutral point $H(1)=1$ no pair is distinguished. At $1/2$, $F=7/5$ and $C=(2-i)/(2+i)$; the two primes over 5 can decode any signed cover indices in a single trial. For unbounded indices these exact valuation readings have unbounded precision cost.

The odd primes that can read each part have a complete classification. An odd prime dividing $M$ never divides $N$ and requires 2 to be a quadratic residue, since $s^2\equiv2q^2\pmod p$. Conversely choose $s=1$ and $q>1$ with $2q^2\equiv1\pmod p$. To put a split prime in $N$, take $u=1$ and $q>1$ with $q^2\equiv-1\pmod p$. The supplementary laws of quadratic reciprocity give the table. At 2 both $F,C$ are units, since if $q,u$ are both odd, $M,N\equiv2\pmod4$, and otherwise both are odd. “Blind” in the table means that the respective valuation of $H$ is always zero. Residue digits of a unit can carry information. [Quadratic reciprocity and its supplementary laws](https://ctnt-summer-math.media.uconn.edu/wp-content/uploads/sites/1632/2024/06/CTNT-usingQR.pdf)

| Prime class | Available by choosing a rational trial |
| --- | --- |
| $p\equiv1\pmod8$ | Two split valuations reading $-m\pm n$ up to scale, or an amplitude-only valuation on a different trial |
| $p\equiv5\pmod8$ | Two split valuations reading $-m\pm n$ up to scale |
| $p\equiv7\pmod8$ | Amplitude-only valuation |
| $p\equiv3\pmod8$, or $p=2$ | Valuation-blind on every interior rational trial |

Three trials with the same numerator illustrate the difference between 37 and 73. Their decimal digit reversal plays no role in the proof.

| $t$ | $F$ | What is seen |
| --- | --- | --- |
| $5/6$ | $47/37$ | The two factors of 37 distinguish both cover indices. |
| $5/7$ | $73/53$ | At 73, either valuation reads $m$ alone. |
| $5/8$ | $103/73$ | The two factors of 73 now distinguish both indices. |

## 43 sees two clocks in the unit digits

Fix $p=43\equiv3\pmod8$. Its valuation is zero on every packed interior rational trial. Retain instead the Gaussian residue of $H$ modulo $43^r$ at $t=5/6$, for $r\ge1$. The exact multiplicative orders of the amplitude and phase there are respectively
$$
         L=42\cdot43^{r-1},\qquad K=44\cdot43^{r-1}.
$$
Indeed $F\equiv28,C\equiv30+2i\pmod{43}$. For $F$, powers $6,14,21$ give $11,6,-1$. For $C$, powers $4,22$ give $11-3i,-1$, and $C^{44}=1$ modulo 43. The norm of $C$ is one. Modulo $43^2$,
$$
             F^{42}=1+19\cdot43,\qquad C^{44}=1+i\cdot43 .
$$
If a unit is $1+43^dV$ with $V\not\equiv0\pmod{43}, d\ge1$, raising to 43 increases the order of its difference from 1 to exactly $d+1$, by the binomial expansion. This proves the order formulas at every precision. The orders 42 and 44 correspond to nonzero ground-field scalars and norm-one elements of the quadratic residue field, respectively.

For $H=F^m C^n$, one residue at $5/6$ determines $(m\bmod L,n\bmod K)$ up to exactly the shift $(L/2,K/2)$. A scalar in the norm-one subgroup squares to 1 and is $\pm1\pmod{43^r}$. Hence the only collisions are the two common signs, and $-1$ is reached at the respective half-orders. A second reading at $5/7$ **only modulo 43** resolves the ambiguity for every $r$. There $F\equiv3$ has order 42 and $C\equiv26+23i$ has order 11. The half-shift multiplies the second result by $-1$, since $43^{r-1}$ is odd. Even one retained sign bit suffices. Assign the lexicographically smaller of the standard coordinate pairs for each ${z,-z}$ modulo 43 bit zero and its partner bit one. Thus two trials reveal exactly $L K=1848\cdot43^{2r-2}$ possible classes of the two integers with this instrument. The full two-coordinate measurement recovers ordinary signed indices in the inverse limit. For a specified symmetric box $|m|,|n|\le B$, $2B<L$ is a sufficient uniform precision condition.

This is a different prime experiment from #732's clock-17 reading of the raw BBP state. There 43 detects a reflection with its principal part. Here the valuation stays zero and its unit digits distinguish indices. The trial point, observed object and retained digit precision determine what the observer learns. [Earlier raw-state discriminator](../scalar_twins/LANE_RIGIDITY.md) · [Exact arithmetic probe](residue_reconstruction.py) · [Receipt](residue_reconstruction_receipt.json)

## The dyadic place resolves both indices from one rational trial

At $t=1/3$ the two readings inside the packed number are
$$
 F=17/13=1+4/13,\qquad C=(5-12i)/13=1+4(-2-3i)/13 .
$$
Both have valuation zero at the Gaussian prime above 2. Retain the real and imaginary *coefficients* of $H=F^m C^n$ modulo $2^r$, with $r\ge2$. Then
$$
 H(m,n)\equiv H(m',n')\pmod{2^r}
 \quad\Longleftrightarrow\quad
 (m,n)\equiv(m',n')\pmod{2^{r-2}}
$$
coordinate by coordinate. These two residue digits per precision step distinguish four possible lifts of the previous reading.

Here divisibility by $2^r$ means that both rational coefficients belong to $2^r\mathbb Z_2$. It is a two-component observation in $\mathbb Z_2[i]$, where 2 ramifies. For arbitrary signed integer indices $a,b$ we have
$$
 F^a C^b\equiv 1+4(a+bi)\pmod 8 .
$$
Although $i^2=-1$, the two coefficient directions $1,i$ remain linearly independent over $\mathbb F_2$ in $\mathbb Z_2[i]/2$. If $(a,b)$ is a nonzero pair, remove their greatest common power $2^d$. The remaining pair has nonzero leading coefficient vector after subtracting 1 and dividing by 4. Squaring $1+2^k V$ for $k\ge2$ yields $1+2^{k+1}V$ modulo $2^{k+2}$. Restoring the removed power gives an exact coefficient divisibility order of $d+2$ for $F^a C^b-1$. Applying this to $(a,b)=(m-m',n-n')$ proves the equivalence.

At precision $r$ there are exactly $2^{2(r-2)}$ packed outputs, exhausting the coset $1+4\mathbb Z_2[i]$ modulo $2^r$. The correspondence extends by compatible reductions to the entire dyadic parameter plane $\mathbb Z_2^2$. In a constructive decoder, take any solution $(m_0,n_0)$ at depth $r$, divide the next reading by $F^{m_0}C^{n_0}$, subtract one and divide by $2^r$. The two coefficients modulo two give, respectively, the missing bit of $m$ and that of $n$. Recovering the ordinary signed integers at finite depth needs a declared bound on their size. With signed orientations a real-component-only reading cannot distinguish $n$ from $-n$ even at infinite precision, since conjugating $H$ leaves its real component fixed. The two-component observation resolves that ambiguity.

For this trial all denominators in $H$ for signed indices are prime to ten. A compatible Gaussian-integer residue modulo $10^r$ supplies the binary reading by reducing each of its two coefficients modulo $2^r$. The complementary component modulo $5^r$ is a separate record by the Chinese remainder theorem. Taking a real fractional part of an arbitrary rational quantity is a different measurement.
