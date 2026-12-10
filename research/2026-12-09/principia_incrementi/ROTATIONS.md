# An upper bound on the measured bit at polynomial resolution

**RT-1 to RT-3 · PROVED LOCAL, conditional only on the classical inputs of AR-1 and EN-2.** The one-bit test has an unconditional saving from its maximum on the actual hard chart words. We use thirteen fixed origins of the bins and three pooled dyadic shells. The same terminal can also be used throughout a prefix. Neither an unbounded number of rotations nor any change in the initial lift is needed.

## RT-1. The observation and the limit still tested

Use $b=16$, $I=(B,8B]$, $N=8B+1$, the bank at scale $4B$ and the terminal formulas in [EN-7](ENTROPY.md). On a prefix $[1,8B]$ extend the storage to $b^{8B}$. Always take $t=N-n$ and $Y_n=\{b^n\beta\}$ with $\beta=15\pi/16$. For $h=0,\ldots,12$ use the two phases

$$
 X'=\{X_p(t)+h/13\},\qquad F'=\{F_p(t)-h/13\}.
$$

They have exactly the original sum on the circle at **each** observation. Read $U=\lfloor MX'\rfloor$, $H=[\lfloor 2MX'\rfloor]_2$, $V=[\lfloor MF'+1/2\rfloor]_M$ at $M=b^\ell$. Put

$$
 \mathcal P_{p,M}(I)=\frac1{13}\sum_{h=0}^{12} I_{\rm nat}(H;V\mid U)_{p,h,I}.
$$

This is a deterministic mean of thirteen scores. Equivalently, supply a uniform rotation label independently of the clock and keep it in the conditioning data. We do not mix histograms and then discard the label.

Fix $0<\epsilon<1$. For some $a,c>0$, all sufficiently large $B$, and all but at most $\lceil B^\epsilon\rceil$ primes of this bank, **simultaneously** for every $M=b^\ell\le B^a$,

$$
 \boxed{\mathcal P_{p,M}(I)\le\log2-c\frac{\log B}{B},\qquad
 \mathcal P_{p,M}([1,8B])\le\log2-c\frac{(\log B)^2}{B}.} \tag{1}
$$

The same bounds hold for the minimum over rotations. We prove the stronger lower bounds on the rotation mean of $H(H\mid U,V)$, where the outer $H$ denotes entropy. The argument allows the witnessing rotation to vary with the chart and level. It does not certify the same saving for each separate origin.

**Why this still tests the right mode.** CH-1 at $26M$ controls all of these bin events at once, since every boundary is a node of that finer grid. In its continuous comparison take a uniform independent primary and set the complement equal to the completed phase minus that primary. Opposite translations preserve this joint comparison law. Thus each chart score in a good chart is within $O(B^{-\xi}\log(2B))$ of the same $P_8$ of [BT-1](BIT.md). The mean and minimum obey that comparison as well. CH-1 applies on $I$ by EN-7 and on the full prefix by the same proof. At $M=1$ the reading is constant on the complementary side and the information is zero.

For either family of intervals, base-16 normality of $\pi$ is equivalent to vanishing of the median of $\mathcal P_{p,M}$ on **some** growing admissible schedule, with $B$ dyadic. The proof of BT-3 needs only the endpoint error of the empirical orbit, now $1/|I|$ or $1/(8B)$. For necessity use fixed scales and diagonalization. For sufficiency (2) of BT gives Haar convergence by the nonnegative Fourier series for $J$. To recover arbitrary prefixes from the sampled intervals, on a Haar-converging interval every nonzero harmonic has sum $o(B)$ uniformly over subintervals. Indeed average its next $k$ shifts at each clock at a cost $O(k)$ in the sum. By Cauchy–Schwarz and orthogonality under Haar the limsup of the normalized subinterval sum is $O(1/\sqrt{k})$, then take $k\to\infty$. This covers the dyadic slabs within the pooled intervals and all their prefixes. Use the same base-equivalence for $\beta$ as in CH-5.

## RT-2. One forced error visible to a finite set of origins

We give the proof uniformly for intervals $(D,8D]$ with integer $D\ge\sqrt B$, $D\le B$, used one at a time with the **same terminal**. The joint CH-1 error can be taken $O(B^{-\xi})$ on $26M\le B^\delta$ except for $O(B^{\epsilon/2})$ primes per chosen interval. Indeed [AR-1](../principia_interferentiae/ARITHMETIC.md) applies to the prime differences at length exponent $1/2$ at bank scale $4B$. The terminal error is $\ll b^{-(N-n)}$ as before. In CH-1's coupling, throwing away the final $O(\log B)$ clocks now costs at most $O((\log B)/\sqrt B)$. Small positive polynomial exponents in its Gram and smoothing estimates therefore still work. This use of old primes concerns their terminal charges, even when some observed clocks precede activation. We will use only $O(\log B)$ such intervals.

Let $L=7D$, choose $0<\eta<\min(\xi,1/4)$ and $0<a<\min(\delta,\eta/2)$. Put $E=\sum_{D<n\le8D}\|Y_{n+\ell}\|_{\mathbb T}$. This is exactly the clock sum of $\|M Y_n\|_{\mathbb T}$. At scale $M$ the common part of the two ideal output laws in BT-1 includes $o_j=s_{2M}(2j+1)$ at outcome $j$. Hence

$$
 H_{\rm ideal}(H\mid U,V)\ \ge\ (\log2)\sum_j o_j
 =2(\log2)E/L.
$$

For example, reveal the membership of the common part, on which the bit remains fair. The last identity follows from summing the odd triangular hats. If $E\ge L B^{-\eta}$, entropy continuity transfers a bound $\gg B^{-\eta}$ to **each** hard observation. Its unnormalized cost is much larger than $\log B$.

Otherwise $\sum_{D<n\le8D}\|Y_n\|_{\mathbb T}\le E+\ell$ by cancellation of the overlap. Thus

$$
 e_0=s_{2M}(0)\ge1-2M(E+\ell)/L=1-o(1).
$$

In particular for every rotation and every $U=u$, the two configurations
$(H,[U+V]_M)=(0,0),(1,M-1)$ each have **joint** probability with $U=u$ at least $e_0/(2M)$ in the ideal chart. In the actual chart each therefore occurs $\gg L/M$ times, since $B^{-\xi}=o(1/M)$. This lower bound on abundant rows is all we transfer by TV.

Assume $M\ge16$. Some clock $n_0\in(D,\lfloor1.02D\rfloor]$ has $\|Y_{n_0}\|<1/(64M)$ by the small sum. At some later $n_1\le\lfloor7.9D\rfloor$ we must have $\|Y_{n_1}\|\ge1/32$. Otherwise, on the consecutive interval starting at $s=\lfloor1.02D\rfloor+1$ the signed nearest-integer remainders grow by 16 at each step, so
$|\beta-k/16^s|\le16^{-\lfloor7.9D\rfloor}$ for some integer $k$. This contradicts the [Zeilberger–Zudilin exponent bound](https://arxiv.org/abs/1912.06345) as in EN-2, since $7.9>7.10321\cdot1.02$. The contradiction applies for all sufficiently large $D$.

Take the first subsequent clock at which $M\|Y_n\|\ge3/34$. Multiplication by 16 gives $3/34\le M\|Y_n\|\le24/17$. Here $N-n\ge0.1D$, so the signed representative $\delta_*$ of the actual sum times $M$, taken modulo $M$ in $[-M/2,M/2)$, satisfies

$$
 1/12<|\delta_*|<17/12 .
$$

This clock is handled **exactly on the hard words**, without dropping it in a TV estimate. Write $r=\{MX'\}$. Then $[U+V]_M=[\lfloor\delta_*-r+1/2\rfloor]_M$.

* If $\delta_*>0$, take $r\in(1/2,1)\cap(\delta_*-1/2,\delta_*+1/2)$. This gives $H=1$ with $[U+V]_M=0$.
* If $\delta_*<0$, take $r\in(0,1/2)\cap(1/2-|\delta_*|,3/2-|\delta_*|)$. This gives $H=0$ with $[U+V]_M=M-1$.

Both intervals have length $\min(1/2,|\delta_*|,3/2-|\delta_*|)>1/12$. The thirteen values of $r$ form an equally spaced grid because $13$ is coprime to $M$. Thus at least one origin records the opposite bit in an abundant $(U,V)$ row. The unnormalized entropy in that row alone is at least the logarithm of its count by EN-2 (4), hence $\gg\log B$. Averaging over the fixed thirteen labels proves the cost. Twelve offsets $h/(12M)$ also suffice at an individual level, with origins depending on $M$.

## RT-3. Pooling and sharpness

Use $D_j=\lfloor B/8^j\rfloor$ for $j\ge0$ while $D_j\ge\sqrt B$. The intervals $(D_j,8D_j]$ are disjoint. Their number is of order $\log B$. The union of the exceptional sets has size $O(B^{\epsilon/2}\log B)\le\lceil B^\epsilon\rceil$ eventually. For each good prime and each rotation, conditioning additionally on the interval label gives a lower bound on the full prefix conditional entropy. Sum the unnormalized costs over intervals, then average over the thirteen labels. This proves (1), including the pooled interval at $j=0$. For $M=1$ the information conclusion is immediate, and the conditional entropy conclusion follows from the uniform primary comparison.

**Sharpness for the ideal bit under the exponent input alone.** On $x=\sum_{j\ge0}16^{-4^j}$ of EN-4, $\sum\|\{16^n x\}\|$ is bounded on fixed-ratio late intervals and $O(\log B)$ on prefixes by geometric summation. For fixed $M\ge16$ this makes the missing mass of the zero hat $O_M(1/B)$ and $O_M((\log B)/B)$, respectively. At the zero atom the bit is recovered exactly. The same decoder on the mixture errs with probability at most that missing mass. The binary entropy of the error flag bounds the conditional entropy from above. This gives the matching orders for the **ideal** bit on $(B,8B]$ and on prefixes. This comparison makes no assertion about the separate prime charts of a changed seed.

**Finite checks.** The [rotation probe](rotation_probe.py) exhausts 1,136 strata including ties, and an 11-origin grid misses a single crossing in its mutation control. This is a failure of one-clock coverage, with no optimality claim for general decoders. At $B=32$, $p=131$, $M=16$ the [receipt](rotation_receipt.json) also verifies all 2,912 hard readings against the fine-grid map.

**Boundary and falsifier.** The arithmetic upper bounds in (1) can approach $\log2$. Equation (2) of BT instead needs the bit information to approach **zero**. A stronger input must detect diffuse, partially predictable laws. For example the stationary mixture of Haar with an atom at zero has positive shifted-bit information at all large resolutions even though the bit is uncertain on the Haar component. The next target is to show cancellation of the two even-hat readings in BT-1 on the selected numerator. A mere positive count of nonzero currents cannot supply it, as the lifted comparison in [C-1](CURRENT.md) demonstrates.
