# PRINCIPIA OPERATORIS III — The unit successor and the closed Oily square

A clock tick in SUCC is the edge from $n$ to $n+1$. On the positive Oily source that edge has a complement. Together they generate a square whose two paths agree exactly, and whose infinite forward quadrant has finite ordinary mass starting at **$(1,0)$**. Measuring the genuine angle on this square gives a cumulative dispersion which provably diverges for the original zero seed and converges for a locked seed under precisely the same forcing. Its growth per unit tick is an exact base-16 normality criterion. This is a research child of [Quantum Action of the Oily–Macaroni Seam, #766](https://github.com/femboy2112/SUCC/pull/766).

## Where closure holds

The arithmetic source is the four-lane Bailey–Borwein–Plouffe (BBP) recurrence $U_0=0$, $U_{n+1}=16U_n+r(n+1)$, where $r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$. The timestamp and the current rational value determine the next state. The raw phase is $p_n=U_n\bmod 1$. Its completion is $z_n=16^n\pi/16\bmod 1$ and their circular distance is $O((n+1)^{-2})$. Which square an observer needs depends on what it must recover after the tick. [Source and completion](../interferentia_harmonic_dual_seam/HARMONIC_GREEN.md)

| Carrier and retained information | What closes | Boundary |
|---|---|---|
| Positive Oily source, clock $n$ and difference order $k$ | Multiply by $u=t^8$ in time and by $1-u$ for the positive difference. Either order reaches the same cell. Each parent mass equals the sum of both children. | The fork closes already at the origin. The unweighted sum over its whole future quadrant is finite exactly at real anchors $a>7/8$, $b>-1$. [Proof](PASCAL_SQUARE.md) |
| Completed hexadecimal history, future $x$ and recorded past $y$ | The unit tick carries the leading digit of $x$ into $y$. The whole half-open square $[0,1)^2$ admits both the successor and its inverse. | The initial state has a specified start. An earlier history requires a choice. A finite $L$-digit window advancing by $d$ ticks needs $\min(|d|,L)$ new letters on the full digit carrier. [Proof](HISTORY_SQUARE.md) |
| Oriented path on the nonnegative integers | The sum of all intervening edge values gives a unique additive observation of any jump. A backtrack cancels the same traversed edges. | Looking only at the start of each jump changes the sampled data. Subdivision of the counting unit fixes a rational length, while interpolation of the source requires additional information. [Proof](UNIT_COUNT.md) |

At the Oily origin the boundary column alone diverges. Through a square of side $N$ its mass grows as $\Gamma(1/8)N^{7/8}/28$, slower than the $N$ unit ticks. Advance the time corner once, retaining the same initial BBP preparation. The entire forward mass is then $0.21264653858318864\ldots$, with an exact expression in the [Pascal theorem](PASCAL_SQUARE.md). That first corner has truncation error of order $N^{-1/8}$. At $(2,0)$ the error is asymptotic to $1/(64N)$, and the same angular normality criterion applies. A jump of $d$ unit forks still conserves mass when it transports all the intervening binomial routes. Taking only the two pure-axis routes discards the mixed terms.

## What the primal count detects about π

At depth $N$, independently draw two paths given the same Oily parameter $u$. The time endpoints have binomial$(N,u)$ laws. At the first summable anchor those endpoints address the genuine phases $p_{1+k}$. Let $D_N$ be the mean conditional variance of their Green point amplitude. For a point on the unit circle this amplitude has squared norm $1/6$. Thus $0\le D_N\le1/6$. Define
$$
 G(X)=\sum_{N=1}^X D_N,\qquad X=\sum_{N=1}^X1 .
$$
The numerator measures how much the observed angles spread at those depths. The denominator is the ordinary number of successor edges. No subtraction of infinities or choice of summability method is involved. [Definitions and proof](SELECTED_DIVERGENCE.md)

| Same BBP forcing, different initial values | Cumulative dispersion |
|---|---|
| Raw lock, $U_0=-\pi/16$ | $G(X)$ converges. Its increments satisfy $D_N\sim c_{\rm lock}N^{-9/8}$, $c_{\rm lock}>0$. |
| Any completed starting phase $x=U_0+\pi/16$ | $G(X)$ converges exactly when the completed orbit eventually reaches a fixed point, or equivalently $15x\in\mathbb Z[1/16]$. |
| Periodic completed phase $x=1/17^j$, $j\ge1$ | $G(X)/X\to1/6-199/(1734\cdot17^{2(j-1)})$. These nonnormal controls come arbitrarily close to the target. [Periodic rates](PERIODIC_RATES.md) |
| Actual source, $U_0=0$ | $G(X)\ge c\log X-O(1)$, $c>0$. This is a paper deduction using the published irrationality bound for $\pi$. |
| Sparse altered seed with completed initial angle $\sum_{j\ge0}16^{-3^j}$ | $G(X)=\Theta(\log X)$ and the hexadecimal digit frequencies are nonuniform. |
| Actual source, full target | $\pi$ is hexadecimal normal if and only if $G(X)/X\to1/6$. This limit remains open. |

The proof of the selected lower bound finds an adjacent angular displacement in every sufficiently large multiplicative time interval. Positivity then charges that pair to the conditional variance at each depth. Reaching $1/6$ per unit would require decay of the full residual Green energy. The [local time squares](UNIT_COUNT.md) give another specific target for that estimate. Divide each dyadic shell of $B$ ticks into blocks of length the largest power of two at most $\log_2\log_2 B$. The mean within-block energy tends to zero exactly under normality, even at this slowly growing width. Its terms contain the actual old states $U_n$ at their original clocks.

## What the earlier action scale contributes

For $m$ fixed positive lag labels, the Oily action in the parent paper is $\hbar_{\rm OM}=1/r$, $r=m+2$, in the stated dimensionless normalization. On a dyadic time shell of size $B$, the native phase first resolves at frequency of order $B^r$. Appending a unit difference supplies the next coordinate required to advance the amplified phase. At the scale $B^{r+2}$, phase and first difference close as a torus square conditional on shell position. The signed comparison remains an equivalent normality test throughout every fixed polynomial window above onset. Certain exponentially large frequencies alias the entire shell for every seed. [Phase theorem](POLYNOMIAL_PHASE.md) · [Operatoris III action](../principia_operatoris_iii/RANK_AND_ACTION.md)

Counting **all** frequencies from $K$ to $2K-1$ at $K=B^{r+2}$ instead provides an unconditional uniform reference. Its mean shifted Green energy is $1/(6B)+o(1/B)$ for every fixed input tape. The signed comparison with the old tape retains the latter's full discrepancy, up to the same diagonal term and controlled remainder. This construction specifies a convergent comparison even when the selected old tape has unknown asymptotics. [Two-clock reference](REFERENCE_SQUARE.md)

## Evidence and replay

The displayed infinite statements have paper proofs with the source and observer hypotheses specified in the linked notes. Finite records exercise those definitions, the index conventions and adverse inputs. The quantum known-answer checks on this branch are in the parent, including [finite Weyl uncertainty](../principia_operatoris_iii/WEYL_METROLOGY.md) and [Helstrom discrimination with the native observer](../principia_operatoris_iii/REVIVAL_AND_READOUT.md). The canonical signed-pair estimate for $\pi$ remains open. [Project frontier](../../../docs/PI_NORMALITY_FRONTIER.md)

From this directory, each command prints its stored JSON receipt.

| Replay | Receipt |
|---|---|
| `python history_square_probe.py` | [Digit histories, reference and stride](history_square_receipt.json) |
| `python quadrant_probe.py` | [Certified total and finite cutoffs](quadrant_receipt.json) |
| `python pascal_square.py` | [Native and locked positive observers](pascal_square_receipt.json) |
| `python selected_divergence_probe.py` | [Genuine jumps and variance charges](selected_divergence_receipt.json) |
| `python periodic_rate_probe.py` | [Periodic-rate and digit-block controls](periodic_rate_receipt.json) |
| `python unit_count_probe.py` | [Additive walks and local time squares](unit_count_receipt.json) |
| `python phase_jet_probe.py` | [Native phase closure and aliased controls](phase_jet_receipt.json) |
| `python ref_square_probe.py` | [Two-clock averaged energy](ref_square_receipt.json) |
