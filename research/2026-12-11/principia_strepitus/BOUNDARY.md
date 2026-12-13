# ST11–ST14 · The real BBP lottery has extensive unresolved variance

**Problem.** [#893 SORTITIONIS V-01–03](https://github.com/femboy2112/SUCC/blob/f6cc4a2ed7eede857131338a15d3e6c5e1655678/research/2026-12-11/principia_sortitionis/README.md) upper-bounds the quadratic residual on the actual unresolved frontier. Is the linear factor in that bound an artifact of counting cells? Can the *unsplit* four-pole phases align over a short chronological window? We prove a matching order for the first and a uniform gap from perfect alignment for the second. The proofs use the literal denominators. No average over replacement seeds, random residues, or full periods enters either estimate.

## The two circuits

Use $b=16$, $s_k=8k+1$, and

$$
 t_k=4/s_k-2/(s_k+3)-1/(s_k+4)-1/(s_k+5),\qquad
 q_{k,j}=1/[(s_k+j)(s_k+j+1)] .
$$

Telescoping gives $t_k=\sum_{j=0}^4 c_j q_{k,j}$ with $c=(4,4,4,2,1)$. In V-01 a fair hex tape chooses clock $k$ by $k$ zeros, label by the first nonzero symbol in groups of sizes $c_j$, then accepts if the remaining uniform fraction is below $q_{k,j}$. One may also use the 15 slots in [VC1](VACUUM.md) and their reciprocal gaps instead. Both have acceptance probability $\alpha=\pi/16$ and the same accepted mass $b^{-k-1}t_k$ per clock.

Let $P$ be the acceptance bit, $\mathcal F_n$ the first $n$ hex symbols, $v(x)=x(1-x)$, and define

$$
 W_n=b^n\,{\bf E}\operatorname{Var}(P\mid\mathcal F_n)
 =v(T_n)+\sum_{k<n}\sum_j c_j\,v(\{b^{n-k-1}q_{k,j}\}).
$$

Indeed after selecting a slot exactly one suffix cylinder can have a fractional conditional probability, equal to the fractional part shown. The all-zero prefix has probability of acceptance $T_n$ conditional on that prefix. This recovers V-02. Use slot weights and reciprocals in the second version.

**ST11 · Proved.** Fix $0<\delta\le1$. Uniformly on all integer windows $n=B,\ldots,B+H-1$ with $B^\delta\le H\le B$ as $B\to\infty$, in **both** versions

$$
                \frac1H\sum_n W_n\asymp_\delta B .
$$

Consequently a positive fraction (depending only on $\delta$) of dates in every such window have $W_n\gg_\delta B$. This is an average of the **rescaled** costs. The unscaled costs are exponentially small.

**ST12 · Proved.** Let $e(x)=\exp(2\pi i x)$. With the same quantifiers, for every fixed $0<\epsilon<1$, uniformly for $1\le |h|\le \exp(B^{1-\epsilon})$, $h$ integral,

$$
 \frac1H\sum_n
 \left|\frac1n\sum_{k<n} e(h b^{n-k-1}t_k)\right|^2
 \le 1-c_{\delta,\epsilon}
$$

for some $c_{\delta,\epsilon}>0$ and sufficiently large $B$. The frequency can change between windows. It is fixed inside a window. This unweighted sum uses the genuine unsplit signed layer contributions. It is different from $e(hU_n)$, which is the **product** of the same phases.

## Proof · large prime witnesses

Take $\eta=\min(\delta/2,1/8)$, $M=\lfloor B^\eta\rfloor$, $Y=B^{1-\epsilon/2}$ (use $\epsilon=1/2$ for ST11), and $I=[B/4,B/2)\cap\mathbb Z$. At least $(\epsilon/2-o(1))|I|$ of the $s_k$, $k\in I$, have a prime factor greater than $Y$. Here are details to make the prime input explicit. Write $\vartheta(x)=\sum_{p\le x}\log p=O(x)$ by applying $\prod_{m<p\le2m}p\mid\binom{2m}m\le4^m$ on dyadic intervals. Counting multiples in $\lfloor Y\rfloor!$ gives
$\sum_{p\le Y}\log p/p\le\log Y+O(1)$, since rounding down loses at most $\vartheta(Y)$. Replacing $p$ by $p-1$ in the denominator adds only a convergent sum. For odd $p$, divisibility by $p^j$ specifies one class of $k$. The contribution from primes $\le Y$ to $\sum_{k\in I}\log s_k$ is therefore at most

$$
 |I|\sum_{p\le Y}\frac{\log p}{p-1}+O(Y\log(5B))
 \le |I|((1-\epsilon/2)\log B+O(1))+o(B).
$$

The error counts rounding once per prime power up to $5B$. Since $s_k\asymp B$, this proves the assertion.

Discard large primes dividing

$$
              |h|\prod_{j=1}^M (b^j-1).
$$

Their number is $O((B^{1-\epsilon}+M^2)/\log B)$ by taking logarithms. Each affects $O(B/Y)$ indices, so the discarded indices are $o(B)$. For at least $\epsilon|I|/3$ remaining $k$ choose a witness $p_k>Y$. The order of $b$ modulo it exceeds $M$, and it cannot cancel from the denominator of $h t_k$ because the first pole has coefficient four and the other three denominators differ by at most five. It survives in $h q_{k,0}$ and every VC1 slot as well.

For each such $k$, all but $O(B/Y)$ indices $l\in I$ have none of their four denominators divisible by $p_k$. For these pairs the witness also survives in
$h(b^{n-k-1}t_k-b^{n-l-1}t_l)$ for every date of the window. These are directed pairs. Their number is $\gg B^2$.

## Proof · short radix records force interior visits

Consider the fractional parts of any single witnessed slot (take $h=1$) or any witnessed difference from the preceding paragraph, including its frequency. Consecutive values follow $x\mapsto\{bx\}$. They have a common available denominator $D\le (6B)^8$ by multiplying the original denominators, independent of the size of the numerator. On any $M$ consecutive dates all are distinct. Equality at gap $j<M$ would force $p_k\mid b^j-1$ by clearing the reduced denominator at the earlier date.

Let $L=\lceil 9\log_b(6B)\rceil$. The length-$L$ radix words starting on these $M$ dates are all different, since the cell width is smaller than $1/D$. An interior visit means $x\in[1/(2b),1-1/(2b)]$. Between such visits the leading digits are all 0 or all $b-1$ in each run, since a value within $1/(2b)$ of an endpoint maps into the corresponding half of the interval. The number of possible words with at most $\rho L$ visits is bounded by

$$
 2\sum_{j\le\rho L}\binom Lj(2b)^j
 \le 2(L+1)\exp\{L[\mathcal H(\rho)+\rho\log(2b)]\},
$$

where $\mathcal H$ is binary entropy in nats, $0<\rho<1/2$. Choose $\rho=\rho_\delta>0$ so the exponent coefficient is less than $\eta\log b/18$. This is $o(M)$. At least half the words must then contain more than $\rho L$ interior visits. One date is counted at most $L$ times, and at most $L$ dates beyond the block were used. Each block of $M$ dates thus contains at least $\rho M/2-L\ge\rho M/3$ visits. Tiling the window and ignoring its last incomplete block retains at least $\rho H/4$ visits eventually.

On these visits $v$ has a fixed positive minimum. Summing over the witnessed slots and using $W_n\le(15n+1)/4$ proves ST11, including the positive fraction consequence by boundedness. For ST12 use

$$
 1-\left|n^{-1}\sum_{k<n}e(y_k)\right|^2
 = n^{-2}\sum_{k,l<n}(1-\cos(2\pi(y_k-y_l))).
$$

All terms are nonnegative, and on interior visits the corresponding summand is bounded below by $1-\cos(\pi/b)>0$. Retain only the witnessed pairs and use $n\le2B$. This proves the gap.

**Sharp exponent for the allowed log frequency.** Conversely, for any sequence $A=B^{1-o(1)}\le B$, some $1\le h\le\exp(A)$ has the inner modulus tending to one **uniformly** on $B\le n<2B$. Set $L_0=\lfloor cA\rfloor$ for a sufficiently small absolute $c>0$ and take $h=\operatorname{lcm}(1,\ldots,L_0)$. Its log is $\sum_{j\ge1}\vartheta(L_0^{1/j})=O(L_0)$ by the dyadic estimate (only $O(\log L_0)$ nonzero terms). The count of integers up to $17B$ failing to divide $h$ is at most

$$
 17B\sum_{L_0<p^j\le17B}p^{-j}=o(B).
$$

For $j\ge2$ use convergence of the double sum. For $j=1$ dyadic grouping and the same prime bound give $O((1+\log(B/L_0))/\log L_0)=o(1)$. Thus outside $o(B)$ exceptional indices all four denominators divide $h$, so each corresponding phasor is exactly one. This is a worst-frequency statement. The constructed frequencies move with the window.

## ST13 · Same verdict and accepted clock, optimal prefix variance

For **any** event of probability $\alpha$ computed from a fair iid hex tape, the $b^n$ conditional probabilities on its equal cells sum to $b^n\alpha$. Their total $v$ is at least $v(\{b^n\alpha\})$. Moving mass between two fractional entries until one is integral strictly lowers this concave sum. Equality requires at most one fractional cell. The ranked comparator $L<\alpha$ of ST3, with $L$ the **input tape** read in order, attains equality at every depth. Its bit can be decided after $n$ symbols whenever the prefix cell excludes the cut, by refining the rational bounds of ST2 without consuming input. Irrationality ensures that endpoint equality cannot stall the arithmetic. If the cut is inside, certify that by the same bounds, read the next symbol and repeat. The expected input is exactly $16/15$ symbols. For the fixed V-01 or VC1 interpretation of the tape, decide at the first prefix with conditional probability zero or one. Any almost surely correct reader needs at least that many symbols, off null exceptions. At $n=0$ one cell survives. At $n\ge1$ the exact number is $1+15n-d\,1_{n\ge2}$, with $d=4$ for V-01 and $d=6$ for VC1. Only $k=0$ slots with thresholds $1/2$ or $1/4$ have pure power-of-two denominators, respectively. They resolve after one suffix symbol. All other denominators have an odd factor greater than one, and the zero prefix remains fractional. Summing survival probabilities gives $32/15-d/240$, respectively $127/60$ and $253/120$ symbols. Irrationality forces at least one fractional cell at every depth for every implementation, so the rank schedule is stochastically optimal. This counts neither arithmetic work nor reading marks after the verdict.

The comparison can be made pathwise. Under either lottery, rank the accepted pieces by increasing clock, then slot, and use the conditional uniform coordinate inside each piece. Put rejected pieces in the same order from the top. Explicitly, the source piece $(k,a)$ has input length $b^{-k-1}$, split at its acceptance fraction $g_{k,a}$. Translate each accepted interval onto the next available bottom interval of the same length and each rejected one onto the next top interval. This is a measure-preserving bijection off endpoints. Each layer of hits occupies exactly the ST4 interval $[b^{-k}U_k,b^{-k-1}U_{k+1})$. Consequently the **same rank** can be inverted into the gated quarter disk (with independent $W,\sigma$ for the full sample), the V-01 tape, and the VC1 lottery, preserving acceptance and all accepted layer labels $k$. The two lotteries also agree on rejected layers because their rejected masses match at every clock. Their slots can differ, and the disk's rejected layer need not agree. Matching labels across implementations is additional data.

The ranking changes the filtration. The fraction of disagreeing outcomes under the coupling is zero, yet the rank residual is at most $1/4$ in rescaled units and the chronological residual has linear short-window average. Even if the ranked bit is generated first, the conditional mark can still require more input. This is an explicit distinction between energy attributable to the observation schedule and invariant arithmetic information.

## ST14 · A hostile phase alignment

For the original lottery, replace each threshold $q$ by $1-q$ in a **second** copy of its slot and retain both contributions in a synthetic sum. Every $v(\{b^j q\})$ is duplicated. Every paired phase product equals one for integral frequencies. Equivalently double the label space by an auxiliary fair bit, choose the original/complementary comparator, and obtain a rational total probability $1/2$ with the same per-slot variance at fixed clock and label depth. Thus a large unresolved variance by itself cannot prove cancellation of products. This mutation does change the source. ST12 tests a different possible shortcut, persistent alignment of the unsplit phasors. The next missing estimate concerns the product across **all** layers at the selected date.

[boundary.py](boundary.py) checks exact split, unsplit, witness, ranking and complement identities on finite windows. Its rational lower bounds use only the distances of the arguments from the integers. The asymptotic statements above use the proofs, independently of the finite observations.

## Update from VG-09 · Changing the observer's clock

The [later #894 VG-09](https://github.com/femboy2112/SUCC/blob/33a2c9f905919a1748bcc2bd245e52b8656ff821/research/2026-12-11/principia_vacui_generationis/CONCURRENT.md) requires preservation of **the first-nonzero-digit shells as input cells**, a stronger constraint than matching marked accepted masses by a change of variables. This changes the optimum. At depth $n$ inside each early shell $k<n$ the conditional cell probabilities must sum to $b^{n-k-1}t_k$. Apply the ST13 concavity argument separately on each such shell. Only one fractional cell per shell is necessary by packing its accepted mass from one end. This gives the unsplit minimum $V_n$ of [ST15](RESONANCE.md), including $v(T_n)$ on the all-zero prefix. Consequently our linear short-window lower bound propagates to **every** measurable layout keeping those shell masses. For layouts with very many partial cells there is no matching linear upper bound claimed. If the 15 slot masses are preserved separately in each row, the same reasoning inside slots gives the split minimum $W_n$. Thus the all-depth lower bound and independent-continuation local Gaussian theorem extend to every such slot-preserving layout, including noncomputable ones as a statement about measures. The rank change in ST13 physically relocates the input cells and escapes these constraints.
