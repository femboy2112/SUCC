# Where the entropy of the full prime can go

Use the shell, selected prime and observation cells $\mathcal O$ in [the conditional prime theorem](PRIME_FIBERS.md), with $V_n=U_n$. Choose $n$ uniformly on the $B$ actual times. Let $m=16^L$ and $[z]_m=\lfloor m\{z\}\rfloor$. Define finite random variables
$$
 A=[\rho_p(U_n)]_m,\quad C=[U_n-\rho_p(U_n)]_m,\quad
 Y=[U_n]_m,\quad Y^*=[16^{n-1}\pi]_m .
$$
Letters denote bin labels, all on the same time sample. Write $H,I$ for Shannon entropy and mutual information in bits on the empirical distribution. The older [carrier-relative entropy proof](../../2026-11-01/carrier_relative_entropy/PROOFS.md) relates full-word entropy to normality and records the finite sample-size obstruction. The new input is a full-scale prime whose entropy survives conditioning on the growing local observations. The calculation below follows both the information shared with the remaining primes and the part still visible after addition.

## Entropy supplied at the prime

For every interval $J$, the conditional prime theorem and the Fourier expansion of its grid indicator yield
$$
 \mathbb E\left|\Pr(\rho_p(U_n)\in J\mid\mathcal O)-|J|\right|
 \ll\Delta_B,\quad \Delta_B=\varepsilon_B\log(2p)+1/p.
$$
Indeed use the sign of the cell discrepancy as the weight, including on singleton boundary cells. Apply this to each of the $m$ bins. The average total variation distance from uniform conditional on the cells is $O(m\Delta_B)$. The entropy continuity bound gives
$$
 0\le\log_2 m-H(A\mid\mathcal O)\le 1+O(m\Delta_B)\log_2 m.
$$
For each cell couple its conditional law and uniform with disagreement probability equal to total variation. Given the first draw, one bit announces disagreement and at most $\log_2 m$ more bits identify the second outcome on that event; the binary entropy term can be sharpened to the entropy of the disagreement indicator. Averaging proves the bound. In particular for *fixed* $m$ the deficit tends to zero using the sharpened bound and concavity. For $L=\lfloor c\log_{16}B\rfloor$ with $0<c<\min(\eta,1/2-\alpha-4\theta)$ the deficit is $o(L)$, uniformly as $B$ grows. No explicit effective value for the imported $\eta$ is asserted.

## Two terms and at most one bit of raw carry

For each realized $(A,C)$, $Y$ has at most two values, $A+C$ or $A+C+1$ modulo $m$. Conversely $(Y,C)$ leaves at most two choices for $A$. Thus
$$
 \begin{split}
 H(Y)={}&H(A\mid\mathcal O)-I(A;C\mid\mathcal O)
      +I(Y;C,\mathcal O)+s_{B,L},\\
 s_{B,L}={}&H(Y\mid A,C,\mathcal O)-H(A\mid Y,C,\mathcal O),\qquad
 |s_{B,L}|\le1 .
 \end{split}
$$
This is the entropy chain rule twice on the same joint histogram. The two conditional entropies defining $s_{B,L}$ are both between zero and one. Because $0<16^{n-1}\pi-U_n<1/[15(n+1)^2]$, at any fixed $m$ for all late shells, and also at the stated moving depth, knowing either $Y$ or $Y^*$ leaves at most two possible values for the other. Hence $|H(Y^*)-H(Y)|\le1$. This bound permits arbitrary occupancy at digit boundaries.

Write $D_{B,L}=I(A;C\mid\mathcal O)-I(Y;C,\mathcal O)$. Up to the raw and completion carry bounds and the proved prime entropy deficit, $D_{B,L}$ measures the loss of real block entropy. Dependence between the prime and its complement can coexist with normal output when the sum retains the corresponding information. Counting the first mutual information alone can overestimate what is lost.

**Exact iterated criterion.** On the original path,
$$
 \pi\text{ is base-16 normal}\quad\Longleftrightarrow\quad
 \limsup_{L\to\infty}\frac1L\limsup_{B\to\infty}D_{B,L}=0 .
$$
For fixed $L$, the inner limsup differs by at most two bits from that of $4L-H(Y^*)$. Normality gives uniform fixed-word frequencies on every late shell by differencing prefix counts. Conversely, a nonnormal stream has some fixed word length $k$ and an unbounded sequence of shells with $H(Y_k^*)\le4k-\delta$ for a $\delta>0$: otherwise every finite word law on shells would tend to uniform by uniqueness of maximum entropy, hence so would prefix frequencies by summing successive halved ranges (endpoint rounding contributes $O(\log N/N)$). For each fixed $L$, split its contiguous word into $\lfloor L/k\rfloor$ successive $k$-words plus an incomplete end. A displacement of $j<L$ shifts a shell empirical law by at most $j/B$ in total variation, which tends to zero. Entropy subadditivity therefore gives a limsup deficit at least $\lfloor L/k\rfloor\delta$ on the same sequence, allowing the two carry bits. This proves the converse. The observation cells and the prime may vary with $B$ throughout.

**A sufficient growing-depth target.** If $D_{B,L(B)}=o(L(B))$ at the logarithmically growing depth above, normality follows. In the preceding obstruction argument the entropy of each shifted fixed-$k$ law differs by $o(1)$ uniformly for $j<L(B)=O(\log B)$, since $k$ is fixed and $j/B\to0$. Consequently a nonnormal word would force a positive linear deficit along bad shells even at this moving depth. Replacing this target by the stronger $I(A;C\mid\mathcal O)=o(L(B))$ also suffices. Necessity of that stronger condition is not asserted.

For a finite control, take an odd number $m'$ of equally spaced points on the circle and let the prime component be uniform on that grid with trivial side information. For $C_{\rm real}=-A_{\rm real}$ the output is identically zero and the information lost is $\log_2 m'$ at grid resolution. For $C_{\rm real}=A_{\rm real}$ the two inputs still share $\log_2 m'$ bits, but doubling permutes that odd grid, so the sum retains all of them. These are generic addition controls. The real-source test uses the specified hexadecimal resolution, authentic primary numerator, real carry, and a named conditioning instrument. [Finite phase and entropy checks](prime_fibers.py)

**Open arithmetic input.** The uniform conditional prime theorem supplies the entropy on the input side. An all-shell bound on the signed difference of the two mutual informations, or on the collision criterion in [the marked-word analysis](MARKED_COLLISIONS.md), must still come from the literal complementary numerator and its chronology. Finite entropy values in the receipt are descriptive values of exact integer histograms. They supply no such bound.
