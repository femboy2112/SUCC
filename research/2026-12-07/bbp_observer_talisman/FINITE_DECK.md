# Which finite question could expose a persistent defect?

The talisman has a finite search instruction even before it knows where a defect occurs. The instruction reads the first $d$ bits of a local return, compares an address with a cyclic range, and remembers a signed integer. This note proves both that these reads suffice in the limit and that any persistent failure would be visible at **one fixed resolution and translation**.

## T3. An auditable bracket from addresses alone

At clock $n$ collect the $L$ authentic raw phases $y_j=\{Y_{n+2j}\}$ for $0\le j<L$; here $j$ labels an offset within this paragraph. For $M=2^d$, $d\ge4$, let $t=M/16$, $a_j=\lfloor My_j\rfloor$ and let $c_r$ count the occurrences of address $r$ modulo $M$. Set $g(z)=16\#\{j:y_j\in[z,z+1/16)\}/L$. Take $z$ in the interior of origin cell $k$. Then

$$
\sum_{s=1}^{t-1} c_{k+s}\ \le\ Lg(z)/16\ \le\ \sum_{s=0}^{t}c_{k+s}.
$$

Both bounds include every wraparound case. Points exactly on address boundaries use the right-hand cell. Origin cell boundaries have measure zero, including over all dyadic depths. Squaring and averaging the scaled bounds over $k$ gives $C_d^-\le\int g^2\le C_d^+$. Each refinement restricts the possible endpoints and origin, so the lower certificates increase and the upper certificates decrease. The bounds use only integer additions, comparisons and squares.

The integrated difference between the two *density* envelopes is $32/M$ because each phase belongs to $t+1$ possible-origin cells and $t-1$ certain-origin cells. For the energies the sharp uniform cost is

$$
0\le C_d^+-C_d^-\le 512/M .
$$

To verify it, expand both squares over ordered offset pairs. If their addresses have cyclic distance $s$, the numbers of origin cells covering that pair in the upper and lower bounds respectively are $(t+1-s)_+$ and $(t-1-s)_+$. Both origin intervals have length at most $M/2$ cells. The difference is at most two, with equality for equal addresses even when $t=1$. Multiply by $256/(ML^2)$ and sum. Repeating one phase attains the constant. This is a worst-case price of the finite observer's address precision, uniform in $B,L,n$ and with no model for the source distribution.

For a concrete point estimate within the bracket replace each phase by $a_j/M$. Its density in cell $k$ is $16L^{-1}\sum_{s=1}^t c_{k+s}$. Let $C_{B,L}^{(d)}$ be the shell average of its squared integral. There is also a direct approximation bound,

$$
|\mathscr C_{B,L}-C_{B,L}^{(d)}|\le 256/M.
$$

Both phase rounding errors belong to $[0,1/M)$, so their difference has magnitude less than $1/M$. The tent $16(1-16\|u\|)_+$ is 256-Lipschitz on the circle. Apply it to every actual pair before averaging. Neither certificate spends a bound on the number of reads near an address boundary.

## T4. A signed finite-address criterion

For the rest of the note $a_m=\lfloor M\{Y_m\}\rfloor$ uses the physical source index $m$. Fix $d\ge4$ and a translated question $k\in\mathbb Z/M$. Set

$$
F_{d,k}(a)=16\mathbf1_{a\in\{k+1,\ldots,k+t\}\bmod M}-1,\quad
D_{n,L,d,k}=L^{-1}\sum_{j=0}^{L-1}F_{d,k}(a_{n+2j}).
$$

A hit contributes $+15$, a miss $-1$. Under the uniform reference law the mean is zero. With $\mathbb E_B$ denoting the average over **every** start in $[B,2B)$, including starts whose window ends beyond $2B$, the grid identity is

$$
C_{B,L}^{(d)}-1=M^{-1}\sum_{k=0}^{M-1}\mathbb E_B D_{n,L,d,k}^2 .
$$

Indeed the grid density has integral one. For the authenticated source,

