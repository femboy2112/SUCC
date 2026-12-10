# Principia Incrementi · One bit, one signed sum and the price of disclosure

**Research draft · 9 December 2026. Base-16 normality of π remains open.** This packet is an additive child of [PR #820 at 3e936ce6](https://github.com/femboy2112/SUCC/commit/3e936ce6e62020e7f18807d886cbf4ac4a0def4a). The new arithmetic bounds exclude perfect locking on specified pooled intervals. The new reductions identify exactly how much further the bounds have to go.

## What the observer can actually measure

Give the E-Tower's observer the primary reading $X$ and the recomputed complementary carry $F$ from [CH-1](../principia_interferentiae/CHARTS.md). These are two coordinates of the same selected terminal. At resolution $M=16^\ell$, write the primary bin $U=\lfloor MX\rfloor$ and the complementary bin $V=\lfloor MF+1/2\rfloor\bmod M$. The observer gets **one additional bit**, the first binary digit within the primary bin. Record a plus for the lower half and a minus for the upper half. Put the sign in row $U+V\bmod M$.

For each occupied row $j$ let $A_j$ be its signed sum and $N_j$ its count. At shell length $B$ calculate

$$
 G_p=\frac1B\sum_j\frac{A_j^2}{N_j},\qquad
 O_p=G_p-\frac{\#\{\text{occupied rows}\}}B .
$$

$G_p$ is the mean squared predictability of the sign from the row. $O_p$ is precisely its contribution from **distinct** clocks. Repeat over the old-prime bank, taking the median $\widehat O$. No fitted frequencies or phase choices enter the formula.

[SC-2](SIGNED.md) proves the following. Use $B$ dyadic and $2M\le B^\delta$ in the chart aperture. The exponents $\delta,\xi>0$ are those of CH-1, decreasing $\delta$ below one. For $\mu_B$ the empirical law of $\{16^n(15\pi/16)\}$ on $B<n\le2B$,

$$
 J(\mu_B)\ll \max(0,\widehat O)+M/B+B^{-\xi}+\ell/B+M^{-c},
 \qquad c=\log(10/9)/\log16 .
$$

Thus **it suffices that the median signed sum have nonpositive upper limit** on one schedule $\ell_B\to\infty$ in this aperture. The existence of such a schedule is also necessary. The floor $O_p\ge-M/B$ explains the one-sided formulation. Fixed-depth convergence comes before choosing the increasing schedule in the necessity proof. A specific fast schedule can fail even on a normal tape.

At $B=2048$, $M=16$ the 1,151 actual charts gave a median $G_p$ of approximately $0.008061$. The median with the integer winding deleted was $0.998049$. Subtracting the self-pairs leaves a **positive** selected median $O_p$ of about $0.000248$. At $B=1024$ it was negative. See the [integer replay](signed_receipt.json). Neither sign at finite length decides the limit.

## What was proved toward the upper bound

The [parent question](../principia_interferentiae/INCREMENTS.md) concerned three conditional information terms whose sum is the shared information gained on refining both readings. There are now two routes to an upper bound.

1. **Keep both new hexadecimal digits.** [MX-1–5](MIXED.md) bound the full increment linearly by just their mutual information given the two coarse bins, plus the paid chart and endpoint errors. No separate upper bounds on the other two terms are needed. The key identity is a cyclic flux estimate on three adjacent square roots of rounded masses.
2. **Keep only the first new primary bit.** [PD-1–7](PRIMES.md) locate a blind spot of the unshifted readout. A half-cell shift removes it. [BT-1–3](BIT.md) prove the recursion $Z_n\le0.9Z_{16n}+480R_{16n}$ for the hidden odd row, with $R$ measured by this bit. [SC-1–3](SIGNED.md) turn the result into the signed sum above.

There is also direct arithmetic progress on the selected orbit. All information units below are nats.

* On $I=(B,8B]$, for $B/M\to\infty$, [EN-1–6](ENTROPY.md) give $K_M(I)\le\log16-(\log(B/M)-O(1))/(7B)$ for the rounded branch deficit, also for the raw recurrence. The prefix saving has a squared logarithm.
* [EN-7–10](ENTROPY.md) bound the **mean of the first $j$ actual information increments** by $\log16-\Omega(\log B/B)$ for $16^j\le c_1\log B$ outside at most $\lceil B^\epsilon\rceil$ charts in the specified bank. Public opposite shifts extend this to a small polynomial aperture. At level one the bound is on the increment itself. Higher individual levels retain the explicit terms in EN-8.
* [RT-1–3](ROTATIONS.md) give the one-bit test a direct upper bound of $\log2-\Omega(\log B/B)$ at polynomial resolution on the same pooled clocks, averaged over thirteen fixed origins of the bins. On prefixes the saving is $\Omega((\log B)^2/B)$. The rotation is public and cancels in the underlying sum. This proof controls a rare clock that could disappear within the chart approximation error.

Pooling precedes conditioning. These claims do not give the displayed saving on every separate dyadic slab. Most importantly, a saving from $\log2$ that shrinks to zero still permits a positive limiting bit signal. The remaining arithmetic task is to get the signal itself to zero.

## The observer path and the hidden rails

[HR-1–5](RAILS.md) connect the signed test to [the native clock filtration at c5a03c0c](https://github.com/femboy2112/SUCC/commit/c5a03c0c7e9b4814c79524848b3f9c022adf950f). A path record $W$ raises the total reverse-digit cost for the rounded source word $S$ by exactly $I(S;W)$. This is a finite identity about the selected computation. A small public state can still reveal a great deal if it refreshes with new source data on each step.

If the bit signal vanishes at $\ell$ increasing hexadecimal places, the native Green energy escapes every $k=o(\ell)$ disclosed low clock bits. The order of this restriction is sharp on comparison tapes. At the other extreme, if the branch deficit is small and an observer recovers nearly the maximal conditional Green score over a growing word of $L$ places, its path must disclose at least $(4-o(1))L$ bits about that word. The precise hypotheses are in HR-5. These are information and projection statements. They impose no requirement that each individual rail scramble the source independently.

## Claim ledger and adversarial checks

| Claim | Status and evidence | Limit or falsifier |
|---|---|---|
| MX, PD, BT, SC | Local paper proofs, exact coefficient and count checks | Opposing geometric tails defeat a local shortcut. An unshifted bit misses an atom at zero. |
| EN, RT | Local paper proofs using the [Zeilberger–Zudilin exponent](https://arxiv.org/abs/1912.06345) and, for prime charts, [AR-1](../principia_interferentiae/ARITHMETIC.md) via Bourgain–Chang | Sparse finite-type tapes attain the weak orders and can lock on individual dyadic shells. |
| [C-1–3](CURRENT.md) | Paper proof and exhaustive period of 30,375 residues. Every eight consecutive literal paired currents include a positive one. A separate test bounds shifted returns. | Current 255 passes the escape test while hiding a zero phase in a changed lift. |
| [B1–5](BOUNDARY.md) | Local proof of transfer across depths and a sharp same-depth current-error threshold | A fixed rational translation moves one deep increment by a bit. Matched-denominator rivals at the threshold vary by shell. |
| HR | Exact chain identity, energy inequalities and a nearly complete disclosure converse | A deterministic periodic lane inside a normal comparison tape defeats unrestricted growing disclosure. |
| [Finite results](VALIDATION.md) | Reproducible observations and enclosures only | No fitted rate or certification of an asymptotic onset. |
| Decay on the selected zero boundary | **OPEN** | Bound the positive excess in SC-2 on one cofinal schedule, without changing the terminal integer winding. |

The sibling [signed current construction at b176eb20](https://github.com/femboy2112/SUCC/commit/b176eb20da6843a4adcc360862988fed712c1a60) and the native clock result above are read-only references. The packet changes no imported claims or defaults. These proofs are offered for mathematical review, with no claim of formal verification or publication priority.
