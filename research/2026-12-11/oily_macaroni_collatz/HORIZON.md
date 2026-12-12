# The ternary support of new records

**HR1–HR7 · DISCLOSED / local proofs.** Which pasts can carry a positive integer to a new maximum? The support of a late record in the binary and ternary completions will be exactly $\mathbb Z_2\times\mathcal R$. The closed set $\mathcal R\subset\mathbb Z_3$ has dimension $H_2(\log_3 2)$ and zero Hausdorff measure even at this dimension. All components share that limiting support when the starting label can vary. A fixed source need only see a subset of it. A projection onto these arithmetic marks preserves the [escape operator of X3](EXIT.md) up to a vanishing trace error.

[DIFFUSIONIS #885, DFU-01–04](https://github.com/femboy2112/SUCC/blob/7d4d9e4143469e3ef26cefecb8fe4c312ba0f4da/research/2026-12-11/principia_diffusionis/THEOREMS.md) asks how much of a selected chronology admits a prescribed rotation. We use its matching test on actual record marks rather than arbitrary inverse edges. [#884 OM-S1–2](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/SELECTED_ORBIT.md) reads an integer's future from its low binary digits. Here the ternary coordinate constrains the past. Use the literal shortened positive map $T(x)=(3^b x+b)/2$, $b=x\bmod2$, with no pin. No literature priority is claimed.

## HR1. A strict arithmetic filter for a record

Write $w=T^N z$ for a strict record from $z$, meaning $w>T^i z$ for $0\le i<N$. Assume there are at least $m\ge1$ odd inputs. Let $K_1<\cdots<K_m$ be the distances back from date $N$ to the most recent $m$ odd inputs $u_j=T^{N-K_j}z$. Necessarily $K_1=1$. Put $p_j=T(u_j)$, the post-odd peaks. Define
$$
 \begin{aligned}
 \mathcal D_m&=\{1=K_1<\cdots<K_m:\ 2^{K_j-1}<3^{j-1}\ (2\le j\le m)\},\\
 Y_m(K)&=\sum_{j=1}^m 3^{j-1}2^{-K_j}\pmod{3^m},\\
 R_m&=\{Y_m(K):K\in\mathcal D_m\},\qquad
 \mathcal R=\{y\in\mathbb Z_3:y\bmod3^m\in R_m\ \forall m\ge1\}.
 \end{aligned}
$$
Here $K_j$ are integers and all divisions by 2 in $Y_m$ use the ternary unit. Removing the oldest odd reduces $Y_m$ compatibly. Conversely adding one earlier gap of length one preserves the strict inequalities. Each mark extends to every larger depth.

**Necessity at a specified height.** The exact affine convolution gives $w\equiv Y_m(K)\pmod{3^m}$. Moreover
$$
 \boxed{(w+1)(2/3)^m\ \ge\ 2400(2m)^{14}
       \quad\Longrightarrow\quad K\in\mathcal D_m.} \tag{HR1}
$$
To see this, put $V=(w+1)(2/3)^m$. Since an odd step multiplies the label plus one by $3/2$ and an even step decreases it, $u_i+1\ge(w+1)(2/3)^i\ge V$. For $V\ge2$, $u_i\ge(w+1)(2/3)^i/2$. Hence, for $j\ge2$, with $l=K_j-1$ and $t=j-1$,
$$
 0<\ln(w/p_j)= t\ln3-l\ln2
    +\sum_{i<j}\ln(1+1/(3u_i)),\qquad
 \sum_{i<j}\ln(1+1/(3u_i))<2/V.
$$
The last bound is a geometric sum. The first inequality gives $l<2m$ under (HR1). By [CY-1, Rhin in Lagarias's explicit form](CYCLES.md),
$|t\ln3-l\ln2|\ge(\ln3)/(1200 l^{13.3})>2/V$.
Only the positive sign works. The comparison is with $p_j$, not merely $u_j$. For fixed $m$ the same eventual result follows without Rhin by taking the minimum nonzero log difference over $1\le l\le2m$ and $1\le t<m$.

**Sufficiency with a chosen start.** Conversely prescribe a word starting at its oldest odd input, with the $m$ odd positions exactly at distances $K_j$ from its end. Every positive realization of that word with $K\in\mathcal D_m$ ends at a strict record from its start. Indeed the slope from each $p_j$, $j\ge2$, to $w$ exceeds one and the offsets are positive. Every odd input is below its own peak and subsequent halving runs decrease. Necessity for a record with a longer prehistory does not imply that the word alone controls what happened before it began.

## HR2. Same sharp support in every component

For a weak component $\mathcal C$ consider all pairs $(z,w)$ of starting labels and records in that component. Take the diagonal embedding of the **terminal label** $w$ into the two completions. Then
$$
 \boxed{\operatorname{Cluster}_{w/z\to\infty,\ z\in\mathcal C}
    (w,w)=\mathbb Z_2\times\mathcal R.} \tag{HR2}
$$
For the upper inclusion the number of odd inputs tends to infinity since $w+1\le(3/2)^{\#\mathrm{odd}}(z+1)$. Apply HR1 for each fixed depth. Conversely prescribe any terminal ternary mark in $R_m$, a terminal binary residue modulo $2^r$, and a required real gain $G$. Choose a witnessing word as above. Prepend sufficiently many odd inputs, i.e. earlier gaps of length one, so that its total slope exceeds $G$. The extended word still forces a record and its last $m$ odd inputs retain the given mark. Append the length-$r$ parity word associated to the binary residue by the parity bijection. [Y1](FIBRES.md) realizes that combined word inside the chosen component. Taking successively finer marks and larger gains proves the reverse inclusion.

For fixed marks and gain, [Y2](FIBRES.md) even supplies $\gg_{\mathcal C,m,r,G} X^{5/6}$ distinct such records below $X$ for large $X$. Indeed take the source cutoff $2^{-L}X$, with $L$ the fixed length through the peak, since $T^L z\le2^L z$. The map to the peak is injective on that word. The exponent uses I2's finite certificate. Neither the set identity nor the dimension calculation uses that certificate.

## HR3. The cost of all compatible chronologies

Put $\theta=\log_2 3$, $h=H_2(1/\theta)$ and $E=\theta h$ in bits. Use $|3|_3=1/3$. Then
$$
 |R_m|\ll 3^{hm}m^{-3/2},\qquad
 \boxed{\dim_{\rm H}\mathcal R=\dim_{\rm box}\mathcal R=h,\qquad
        \mathcal H^h(\mathcal R)=0.} \tag{HR3}
$$
Indeed the $m-1$ positive gaps after the first forced digit belong precisely to the language $D_{m-1}(0)$ of [SV-1](SURVIVORS.md), read in backward order. Its cardinality is $O(2^{E(m-1)}m^{-3/2})$ by SV-1 (2) at $t=0$. Cover by the corresponding $3^{-m}$ balls. This gives the upper bounds and zero critical measure. Counting words alone cannot give the lower bound because the ternary projection has collisions.

For the lower bound fix a block size $k$. Take the **forward** accelerated gap words $a_1,\ldots,a_k$ in $D_k(0)$, with partial sums $S_i$, $S_0=0$, and $S=S_k$. Reverse each to form a candidate block of backward gaps $g_1,\ldots,g_k$, with partial sums $G_j$. The residue emitted by this block in isolation is
$$
 Y(g)=\sum_{j=1}^k3^{j-1}2^{-G_j}
  =2^{-S}C,\qquad C=\sum_{i=0}^{k-1}3^{k-1-i}2^{S_i}.
$$
Here $0<C\le k3^{k-1}$ by forward deficiency. For given $Y(g)\bmod3^k$ and $S$, there are at most $1+k/3$ possible integers $C$. Each recovers the word by successively reading the smallest binary valuation and subtracting that term, since the exponents increase strictly and the remaining coefficients are odd. As $S\le\theta k$, there are at most $O(k^2)$ words per mark. By the matching lower count in SV-1, we can select $N_k\gg 2^{Ek}k^{-7/2}$ blocks with distinct residues.

Reversing the words may destroy their prefix inequalities. To fix this, start the backward code with $K_1=1$ and then $b$ unit gaps where $b(\theta-1)>\theta k$. This single buffer absorbs the worst within-block loss since every selected block has $G_j\le S\le\theta k$ and ends with a positive slack $\theta k-S$. Arbitrary infinite concatenations of the selected blocks now stay inside $\mathcal R$. A block acts on its remaining tail $v$ by
$Y(g)+3^k2^{-S}v$, a similarity of ratio $3^{-k}$ with images in disjoint residue classes. After the fixed buffer, assigning equal weights to all choices gives mass $N_k^{-j}$ per $j$-block cylinder. Every ball at an intermediate depth meets at most one containing cylinder at the last completed depth. Thus the ball mass is bounded by a constant depending on $k,b$ times radius to the power $\log_3 N_k/k$. Summing over covers gives the same lower bound on Hausdorff dimension. Let $k\to\infty$. The equal weights here construct a measure on a set for the covering proof. They do not describe the trajectory of any integer.

This distinguishes the support of possible records from the support of arbitrary labels in [Y1–3](FIBRES.md). It also prevents replacing a weighted orbit estimate by a smaller exponential count of these ternary marks alone.

## HR4. Rotate the observed marks, with both marginals retained

Let $\mu$ be *any* probability law of selected record marks at ternary aperture $q=3^m$. It may come from sampling dates of one trajectory. For each shift $c\in\mathbb Z/q$ let $A_c$ be the largest mass transportable between two copies of the sample requiring output label $y+c$ for each input label $y$. With equal clock weights this is a partial permutation. With general weights allow fractional transport. If $\eta=\mu(R_m^c)$, the complement mass, then
$$
 \begin{aligned}
 A_c&=\sum_{y\bmod q}\min(\mu(y),\mu(y+c)),\\
 \frac1q\sum_c A_c&\le |R_m|/q+2\eta,\\
 \sum_{j=0}^{q-1}|\widehat\mu(j)|^2
  &\ge q(1-\eta)^2/|R_m|,\qquad
 \widehat\mu(j)=\sum_y\mu(y)e^{2\pi i jy/q}.
 \end{aligned} \tag{HR4}
$$
Indeed the matched amount is exact cell by cell as in DFU-03. Counting only pairs with both endpoints in $R_m$, every source has at most $|R_m|$ possible shifts. The two discarded marginals cost at most $2\eta$. The Fourier bound follows by orthogonality and Cauchy–Schwarz on $R_m$. At $\eta=0$ both inequalities are sharp. Use one constructed occurrence per mark from HR2 with the same required gain and binary suffix. This is a deliberately chosen finite family in one component. A single orbit need not attain these bounds.

A fixed nonzero ternary translation also has a nonvanishing obstruction. Take $s=v_3(c)$ and choose $l>s$ so large that $|R_l|<3^{l-s}$. At depth $m\ge l$ write $P=3^{l-s}$. Then
$$
 1-A_c\ \ge\
 \frac{1-\eta-|R_l|/P}{\lfloor P/2\rfloor}.
$$
Indeed reduce modulo $3^l$, where the shift has order $P$. The total variation from its one-step translate is at most $1-A_c$ by projection. The distance to its cyclic average is at most $\lfloor P/2\rfloor(1-A_c)$ by the triangle inequality in either direction. That average is uniform on each coset conditionally, assigning at most $|R_l|/P$ to $R_l$. The starting law gives $R_l$ mass at least $1-\eta$. This is a Hall deficiency forced by the *actual aperture*, even when the ambient component realizes every possible congruence class without the record restriction.

## HR5. Retain the entire escape operator after projection

Use $C_R,K_R$ of [X1–3](EXIT.md) at $a>1$. Fix $D>14$, and for large real $x$ set
$$
 m(x)=\left\lfloor\log_{3/2}\frac{x}{(\ln x)^D}\right\rfloor .
$$
Use $m=1$ at small $x$ if needed. On the column space let $P_R$ keep only labels $w>R$ whose residue modulo $3^{m(R)}$ belongs to $R_{m(R)}$. Then
$$
 \boxed{\|K_R-C_RP_RC_R^*\|_1
      \ll_{a,D}(\ln R)^{-D(a-1)}.} \tag{HR5}
$$
For large $R$, every $w>R$ satisfies (HR1)'s height threshold at depth $m(R)$ since $(w+1)(2/3)^{m(R)}\ge(\ln R)^D$. A first exterior hit from a source $z\le R$ is a strict record. If it fails the mark test, fewer than $m(R)$ odd inputs preceded it, so $z+1\ge(w+1)(2/3)^{m(R)}$. Sources initially outside already exceed $R$. Every discarded row contribution to the trace is at most $z^{-a}$ by X1, and the discarded operator is positive. The tail sum proves (HR5).

By X3 the projected matrices converge in trace norm to precisely the same operator on the escaping components. If its trace is positive, normalizing the squared column norms of $C_R$ gives a selected probability with $\eta\to0$ in HR4. In particular every weak limit on $\mathbb Z_3$ is supported on $\mathcal R$, including for a mixture of escaping components. A finite nonzero trace at one cutoff cannot establish the premise.

**Summable loss for the record-pair target.** Write $M_w(p)$ for the record mass in X2 with exponent $p>1$. Use depth $m(w)$ at the individual record. For $D>\max(14,1/(p-1))$,
$$
 \sum_{\substack{w\ge X\\ w\bmod 3^{m(w)}\notin R_{m(w)}}}M_w(p)
 \ll_{p,D} (\ln X)^{1-D(p-1)}.
$$
Indeed a contributing $z$ must have $z+1\ge(\ln w)^D$, as before. It can contribute only to its initial record or records among its first $O_D((z+1)^{1/D})$ odd steps, since there were fewer than $m(w)\ll\ln w$ such steps. Each contribution is at most $z^{-p}$. Sum for $z+1\ge(\ln X)^D$. By X5, $2B_{w,d}\le M_w(2a)$, so for **every** fixed $a>1$ and $d\ge0$ this filter loses only a summable amount of the desired pair sum for any $D>14$.

On $[X,2X)$ the projection of the retained marks to $l=\lfloor\log_3 X\rfloor$ is contained in $R_l$ for large $X$. There are at most $O(X^h/(\ln X)^{3/2})$ possible retained labels in that shell by HR3, since each class occurs at most four times. The deep projection imposes many further conditions above that depth. No upper bound of order $o(\log X)$ for the retained weighted sum follows here.

## Crucible and remaining test

* **REFUTED.** Component density alone allows arbitrary terminal rotations of old records. Already $R_2=\{8\bmod9\}$ since the only legal second distance is 2. On a fresh one-step exit $3\to5$ the two-input hypothesis fails. At depth three the distances $(1,2,4)$ are allowed, while $(1,3,4)$ would pass the weaker test $2^{K_j}<3^j$ at every cut. The literal path $11,17,26,13,20$ witnesses why the earlier peak matters.
* **REFUTED.** The record set depends only on invertibility of the branch maps. With the odd law $(5x+1)/2$ the distances $(1,3)$ now give positive peak growth $5/4$ and are realized by the strict record $7,18,9,23$. See the exact changed-law example in the probe. Every strict peak test uses the actual multiplier and the sign of the offset.
* **UNVERIFIED.** The common closed support might still permit every escaping path needed by X3. The next probe is a simultaneous *integer-size* bound for the further $m(w)-\lfloor\log_3 w\rfloor$ constraints, when the low ternary mark already fixes the candidate inside a short real interval. HR2 permits arbitrarily large gain at any **fixed** precision by moving the start, so a fixed-depth support argument cannot suffice.

[Probe](horizon.py) and [raw output](horizon.json) are finite checks of these interfaces. They use actual iterates, a reverse congruence implementation, a second finite matching calculation and mutations. For $w=3^k-1$ at $k\ge2$, an attempted negative control starting at $2w+1$ actually passes the depth-two mark test as $3w+2\equiv8\bmod9$. Starting at $2w+3$ gives $3w+5\equiv2\bmod9$, a genuine short exit outside that mark. Both are retained. The asymptotic conclusions rest on the proofs.


## HR6. What future matching can see at ordinary dates

This last result uses the time selection of DFU-01 on **all** dates rather than conditioning on records. Work with any stationary two-sided process of marks
$$
 B_i\in\{0,1\},\qquad Y_i\in\mathbb Z_3,\qquad
 2Y_{i+1}=3^{B_i}Y_i+B_i.
$$
For instance one may take a subsequential limit of time averages of shifted journals and ternary labels from one positive trajectory. Here stationarity follows by shifting a bounded test by one date, losing only two endpoints. Extend the past arbitrarily before the original start since any fixed negative dates then affect a vanishing fraction. The affine law passes to the limit by continuity. Write $Y_i^{[k]}$ for reduction modulo $3^k$. All entropies below are in bits.

The available predecessor matching uses the opposite bit, preserving both the next $m$ parity bits and the current $m$ ternary digits. Its exact capacity is the cell average of $2\min(q,1-q)$ for the conditional probability $q$ of predecessor bit one. This is at most
$c_m=H(B_{-1}\mid Y_0^{[m]}, B_0,\ldots,B_{m-1})$ by binary entropy concavity. The quantities $c_m$ decrease to a limit $c$. Put $W=(B_{-m},\ldots,B_{-1})$, with $s_t$ ones in its first $t$ places, $s=s_m$, and $D_m=\max_{0\le t\le m}(t-\theta s_t)$. Then
$$
 \boxed{m c_m\le H(W\mid Y_0^{[m]})\le
              3\log_2(m+1)+1+\mathbb E D_m.} \tag{HR6}
$$
In the chain rule reading $W$ from the most recent end, the term for $B_{-i-1}$ conditions on $Y_0^{[m]}$ and the $i$ subsequent past bits. These are determined by $Y_{-i}^{[m]}$ and its next $m$ bits. Conditioning on the latter information costs at most the original entropy and gives $c_m$ by stationarity. This proves the lower bound.

For the upper bound let $t_j$ be the zero-based position of the $j$th one in $W$ and $C=\sum_{j=1}^s2^{t_j}3^{s-j}$. Given $s$, the relation $C\equiv2^mY_0\bmod3^s$ specifies the residue. The quotient satisfies
$$
 C/3^s=\sum_{j=1}^s2^{t_j}/3^j\le m2^{D_m}.
$$
Hence specifying $s,\lceil D_m\rceil$ and the integer part of the quotient suffices to decode $C$, then every position $t_j$ by successive binary valuations. The first two choices cost at most $2\log_2(m+1)$ bits together, the last at most $\log_2(m+1)+\mathbb E\lceil D_m\rceil$ conditionally. This proof uses the actual ternary recursion.

**Stationary laws with a frequency.** Suppose $s_m/m\to p>0$ in probability for a constant $p$ (in particular for an ergodic law by [the pointwise ergodic theorem](https://tamuz.caltech.edu/teaching/ma144a/lectures.pdf#page=71)). Let $h_B=\lim H(W)/m$, which exists by subadditivity. Then
$$
 \max(0,h_B-\theta p)\le c\le (1-\theta p)_+,\qquad
 \lim_{k\to\infty}\frac{H(Y_0^{[k]})}{k\theta}
   =\frac{h_B-c}{\theta p}. \tag{HR7}
$$

Indeed $D_m/m\to(1-\theta p)_+$ in mean. To see this first use stationarity and the assumed convergence at every point of a fixed finite grid of fractions of $m$, then bound the error between grid points by bounded steps and let the mesh shrink. Boundedness gives the mean assertion. This proves the upper bound on $c$.

Take $k=\lceil pm\rceil$. The affine formula gives
$H(Y_0^{[k]}\mid W)\le\theta\mathbb E(k-s)_+=o(m)$.
We show $H(W\mid Y_0^{[k]})=mc+o(m)$. The lower bound follows from (HR6) since $k\le m$. For an upper bound first give the decoder $k'=\lceil(p+\epsilon)m\rceil$ digits at a cost of at most $(k'-k)\theta$ bits. Fix $\ell$ and use the same reverse chain rule. In the term for $B_{-i-1}$ with $i\ge\ell$, invert the known subsequent $i$ bits from $Y_0^{[k']}$ to recover $Y_{-i}^{[\ell]}$. Each odd step consumes one ternary digit and each even step costs none. Failure is detectable from these bits and has probability at most $\Pr(s>k'-\ell)=o(1)$. On success the conditioning determines the $\ell$-digit mark and next $\ell$ bits, with the success-weighted conditional entropy at most $c_\ell$ by conditioning on the success flag. Failure costs at most one bit. The first $\ell$ terms cost at most $\ell$. Divide by $m$, then send $m\to\infty$, $\epsilon\downarrow0$ and $\ell\to\infty$ in that order. This proves the claimed asymptotic. Subtract the two conditional entropies in the joint entropy identity. The sequence $\lceil pm\rceil$ visits every positive integer, proving the dimension formula. Since the left side is at most one, the lower bound on $c$ follows.

For any such limit of **prefix** averages along an escaping positive trajectory, the exact log product and D4 imply $p\ge1/\theta$. Indeed the average log correction tends to zero and $\ln(T^N z/z)/N$ has nonnegative lower limit. Thus $c=0$, the predecessor matching at growing joint apertures vanishes in this stationary law, and its ternary entropy dimension is $h_B/(\theta p)\le H_2(1/\theta)=h$. This assertion concerns the limit law with the specified frequency assumption, not a uniform estimate on every growing empirical aperture. HR1–5 require no stationarity or frequency assumption.

**Hostile control.** The iid fair bit process with the ternary coordinate built by summing the past affine offsets is stationary. The series converges in $\mathbb Z_3$ because almost surely the past contains infinitely many ones. Now $p=1/2$, $h_B=1$ and (HR7) forces $c=1-\theta/2>0$. Mixing this process with the all-one process at the ternary fixed point $-1$ can bring the mean frequency above $1/\theta$ while retaining positive conditional entropy by concavity. Mean bias alone does not imply the constant-frequency premise. The next test is a deterministic bound on the empirical drawdowns $D_m$ in (HR6) that survives changes of time scale on a single positive orbit.


The probe also takes all nonzero binary tapes of periods one through six, with uniform phase. It solves the cyclic affine fixed point modulo $3^m$ for $1\le m\le5$, checks the step law and decoder, and tests the lower inequality of (HR6) with exact rational values of $2^{nH(\cdot\mid\cdot)}$ for period $n$. These cyclic controls lie in the stationary model. No positive integer cycle is inferred.

## HR7. Unconditional matching on one escaping trajectory

We can remove the stationary frequency premise by selecting intervals *inside the same trajectory*. There is also a bound on all prefixes. For a literal orbit put
$$
 a_r=\max_{i\ge1}\sum_{j=0}^{r-1}B_{i+j},\qquad
 p_*=\lim_{r\to\infty}a_r/r,\qquad
 M_m=\max_{0\le r\le m}(a_r-rp_*).
$$
Take $a_0=0$. The limit exists and equals the infimum by subadditivity (divide into equal blocks and a remainder). Thus $M_m=o(m)$. On an escaping trajectory $p_*\ge1/\theta$ by the prefix log product above. For an interval $I=[L,L+n)$ of integer clocks, $L\ge1$, let $p_I$ be its fraction of ones and $A_m(I)$ the largest fraction admitting opposite-predecessor matching while preserving the current $m$ ternary digits and next $m$ bits. Include the bit at the current clock as the first of those next bits. Both copies of the matching are on $I$. For $1\le m\le n$,
$$
 \boxed{
 A_m(I)\le
 \frac{3\log_2(m+1)+1+\theta M_m}{m}
 +\theta(p_*-p_I)+
 \frac{m+1}{n}+\frac{\theta(m-1)}{2n}.
 } \tag{HR8}
$$
This assumes only $p_*\ge1/\theta$, with no stationarity, and takes no ensemble for the integer labels.

**Proof.** Select $i$ uniformly in $I$ and apply the upper decoder bound of (HR6) to the length-$m$ word from $i$ through $i+m-1$, with terminal mark $Y_{i+m}^{[m]}$. That bound used no stationarity. The reverse chain rule in its lower bound now gives at least $\sum_{j=1}^m A_m(I+j)$. Indeed the term for $B_{i+j-1}$ can be further conditioned on the mark and next $m$ bits at $i+j$. These determine the terminal mark and the remaining bits of the word, and the resulting entropy dominates the indicated matching capacity. A matching on $I$ loses at most $2j$ clocks when restricted on both sides to $I\cap(I+j)$. Thus the lower bound is at least $mA_m(I)-m(m+1)/n$.

For the upper bound, the suffix after $t$ bits contains at most $a_{m-t}$ ones. Hence
$$
 D_m\le m-\theta s_m+\max_{0\le r\le m}(\theta a_r-r)
      \le \theta(mp_*-s_m+M_m).
$$
The mean count $\mathbb E s_m$ is at least $mp_I-m(m-1)/(2n)$ by shifting the interval one clock at a time. Combining the bounds proves (HR8).

**Consequences.** At *any* joint aperture $m_n\to\infty$ and for intervals of length $n\to\infty$,
$$
 \limsup_{n\to\infty}A_{m_n}(I_n)
 \le\theta(p_*-\liminf_{n\to\infty}p_{I_n}).
$$
Indeed apply (HR8) with $\min(m_n,\lfloor\sqrt n\rfloor)$ since enlarging the aperture can only delete edges. Every escaping positive trajectory therefore has actual intervals of each increasing length with vanishing opposite-predecessor matching, by choosing intervals attaining $a_n$. On the original prefixes starting at clock 1 the upper limit is at most $\theta p_*-1\le\theta-1$. If $p_*=1/\theta$ even these prefix capacities vanish. The supremum $a_n$ ranges over the entire infinite path. Its attainment uses discreteness and supplies no effective search cutoff.

Finally every subsequential stationary law of the maximizing intervals has constant limiting frequency in probability. The expected length-$r$ fraction is $p_*$ by stationarity and its value is at most $a_r/r$ almost surely. Its mean absolute deviation from $p_*$ is at most $2(a_r/r-p_*)\to0$. Therefore the zero conditional entropy and ternary dimension conclusions of (HR7) hold on **every such limit**. This selects a family of windows in any putative escape. It leaves open a uniform obstruction to escape on the remaining windows.


The interval probe checks all four finite inequalities (matching loss, lower chain estimate, upper decoder and drawdown sum) on eight positive trajectories at apertures 1–8. For the drawdown inequality alone it uses the valid finite substitute $p=2/3$ and the maximum excess over observed word suffixes relative to this reference. The proof of that inequality works for any $p\ge1/\theta$ bounding suffix counts by $pr+M_m$. No value of the infinite-orbit $p_*$ is estimated by this test.
