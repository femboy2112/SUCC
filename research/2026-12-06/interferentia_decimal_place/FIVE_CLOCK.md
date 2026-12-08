# The decimal point of the BBP state and a second source clock

Fix the physical zero seed and the original taps
$P=(4,0,0,-2,-1,-1,0,0)$. Set $r(n)=\sum_{j=1}^8P_j/(8n-8+j)$ and $U_n=16U_{n-1}+r(n)$. All local statements concern this one rational number at the named integer cutoff. Put

$$
c(a)=P_{1+((a-1)\bmod8)}16^{-\lfloor(a-1)/8\rfloor},\qquad
S(n)=16^{1-n}U_n=\sum_{a=1}^{8n}\frac{c(a)}a,\qquad S(0)=0.
$$

## The minimal decimal-point shift

For $n\ge1$ define $k=\lfloor\log_5(8n)\rfloor$ and $m=\lfloor8n/5^k\rfloor$. Then

$$
v_5(U_n)=-k,\qquad
5^k U_n\equiv\begin{cases}-1&m=1,2,3,\\1&m=4\end{cases}\pmod5.
$$

Indeed only $a=5^k j$, $1\le j\le m$, contribute to $5^kS(n)\bmod5$. Multiplication of addresses by 5 preserves the tap coefficients modulo 5. Lanes 1 and 5 exchange, with $4=-1\bmod5$, lanes 2 and 6 are fixed individually, lane 4 is fixed, and the remaining exchanged lanes 3 and 7 both vanish. Also $16=1\bmod5$. The first four cumulative tap sums $\sum_{j\le m}P_j/j$ therefore have residues $4,4,4,1$. Each result is a unit. The combined rational forcing has odd denominator at every integer clock, hence so does the accumulated state. The [dyadic source theorem](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md) more precisely gives $v_2(U_n)=v_2(n)$. It follows that the smallest integer exponent $k'$ with $10^{k'}U_n\in\mathbb Z_{10}\cong\mathbb Z_2\times\mathbb Z_5$ is exactly $k$. If $Z_n=10^kU_n$, then $v_2(Z_n)=k+v_2(n)$ and $v_5(Z_n)=0$.

## A five-adic clock from two cutoffs of the same source

Define
$$
E(n)=5S(5n)-S(n),\qquad D(n)=E(n)/25.
$$
**Theorem.** For $n,h$ nonnegative integers with $h>0$,
$$
\frac{D(n+h)-D(n)}h\in4+5\mathbb Z_5.
$$
In particular $D(0)=0$, $v_5(D(n)-D(m))=v_5(n-m)$ for distinct nonnegative integers, and $D$ extends uniquely to an analytic isometric bijection of $\mathbb Z_5$. The congruence holds at all precisions and supplies the sharp equality
$$
v_5(5U_{5n}-16^{4n}U_n)=2+v_5(n)\quad(n\ge1).
$$

*Proof.* Put $b=-1/4\in1+5\mathbb Z_5$. The exact covariance $c(5a)=b^a c(a)$ follows by checking $a=1,\ldots,8$ then translating by octaves, using $b^8=16^{-4}$. Separate multiples of 5 in $S(5n)$. In the resulting difference take the contribution of the next octave at source clock $x+1$. This gives $E(x+1)-E(x)=g(x)$ at every nonnegative integer $x$, with
$$
g(x)=16^{-x}\sum_{j=1}^{8}P_j\frac{b^{8x+j}-1}{8x+j}
 +5\,16^{-5x}\sum_{\substack{1\le i\le40\\5\nmid i}}\frac{c(i)}{40x+i}.
