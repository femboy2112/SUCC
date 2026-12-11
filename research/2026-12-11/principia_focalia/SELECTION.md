# Two blocks of BBP clocks and the sharp uniform logarithmic error

**IS-1 to IS-4 · PROVED LOCAL (paper).** A single very small arc may have many visits. Bounding every center by the worst occupancy wastes information. We instead compare two short blocks of clocks. Repeated agreements overdetermine their two incoming states. A large prime dividing just one tap must be absorbed by an integer coefficient. The remaining shared primes cost little on average. This closes the uniform order gap in [IA-3](ARITHMETIC.md).

**Provenance and domain.** Keep [the original source](../../../docs/principia/PROOF_SPINE.md) at Main XXVIII, the local [IA-1 determinant and lcm bounds](ARITHMETIC.md) at `ad05ba51`, and the comparison with [Gamma Prybar §2](../../2026-11-04/gamma_prybar/PROOFS.md). We use the four-pole recurrence $U_n=16U_{n-1}+r(n)$, $r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$, $I_B=[B,2B)\cap\mathbb Z$, $B$ a sufficiently large integer. The readings are $x_n=\{U_n\}$ or $v_n=\lfloor H_n x_n\rfloor/H_n$, $H_n=\operatorname{lcm}(3,1,3,\dots,2n-1)$ using the odd numbers. Write $b=16$ and $\|x\|$ for distance to the nearest integer. Logs are natural.

## IS-1 · Two-cloud small-ball estimate

Use **two** copies $y_n,y'_m$, each with its own arbitrary real seed, each consistently raw or snapped. They may be identical. For every fixed positive integer $c$ and all real $D\ge1$,

$$
\boxed{\displaystyle
 B^{-2}\#\{(n,m)\in I_B^2:\|c(y_n-y'_m)\|\le e^{-D}\}
 \ll_c \min\!\left(1,\ \frac1B+\frac1D+
                 \frac{\log^2(e+B/D)}{D^2}\right).
} \tag{1}
$$

The seeds may depend on $B$. The count includes coincidences and ordered pairs. The $1/D$ term gains a logarithm over controlling all centers by their worst occupancy in IA-2 when $D\gg\log^2 B$ and $D=o(B)$. At polynomial widths the older Gamma Prybar bound is useful instead.

### Step 1 · What a block of agreements forces

Partition $I_B$ into consecutive blocks of $w$ clocks with the last possibly shorter. We prove that for absolute $\eta>0$ sufficiently small and $C_c$ sufficiently large, whenever

$$
2\le w\le\eta B,\qquad D\ge C_c w\log(eB/w),
$$

the fraction on the left of (1) is
$O_c(w^{-2}+[w\log(eB/w)]^{-1})$.

Fix ordered blocks $P,Q$ and draw a bipartite edge for each counted pair. Each vertex has degree at most $2c$. Indeed the other reading must lie in one of $c$ arcs of radius $e^{-D}/c$, and three visits in any such arc within one block violate IA-1. Greedy removal of both endpoints of an edge discards at most $4c$ edges each time. Thus a matching of size $r$ can be chosen carrying at least $1/(4c)$ of all edges.

Suppose $r\ge6$. There is a choice of two or three edges $(n_i,m_i)$ whose largest coordinate span $t$ is at least $r/6$ and with **nonzero integer** weights $a_i$ satisfying

$$
\sum_i a_i b^{n_i-n_*}=\sum_i a_i b^{m_i-m_*}=0,\qquad
 |a_i|\le b^{2t},\qquad n_*=\min_i n_i,\quad m_*=\min_i m_i.
$$

If an offset $m-n$ repeats at least $r/3$ times, take the extreme two edges there and weights $(b^t,-1)$ in increasing order. Otherwise take the smallest $n$ and the largest $n$ with a different offset. The latter has at least $2r/3$ candidates, so their span is at least $2r/3$. Add an edge of a third offset. The signed $2\times2$ minors of the two displayed rows give the weights. All minors are nonzero since the offsets are distinct.

Use the unwrapped $U,U'$ and form $A=c\sum_i a_i(U_{n_i}-U'_{m_i})$. Both incoming states cancel. Thus $A$ is a rational combination with integer coefficients of the forcing taps in these two blocks. Its denominator divides the product of the two interval lcms of IA-1, whose log is $O(w\log(eB/w))$. On the other hand

$$
\|A\|\le 3b^{2w}(e^{-D}+2c/H_B).
$$

