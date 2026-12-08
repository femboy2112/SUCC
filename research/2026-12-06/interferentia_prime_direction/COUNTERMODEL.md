# Holding the reflected spectrum fixed while tuning the 73 denominator

**Question.** Could the auxiliary half-centered spectrum, its logarithmic derivative, the common BBP period, and the entire history of 37 denominator losses determine the 73 loss bound? A counterexample can be constructed inside the two reflected SUCC charts. This experiment changes the original four-tap source. Its conclusion specifies which data distinguish that source.

Let $P=(4,0,0,-2,-1,-1,0,0)$ and $Q=(0,4,2,2,0,0,-1/2,0)$. For rational $\lambda$ define $W_\lambda=(1-\lambda)P+\lambda Q$, and use its eight taps, the original zero seed and radix 16 in the recurrence at every clock. Denote its rational state by $U_n^\lambda$. The physical chart is $W_0=P$.

## C1. Reflected fields of a convex pair

By [RHF-01–05](../interferentia_reflected_half_density/REFLECTION.md) and linearity, the internal reflection $R$ exchanges the forms of $W_\lambda,W_{1-\lambda}$ with the same oriented minus sign. Their centered Mellin transforms satisfy $M_\lambda(s)=M_{1-\lambda}(1-s)$ and $M_\lambda(1/2)=\pi/16$. For every complex $s$,

$$
M_\lambda(s)+M_{1-\lambda}(s)=M_P(s)+M_Q(s),\qquad
D_\lambda(s):=M_\lambda(s)-M_{1-\lambda}(s)=(1-2\lambda)D_0(s).
$$

For $\lambda\ne1/2$, the odd field retains **every zero and multiplicity**, its entire derivative-normalized shape $D_\lambda(s)/D_\lambda'(1/2)$, and the identical meromorphic logarithmic derivative $D_\lambda'/D_\lambda=D_0'/D_0$. The Jacobian-weighted translate retains the corresponding properties centered at $5/2$. With $0<\lambda<1$ both source densities are convex combinations of the two positive densities. Raw odd amplitudes, the individual Mellin transforms away from the center, and the physical tap support generally change. An absolute source normalization can therefore distinguish these charts.

## C2. Sharp local separation

**Disclosed.** Given any integer $d\ge1$ and any real $\epsilon>0$, there is a single rational $0<\lambda<\min(1,\epsilon)$ satisfying C1 such that

1. At every $n\ge1$, the exponent of 37 in the reduced denominator of $U_n^\lambda$ equals that in $U_n^0$.
2. At 73, $U_n^\lambda$ loses exactly $d$ available denominator powers on an explicit positive-logarithmic-density set of clocks. In particular these clocks occur at arbitrarily high 73 scales. The chart may depend on $d$.

*Proof at 37.* Require $\lambda\equiv0\bmod37^{61}$, as a 37-integral rational. At a given clock let $k=\lfloor\log_{37}(8n)\rfloor$. The numerator of $37^k16^{1-n}U_n$ changes by a multiple of $37^{61}$ in the 37-local rationals, because the two sets of taps are 37-integral and every address denominator divides a 37-unit times $37^k$. When $k\ge60$ the [forward certificate U5](../interferentia_nine_clock/UNITS.md) bounds the valuation of this normalized physical state by 60. Hence the valuation, and even its stripped leading unit, agree at those clocks. When $k<60$, any original negative state valuation is detected below precision 61 in its normalized residue. If the original state is integral, the perturbed state remains integral as well. This proves equality of the *reduced denominator exponents* at every clock, including the small scales.

*Construction at 73.* Let $p=73$, $n_0=\lceil p^d/8\rceil$, $m=8n_0$ and $L=d+1$. Then $p^d\le m<p^d+8<2p^d$. For either original chart $T$, at this clock put $S_T=p^d16^{1-n_0}U_{n_0}^T\bmod p^{d+1}$. Modulo $p$ the only surviving address is $p^d$. It has lane 1 and its octave index $(p^d-1)/8$ is divisible by nine. Thus $S_P\equiv4$ and $S_Q\equiv0\bmod p$. Their difference is invertible at every precision. Impose

$$
\lambda\equiv (p^d-S_P)(S_Q-S_P)^{-1}\pmod {p^{d+1}}.
$$

The normalized selected state is now exactly $p^d\bmod p^{d+1}$. The congruence has $\lambda\equiv1\bmod p$. Set $B=37^{61}p^{d+1}$. CRT gives a representative $0<b<B$ satisfying this congruence and $b\equiv0\bmod37^{61}$. Every $\lambda=b/(1+jB)$, $j\ge1$, has the prescribed residues at both primes. These positive rationals tend to zero and cannot equal $1/2$ by reduction at 37.

*Recurrence of the 73 loss across scales.* For $k\ge d$, consider clocks in the cell

$$
\frac{m}{p^d}\ \le\ \frac{8n}{p^k}\ <\ \frac{m+1}{p^d}.
$$

The normalized residue modulo $p^L$ is the same as at $n_0$. Here is the stabilization argument for any 73-integral taps. Group contributing addresses by $p^{k-h}u$ with $p\nmid u$ and $0\le h\le d$. Their weights carry $p^h$, so the octave coefficient is needed only modulo $p^M$ where $M=L-h$. As a function of its address, that coefficient has period $72p^{M-1}$ modulo $p^M$, because shifting by that period fixes its lane and multiplies the radix weight by $16^{-9p^{M-1}}\equiv1\bmod p^M$. The last identity follows by binomial expansion of $16^9\equiv1\bmod p$. Since $p=1\bmod72$ and $k-h\ge M-1=d-h$, the addresses $p^{k-h}u$ and $p^{d-h}u$ agree modulo $72p^{M-1}$. The upper cutoff for $u$ is $\lfloor 8n/p^{k-h}\rfloor=\lfloor m/p^{d-h}\rfloor$, constant on the displayed cell. Every layer therefore agrees with the seed clock. Its normalized valuation is exactly $d$, giving denominator exponent $k-d$ and loss $d$. By the [logarithmic mantissa law](../interferentia_nine_clock/LOGCLOCK.md), this cell has conditional logarithmic density $\log(1+1/m)/\log73$ in each clock residue modulo nine. Additional cells could also realize loss $d$.

## C3. Concrete falsifier

Take $d=2$, $n_0=667$. Direct rational states give $S_P=220902$ and $S_Q=325142\bmod 389017=73^3$. Choose

$$
\lambda=\frac{91378\cdot37^{61}}{1+37^{61}73^3}.
$$

Then $\lambda\equiv361059\bmod73^3$, and the mixed normalized residue is $5329=73^2$. The original four-tap chart has maximum loss 1 at this prime. [countermodel_probe.py](countermodel_probe.py) replays the literal state, the independent address-layer reduction, two distinct convex coefficients, and four increasing scales. It can be run with Python's standard library.

These controls preserve the auxiliary critical-line zero set and its logarithmic derivative exactly. A proposed link that also uses the individual source amplitude or the calibrated four taps has an additional observable with which to distinguish the physical path. The construction establishes no assertion about the Riemann zeta zeros.