$$
The two sums have their actual cutoffs, including the age of each force. Write $g(x)=\sum_{r\ge0}a_rx^r$ over $\mathbb Z_5$; use the analytic removable value at $8x+j=0$. The coefficient bound
$$
v_5(a_r)\ge\left\lceil\frac{3(r+1)}4\right\rceil
$$
follows directly from the power series. In detail, for $z=8x+j$, $(b^z-1)/z=\sum_{d\ge0} (\log b)^{d+1}z^d/(d+1)!$. Since $v_5(\log b)\ge1$ and $v_5(e!)\le e/4$, its coefficient of $x^l$ has valuation at least $3(l+1)/4$. The degree-$t$ coefficient of $16^{-x}=\exp(-x\log16)$ has valuation at least $3t/4$. For the second sum the geometric expansion of $1/(40x+i)$ has degree-$l$ valuation at least $l$, the exponential factor satisfies the same bound as before, and the outside 5 contributes one. These series converge on all of $\mathbb Z_5$. [Local exponential and logarithm](https://kconrad.math.uconn.edu/blurbs/gradnumthy/infseriespadic.pdf)

The only low coefficients requiring extra information are $a_0,a_1$. Exact evaluation from the original finite rational sums gives $E(0),E(1),E(2)\equiv0,100,75\bmod125$. Thus $a_0=g(0)\equiv100\bmod125$ and $g(1)-g(0)\equiv0\bmod125$. All $r\ge2$ coefficients already vanish modulo 125, so $a_1\equiv0\bmod125$. For every $r\ge1$,
$$
v_5(a_r)\ge 3+\lfloor\log_5(r+1)\rfloor.
$$
For $r=1,2,3$ this follows from the preceding checks or bounds. On each subsequent interval $5^l\le r+1<5^{l+1}$ it suffices that $\lceil3\cdot5^l/4\rceil\ge3+l$ for $l\ge1$, true by induction. The excess grows without bound as $r\to\infty$.

Let $A_r(X)$ be the polynomial giving $X^{-1}\sum_{x=0}^{X-1}x^r$ at positive integers. The Stirling expansion of $x^r$ in falling factorials and telescoping binomial sums give
$$
A_r(X)=\sum_{i=0}^r {r\brace i}\frac{(X-1)(X-2)\cdots(X-i)}{i+1}.
$$
The empty product is 1. Every coefficient has valuation at least $-\lfloor\log_5(r+1)\rfloor$. Summing the increments now gives the restricted convergent power series
$$
D(X)=(a_0/25)X + X\sum_{r\ge1} a_r A_r(X)/25.
$$
The terms in the sum have every coefficient divisible by 5 and their norms tend to zero. Any restricted power series with integral coefficients is 1-Lipschitz, by factoring differences of powers. Its multiple by 5 perturbs every difference quotient by a multiple of 5. Since $a_0/25=4\bmod5$, the claimed congruence follows. Isometry makes each induced finite map injective, hence bijective. Compatible finite inverses give surjectivity on $\mathbb Z_5$; density of nonnegative integers gives uniqueness.

**Two-object observation.** At a physical cutoff $n$, the dyadic coordinate $U_n$ and the five-adic coordinate $D(n)$ encode the same clock:
$$
n\longmapsto (U_n,D(n))\in\mathbb Z_2\times\mathbb Z_5.
$$
The first component uses the authentic dyadic isometry $F(n)=U_n$; its backward-origin cancellation and proof are in the linked dyadic theorem. The second uses the new dilation calculation above. For any exponents $a,b\ge1$, this pair runs once through every pair modulo $2^a,5^b$ in each $2^a5^b$ consecutive clocks by CRT. At $a=b$ the pair is an isometric decimal encoding for the powers-of-ten congruence filtration. One can invert the finite pair digitwise to get $n\bmod2^a5^b$. A known horizon $0\le n<H\le2^a5^b$ selects the physical $n$ and hence the exact rational state by the original recurrence. Keeping a scalar word with just $U_n\bmod2^a$ discards the independently readable five-time coordinate. The data for the second component come from both $n$ and $5n$: observing it from a sequential physical run requires reaching $5n$, or evaluating the known forcing separately. This clock recovery does not give digit cancellation in the real orbit.

A separate consequence uses $V_n=5^k S(n)$. Then $V_{5n}-V_n=5^kE(n)$, so its exact valuation is $k+2+v_5(n)$. Along $5^j n$ the next difference has valuation $k+2+v_5(n)+2j$. This strictly increasing arithmetic progression gives a Cauchy limit, whose distance from the $j$-th term has precisely that valuation. For the minimally shifted decimal state, $Z_{5n}-2\,16^{4n}Z_n$ has the same valuation. The unit and the age factor are both observable in this dilation law.

## Distribution of the minimally shifted state

Give physical clocks $1\le n\le X$ weights proportional to $1/n$. For every fixed $a,B\ge1$, the limiting joint law of $U_n\bmod2^a, Z_n\bmod5^B$ is the uniform product on
$$
(\mathbb Z/2^a)\ \times\ (\mathbb Z/5^B)^\times .
$$
Thus the joint weak limit of $(U_n,Z_n)\in\mathbb Z_2\times\mathbb Z_{10}$ is Haar on $\mathbb Z_2$ times the product of a point mass at dyadic zero and Haar probability on $\mathbb Z_5^\times$. The complete set of subsequential limits is $\mathbb Z_2\times(\{0\}\times\mathbb Z_5^\times)$. Every product neighborhood there has positive limiting logarithmic mass, and $v_2(Z_n)\to\infty$. In particular no continuous function of the dyadic $U_n$ alone takes all the prescribed normalized five-adic values, even asymptotically with error tending to zero.

*Proof.* Ignore the finitely many scales $k<B-1$. On each scale split the address range $5^k\le 8n<5^{k+1}$ at consecutive multiples of $5^{k-B+1}$, retaining half-open subintervals, and at the integer mantissa boundaries. There are $O_B(1)$ intervals per scale. At two consecutive clocks in one interval no newly added address has 5-valuation above $k-B$; therefore $Z_{n+1}=16Z_n\bmod5^B$. The order of 16 modulo $5^B$ is $5^{B-1}$, because $16=1+3\cdot5$ and raising an element $1+5^j u$, $5\nmid u$, to the fifth power increases the valuation of its difference from 1 by exactly one. Over a full period the rotation fills the entire class of units above the interval's fixed first digit $\pm2^k\bmod5$. By the dyadic source isometry the specified dyadic state restricts time to one class modulo $2^a$. On each interval the joint output follows a possibly truncated arithmetic progression of modulus $2^a5^{B-1}$ for each eligible five-adic lift. Its harmonic weight is $1/(2^a5^{B-1})$ times the full integral $\int dx/x$, with $O_{a,B}(5^{-k})$ error per interval by partial summation. These errors are summable. The mantissa range $[1,4)$ has logarithmic length $\log4$, first digit $-2^k$, and $[4,5)$ has length $\log(5/4)$, first digit $2^k$. Summing over four consecutive scales gives each of the four digits total length $\log5$. An incomplete terminal cycle has bounded weight. Normalizing by $\log X+O(1)$ proves the product law.

Natural density fails already for $Z_n=1\bmod5$. At $k=2\bmod4$ the whole range $5^k\le8n<4\cdot5^k$ hits, giving upper natural density at least $3/4$. At $k=3\bmod4$ the entire scale misses, so lower natural density is at most $1/5$.

**Time direction.** For fixed $h,B$, all but $O_{B,h}(\log X)$ clocks $n\le X$ satisfy $Z_{n+j}=16^jZ_n\bmod5^B$ simultaneously for $0\le j\le h$. Each exceptional window crosses an interval boundary or lies on a finite initial scale. Consequently the limiting finite-window process in logarithmic sampling is $(F(t+j),16^jv)$ in the dyadic original and five-adic shifted coordinates, with $t,v$ independent Haar on $\mathbb Z_2,\mathbb Z_5^\times$. At fixed finite precisions, one sample of this limiting process determines the following samples using the conjugate dyadic successor and five-adic unit rotation. Its entropy rate is zero, despite its uniform one-time marginal. The four first-digit components in these local limits are mixed across physical scales by the basis-point shifts and the sign change at mantissa 4.

**Controls and boundaries.** The [probe](five_clock_probe.py) compares the combined four-force formula with direct summation, checks the low coefficients required in the proof, exhausts dyadic/decimal finite clock rings, tests exact rather than merely sufficient valuations, and checks complete residue cycles in an independently evaluated finite physical window. Replacing $5S(5n)-S(n)$ by $5S(5n)-2S(n)$, dropping the octave age, or omitting the advancing basis point changes the predicted results. The product law is for the stated moving unit; no uniform real fractional-part distribution is required or inferred.
