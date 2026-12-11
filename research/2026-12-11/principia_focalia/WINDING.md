# Reading the BBP defect by counting crossings

**IW-1 through IW-4 · PROVED LOCAL.** The [sparse, fixed-excursion experiment](RAIL.md) can focus on some normal streams. Here a different single experiment detects **exactly** normality, with an absolute finite-shell error. It accepts normal streams with arbitrarily slow convergence. Even finite integrated null stress and perfect cyclic return allow a locked input.

The arithmetic target is [Main XXVIII, TARGET PS](../../../docs/principia/PROOF_SPINE.md). The construction uses [IR-1/2](RAIL.md), the [Luminis L7 test field](../../2026-12-10/principia_luminis/OPTICS.md) and the [IG-1 signed pair](GEOMETRY.md). The readout here works through arbitrarily many caustics. Throughout, the record phases and path are prescribed characteristic data and the probe does not backreact. No priority, physical identification or zero-seed upper estimate is claimed.

## IW-1 · The one-digit apparatus

Use $B=2^j$, $j\ge4$, and the same $B$ unweighted raw or cofactor records $y_n$, $B\le n<2B$, throughout a cycle. Write $\nu$ for this cloud. The full, unmasked one-digit score at $q=1$ is

$$
A_B=\frac1{B^2}\sum_{n,m}\left[16(1-16\|y_n-y_m\|)_+-1\right]
=\sum_{k\ge1} a_k|\widehat\nu(k)|^2,\quad
a_k=2\,\mathrm{sinc}^2(\pi k/16)
$$

with $\mathrm{sinc}(t)=\sin(t)/t$. The Fourier identity follows by autocorrelating a length-$1/16$ interval. Multiples of 16 disappear. A point gives $\sum a_k=15$. Denote the sum through $K=64B$ by $A_{B,K}$. Then

$$
0\le A_B-A_{B,K}\le 512/(\pi^2 K)<1/B .
$$

Pick $M_j>0$ in advance with $M_j\to\infty$ and $\sum_j M_j^2/B<\infty$, for example $M_j=\sqrt B/j$. In the signed preparation of IR-1 use one label per positive primitive $k\le K$, with mass $w_k=a_k/(15k^2)$ split equally between the two signs. Put all remaining mass in the vacuum. This is feasible since $\sum w_k\le1$. With the clock DFT and pair intact the marked turn is

$$
|\Phi(x)\rangle=e^{ix C}|\Phi(0)\rangle,\quad
C|\sigma,k,l;\overline{\sigma,k,l}\rangle
=\sigma k\,\mathbf1_{l=0}|\sigma,k,l;\overline{\sigma,k,l}\rangle,
\quad C|o,o\rangle=0 .
$$

Because opposite signs have equal masses, $\langle C\rangle=0$ and
$\langle C^2\rangle=A_{B,K}/15$. One may feed $8d_+-9d_-$ on the same clock through [IU-2](UNCERTAINTY.md). Neither the score nor a digit histogram is a gate input. Keeping the untransformed index on an external copy would destroy the signal.

