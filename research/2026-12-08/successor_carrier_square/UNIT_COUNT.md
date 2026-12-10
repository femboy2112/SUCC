# The unit successor path as a normalization basis

Let $S(n)=n+1$ with clock origin zero. The first $N$ edges have counting mass $N=\sum_{n=0}^{N-1}1$. In the ordinary order their masses tend to $+\infty$. This fixes units, orientation and exhaustion. The ordered chain has type $\omega$. A scalar divergence, a normalized rate, and the order type answer different questions. A rate of zero can coexist with divergence, as the harmonic sum or the Oily boundary column illustrates. [Successor primitive ZS-01](../../2026-12-06/interferentia_zeta_successor/SUCCESSOR.md) · [Source carrier and recursion](../../2026-10-24/PI_NATURAL_CARRIER_BBP_LIFT.md)

## Which step changes preserve an observable?

Give each oriented unit edge $n\to n+1$ a scalar or Hilbert-space value $v_n$. The unique additive extension to jumps with the same orientation convention is $C(a,b)=F(b)-F(a)$, with $F(N)=\sum_{0\le n<N}v_n$. In particular $C(a,c)=C(a,b)+C(b,c)$ and $C(b,a)=-C(a,b)$. Uniqueness follows by splitting at every intervening integer. Any finite walk within the natural carrier starting at $a$ and ending at $a+N$ therefore has total $F(a+N)-F(a)$, even if it backtracks or jumps over many ticks. Dividing by $N$ measures accumulated signal per net unit. Dividing by total distance instead prices the work spent backtracking. A walk with zero net displacement has no net-unit rate.

A reader who uses only the first state of each long edge implements a different sampling rule. If $N$ is a multiple of $d$ and the reader samples every $d$th tick, the supremum of the error between the resulting sample mean and the full mean over all real $|v_n|\le1$ is $2(1-1/d)$. This is the sum of absolute differences of their weights, attained by choosing $+1$ at sampled ticks and $-1$ elsewhere. The bound concerns arbitrary inputs. The completed radix orbit has an extra law and preserves normality along every fixed integer stride. [History and stride](HISTORY_SQUARE.md)

Refining an edge to fractional times requires specifying intermediate values. For the **unit meter** an additive, translation-invariant subdivision into $q$ equal pieces on the rational line prices each at $1/q$. That fixes the meter on every rational interval. It leaves the source readout at a fractional tick unspecified. Likewise, negative motion within an already traversed record is determined if the lost data or exact lift are retained. Extending a source before its specified initial state requires a past. These statements concern clocks and observed states separately.

## Exact normalized time squares for the actual BBP phases

Use $p_n=\{U_n\}$ for the raw four-lane recurrence with $U_0=0$. Write $\Phi(x)$ for the unit-circle Green amplitude of $\delta_x-m$, with $m$ Haar. Its point norm squared is $1/6$ and its inner product kernel is $b(x-y)=B_2(\{x-y\})$, $B_2(t)=t^2-t+1/6$. The data are the chronological raw phases. No input sampler for $\pi$ or conjecture about their distribution is required to compute the statistic. [Operatoris Green form](../principia_operatoris/OBSERVER_ALGEBRA.md)

Take a dyadic shell $I_B=[B,2B)$ with $B=2^j$. Partition its integer ticks into consecutive intervals $Q$ of a common dyadic length $L\mid B$. Integrate the correlation only on the disjoint time squares $Q\times Q$. Their total counting area is $BL$. Define

$$
 E_{B,L}=\frac1{BL}\sum_Q\sum_{n,m\in Q}b(p_n-p_m)
        =\frac{L}{B}\sum_Q\left\|\frac1L\sum_{n\in Q}\Phi(p_n)\right\|^2 .
$$

Every term on the right is nonnegative. Merging sibling intervals removes exactly their contrast. Write $v_Q=L^{-1}\sum_{n\in Q}\Phi(p_n)$ for length-$L$ blocks. If $2L\mid B$, then

$$
 E_{B,L}-E_{B,2L}
   =\frac{L}{2B}\sum_{\rm siblings}\|v_{\rm left}-v_{\rm right}\|^2.
$$

The initial energy $E_{B,1}=1/6$ is fixed. The contrasts telescope across all dyadic merges. This is the conditional-variance identity of Virtualis on a specific time partition. Equal forward and backward unit counts leave it invariant under reversal of a complete block. [Virtualis VF-02](../principia_virtualis/VIRTUAL_FIELD.md)