As in IA-1, $\log H_B\gg B$ eventually. Choose $\eta$ small and $C_c$ large so the last bound is strictly smaller than the reciprocal of the lcm product. **Then $A$ is an integer**, including when the copies have different seeds. This uses the raw taps even when the edge test used snapped readings.

### Step 2 · A prime budget for this particular pair of blocks

For a block $P$ write $\mathcal A(P)$ for its four tap addresses per clock, all distinct and in $[1,16B]$. Put

$$
H(P)=\sum_{u\in\mathcal A(P)}\sum_{p^j\mid u,\ j\ge2}\log p,
\qquad
J(P,Q)=\sum_{\substack{p>8w\\ p\mid u,\ p\mid v\text{ for some }u\in\mathcal A(P),\ v\in\mathcal A(Q)}}\log p,
$$

where every $p$ here is prime. $H(P)$ accounts for repeated powers and differs from the clock grid $H_n$.

Use the side attaining span $t$ and call that block $P$ for this paragraph, swapping the copies if necessary. In the expansion of $A$ there is a consecutive segment of $m\ge t/2$ forcing taps on that side with coefficients $K b^j$, $j\ge0$, for a fixed nonzero integer $|K|\le c b^{3t}$. Indeed, sort its selected clocks. After the penultimate clock through the last clock the coefficient is the last weight times $\pm c$ times a radix power. In the three-edge case, from just after the first clock through the middle clock the common factor is $\pm c(a_{\rm mid}+a_{\rm last} b^{n_{\rm last}-n_{\rm mid}})$, nonzero by the first weight and cancellation. Its absolute value is at most $c b^{2t}$ by the same identity. Use the longer segment.

Consider the product of the $m$ first-lane addresses $8k-7$ there. A prime $p>8w$ hits at most one address in each block. If it hits the product and misses the other block, integrality of $A$ forces $p\mid K$, because the tap numerator 4 and radix are units there. The sum of logs of these distinct unshared primes is therefore at most $\log|K|$. The shared ones cost at most $J(P,Q)$, and all exponents above one cost at most $H(P)$.

For primes $p\le8w$ the number of first-lane addresses divisible by $p$ is at most $m/p+1$ for odd $p$ and zero for $2$. Their first powers cost at most $m\log(8w)+O(w)$. Indeed $\sum_{p\le x}\log p=O(x)$ by IA-1 and $\sum_{p\le x}\log p/p\le\log x+O(1)$ follows by bounding $\sum_{p\le x}\lfloor x/p\rfloor\log p$ by $\log(\lfloor x\rfloor!)$. Comparing to the product lower bound $(8B)^m$ now gives

$$
\frac r{12}\log(B/w)\le m\log(B/w)
\le O_c(w)+H(P)+H(Q)+J(P,Q). \tag{2}
$$

For smaller matchings, just add six to the resulting bound on $r$.

### Step 3 · Average before paying for shared primes

Let $M=\lceil B/w\rceil$ be the number of blocks. Each address appears once, so

$$
\sum_P H(P)\le16B\sum_p\frac{\log p}{p(p-1)}=O(B).
$$

A large prime meets at most $16B/p$ blocks. Thus even including the same block twice,

$$
\sum_{P,Q}J(P,Q)\le (16B)^2\sum_{p>8w}\frac{\log p}{p^2}
\ll B^2/w,
$$

by dyadic summation of the prime log bound. Both costs average to $O(w)$ over the $M^2$ ordered block pairs. Hence (2) and the matching bound give at most $O_c(1+w/\log(B/w))$ edges **on average per block pair**. Multiplying by $M^2/B^2$ proves the block estimate.

Finally choose $w=\lfloor\alpha\min(B,D/\log(e+B/D))\rfloor$ with $\alpha$ sufficiently small as in IA-2. The range $w<2$ is covered by the trivial bound. Otherwise $w\log(eB/w)\asymp_c\min(B,D)$ and the required upper restriction on $w$ holds. This proves (1).

## IS-2 · A sharp order in the joint cutoff limit

Let $\mu_B$ be the equal-weight law of one cloud, either raw at the original zero seed or snapped at **any** seed. Write $d_B=\sum_x\mu_B(\{x\})^2$ and $\widehat\mu_B(k)=\int e^{2\pi ikx}\,d\mu_B(x)$. Uniformly for all integers $L\ge1$,

$$
\boxed{\displaystyle
\sum_{1\le k\le L,\ 16\nmid k}\frac{|\widehat\mu_B(k)|^2}{k}
=\frac{15}{16}d_B\log L+O(\log B).
} \tag{3}
$$

