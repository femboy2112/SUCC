# Two consecutive binary radix positions recover the physical clock

Use the actual partial sums of the four-tap BBP series, $S(n)=16^{1-n}U_n$ for $n\ge1$, with $S(0)=U_0=0$. Here the input to the observer consists of the **positions of the lowest occupied binary digits** in two consecutive normalized sums, in chronological order. It receives neither the clock index nor a quinary register. The radix-16 source, its integer weights, and its zero seed are known.

## Exact causal readout

Use the binary denominator depths $d_j=-v_2(S(j))$ for $j\ge1$, and $d_0=-\infty$. By the [original dyadic isometry](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md), $v_2(U_j)=v_2(j)$. Consequently
$$
d_j=4(j-1)-v_2(j),\qquad
\boxed{\displaystyle n=1+\frac14\max\{d_n,\ d_{n-1}+4\}}\quad(n\ge1).
$$
Indeed, for $n\ge2$, the two entries in the maximum are $4(n-1)-v_2(n)$ and $4(n-1)-v_2(n-1)$. One of two consecutive integers is odd. Its valuation is zero and the other is positive. At $n=1$ the first entry alone is zero. The larger entry even tells which of the two cutoffs was odd. This is a causal observation of two genuine prefixes, using their binary scales only.

A single scale has infinitely many collisions: $d_{n-1}=d_n$ whenever $v_2(n)=4$ and $n$ is even, or equivalently $n\equiv16\pmod{32}$. In particular $d_{15}=d_{16}=56$, while $d_{14}=51$. The ordered readings $(51,56)$ and $(56,56)$ identify clocks 15 and 16. For positive, noninitial cutoffs, the two scale offsets are bounded by $4(n-1)$; recording the two indices takes $O(\log n)$ bits. Measuring a position from a real approximation or from an unlabelled fixed-width window has a different cost. The finite two-register guarantee assumes the radix positions themselves can be observed.

Keeping both exact prime depths and fixed numbers of unit digits from just the current prefix still admits positive-density neighboring collisions with different real phases. [Proof and literal witnesses](ADJACENT_COLLISIONS.md)

## Measurement tolerance and the same readout in radix ten

For $n\ge2$, distinct valid ordered pairs of depths have minimum distance 5 in the maximum norm. For cutoffs separated by $h\ge2$, the displayed maximum changes by $4h$, giving distance at least $4h$. For adjacent cutoffs one of $n-1,n$ is even; for that even $j$, $d_{j+1}-d_j=4+v_2(j)\ge5$. Clocks 2 and 3 have codewords $(0,3)$ and $(3,8)$ at distance 5. Thus integer-valued readings perturbed by up to two positions in each coordinate still uniquely identify a valid clock. Three positions of error can leave two clocks compatible.

At radix ten let $\delta_n=-\min(v_2(S(n)),v_5(S(n)))$. The [exact five-adic depth](FIVE_CLOCK.md) is $k_n=\lfloor\log_5(8n)\rfloor$ because 16 is a unit at 5. For $n\ge2$, $d_n\ge3(n-1)>\log_5(8n)$: the latter inequality follows from $5^3>16$ at $n=2$ and induction. Hence $\delta_n=d_n$ at all these cutoffs. Initially $\delta_1=1$, while $d_1=0$. With $\delta_0=-\infty$ the all-clock formula is
$$
 n=1+\left\lfloor\frac{\max(\delta_n,\delta_{n-1}+4)}4\right\rfloor .
$$
The first two maxima are 1 and 5. Thus two *ordinary decimal radix positions* work even if the instrument does not label which prime supplies the minimum. The distinction between primes becomes essential for the moving 5-unit of the unnormalized state $U_n$.

These binary depths also quantify the precision of the real endpoint. Put $H=\max(d_n,d_{n-1}+4)$. Since $\pi-S(n)=2^{-H}T_n$ and $T_n\sim1/(64n^2)$, one has $(H+4)^2 2^H(\pi-S(n))\to1/4$. This uses the genuine real tail estimate and the binary clock identity. [Tail calculation](TWO_READINGS.md)

## A fully finite binary-to-decimal-to-real calculation

Once the two binary depths identify $n$, compute the known source envelope $L=\operatorname{lcm}(1,\ldots,8n)$. The integer $A=L U_n$ is positive and bounded by $H=4L(16^n-1)/15$ because every forcing term is positive and at most four. Choose the smallest $K$ with $10^K>H$. In each of the two moduli $2^K$ and $5^K$ start at zero and perform $n$ updates
$$
a_j=16a_{j-1}+\sum_{t\in\{1,4,5,6\}}P_t\frac L{8(j-1)+t}.
$$
Every quotient is an ordinary integer. These registers evaluate the same integer $A$ locally. Their CRT representative in $[0,10^K)$ is exactly $A$ by the height bound. Therefore the real output is $(A\bmod L)/L$. The decimal cut and its orientation are specified by the representation of the nonnegative, denominator-cleared numerator. The original winding, reduced denominator and real output never enter as inputs. The bound $L\le4^{8n}$ shows $K=O(n)$. Producing the decimal registers by this implementation still replays the $n$ chronological updates. The small *clock tag* and the precision of a *real readout* have different costs. [Implementation and independent Fraction checks](binary_prefix_probe.py)

For example, the two binary denominator depths at cutoffs 42 and 43 are 163 and 168. They identify 43. Clearing and replaying the finite decimal registers gives a real fractional part beginning $0.62184554797087509191\ldots$. The paired address $W(43)\bmod100=47$ in [the quinary dilation construction](CLOCK.md) is another measurement of that same cutoff.

The injection here is restricted to the prescribed BBP orbit with its known source. Arbitrary dyadic integers admit no continuous conversion to decimal integers extending the ordinary integer embedding. This calculation explains how source knowledge and retained scale positions let a binary observer construct the missing quinary computation in this particular case.
