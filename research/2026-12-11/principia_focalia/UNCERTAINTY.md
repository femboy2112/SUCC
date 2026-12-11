# An oriented uncertainty experiment on the compiled pair

**IU-1 and IU-2 · PROVED LOCAL.** Here the two operations act on the same prepared system. The orientation of the second measurement matters. Compare [the affine uncertainty relation](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/AFFINE.md), [the finite causal phase cell](https://github.com/femboy2112/SUCC/blob/8e1ca57e439e364bb8ead56323f430699832367a/research/2026-12-11/principia_angustiae/CAUSAL_UNCERTAINTY.md) and [the complementary 15 and 17 channels](https://github.com/femboy2112/SUCC/blob/1609ae455baeb9e15fccdf4cd2310c3ba5b98ed7/research/2026-12-11/principia_geminorum/PAIR.md). Their hypotheses and coordinates differ.

## IU-1 · Commutator, orientation and an interferometric phase

Use the finite ray of [IG-1 and IG-2](GEOMETRY.md). Fix its current $s,x,\theta$ and operators during the following local experiment. Assume $Z,M>0$. Let $\Pi$ select the nonvacuum zero clock port, $J$ act as the sign $\sigma$ on both sign sectors and zero on the vacuum, and $K$ be the positive mode label on nonvacuum labels. On the first wing define

$$
C_{\rm odd}=\Pi J(K-\beta),\qquad C_{\rm even}=JC_{\rm odd}=\Pi(K-\beta).
$$

Both are centered and have variance $M=ZV$. $C_{\rm odd}$ represents the horizontal angular tangent of IG-2. $C_{\rm even}$ is an alternative operation obtained by reading the sign in a common orientation, **not** the original angular tangent. Take $A$ as in IG-2, $\rho=|\Psi\rangle\langle\Psi|$ and the joint generator $G=-i[A,\rho]$ of motion in $s$. Then

$$
\langle G\rangle=0,\quad \Delta G^2=W,\quad
\langle[G,C_{\rm odd}]\rangle=0,\qquad
\boxed{\ \langle[G,C_{\rm even}]\rangle=2iM,\qquad
\Delta G\,\Delta C_{\rm even}=\sqrt{WM}\ge M.\ }
$$

Indeed $G|\Psi\rangle=-iA|\Psi\rangle$, so $\langle GC\rangle=i\langle AC\rangle$. The odd contributions cancel. The even ones give $M_2-\beta M_1=M$. The symmetrized covariance vanishes. The squared ratio of the Robertson lower bound to the actual product is exactly $M/W$, tending at fixed odd exterior to $\sum_x\mu(\{x\})^2$ by IG-4. Even two clouds with the same number of records can therefore yield different ratios if coincidences differ. For the actual distinct raw shell the iterated ratio squared is $1/B$ once $B$ is sufficiently large.

The group commutator with frozen generators has the marked reference amplitude

$$
\langle\Psi|e^{i\epsilon G}e^{i\epsilon C}e^{-i\epsilon G}e^{-i\epsilon C}|\Psi\rangle
=1-\epsilon^2\langle[G,C]\rangle+O_L(\epsilon^3).
$$

This follows by multiplication of finite matrix Taylor series. The order and sign are part of the test. Reversing the loop reverses this phase. An external coherent reference or equivalent quadrature is required. A zero odd expectation does not say the operator commutes. The expansion is local at a fixed cutoff and fixed state, with no uniform small-pulse accuracy claimed. The generator itself uses the joint projector, realizable abstractly by the known preparation and its inverse. It is state dependent and is **not** a universal canonical momentum.

## IU-2 · What the conditional branch would report

On the normalized positive successful branch $|\psi_+\rangle$ only, set $\rho_+=|\psi_+\rangle\langle\psi_+|$, $G_+=-i[K,\rho_+]$. The same calculation gives
$\langle[G_+,K]\rangle=2iV$ and $\Delta G_+\Delta K=V$. In fact $G_+|\psi_+\rangle=-i(K-\beta)|\psi_+\rangle$. The conditional state saturates the bound. Its preparation succeeds with probability $Z/2$ in the full experiment, and the rebuilt generator is a different one. Thus the apparent saturation can coexist with a vanishing probability of seeing the conditioned branch at all.

For a *finite phase ruler*, a different preparation starts from the SUCC shift $S$ on an odd $q$ grid and FUCC multiplication by $16$. Their group commutator is $S^{15}$. With $M_q|j\rangle=e^{2\pi i j/q}|j\rangle$, the Weyl phase of $M_q$ and $S^{15}$ is $e^{2\pi i15/q}$, of order $N=q/\gcd(q,15)$. Its generated phase subgroup has smallest positive angle $2\pi/N$ for $N>1$. Order one is trivial. Within a single cycle, a vector pinned to $r$ positions has every Fourier probability at most $r/N$ by Cauchy–Schwarz. Hence the Shannon entropy is at least $\log(N/r)$, with equality for a single position. [MI-3 and MI-4](MIRROR.md) explain how access to correlated quantum memory changes prediction. If observables act on separate tensor factors, they commute. None of these dimensionless tests calibrates a physical action unit. Multiplying an action and its chosen $\hbar$ by the same positive scalar leaves the phase invariant.

**15 and 17 check.** At resolution $16$ the two relative label maps are $d_-=15y$ and $d_+=17y$. Reversing the clock alone reproduces the first kernel. Parity of the inverse **label** and transport to the common chart supply the second. On the circle $8d_+-9d_-=y\bmod1$. Consequently the signed source gate of [IR-1](RAIL.md) can equivalently use the two phases $e(-8\sigma k d_+)e(9\sigma k d_-)$ on the **same clock index**, where $e(x)=\exp(2\pi i x)$. This equality gives an exact implementation contract from the paired ports. Separate marginal means cannot replace the product. It assumes access to both ports and phases. On the order-17 sector multiplication by four squares to parity, while on the order-15 sector it squares to identity. This label rotation differs from the two Hilbert-space quarter turns in MI-1. A 15-fold fiber count does not force error probability $15/16$.

**Next falsifier.** Delivering a physical uncertainty unit would require an independent action calibration, a native joint Hamiltonian implementing $G$, and phase-stable orientation of the two records. The signed, unsigned and reversed-loop controls must be discriminated at finite pulse strength. Distinct accessible entropies, commutator expectation, symplectic phase and stress are recorded separately.
