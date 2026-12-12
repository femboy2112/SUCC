# What the inverse wing can recover

**Steelman.** Keep the complex phase of the primitive Green state in an oriented pair. Give the observer a chosen amount of coherent memory. Can the observer recover the source and certify scrambling even when the exterior is finite and the interior momentum diverges?

**Verdict.** Exact inversion and stable statistical inference separate sharply. With an odd grid of size $Q$, a single designated mode at $Q$ restores the missing scale. Yet a normal orbit and a locked orbit under the very same forcing can give asymptotically indistinguishable normalized pairs on every late dyadic shell, even with both wings and the entire infinite spectrum. The controls use two fixed alternative seeds. The original zero seed remains the target.

Local paper proofs MI-1 through MI-5 below. Natural logs. The source is the [Main XXVIII proof spine](../../../docs/principia/PROOF_SPINE.md), §§1–2. Read-only antecedents are [GE-01–03](https://github.com/femboy2112/SUCC/blob/1609ae455baeb9e15fccdf4cd2310c3ba5b98ed7/research/2026-12-11/principia_geminorum/PACKETS.md), [DY-02](https://github.com/femboy2112/SUCC/blob/354b464a8d806a4deac9db1a2574949e96b0d2a3/research/2026-12-11/principia_dyadis/FRAME.md) and [IN-07](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/SOURCE.md). The following mode-pair isometry is an additional preparation contract.

## MI-1 · The second rotation and the missing ruler

For a circle probability $\mu$ put $\widehat\mu(k)=\int e^{-2\pi ikx}d\mu(x)$ and, for $1\le k\le L$,

$$
g_k=1_{16\nmid k}\widehat\mu(k)/k,\quad
A_L=\|g\|_2,\quad a=g/A_L,\quad
|\Psi_{\mu,L}\rangle=\sum_k a_k |k\rangle_S|-k\rangle_F .
$$

Allow $L=\infty$ where no finite DFT is used. Normalize only if $A_L>0$. In GE units $A_\infty^2=\pi^2 J_{\rm prim}$. This is a linear isometric encoding of the normalized one-wing vector by copying its *basis label*. A tensor square of the unknown vector would be a different preparation.

On the two signed mode spaces take $R|k\rangle=-i\,\mathrm{sgn}(k)|k\rangle$ and $P|k\rangle=|-k\rangle$. Thus $R^2=-I$, $(PR)^2=I$ and $(R\otimes R)|\Psi\rangle=|\Psi\rangle$. Applying $PR$ on both sides and then swapping returns the exact ket. The product quarter-turn cancels on **every** paired basis label. It cannot uncover lost relative phases.

For finite $L$ use $|f_j\rangle=L^{-1/2}\sum_k e^{2\pi ijk/L}|-k\rangle$ on $F$, $j\bmod L$. Its outcome is uniform. Given $j$, the positive ket is exactly $\sum_k a_k e^{-2\pi ijk/L}|k\rangle$, so the opposite phase ramp restores $a$. Forgetting $j$ gives the diagonal state. This requires a matched phase convention and transmission of the outcome. Recovering the *classical* amplitudes requires tomography or equivalent data.

Suppose $\mu$ is supported on the known odd grid $\mathbb Z/Q$. At $L\ge Q$ the coefficient $a_Q=1/(Q A_L)$ fixes both scale and phase. For $1\le r<Q$ use $k=r$ when $16\nmid r$, and otherwise $k=Q-r$, which is primitive. Then $(k/Q)a_k/a_Q$ gives $\widehat\mu(r)$ in the first case and its conjugate in the second. Fourier inversion recovers $\mu$. The cutoff is sharp over this class for $Q>1$. For every $1\le L<Q$, $\delta_0$ and $(\delta_0+u_Q)/2$ have identical normalized rays, with $u_Q$ uniform on the grid. Their raw norms differ by a factor of two.

At $L\ge 2Q-1$ the worst-case inverse Lipschitz constant from projective ket distance to total variation is $\Theta(Q)$ for odd $Q\ge3$, uniformly through $L=\infty$. Indeed, match two normalized rays at distance $\eta=\|a_\mu-e^{i\theta}a_\nu\|_2$ and set $\lambda=e^{i\theta} A_L(\mu)/A_L(\nu)$. Choose one primitive representative in $[1,2Q-1]$ of every residue ($Q$ for zero, otherwise $r$ or $r+Q$). Parseval and Cauchy–Schwarz give

$$
\|\mu-\lambda\nu\|_1\le\|\widehat\mu-\lambda\widehat\nu\|_{\ell^2(\mathbb Z/Q)}
\le 2Q A_L(\mu)\eta,\qquad |1-\lambda|\le Q A_L(\mu)\eta .
$$

Now $A_L\le\pi/\sqrt6$. For the lower bound use the same two laws as above. Their total variation distance is $(1-1/Q)/2$, while $\|g(u_Q)\|\le \pi/(\sqrt6 Q)$ and $\|g(\delta_0)\|\ge 1$. Normalizing changes the direction by at most $2\pi/(\sqrt6 Q)$.

**One population suffices in exact arithmetic.** On the authentic cofactor shell use $Q=H_{2B-1}$ and any $L(B)\ge Q$. With $p_Q=|a_Q|^2$,

$$
\frac{1}{Q^2p_Q}=A_L^2,\qquad
0\le\pi^2 J_{\rm prim}-A_L^2\le 1/L .
$$

Thus $\pi$ is base-16 normal iff $Q^2p_Q\to\infty$ on the dyadic shells. Indeed, in the completed orbit every fixed primitive Fourier coefficient must vanish if $J_{\rm prim}\to0$, every other nonzero one follows by a fixed clock shift, and the converse follows by dominated convergence. The raw and snapped transports and dyadic coverage are justified below. A scalar population recovers the *norm* here because the odd grid supplies a calibrated reference harmonic. It does not recover the phases of the other coefficients. The conductor and precision costs are substantial. No estimate of this population for the selected limit is supplied.

## MI-2 · Fixed normal and locked seeds with almost the same normalized ray

**PROVED LOCAL.** Write $U_0(s)=s$, $U_n(s)=16U_{n-1}(s)+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$. Take equal weights on $B\le n<2B$ using any of

- completed phases $z_n(s)=\{16^n(\pi/16+s)\}$,
- raw phases $x_n(s)=\{U_n(s)\}$,
- the snapped readings $\lfloor H_n x_n(s)\rfloor/H_n$, $H_n=\mathrm{lcm}(3,1,3,\ldots,2n-1)$ over odd integers.

The last is the authentic cofactor for $s=0$. For comparison seeds it denotes only the indicated snapping operation. There exist **two fixed real seeds** $s_*,s_0$ for which the completed initial numbers are respectively base-16 normal and locked at zero, while on every sufficiently large dyadic shell

$$
\sup_{1\le L\le\infty}\,
\big\|\,|\Psi_{*,B,L}\rangle-|\Psi_{0,B,L}\rangle\,\big\|
=O\big((\log B)/B\big).
$$

Here subscript $0$ labels the lock $s_0=-\pi/16$, distinct from the original seed $s=0$. All three readings obey the bound. In contrast, $A_\infty$ tends to zero for the normal orbit and to $\pi\sqrt{(1-16^{-2})/6}$ for the lock.

**Proof.** For $B=2^j$ large take the largest $q=3^a5^b\le B(1-1/j)$ with $a,b\ge0$ integers and set $k=B-q$. Then $k\ge B/j$ and $k=o(B)$. Indeed the residues $a\log 3\bmod\log 5$ are dense by irrationality, so a finite prefix forms a mesh with arbitrarily small maximum circular gap. Approximate any sufficiently large target logarithm from below using this fixed prefix and a nonnegative multiple of $\log 5$. Let the mesh shrink after taking the large-target limit.

The $16$-orbit of $1/(15q)$ consists of exactly the $q$ points

$$
\left\{\frac{1+15h}{15q}:0\le h<q\right\}.
$$

For $p=3,5$ one has $v_p(16^r-1)=1+v_p(r)$ by binomial expansion. Raising a unit congruent to one modulo $p$ to a power prime to $p$ keeps the valuation of its difference from one, and raising to $p$ increases that valuation by one. Hence the order modulo $15q$ is $q$, and all powers are $1\bmod15$. This uses the $16-1$ rail itself to construct a full shifted grid.

Define **one** hexadecimal tape $y=0.d_1d_2\ldots$ as follows. On positions $B+1$ through $2B$ write $k$ zeros followed by the first $q$ digits of $1/(15q)$. These blocks are disjoint and cover all late digits. Set $s_*=y-\pi/16$. On that shell the first $k$ phases are close to zero and the last $q$ follow the shifted grid. At each position with $d$ digits still prescribed in its segment, distance to the comparison point is at most $16^{-d}$.

For the point vector $g_L(x)=g(\delta_x)$ there is an absolute bound
$\|g_L(x)-g_L(y)\|\le C\sqrt{\|x-y\|_{\mathbb T}}$.
Square and sum $\min(4/k^2,4\pi^2\|x-y\|_{\mathbb T}^2)$ after splitting at inverse distance. Thus the sum of all segment errors is $O(1)$ by a geometric series. The uniform shifted grid has vector norm at most $\pi/(\sqrt6 q)$ since only multiples of $q$ survive. Uniformly in the cutoff this gives

$$
g_{*,B,L}=(k/B)g_L(0)+O_{\ell^2}(1/B),\qquad
g_{0,B,L}=g_L(0)+O_{\ell^2}(1/B).
$$

The same bounds hold for the raw and snapped readings. The tail costs at most $(8B+1)^{-2}$ in circle distance by §1 of the proof spine, and snapping adds $1/H_B=O(B^{-2})$ since the last two odd factors are coprime. Since $\|g_L(0)\|\ge1$, normalization costs $O(1/k)$, as claimed.

For completeness, the completed shell laws tend to Haar by the grid approximation and $k=o(B)$. More generally, if all nonzero Fourier coefficients vanish on dyadic shells, the endpoint prefix laws do too by geometric averaging. Every subsequential prefix limit at an intermediate clock is dominated by twice Haar by comparison with the next dyadic endpoint. The limit is invariant under multiplication by $16$ by telescoping. Its nonzero Fourier coefficients therefore equal those at arbitrarily high powers of $16$ times the frequency and vanish by absolute continuity and Riemann–Lebesgue. This proves full normality. Conversely, normality gives the dyadic shell law by prefix subtraction.

**Discrimination cost.** If handed only $m$ identical copies of the normalized pair at one such shell, with equal priors and no source record or success flag for the preparation, even a global joint measurement has advantage over a fair guess at most $O(\sqrt m/k)$. Indeed the half trace distance of two pure tensor powers is $\sqrt{1-|\langle\Psi_*|\Psi_0\rangle|^{2m}}$ by diagonalizing on their span. This is at most $\sqrt m\,\|\Psi_*-\Psi_0\|$ and bounds every event probability gap. Constant advantage requires $\Omega(B^2/\log^2 B)$ copies. No such bound is asserted for access to the unnormalized norm, a preparation oracle, or histories from earlier shells. The construction refutes a uniform inference from ray convergence alone. It changes the boundary and says nothing adverse about normality at the selected seed.

## MI-3 · How much uncertainty survives a coherent mirror?

At finite $L$ allow any maximally correlated density
$\rho=\sum_{k,l} C_{kl}|k,-k\rangle\langle l,-l|$,
$C\ge0$, $\mathrm{Tr}\,C=1$, $p=\mathrm{diag}\,C$. For the measurement of MI-1, the memory $S$ receives $D_j C D_j^\dagger$ conditional on the uniform label $j$, with $D_j=\mathrm{diag}(e^{-2\pi ijk/L})$. Direct block entropy and averaging give the conditional von Neumann entropy

$$
H(j|S)=\log L+S(C)-H(p).
$$

The signed mode label is predictable exactly by reading the other mode. For optimal guessing of the *phase* label from a single memory one has

$$
L P_{\rm guess}=\max_{M\ge0,\ M_{kk}=1}\mathrm{Tr}(CM)
\ \le\ \sum_{kl}|C_{kl}|=\|\rho^{T_F}\|_1 .
$$

This is the finite phase-discrimination optimization of [Napoli et al.](https://doi.org/10.1103/PhysRevLett.116.150502) and [Piani et al.](https://arxiv.org/abs/1601.03782) in paired coordinates. For the negativity connection see [Zhu, Hayashi and Chen](https://doi.org/10.1103/PhysRevA.97.022342). Here is a direct derivation. For a POVM $E_j$ take $M=\sum_j D_j^\dagger E_j D_j$. Conversely $E_j=D_j M D_j^\dagger/L$ sums to identity by Fourier orthogonality. Positivity gives $|M_{kl}|\le1$. The partial transpose has singleton eigenvalues $p_k$ and two-dimensional blocks with eigenvalues $\pm|C_{kl}|$ for $k<l$.

For $C=aa^\dagger$, choose $M=vv^\dagger$ with $v_k$ the phase of $a_k$ (arbitrary unit phase at zero). This gives
$L P_{\rm guess}=(\sum |a_k|)^2$.
Complete dephasing $C=\mathrm{diag}(p)$ has the same marginal spectra, the same local momentum moments and $L P_{\rm guess}=1$. A known phase calibration and access to coherence matter.

## MI-4 · The memory law at a fixed shell

Fix any probability on an odd grid $Q$. Put
$c_\mu=\frac{15}{16Q A_\infty}\sum_{r\bmod Q}|\widehat\mu(r)|>0$.
Take $L$ sufficiently large and $1\le D\le L$. Allow an arbitrary quantum channel compressing the conditional memory to dimension $D$, followed by any POVM, without a free classical side record. For the pure pair, the optimal success probability satisfies

$$
\boxed{\sqrt{L P_{\rm guess}^{(D)}}=c_\mu\log D+O_\mu(1)}
$$

uniformly in these two cutoffs. In particular if $\log D/\log L\to\alpha$, the fraction of full guessing success tends to $\alpha^2$. Even the full success tends to zero.

**Proof.** Let $s_D=\sum_{k\le D}|a_k|$, $t_D=\sum_{k>D}|a_k|^2$. Then

$$
s_D\le\sqrt{L P_{\rm guess}^{(D)}}\le s_D+\sqrt{D t_D}.
$$

Keep the first $D$ amplitudes coherently and send the remaining block to a fixed state, dropping cross terms. The restricted covariant POVM of MI-3 earns at least $s_D^2/L$. For the upper bound, pull the compressed POVM back through the channel. Apply the triangle inequality to the direct sum over $j$ of its square-root effects acting on $D_j a$, split at $D$. The first part costs at most $s_D$ by the unrestricted MI-3 formula on a subnormalized vector. For the second, each channel output on the remaining block has trace $t_D$, so its success contribution before dividing by $L$ is bounded by $t_D$ times the trace of the corresponding output effect. These traces sum to $D$.

Now $t_D=O_\mu(1/D)$. The sequence $1_{16\nmid k}|\widehat\mu(k)|$ has period $16Q$ and mean $c_\mu A_\infty$ by coprimality. Partial summation and $A_L=A_\infty+O_\mu(1/L)$ give $s_D=c_\mu\log D+O_\mu(1)$. This proves the formula.

At full memory the log negativity and the reduction in conditional min-entropy from $\log L$ therefore both equal
$2\log\log L+2\log c_\mu+o(1)$.
In contrast, the reduction in conditional von Neumann entropy tends to the finite Shannon entropy of the infinite Schmidt weights, by domination of their entropy tails by $O_\mu((1+\log k)/k^2)$. This resolves three different limits at one fixed exterior. The mean momentum diverges, the entropy of entanglement stays finite, and the single-guess improvement grows in ratio while absolute success vanishes. None is a thermal energy or a physical action quantum. Constants depend on the cloud throughout.

## MI-5 · A phase loop invisible on every proper subgraph

In MI-3 equality to the partial transpose norm holds **iff** the product of $C_{kl}/|C_{kl}|$ around every oriented cycle of nonzero entries is one. Indeed equality forces $M_{kl}=C_{kl}/|C_{kl}|$ on each edge. In a Gram representation of $M$, adjacent unit vectors are then collinear, so phases telescope. Conversely transport along a spanning forest produces vertex phases $v$ with $v_k\bar v_l=C_{kl}/|C_{kl}|$ precisely when all cycles close, giving $M=vv^\dagger$.

Choose any $m\ge3$ nonzero Green weights $p_k$ within the finite cutoff. Retain the diagonal $p$ and add only a cycle of coherences $C_{k_i,k_{i+1}}=t e^{i\phi/m}$ and their conjugates, with $0<t\le\min_i p_{k_i}/2$ and $|\phi|\le\pi$. Diagonal dominance proves positivity. Such a state can be obtained by correlating each paired mode with an environment. Divide the active matrix entries by $a_k\bar a_l$ to get a positive unit-diagonal Gram matrix, and use tags with $\langle e_l|e_k\rangle=C_{kl}/(a_k\bar a_l)$. Its partial transpose norm is $1+2mt$ for every twist. Every restriction missing a cycle vertex is diagonal-unitarily equivalent to its untwisted restriction, since the surviving graph is a forest. Yet

$$
L P_{\rm guess}=1+2mt\cos(\phi/m).
$$

The cycle adjacency with unit edge magnitudes has Fourier eigenvalues $2\cos((\phi+2\pi r)/m)$, whose maximum is $2\cos(\phi/m)$. The principal block of $M$ has trace $m$ so the bound follows, attained by the all-ones matrix. Thus a third-order triangle or a longer closed phase product can survive identical edge magnitudes, marginal spectra and negativity. With a shared calibrated basis the individual complex edges already reveal the twist. This is an obstruction to *separately gauged* readings, not a claim of irreducible many-body correlations in the pure Green preparation.

**Next falsifier.** Test a physical acquisition model with preparation success and discarded side records retained. Measure the cost of preserving the norm in MI-1 and of aligning cycle phases in MI-5. A claim of a shell-uniform discrimination gap using the normalized vector alone must survive MI-2. To infer normality one must still control the authentic unnormalized defect or an equivalent calibrated statistic. The two alternative seeds, the mixed controls and all stated memory laws leave that estimate open.

**TESTED MODEL.** Run `python mirror_probe.py` in this directory. Integer and rational checks cover nine concatenated dyadic blocks from $8$ through $2048$, all $4088$ shifts of this finite fixture, the $1\bmod15$ grid cycles, the segment error budget and matching triangle bounds. The last finite continuation uses zeros. Separate floating checks cover inversion on six odd grids including a missing multiple of $16$, and 18 matched phase readouts. They test the encoding, not numerical precision at the authentic conductor or an asymptotic claim.