**Local criterion.** For every prescribed sequence of dyadic divisors $L_B\mid B$ such that $L_B\to\infty$ and $L_B/B\to0$, hexadecimal normality of $\pi$ is equivalent to $E_{B,L_B}\to0$. For example, for $B=2^j,\ j\ge2$, take $L_B$ to be the greatest power of two at most $\log_2 j$. Then no measured pair has lag as large as $\log_2\log_2 B$. Computing the displayed direct sum uses $BL_B$ ordered pairs. Its asymptotic vanishing is open for the selected seed.

*Forward.* The completed orbit $z_n=\{16^n\pi/16\}$ obeys $z_{n+i}=16^i z_n\bmod1$, with $d(p_n,z_n)\le\epsilon_B=1/[(8B+1)(8B+2)]$ throughout the shell. The periodic kernel is 1-Lipschitz in circular distance. Replacing both inputs changes $E_{B,L}$ by at most $2\epsilon_B$, uniformly in $L$. For fixed dyadic $H$, sufficiently late shells start at a multiple of $H$. Normality implies that $(z_{Hk})_k$ is Haar-generic: its residue-class limits under the $H$-step map are invariant, their equally weighted mixture is Haar, and Haar is ergodic under multiplication by $16^H$. Ergodicity follows by Fourier expansion or radix coding. Prefix convergence then gives shell convergence. Integrate the continuous function $H^{-2}\sum_{i,l<H}b((16^i-16^l)x)$ on Haar. Each off-diagonal multiplier is a nonzero integer, so those integrals vanish. The diagonal contributes $1/(6H)$. Thus $E_{B,H}\to1/(6H)$. For any fixed $H$ the merger identity eventually gives $E_{B,L_B}\le E_{B,H}$. Let $H\to\infty$.

*Reverse.* For any initial portion of $s\le B$ ticks of the shell, sum its whole blocks and at most one partial block. Cauchy–Schwarz and the point norm give

$$
 \frac1B\left\|\sum_{n=B}^{B+s-1}\Phi(p_n)\right\|
 \le\sqrt{\frac{s}{B} E_{B,L_B}}+\frac{L_B}{\sqrt6\,B}.
$$

If the energy vanishes this holds uniformly in $s$. The last partial shell and a geometric sum of earlier complete shells therefore give a vanishing Green mean at **every** prefix length. Each fixed nonzero Fourier coefficient then tends to zero; by the Weyl criterion and the vanishing tail correction the completed orbit is uniformly distributed. This is precisely base-16 normality. Only bounded point amplitudes and a direct endpoint estimate enter the partial-shell step. [Source and completion](../interferentia_harmonic_dual_seam/HARMONIC_GREEN.md)

## The arithmetic left inside the small squares

Expanding the ordered pairs gives the equivalent signed expression

$$
 E_{B,L}=\frac1{6L}
 +\frac{2}{BL}\sum_Q\sum_{d=1}^{L-1}\ \sum_{\{n,n+d\}\subset Q}
                   b(U_{n+d}-U_n).
$$

The large timestamp still matters. In each summand
$U_{n+d}-U_n=(16^d-1)U_n+\sum_{i=1}^d16^{d-i}r(n+i)$.
The correction is positive and at most $16^d r(B+1)/15$, with $r(B+1)\le16/[(8B+1)(8B+2)]$ by the four-lane integral. Thus the signed formula using only $b((16^d-1)U_n)$ differs by at most $16^Lr(B+1)/15$. At the displayed doubly logarithmic time width this is $O((\log B)^4/B^2)$. The terms retain their clock and their true old state. The canonical far-pair condition uses a different statistic. This local criterion replaces it by an equivalent bound with a growing time width and a stronger nonnegative block readout. A proof of that bound would prove normality. [Canonical frontier](../../../docs/PI_NORMALITY_FRONTIER.md)

For the locked same-forcing seed $-\pi/16$, $p_n=\{-T_n\}$ tends uniformly to zero on late shells. Every block energy tends to $1/6$ uniformly in its length. A periodic alternating $0,1/2$ calibration gives $1/24$ on every even block. The Haar reference has expectation $1/(6L)$ even on deterministic radix-related pairs. This last fact uses exact Fourier orthogonality under a random Haar origin and specifies no prior on the selected arithmetic orbit. [Executable checks](unit_count_probe.py) · [Receipt](unit_count_receipt.json)