$$
\pi\text{ base-16 normal}\quad\Longleftrightarrow\quad
\text{for every fixed }d,k,\quad
\limsup_{L\to\infty}\limsup_{B\to\infty}\mathbb E_B D_{n,L,d,k}^2=0 .
$$

**Proof, necessity.** Under normality the completed compact phases $\{255\cdot16^{n-1}x\}$ are equidistributed. For fixed $d,L$, the whole statistic is a bounded finite-step function of a completed starting phase. Replacing each completed read with its raw read costs a vanishing shell fraction: its discrepancy tends to zero, there are finitely many seams at these fixed parameters and the completed distribution is uniform. For a Haar starting phase each read is a function of its first $d$ binary digits; stride two shifts by eight binary digits. Hence at offset separation at least $s=\lceil d/8\rceil$ the two reports depend on disjoint digits. Each report has variance 15 and all covariances have absolute value at most 15. The shell limit of the square average is at most $15(2s-1)/L$. Taking $L$ to infinity proves the assertion. Independence here computes a reference value under the normality hypothesis.

**Proof, sufficiency.** At fixed $d$ there are finitely many translations, so all their square means disappearing in the stated order implies the same for $C_{B,L}^{(d)}-1$. The unconditional $256/M$ error gives $\limsup_L\limsup_B(\mathscr C_{B,L}-1)\le256/M$. Send $d$ to infinity and apply [MH-06](../interferentia_mixed_history/COMPACT_LAG.md). This direction assumes no equidistribution, independence, or rarity of seams in the actual source. The statistical claim needed is now a signed occupation estimate for concrete, finite, chronologically collected BBP replies.

**If the compass sees a persistent failure.** Let $\Delta=\limsup_L\limsup_B(\mathscr C_{B,L}-1)>0$. Choose $d$ once with $256/2^d\le\Delta/4$. At arbitrarily large $L$ and, for each such $L$, arbitrarily large $B$, the authentic excess is $>3\Delta/4$. The grid excess is then $>\Delta/2$. Some $k$ has $\mathbb E_B D^2>\Delta/2$. A finite pigeonhole argument, first over shells for each $L$ and then over $L$, chooses a **single** $k$ on both subsequences. On each such shell at least a fraction $\Delta/900$ of starts has $|D|>\sqrt{\Delta}/2$: otherwise $\mathbb E_B D^2\le\Delta/4+225\Delta/900=\Delta/2$. Thus the defect has repeatable local witnesses at finite resolution if it exists. This gives a lower bound on opportunities for a walker covering the chronological shell. It gives neither a deadline nor a witness at every starting position. A walker could enumerate resolutions without knowing $\Delta$; determining a limit from its finite transcript would need a separate argument.

**Hostile control for a permanently fixed resolution.** Fix a maximum $d$, put $q=\lceil d/4\rceil$ and $p=\lceil(q+1)/2\rceil$. Choose a cyclic de Bruijn word of order $p$ on an alphabet of 256 hex-digit pairs, then flatten the pairs to hex digits and repeat the period. Such a cycle is an Euler tour on words of length $p-1$ with the length-$p$ words as edges (equal in/out degrees and a path between any two vertices). Every $q$-hex-digit block is uniform at even and at odd starting positions separately: even an odd start uses at most $p$ full pairs. Consequently every tested binary address up to depth $d$ is uniform along both stride-two subsequences over a full period. All the corresponding signed square means tend to zero as $L$ grows. The resulting phase is rational and periodic. It can serve as a completed compact-return initial phase by taking $x$ equal to that rational divided by 255 in the enlarged source class. This need for unbounded available resolution is independent of how many times a fixed deck is replayed.

**First proof obligation at fixed depth.** At fixed $d,k$, expand the square in real chronology. Diagonal terms cost at most $225/L$. The remaining signed terms contain $F_{d,k}(a_{n+2i})F_{d,k}(a_{n+2j})$ for distinct offsets. Bound their mean on the selected source in the $B$-then-$L$ order. Under the reference law the disjoint-bit calculation does this; on the source, the old state and its signed new forcing both enter each address. The [source filter identity](../interferentia_mixed_history/FILTER_CONDUCTOR.md) locates that shared dependence. Its signed contribution remains the open step.
