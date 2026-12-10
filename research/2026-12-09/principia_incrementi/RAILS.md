# What can a hidden rail give back to the observer?

**HR-1 to HR-5 · PROVED LOCAL.** [Principia Decoherentiae, DC-01–04](https://github.com/femboy2112/SUCC/blob/c5a03c0c7e9b4814c79524848b3f9c022adf950f/research/2026-12-09/principia_decoherentiae/README.md) give a native clock filtration and the exact Green energy that it releases. We derive a transfer bound from the new bit test to the energy **after disclosure**. It depends on how much the observer's whole path reports about a source word. It applies to correlated and even source-dependent observations. No independence of the rails is required.

## HR-1. A finite path identity

Use $b=16$, $T(x)=bx\bmod1$. Take any real seed and completed orbit $Y_n=T^n\beta$ on the circle, sampled uniformly on $B<n\le2B$. Write $\mu$ for this shell law. A finite record $W$ can be any function of the sampled clock and the trajectory. In particular it need not be clock-predictable. Let $S$ be stochastic rounding at $b^L$, with the rounding coin independent of the record given the clock. Write $\mu_w$ for the conditional phase law given $W=w$. Define

$$
 J_j=\mathbb E_w J(T^j_*\mu_w),\qquad
 Q_j=\mathbb E_w K_{b^{L-j-1}}(T^j_*\mu_w),\qquad 0\le j<L
$$

and also define $J_L$ by that same formula. Use [CH-5](../principia_interferentiae/INCREMENTS.md) for the rounded branch cost $K$ in nats. The exact ledger is

$$
 \boxed{\ \sum_{j=0}^{L-1}Q_j
 = L\log b-H(S\mid W)
 = D_{b^L}(\mu)+I(S;W).\ } \tag{1}
$$

Indeed $[S]_{b^{L-j}}$ is the rounding of $T^jY_n$ at $b^{L-j}$, including wrap at the final node. In the reverse chain rule condition each digit on the digits to its **right** and $W$. Its conditional entropy is $\log b-Q_j$. The identity holds for a single common rounding coin. Introducing fresh independent digits at the different levels would change that joint law.

In particular a refinement of records from $W$ to $(W,W')$ increases the total cost by exactly $I(S;W'\mid W)$. Each separate change is nonnegative by the same conditional chain rule. Orthogonal Green releases and these information releases measure different aspects of the same empirical filtration. Neither forces a uniform release per bit.

## HR-2. A bound for arbitrary observation paths

Let $C_n$ be **any** finite output sequence defined through clock $2B+s-1$, and take $W=(C_n,\ldots,C_{n+s-1})$ with $1\le s\le L$. This is a comparison of trajectories and grants no live access to future samples. Put
$\mathcal J(C)=\mathbb E_c J(\mathcal L(Y_n\mid C_n=c))$.
Then

$$
 \boxed{\begin{aligned}
 \mathcal J(C)\le{}& \frac{D_{b^L}(\mu)+I(S;W)}{4s(1-b^{-2})}
  +\frac{s-1}{4B}\\
 &+\frac{1}{2s(1-b^{-1})}\sum_{j=0}^{s-1}b^{-(L-j)}
  +\frac1{6s}\sum_{j=0}^{s-1}b^{-2(L-j)} .
 \end{aligned}} \tag{2}
$$

**Proof.** The primitive lower bound in CH-5 and the sharp grid projection estimate in [CH-3](../principia_interferentiae/CHARTS.md) at each conditional law give
$J_j\le Q_j/4+b^{-2}J_{j+1}+1/(2b^{L-j})$.
Iterate this inequality down to $J_L\le1/6$. At step $j$, the accumulated rounding error is at most $b^{-(L-j)}/(2(1-b^{-1}))$. Summing the cost terms for $j<s$ counts each $Q_i/4$ with weight at most $1/(1-b^{-2})$ by positivity.

For $j<s$, $J_j$ dominates the energy obtained by revealing just $C_{n+j}$ at that phase, by conditional Jensen. This last energy differs from $\mathcal J(C)$ by at most $j/(2B)$. Indeed write the Green feature with squared norm $1/6$ and squared diameter $1/2$ as in CH-5. Conditional energy is $1/6$ minus the least expected squared error of predicting that feature from the record. Restrict predictors to the closed convex hull of the feature vectors since conditional means belong there. Every loss then lies in $[0,1/2]$. Shifting the joint sample by $j$ replaces at most $j$ of its $B$ clocks, so even the minimum changes by at most $j/(2B)$. Averaging gives (2).

A convenient consequence with $s=\lfloor L/2\rfloor$, $L\ge2$, is

$$
 \mathcal J(C)\ll_b K_{b^{L-1}}(\mu)
 +\frac{I(S;W)}{L}+b^{-L/2}+\frac{L}{B} . \tag{3}
$$

By (1) of CH-5 and monotonicity,
$D_{b^L}\le L K_{b^{L-1}}+Lh_2(1/B)+L(L-1)(\log b)/(2B)$.
The term $h_2(1/B)$ is $O_b(L/B+b^{-L/2})$ by splitting at $L=\log_b B$. This proves (3) without a logarithmic loss.

**When did the information arrive?** Put $S_i=[S]_{b^{L-i}}$. The extra charge in $Q_i$ when revealing $W$ is $d_i=I(S_i;W\mid S_{i+1})$. In (2) its coefficient before the common factor $1/(4s(1-b^{-2}))$ can be taken at most $b^{-2\max(0,i-s+1)}$, by the same geometric iteration. Consequently for any $s\le t\le L$ one can replace $I(S;W)$ there by
$I(S;W\mid S_t)+(\log b)b^{-2(t-s+1)}/(1-b^{-2})$.
Indeed the first $t$ terms telescope and each later term costs at most $\log b$ before weighting. Information concentrated deep in the suffix has very little leverage on the earlier phase observations.

## HR-3. A one-bit bound on the native conditional spectrum

Specialize to the true zero seed. Take $M=b^\ell$ in [BT-1](BIT.md), $L=\lfloor\ell/2\rfloor\ge2$ and $s=\lfloor L/2\rfloor$. Substituting BT (1) into (3) gives

$$
 \mathcal J(C)\ll
 \widehat P_8(M)+B^{-\xi}\log(2B)+\ell/B
 +M^{-c_*}+\frac{I(S;W)}{\ell},
 \qquad c_*=\frac{\log(10/9)}{2\log b}. \tag{4}
$$

Here $\widehat P_8$ is the actual median information of a single primary bit, given the coarse primary, against a complementary word read half a cell away. Its construction is independent of the observer $C$. Thus (4) holds simultaneously for every finite observer, including those chosen after seeing the data. If a positive conditional energy survives while that test goes to zero, the path must reveal a positive rate of information about the rounded source word. The upper bound $I(S;W)\le H(W)$ is sometimes enough. For instance a deterministic successor rule on $q$ states gives $H(W)\le\log q$, however long the path.

On dyadic $B$, let $C_n=R_n\bmod 2^k$, $0\le k\le\log_2 B$. The native isometry DC-01 identifies this with a relabeling of $n\bmod 2^k$ for these clocks and all future ones. Thus the entire path costs only $k\log2$ nats. The raw Green ledger $\Lambda_B$ of DC-02 uses the shell $B,\ldots,2B-1$. Shifting one endpoint costs $O(1/B)$ by HR-2, and replacing completed phases by the raw ones costs $O(1/B)$ by the DC-03 feature bound. Therefore

$$
 \boxed{\Lambda_B([0,k])\ll
 \widehat P_8(M)+B^{-\xi}\log(2B)+\ell/B+
 M^{-c_*}+k/\ell .} \tag{5}
$$

Consequently if the bit signal vanishes on a growing schedule, the native energy escapes **every** disclosed depth $k=o(\ell)$ on that schedule. This allows $2^k=M^{o(1)}$ residue classes. It uses a measured high-resolution input. The earlier DC-03 estimate instead takes the scalar root energy as input. Neither estimate supplies decay of its own input.

**A scalar signed test.** In a genuine chart put $D=[U+V]_M$ with the shifted complementary word of BT-1. Accumulate
$z_j=B^{-1}\sum_n(-1)^{H_n}\mathbf1_{D_n=j}$, and let $\widehat V$ be the median of $\sum_j|z_j|$ over the bank. In the ideal comparison $z_j=(e_j-e_{j+1})/2$ exactly. Its absolute sum $v$ is the TV distance between the two conditional laws of $D$ given the bit. It equals twice the advantage over one half of the optimal bit guess from $D$. The posterior binary entropy bound by the chord and Pinsker give
$v^2/2\le P_8\le(\log2)v$.
TV transfer costs $O(B^{-\xi})$ in $v$ by the triangle inequality. Thus all the information upper bounds above can use $(\log2)\widehat V$ instead of $\widehat P_8$, within their chart error. This is an actual signed cross-observation with no logarithms or rare conditional denominators in the estimator.

## HR-4. Why the available path length matters

**Sharpness of order for the clock term, on comparison orbits.** Fix a power of two $d\ge1$. There is a normal base-$b$ tape with $K_{b^{L-1}}\to0$ on a growing schedule, but $\mathcal J(n\bmod 2^k)\gtrsim1/d$ at $k\sim(4/d)L$. The construction even has near-uniform histograms on blocks longer than $L$. Thus a vanishing single-letter marginal cost at high resolution need not survive disclosure of a comparable number of predictable clock bits.

Here are the details. On each shell $B=2^m$ prescribe digits at positions $n+1$ for $B<n\le2B$. Fix $0<\theta\le1/2$ and use $r=\lfloor\theta m/(4d)\rfloor$, sufficiently large. Fill positions in groups of $d$. The first symbol of each group runs cyclically through a de Bruijn word of order $r$ on $b$ letters, of period $Q=b^r$. Such a cycle follows by taking the Euler circuit on the overlap graph of the length-$r$ words, which is balanced and strongly connected. The remaining $d-1$ symbols per group run through the following deterministic pattern.

Enumerate all $b^{r(d-1)}$ arrays with $r$ rows and $d-1$ columns. For each array use $rQ$ groups, cycling through its rows. Repeat this entire construction of period $P=d r Q b^{r(d-1)}$ and truncate at the shell end. Since $P=O_d(m\sqrt B)$, an incomplete period costs $o(1)$ in TV. At a uniform start in a complete period, the offset within a group is uniform. The group index within the array is independent of the array, and its residue modulo $Q$ is uniform. In a block of $dr$ symbols the $r$ marked digits are thus uniform as a word. If the current array is continued cyclically, all other positions read distinct entries of a uniform array, conditionally uniform given the start offset and group index within that array. Crossing to a different array costs at most $1/Q$ in TV. The final shell boundary costs $O(dr/B)$. Therefore the law of $dr$ consecutive digits is $o(1)$ from uniform in TV.

Take $L=dr-\lfloor\sqrt r\rfloor$. Replacing the unexplored tail after $dr$ places costs at most $b^{L-dr}$ in TV for rounding at $b^L$ by the interpolation hats. Couple to a uniform real with the same first $dr$ digits on success. Thus $s_{b^L}$ tends to uniform in TV. The fixed digit alphabet and conditional entropy continuity give $K_{b^{L-1}}\to0$. The same coupling at $2b^L$ costs at most $2b^{L-dr}$ beyond the hard block error. Thus the ideal shifted bit has $P_8(b^L)\to0$ by HR-3 as well. Fixed blocks converge to uniform on every dyadic shell, hence normality by the subinterval argument of [RT-1](ROTATIONS.md).

Now $2^k=dQ$ divides $B$ for large $m$. One in $d$ residue classes by proportion fixes the first digit, since the marked word runs uninterrupted throughout the shell. Its conditional phases lie in an interval of length $1/b$, so the modulus of the first Fourier coefficient is at least $\cos(\pi/b)$ by rotation to the midpoint. The two first modes alone give $\mathcal J(C)\ge\cos^2(\pi/b)/(d\pi^2)$. This proves the assertion. The comparison can be given a different real initial lift in the forced recurrence. It has no claim to the literal numerator.

**A tiny observer can also refresh too quickly.** Reading just the next digit every clock leaves the same positive conditional Green lower bound even on Haar input. Its path can reveal a linear amount of information. Replacing the path charge by the entropy of the first report alone therefore fails for arbitrary observers. These two controls distinguish predictable clock capacity from continual new disclosure.


## HR-5. Near-complete disclosure costs nearly four bits per digit

For the opposite end of the spectrum take $s=L$ in HR-2, and put $\gamma=1/6-\mathcal J(C)$. The following bound quantifies the information cost of resolving almost all Green energy. Set
$p_*=\min\{b/(b+1),4b(\gamma+L/(2B))\}$. Then

$$
 \boxed{\ D_{b^L}(\mu)+I(S;W)\ \ge\
 L[\log b-h_2(p_*)-p_*\log b]-\log3 .\ } \tag{6}
$$

**Proof.** Draw a conditionally independent copy $Y'$ of $Y_n$ given the entire record $W$, independent also of the rounding coin. Write $z_j$ for the centered representative of $b^j(Y_n-Y')$ in $[-1/2,1/2)$. By the Bernoulli pair formula and the HR-2 shift bound,

