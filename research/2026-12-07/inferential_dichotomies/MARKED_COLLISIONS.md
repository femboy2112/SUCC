# A two-time test for real digit normality using a single marker

Fix radix $b=16$ and the marker digit $a=4$. Write $U_n$ for the original zero-seeded four-lane radix-16 BBP state. Its completed real phase is $x_n=\{16^{n-1}\pi\}$, with $x_n=\{U_n+T_n\}$ and $0<T_n<1/[15(n+1)^2]$ for $n\ge1$. The radix expansion beginning at $x_n$ is the actual digit stream from position $n$. Use one start per integer $n$; a pair of starts is sampled uniformly with replacement. [Original source and tail, RS-01](../../2026-11-06/adelic_return_bridge/THEOREMS.md)

## MC-01. A necessary and sufficient pair of selected-path estimates

For $N$ starts write $f_N(w)$ for the fraction whose digits begin with the finite word $w$. For $L\ge2$ set
$$
 h_{N,L}=\sum_{w=aua,\,|w|=L} f_N(w)^2,\qquad
 H_L=\limsup_{N\to\infty}h_{N,L}.
$$
This is the probability that two actual clocks produce equal length-$L$ words that both begin and end in 4. The two sampling indices are independent. The source and digit streams at them are fixed. For the original BBP path, base-16 normality of $\pi$ is equivalent to the conjunction
$$
 \liminf_{N\to\infty} f_N(4)\ge1/16,\qquad
 \limsup_{L\to\infty} L^{-1}\log(16^L H_L)\le0. \tag{1}
$$
Use $\log 0=-\infty$. No rare word needs a separate asymptotic count in (1). The length limit follows the time limit. For the uniform digit law $H_L=16^{-L-2}$. Both asymptotic estimates on the selected BBP path are open. All results below are paper proofs with finite checks for the stated arithmetic observer.

**What the second estimate alone identifies.** Every subsequential empirical distribution of the one-sided digit stream then has the form
$$
 \mu=c\lambda+(1-c)\nu,\qquad 0\le c\le1,
$$
where $\lambda$ is uniform independent hexadecimal digits and $\nu$ is shift-invariant and supported on streams containing no marker. For $c=1$ the unused $\nu$ is immaterial. In particular $\mu([4])=c/16$. The first inequality forces $c=1$ for every such distribution. Conversely any such mixture has marked masses $c16^{-L}$ and collision energy $c^2 16^{-L-2}$. Thus the invisible alternatives are specified exactly. Positive marker density below $1/16$ leaves room for genuine mixtures. Taking the process supported on all 4s instead meets the marker inequality while violating the energy estimate exponentially. These are controls for the observation criterion with changed endpoints.

**Proof.** Compactness gives a subsequential measure on digit sequences from any sequence of time horizons after taking a further subsequence. The shift changes each empirical cylinder count by at most $1/N$, so every limit is invariant. Cylinder probabilities converge along that subsequence. Its marked squared masses at every fixed $L$ are bounded above by $H_L$.

Fix a word $v$ of length $k$ and tolerance $\epsilon>0$. The number of length-$L$ strings whose overlapping frequency of $v$ differs from $16^{-k}$ by more than $\epsilon$ is at most $16^L C e^{-c_0L}$ for constants $c_0>0,C<\infty$ depending only on $v,\epsilon$. Indeed, under independent uniform digits, split the starting positions into the $k$ classes modulo $k$. Occurrences in each class use disjoint digit blocks and are independent Bernoulli trials. An exponential Markov bound for their binomial sum, followed by a union bound over the $k$ classes, proves the claim, with small $L$ absorbed into $C$. By Cauchy–Schwarz the $\mu$-mass of the marked strings among these atypical strings is bounded by
$$
 (16^L C e^{-c_0 L} H_L)^{1/2}\longrightarrow0. \tag{2}
$$

In the ergodic decomposition of $\mu$, let $p(x)$ be the marker frequency of the component through $x$. If a positive set of components with $p>0$ differs from $\lambda$, there is some $v$ and rational $\epsilon>0$ for which the invariant set $E$ of streams on these components exhibiting discrepancy greater than $2\epsilon$ has positive measure. This follows because finite-word probabilities determine the law. The pointwise ergodic theorem says that almost every point of $E$ has atypical length-$L$ prefixes for all sufficiently large $L$. By (2), the mass of paths in $E$ with marker at both endpoints of their prefix therefore tends to zero. But its Cesàro average over $L$ tends to
$$
 \int_E 1_{[a]}(x)p(x)\,d\mu(x)=\int_E p(x)^2\,d\mu(x)>0