**Proof.** As in IA-3 both allowed charts have an odd common grid of denominator $q\le e^{C B}$. For $c=1,16$ the positive distances $u_{ij}=\|c(y_i-y_j)\|$ are at least $1/q$, and the coincident fraction is $d_B$ in either case. Layer integration of (1) bounds the off-site mean of $\log(1/u_{ij})$, with normalization $B^{-2}$, by

$$
 O\!\left(1+\log B+
 \int_{\log B}^{\max(\log B,\log q)}
 \left[\frac1B+\frac1D+\frac{\log^2(e+B)}{D^2}\right]dD\right)
 =O(\log B).
$$

The initial $\log B$ uses just the trivial probability bound. Apply the harmonic cosine estimate of IA-3 and subtract the $16$-divisible terms there. This proves (3). In particular $d_B\ge 1/B$ gives a relative asymptotic as soon as $\log L/(B\log B)\to\infty$. The same argument bounds the absolute signed finite part in IA-3 by $O(\log B)$ and improves the selected normalized log squared Vandermonde lower bound there to $-O(\log B)$.

**Crucible.** This order is sharp over the allowed snapped seeds. Under the changed seed $-\pi/16$ the snapped cloud lies within $O(B^{-2})$ of zero. At $L=B^2$ the left side of (3) is $(15/8)\log B+O(1)$ by IA-3, while (1) at $D=B$ gives $d_B=O(1/B)$. Even at $\log L\asymp B\log B$ a relative asymptotic can fail for this family. In fact take $L=\lfloor B^{\epsilon B}\rfloor$ for fixed sufficiently small $\epsilon>0$. The diagonal term is $O(\epsilon\log B)$, but the left side dominates its value at $B^2$ by positivity. A point mass at every time under zero forcing also refutes (1) if the four taps are omitted.

### IS-3 · The error is asymmetric (PROVED LOCAL)

In fact the left side of (3), denoted $S_B(L)$, satisfies
$$
-O(1)\ \le\ S_B(L)-\frac{15}{16}d_B\log L\ \le\ O(\log B)
$$
uniformly. For $L\le16q$ the lower bound follows from positivity and $d_B\log(16q)=O(1)$ by (1). For $L>16q$, the off-site difference between the error at $L$ and at $16q$ is bounded by $O(1)$. Indeed each cosine tail beyond $M$ has size $O(1/(M\|x\|))$ by geometric summation and partial summation. Here $M\ge q$ even after removing multiples of 16, and $\|x\|\ge1/q$ off-site for both multipliers. The diagonal harmonic-minus-log correction is $O(d_B)$.

For the same locked snapped seed, all $L\ge B^2$ satisfy
$$
S_B(L)-\frac{15}{16}d_B\log L\ge\frac{15}{8}\log B-O(1).
$$
Indeed apply positivity of the added powers through $\max(B^2,16q)$, paying only $O(1)$ for the diagonal logarithm, and use the tail estimate beyond. Thus the signed finite part can itself be of logarithmic size, and no schedule with $L\ge B^2$ and $\log L=O(B\log B)$ gives a uniform relative asymptotic in this seed family. The finite part here can use the harmonic subtraction in IA-3 since that changes the limiting constant by $O(d_B)$.

## IS-4 · A causal-pair momentum criterion with growing shells (PROVED LOCAL)