$$
 \mathbb E |z_j|\le2\mathbb E[|z_j|(1-|z_j|)]
 =2(1/6-J_j)\le2(\gamma+j/(2B))\qquad(0\le j<L).
$$

The integer $v_j=bz_j-z_{j+1}$ lies in $\{-8,\ldots,8\}$. A nonzero value requires $|z_j|\ge1/(2b)$. Hence its nonzero probability is at most $4b(\gamma+j/(2B))$. Its entropy is at most $h_2(p_*)+p_*\log b$, since there are sixteen nonzero symbols and the bound is maximal at $b/(b+1)$. Given $Y'$ and all the $v_j$, the value of $b^LY_n$ modulo $b^L$ differs from $b^L Y'+\sum_{j<L} b^{L-1-j}v_j$ by $z_L$. Thus the rounded node $S$ has at most three possibilities, all at circular grid distance strictly less than $3/2$ from that center. Now

$$
 H(S\mid W)=H(S\mid W,Y')\le\log3+\sum_{j<L}H(v_j).
$$

Use (1) to finish. If $L\to\infty$, $L/B\to0$, $\gamma\to0$ and $K_{b^{L-1}}\to0$, then $D_{b^L}=o(L)$ as in HR-2. The record must disclose $(4-o(1))L$ bits of information about $S$. A native clock with $k$ available bits therefore needs $k\ge(4-o(1))L$. The leading coefficient is attainable on comparison orbits by disclosing the first digit at every clock, which fixes the entire hard word up to one rounding bit. To make the Green error vanish as well, report a sliding window of $u\to\infty$ digits with $u=o(L)$, so the path contains at most $L+u-1$ distinct digits.

**Verdict.** A signal can be fully determined by the hidden state yet nearly unpredictable from a restricted observation. Under a small rounded deficit the quantitative cost to recover it rises with the fraction of energy recovered. The arithmetic problem remains to establish that small deficit for the literal lift. The [finite path checks](rails_probe.py) and [receipt](rails_receipt.json) verify (1), endpoint control and the distinction between the high and low digits in the fold.