$$
by the same ergodic theorem applied to the final marker. This contradiction forces every component with positive marker frequency, up to null sets, to equal $\lambda$. On a component with $p=0$ the union of all nonnegative marker visits has zero measure by invariance. This proves the decomposition and (1). The argument applies to a prescribed stream as well as to random stationary laws.

## MC-02. A finite lower-count alternative

A checkable second route is $\liminf_N f_N(4u4)\ge16^{-|u|-2}$ for all words $u$, including the empty word. These inequalities alone imply normality. For a word $v$ and integer $r\ge1$, bracket each occurrence of $v$ by the nearest 4 in the preceding $r$ positions and the nearest 4 in the following $r$ positions, if present. These disjoint events have the form $4svt4$, with marker-free words $s,t$ of lengths $0,\ldots,r-1$. For a shift-invariant empirical limit, their probabilities sum to at most $\mu([v])$. The proposed lower bounds sum to
$$
 16^{-|v|}(1-(15/16)^r)^2.
$$
At a finite $N$ the same lower bound from the *observed sum* holds up to an additive $r/N$ in the inequality for $f_N(v)$: restrict each counted bridge to occurrences whose central $v$ begins within the $N$ target starts. The lost central starts lie in the next $r$ positions, and the nearest-marker events are disjoint at each position. Let $r$ grow after the time limit. Lower bounds for all $v$ at any one length must be equalities, since their probabilities sum to one.

Restricting to words $4u4$ with *no* interior 4 would lose the information needed for this proof. For a hostile example generate successive marker-to-marker excursions from a uniform iid digit stream, then emit each excursion twice consecutively. In a return word the leading marker is included and the ending marker begins the next return. Typical iid excursion lists have mean return length 16, and duplication preserves this mean and every single-return frequency by the strong law. All first-return word frequencies remain the uniform ones. Two unequal specified consecutive excursions can occur only across a duplicated-pair boundary, so the word 4414 has limiting frequency $16^{-4}/2$. A stationary version is obtained by sampling the time origin from the length-biased excursion stream. This changed digit process demonstrates exactly what dependence the two-end test retains.

## MC-03. Deterministic error on genuine rational time states

For a fixed interior-marked length-$L$ word $w$ let $I_w=[j/b^L,(j+1)/b^L)$ be its real digit interval. Its boundary grid points lie strictly between 0 and 1 because the leading digit is 4. From the literal rational $U_n$ and the stated tail bound test whether the short positively oriented circle arc
$$
 [U_n,U_n+1/(15(n+1)^2)]\pmod1
$$
is wholly inside $I_w$, misses it, or meets its boundary. The first two outcomes certify membership and nonmembership; the last can be left undecided. One can likewise label each time by its specific marked word or by 'unmarked', leaving uncertainty only at an interior grid point adjacent to a marked bin. An arc crossing the circle seam near zero is unmarked at both ends. These joint labels include every candidate marked span at the named length.

Here is a uniform bound independent of any real normality hypothesis, valid for all tested bins **together**. On a time interval $M\le n\le N$ put $\eta=1/[15(M+1)^2]$. Choose $R\ge L$ such that $(b^R+1)\eta<b^{-L}$. Every undecided time has $x_n$ within circle distance $\eta$ of a nonzero grid point $j/b^L$. For $L\le t\le R$, multiplication by $b^t$ sends that grid point to zero, so $\|x_{n+t}\|\le b^t\eta$. Every nonzero grid point stays at least $b^{-L}$ from zero. Thus no other undecided time can occur at distances $L,\ldots,R$. Selecting the first undecided time and starting another cluster after $R$ proves
$$
 A_{[M,N],L}\le L\left(1+\left\lfloor\frac{N-M}{R+1}\right\rfloor\right).
$$
This holds for any source of phases with this orbit law and tail budget, including one with positive mass at the real seam. On $[1,N]$ take $M=\lceil\sqrt N\rceil$ and $R$ of order $\log_b N-L$. The erased fraction is $O_L(1/\log N)$ at fixed $L$ and still tends to zero whenever $L=o(\log N)$. The digit-4 frequency can be read by the same argument at length 1. If the certified marked counts are $c_w$ and $A$ times remain undecided, the pair probability is bracketed by
$$
 N^{-2}\sum c_w^2\le h_{N,L}\le N^{-2}\left(\sum c_w^2+2 A\max c_w+A^2\right).