Use IR-2, with $V=\kappa(\chi'^2+Q^\Phi_{uu})/2$, $0<c=\kappa\ell^2/2<1/4$ and $\chi=\ell\log u$ on $u\ge1$. On $u=2B(1+s)$, $0\le s\le1$, prepare, turn, reverse and unprepare. Take a fixed smooth $f$ supported inside $(1/4,3/4)$ with $f'=1$ on $J=[5/16,7/16]$. For example multiply $s$ by a smooth cutoff identically one on a neighborhood of $J$. Choose

$$
x(s)=8\pi\sqrt{30/\kappa}\, M_j f(s) .
$$

Use the IR-1 bounded-speed preparation before $1/4$ and its reverse after $3/4$ with fixed smooth timing. The shell has already been acquired. The cyclic branch has gain one. The clock keeps running, including through the measurement. The amplitude $M_j$ is a growing, declared angular excursion. The next shell starts with the same apparatus ray. We never reset the Jacobi field.

## IW-2 · The count with error at most two

For any nontrivial real transverse solution $R''+VR=0$, let $N_j$ count its distinct zeros in the half-open image of $J$ (omit the right endpoint). Count one transverse scale, even though the isotropic geometry has two transverse directions. On this interval

$$
R_{ss}+\left[(8\pi M_j)^2 A_{B,K}+\frac{c}{(1+s)^2}\right]R=0 .
$$

For an equation $y''+q(s)y=0$ at a constant comparison frequency $\omega>0$ put $(y,y'/\omega)=r(\sin\theta,\cos\theta)$. The pair never vanishes by uniqueness. Differentiation gives
$\theta'=\omega\cos^2\theta+(q/\omega)\sin^2\theta$. Thus $q\ge\omega^2$ gives at least $\omega |J|/\pi-1$ zeros, and $0\le q\le\omega^2$ gives at most $\omega |J|/\pi+1$. This counts crossings of $\pi\mathbb Z$ for any incoming phase. With $|J|=1/8$, comparing to the two constants in the display (use the trivial lower bound if $A_{B,K}=0$) yields

$$
M_j\sqrt{A_{B,K}}-1\le N_j
\le M_j\sqrt{A_{B,K}}+1+\frac1{16\pi}.
$$

Consequently

$$
\boxed{\quad
\left|\frac{N_j}{M_j}-\sqrt{A_B}\right|
\le\frac{1+1/(16\pi)}{M_j}+\frac1{\sqrt B} .
\quad} \tag{1}
$$

For $M_j=\sqrt B/j$, $j\ge4$, the unscaled error is less than two. For the repository's literal seed,

$$
\pi\ \text{normal in base }16
\iff \mathrm{TARGET\ PS}
\iff N_j/M_j\longrightarrow0 .
$$

Indeed the [fixed-width proof](../../../docs/principia/PROOF_SPINE.md) and [dyadic lemma](MIRROR.md) give $A_B\to0$ exactly for normal completed orbits. For clarity, each primitive character has positive weight. The completed orbit differs from the readings by $O(B^{-2})$, and shifting finitely many clocks reduces every fixed nonzero character to a primitive one. Vanishing on dyadic shells gives Haar at dyadic prefix ends by geometric averaging. Intermediate prefix limits are invariant by telescoping and dominated by twice Haar, hence Haar by Fourier decay of their densities. The reverse uses prefix subtraction and summable weights. This argument applies also to changed seeds with their own completion. The masked signed sum can be negative and is never inserted as a variance.

## IW-3 · Schrödinger phase, Heisenberg uncertainty and an idler

In the [L7](../../2026-12-10/principia_luminis/OPTICS.md) transverse test mode set $m=\hbar=1$. The fixed-null-momentum Schrödinger generator is $(P^2+V X^2)/2$. Let $a,b$ solve the Jacobi equation from $u=1$ with respective data $(1,0),(0,1)$. The Heisenberg position is $X_H=aX+bP$ and $ab'-a'b=1$. With the initial oscillator vacuum and first excitation,

$$
p(u)=\sqrt2\,\langle0|X_H(u)|1\rangle=a-ib,\qquad
\Delta_0 X_H^2=\tfrac12|p|^2,\qquad
-\partial_u\arg p=\frac{1}{|p|^2}.
$$

The last equality follows from the Wronskian, the same determinant preserving $[X_H,P_H]=i$. The phase is continuous and unwrapped, even through a focus. Every real $R$ is a fixed nonzero real projection of this complex solution. Its zeros occur once per half-turn. Therefore on the measurement interval $J_j$ in affine time,

$$
\boxed{\quad
\left|N_j-\frac1{2\pi}\int_{J_j}\frac{du}{\Delta_0 X_H(u)^2}\right|\le1.
\quad} \tag{2}
$$

One can replace $N_j$ in the equivalence by the integral divided by $2\pi$. Generalization to **any fixed initial probe covariance** $\Sigma>0$ with finite entries is exact up to the same counting error. Replace the prefactor $1/(2\pi)$ by $\sqrt{\det\Sigma}/\pi$ and take the corresponding variance. Indeed $(a,b)\Sigma^{1/2}$ has squared length $\Delta_\Sigma X_H^2$ and determinant against its derivative $\sqrt{\det\Sigma}$. The angle is monotone and every $R$ is still a constant projection. Common finite squeezing or thermal noise changes this calibration. A time-varying unknown covariance is outside the theorem.

For the retained idler of L7, $|\Omega\rangle=(|00\rangle+|11\rangle)/\sqrt2$, the pair of cross correlations gives $2(\langle X_H Y\rangle+i\langle X_H P_Y\rangle)=a-ib$. Either this joint measurement or the vacuum variance history supplies the rotation. The idler by itself is constant. Dephasing this pair kills that cross signal while the local variance law with its own initial covariance remains valid. The law is no entanglement witness or wormhole criterion. Endpoint phases modulo $2\pi$ can alias arbitrarily many crossings. Resolving the path can require many copies, high precision and a stable clock.

## IW-4 · How much can a finite affine budget resolve?

On the entire window the bounded preparation and $A_{B,K}\le15$ give $(2B)^2 V\le C(1+M_j^2)$, for a constant fixed by the profile and action. Thus $\int_1^\infty V\,du<\infty$ on **every tape**. The same smooth extension and geodesic completeness proof as IR-2 applies. For the changed seed $-\pi/16$, $A_B\to15$, so $N_j/M_j\to\sqrt{15}$ even with finite integrated null stress, zero turn mean and an exact return. This is a per-ray quantity. The fronts have infinite transverse extent.

There is a converse resource limit for **any** continuous $V\ge0$ in this scalar Jacobi equation. On a gap of length $d$ between consecutive zeros, let $H$ be the peak absolute amplitude and $t$ its distance from the left zero. Integration by parts and Cauchy–Schwarz on the two sides give the [classical Lyapunov estimate](https://www.sciencedirect.com/science/article/abs/pii/S0096300310000238)
$$
H^2\int V\ge\int (R')^2\ge H^2(1/t+1/(d-t))\ge4H^2/d.
$$
The gaps lie in a window of length at most $2B$, so $\int_{2B}^{4B}V\,du\ge 2(N_j-1)_+^2/B$. Finite integrated stress implies $\sum N_j^2/B<\infty$. In particular any apparatus promising counts comparable to $M_j$ on a lock must satisfy the square-summability condition above. The construction attains **every** such divergent schedule, including $M_j=\sqrt B/j$, up to bounded additive errors. The bound concerns the count itself. It does not limit other kinds of phase measurements.

This experiment prices the apparatus ray and the logarithmic clock only. If another nonnegative load $V_{\rm extra}$ is present on $J_j$, a sufficient robustness condition is $\sup_{J_j}(2B)^2V_{\rm extra}=o(M_j^2)$ by the same constant comparison. Even a large controller load **outside** the measured interval can change the incoming phase but cannot change (1) beyond the given error. It can invalidate the finite integrated budget. See [IC-3](RECIPROCAL.md). The two questions are distinct.

**Next falsifier.** On authentic zero-seeded shells bound the actual distant-pair excess above by $o(1)$, or find a fixed positive limsup. The [integer census](CENSUS.md) tests finite claims only. A proof of global regularity or low cost without the normalized winding estimate cannot settle the arithmetic.