At a fixed shell the positive first moment runs away even on a lock. [IN-07](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/SOURCE.md) proves the fixed-cloud asymptotic, and [IT-03](https://github.com/femboy2112/SUCC/blob/d03cda27656a4f357dfdbef1a32990fbf799df72/research/2026-12-11/principia_interioris/CONTACTS.md) identifies the finite part. The following experiments grow the shell and the spectral cutoff together.

Use the normalized **marked** pair of [MI-1](MIRROR.md) and read the absolute mode on one wing, equivalently the positive chirality with its own normalization. In the Fourier sign convention of this file one can take
$$
 |\Psi_{B,L}\rangle=\frac{1}{A_L}\sum_{1\le k\le L,\ 16\nmid k}
 \frac{\overline{\widehat\mu_B(k)}}{k}|k\rangle_S|-k\rangle_F,\qquad
 A_L^2=\sum_{1\le k\le L,\ 16\nmid k}\frac{|\widehat\mu_B(k)|^2}{k^2}.
$$
The unsigned observable $|K|$ multiplies the displayed basis vector by $k$. A sign-balanced duplication gives the same unsigned moment and zero signed mean. An unconditional preparation retaining a vacuum port changes the normalization. Below $\langle |K|\rangle=S_B(L)/A_L^2$.

**One aperture.** At $L=B^B$, IS-2 and IS-3, together with $1/B\le d_B\ll1/B$, imply $S_B(L)\asymp\log B$. Thus $A_L>0$ eventually and
$$
\frac{\langle\Psi_{B,L}|\,|K|\,|\Psi_{B,L}\rangle}{\log B}
\asymp \frac{1}{A_L^2}.
$$
The same comparison holds if $\log L\asymp B\log B$. For the selected zero seed in either chart this gives
$$
\boxed{\quad \pi\text{ normal in base }16\quad\Longleftrightarrow\quad
 \langle |K|\rangle/\log B\longrightarrow\infty .\quad}
$$

**Two cutoffs on one ket.** Take $q$ to be the odd part of $\operatorname{lcm}(1,\ldots,16B)$ for raw readings or $H_{2B-1}$ for snapped readings. Thus $\log q\asymp B$ by IA-1. Use $R=16Bq$, $L=R^2$, and keep only $R<|K|\le L$ in the expectation, without renormalizing the band. The IS-3 tail bound gives
$$
 A_L^2\,\langle |K|\mathbf1_{|K|>R}\rangle
 =S_B(R^2)-S_B(R)
 =\frac{15}{16}d_B\log R+O(1/B)\asymp1.
$$
Indeed $q/(R/16)=1/B$ bounds the off-site tail up to an absolute factor. The diagonal harmonic error is $O(d_B/R)$. This second experiment uses only exponential aperture and gives the same equivalence with $\langle |K|\mathbf1_{|K|>R}\rangle\to\infty$. The two expectations being differenced must use the **same** normalization $A_L$. The band test uses the odd grid and the occupancy bound alone. The full-moment test exploits the sharper two-block estimate to control the low modes as well.

**One complete period.** There is also an exact shorter band. At $L=17q$ retain $q<|K|\le17q$. Each residue modulo $q$ occurs sixteen times there before the primitive mask and fifteen times afterward, since $q$ is odd. By finite Fourier orthogonality the unweighted sum of primitive powers on that interval is $15q d_B$. Bounding $1/k$ at the two ends yields
$$
\frac{15}{17}d_B\le A_L^2\,\langle |K|\mathbf1_{|K|>q}\rangle
=S_B(17q)-S_B(q)\le15d_B.
$$
Thus $B\langle |K|\mathbf1_{|K|>q}\rangle\to\infty$ is an alternative equivalent test. The same band gives $A_L^2\langle K^2\mathbf1_{|K|>q}\rangle=15q d_B$ exactly. For an even grid the mask may remove entire residue classes, for example the uniform 16-grid loses every nonzero coefficient. These period identities are independent of the two-block proof.

**Why the tests work.** Along every integer $B$ or along dyadic $B$ alone, $A_L^2\to0$ is equivalent to vanishing of every fixed primitive coefficient by the bound $\sum_{k>N}k^{-2}\le1/N$. The [source completion](../../../docs/principia/PROOF_SPINE.md) changes each fixed coefficient by $o(1)$, and a fixed shift of the completed clocks reduces any other nonzero frequency to a primitive one. Use [dyadic domination and invariance](../../2026-12-07/persistent_mode_boundaries/ARC_DISCREPANCY.md) or the all-shell Weyl argument in the spine. These implications also apply to the completed initial number $\pi/16+s$ for a fixed changed seed $s$ when the measurements use the snapped chart. The almost indistinguishable normal and locked rays of [MI-2](MIRROR.md) therefore separate by each statistic. Their small Hilbert distance is compatible with this conclusion because the norms of the measuring operators grow without bound. A finite-cost estimation protocol and the growth on the actual selected input both remain open.

**Boundary.** The spacing estimate uses the actual changing four poles and survives arbitrary homogeneous shifts. It cannot by itself separate the zero seed from the locked trajectory, certify Haar, or justify exchanging the order of limits for the normalized Green ray. The next discriminating test is the *signed* low-frequency excess on the chosen clock pair, for example the product in [IB-3](BANDS.md). A uniform-in-seed absolute occupancy estimate cannot make that selection.

[Probe](selection_probe.py) · [Exact receipt](selection_receipt.json). The finite checks exercise both determinant ranks, the pole budgets, a sign mutation, the greedy matching count and a zero-forcing control. The period check verifies residue counts including the even-grid mutation. No unknown asymptotic threshold is estimated from these samples.