$$
For the empty dictionary use a maximum of zero. This pays the one-time errors before comparing pair counts. The bound is sufficient for the *iterated* limit at fixed length. It does not justify dividing a growing-length finite bound by $16^{-L}$ without new estimates.

## MC-04. Two overlapping real views remove the attendance assumption

Use the contiguous gate of digits $G=\{3,4,\ldots,11\}$ and the exact rational shift $s=7/15$. Observe $x_n^{(0)}=x_n$ and $x_n^{(1)}=x_n+s\pmod1$ on the *same clocks*. Both obey the identical radix successor because $16s-s=7$. Their certified finite inputs are $U_n$ and $U_n+s$, with the same positive tail budget. At a fixed $L\ge2$, let $h_{N,L}^{(j,G)}$ sum squared frequencies for length-$L$ words whose initial and final digits belong to $G$ in view $j$. Then the original literal orbit is normal if and only if the following single rate bound holds:
$$
 \limsup_{L\to\infty}\frac1L\log\left[16^L\limsup_{N\to\infty}
  \left(h_{N,L}^{(0,G)}+h_{N,L}^{(1,G)}\right)\right]\le0. \tag{3}
$$
Normality yields $h_{N,L}^{(0,G)}+h_{N,L}^{(1,G)}\to 2|G|^2 16^{-L-2}$ at fixed $L$. For the converse apply (2) with the gate indicator $1_G$ in place of the singleton marker. A joint subsequential limit of the two digit streams projects to shift-invariant laws. In either law every ergodic component visiting its gate with positive probability is uniform by the proof of MC-01. This assertion also holds on almost every joint ergodic component, because a factor of an ergodic measure is ergodic and the projected ergodic decomposition is unique. The represented real numbers in each path of the joint limit differ by $s$ on the circle, since digit evaluation to the circle and rotation are continuous.

The actual open interiors of $[3/16,12/16)$ and its translate by $-7/15$ cover the circle. The intervals have width $9/16>\max(7/15,8/15)$. Thus **every** joint component visits a gate of positive probability. The use of interiors makes the claim valid also at the countable double-expansion endpoints. The corresponding real marginal is Haar. Rotation preserves Haar, so both real marginals on this component are Haar. A Haar circle marginal lifts uniquely to the uniform digit law, because alternate radix expansions project to a Haar-null set. Every joint component has uniform original digit marginal. This proves (3). The sum in (3) adds two within-view pair counts. The translated observations supply coverage; no statistical independence between the two views enters.

A control retains the original gate only and puts all mass at the fixed phase zero. The original gated energy then vanishes at all lengths although the orbit is constant. Under the second view this phase becomes $7/15=0.777\ldots_{16}$ and the hypothesis fails exponentially. In the other direction the phase $8/15=0.888\ldots_{16}$ goes to zero under the translation, so omitting the first view also loses a fixed counterexample. Tests with finite-order sources or rational states still require the actual source's time statistics before being applied to $\pi$. For the two-view criterion (3), the remaining analytic target is the genuine sum of these long-word pair collisions after the time limit.

Finite samples contain diagonal pairs $(n,n)$. An off-diagonal formulation subtracts $N^{-1}\sum_{w}f_N(w)$ in each view and yields the same iterated limits. At large $L$ relative to $N$ diagonal pairs can dominate a finite experiment. The raw receipt retains the ordered-pair convention and certifies each time window against a separately bounded [Machin arctangent calculation](https://www.math.brown.edu/reschwar/M10/machin.pdf).

## MC-05. One late observation limits the entire two-view history to one binary choice

For $N$ start clocks and word length $L$, take $K=N+L-1$. The terminal physical state $U_K$ suffices to enclose the **whole** two-view digit record. The source's exact normalization gives
$$
 16^K\pi\in\left(16 U_K,\;16 U_K+\frac{16}{15(K+1)^2}\right).
$$
Write $y=16^K\pi$. The two integer prefixes whose low $K$ hexadecimal digits determine all the required words are $\lfloor y\rfloor$ and $\lfloor y+16^K(7/15)\rfloor$. Since $16^K=1\bmod15$, their jump sets are $\mathbb Z$ and $\mathbb Z-7/15$. The smallest gap between jumps in their union is $7/15$. The bracket has width at most $4/15$ for every $K\ge1$. It therefore permits at most two simultaneous prefix pairs, obtained just by taking the floors at the two interval endpoints. The use of closed endpoints may retain a harmless extra candidate. If a jump occurs, exactly one of the two prefixes increases by one. This is a single common binary ambiguity for the complete observation, irrespective of $N$.

Adding one to the integer prefix changes a carry digit and replaces the trailing string of Fs by zeroes. Every word wholly past the carry has both endpoints outside $G$ in both strings. Every word wholly before it has its old label. Only the at most $L$ windows containing the carry can change their marked label. If the carry runs past all $K$ fractional digits, both $K$-digit strings are constant extremal strings and every window is unmarked. The identical argument applies to the singleton 4. For $d=\min(L,N)$ at most $2Nd-d^2$ ordered pairs touch the affected starts. The other chart is unchanged. Thus the two candidate values of the combined energy differ by at most $2L/N$; direct counting gives their exact finite interval. Consequently the *measurement* error after scaling by $16^L$ vanishes even for $L\le(1-\epsilon)\log_{16}N$ with fixed $\epsilon>0$. The remaining real collision bound in (3) requires information about how often the source revisits these words. Bounding the cost of observing them supplies no such estimate by itself.

This terminal version uses cutoff $N+L-1$ and permits retrospective reads. MC-03 instead acts sequentially from each individual cutoff. The two protocols use the same original forcing.

[Executable rational certificates and hostile controls](marked_collision_probe.py). All-places successor and winding results give routes to the same $U_n$ through different inputs. The two source estimates in (1) concern real visits at two selected times. The earlier log-sampling and partial-prime laws have different observables. [Decimal return and cutoff work](../../2026-12-06/interferentia_decimal_place/README.md) · [Refined multi-place frontier](../../2026-12-06/interferentia_mantissa_cocycle/FRONTIER.md)

## MC-06. Why the two views use nine digits and a shift of seven fifteenths

Among constant translations on the circle that commute with a **single** radix-16 step, a shift $s$ satisfies $15s=0\bmod1$. Its order $t$ divides 15 and is odd. Let $G$ be any measurable gate. Requiring the same gate in the two views to cover every phase means that for every $x$, at least one of $x,x+s$ lies in $G$. On every $t$-cycle at most $\lfloor t/2\rfloor$ vertices may be outside: two consecutive omitted vertices leave that pair uncovered. Averaging around the cycles against Haar gives
$$
 \lambda(G)\ge \frac{t+1}{2t}\ge\frac8{15}.
$$
This applies also to noncontiguous gates. A gate composed of entire hexadecimal digit intervals therefore needs at least $\lceil16(8/15)\rceil=9$ digits. The gate of MC-04 attains nine, with its open interiors covering the circle. Its two views overlap on exactly $2(9/16)-1=1/8$ of the circle in Haar length. For example both accept $x=1/4$. This is pointwise **coverage with overlap**: only coverage is needed to rule out a component invisible in both views. Declaring the two gate events mutually exclusive would be an incorrect premise. The length $1/8$ is geometric and asserts no visit frequency for the selected π orbit.

For a contiguous arc of width $9/16$ the two cyclic gaps between starts have lengths $s$ and $1-s$. Both must be at most $9/16$. Among $s=k/15$, only $k=7,8$ qualify, and both satisfy the strict inequality. Thus the two possible shifts at the minimal contiguous gate are opposite orientations. An exact half-turn gives $16s=0\bmod1$ while $s=1/2$, so it fails the stipulated single-step commutation test. The lower bound is for this pointwise covering protocol with a common gate in both views. A different protocol can establish adequacy by different evidence. [All finite digit gates checked on the exact boundary grid](marked_holdout.py)

## Larger selected-path measurement

The [extended receipt](marked_holdout_receipt.json) reads through cutoff 65,543 using directed integer rounding on each original BBP tap. Independent binary splitting of the two alternating arctangent series in Machin's identity certifies the identical pair of complete hexadecimal prefixes. Both algorithms use explicit remainder intervals. On the disjoint start windows 1–32,768 and 32,769–65,536, the exact **distinct-time ordered** marked six-digit collision counts summed over the two views are 48 and 50. For length seven they are 2 and 4, and for length eight both are zero. Counts compare two starts within the same view. Each view has $32768^2$ ordered pairs before the diagonal is removed. This records finite sensitivity at each resolution; it leaves the iterated limiting rate in MC-04 open.
