# What runs away inside a finite shell?

**Steelman.** A finite list of exterior readings can retain a coherent, unbounded interior spectrum. Test the time cost of repeatedly asking whether the whole paired state has returned. Distinguish an atomic singularity from a statistical bias and keep the phase reference, all unsuccessful clock labels and the amplitude.

**Verdict.** At a fixed shell the ordinary translation and the free Schrödinger evolution have different short-time laws. Changing the rate at which spectral support is opened changes the answer to the repeated question. On a growing selected orbit, persistence of bias forces almost complete loss of survival on a positive proportion of a specific ladder of experiments. The order of limits matters. These are mathematical tests of a specified preparation.

## II-1 · A linear cusp with an exact coefficient

Take the signed-frequency pair in [IG-1](GEOMETRY.md) with $s=x=\theta=0$. For a probability $\mu$ on a finite list set

$$
a_k=\mathbf1_{16\nmid k}|\widehat\mu(k)|^2,\qquad
p_k=\frac{a_k}{\pi^2 k^2}\ (k>0),\qquad
Z_L=\sum_{k\le L}p_k,\quad p_0=1-Z_L\ge5/6 .
$$

Here $p_0$ collects all unmarked branches, including the vacuum. They are stationary in this experiment. For known unequal masses $w_i$, prepare $|r\rangle=\sum_i\sqrt{w_i}|i\rangle$ instead of a uniform index and use the inverse of that preparation in place of the clock DFT. The zero port then gives the weighted Fourier coefficient. The two signs in mode $k$ carry mass $p_k/2$ each. Real weights and matched signs are essential. No gate requires a numerical value of $Z_L$ as an input. The [full clock transform](GEOMETRY.md) supplies the weights. With $K$ the signed mode index on the marked register and zero elsewhere, define at $L=\infty$

$$
C(u)=\langle\Psi|e^{-2\pi i uK}|\Psi\rangle
=1-\sum_{k\ge1}p_k(1-\cos(2\pi ku)).
$$

Let $T x=16x\bmod1$, $P\mu$ the mean of the sixteen translates by $j/16$, $d(\mu)=\sum_x\mu(\{x\})^2$ and

$$
\alpha=d(\mu)-d(T_*\mu)/16
=\sum_x|(\mu-P\mu)(\{x\})|^2 .
$$

Indeed $P$ averages masses within each fiber and is the orthogonal projection onto constant vectors there. If the sites lie in an odd grid then $\alpha=15d(\mu)/16>0$. A complete uniform sixteen-grid gives $\alpha=0$, though its total mass is one. For **every** finite cloud,

$$
\boxed{C(u)=1-\alpha |u|\quad\text{for all sufficiently small }|u|.}
$$

**Proof.** Use the [Bernoulli Fourier identity](https://dlmf.nist.gov/24.8) in the [CVL-03 projection](../../2026-12-10/principia_circuitus_vacui/THEOREMS.md). With $B_2(t)=t^2-t+1/6$ let $D(v)=B_2(\{v\})-16^{-2}B_2(\{16v\})$. Then $1-C(u)$ is the double average of $D(x-y)-D(x-y+u)$. The second derivatives cancel on each linearity interval. The term $B_2$ has a derivative jump $-2$ at zero, and the subtracted term contributes $+2/16$ on the sixteen-grid. Symmetrizing $u,-u$ leaves precisely the stated coefficient until a new kink is crossed. For a common odd denominator $Q$, $|u|\le1/(16Q)$ always works. Equivalently, the residue mean of $a_k$ over $16Q$ indices is $\alpha$ by finite Fourier orthogonality. The value $D(0)=(1-16^{-2})/6$ inherits $1/6=\zeta(2)/\pi^2=-2\zeta(-1)$ via [DLMF §25.6](https://dlmf.nist.gov/25.6). The slope instead measures squared atomic mass in the projected source.

[Interioris IT-02](https://github.com/femboy2112/SUCC/blob/d03cda27656a4f357dfdbef1a32990fbf799df72/research/2026-12-11/principia_interioris/CONTACTS.md) already gives the odd-grid contact law by a jump count. This derives the same coefficient by a kernel calculation and extends it to colliding fibers and general measures. The distinction in IT-01 matters. An exactly specified atomic source can determine its entire infinite harmonic tail even with zero remaining interior Dirichlet error. Unbounded support alone neither certifies independent hidden variables nor assigns a temperature.

The unbounded tangent has a direct operational meaning. The squared Hilbert chord is $2\alpha|u|$, so the continuous orbit is not differentiable at zero for $\alpha>0$. Dividing a nontrivial interval into $m$ pieces gives length growing as $\sqrt{m}$ even for projective distance, by the small-step overlap. This does not contradict [IG-4](GEOMETRY.md) finite distance in the filter direction. At each finite cutoff the tangent is smooth. Cancellation of opposite signed means in a symmetric cutoff does not define a finite absolute momentum in the uncut pair.

After $N$ equal translations with total displacement $u$, project back onto the prepared joint ray after every step. The all-success probability is $|C(u/N)|^{2N}\to e^{-2\alpha|u|}$. A fixed cutoff first gives limit one. If only the normalized, marked two-sign sector is used, $\alpha$ in the uncut formula is replaced by $\alpha/Z_\infty$ when $Z_\infty>0$. This change of conditioning is experimentally substantial.

**General measure check.** For any circle probability the right derivative of $1-C(u)$ at zero still equals $\alpha$. Apply dominated convergence to the symmetric difference quotient of the Lipschitz kernel. Only exact coincidences in $x-y$ or $16(x-y)$ contribute. In particular a diffuse biased stationary measure, for instance the radix coding of independent digits with positive unequal probabilities, also freezes under translation. Its fixed words have the stipulated product frequencies and every singleton has mass zero. A trivial translation loss in the limit cannot certify Haar.

## II-2 · The free Hamiltonian and the cutoff transition

Use units with $\hbar=1$ and $H=K^2$, the free circle Hamiltonian divided by $2\pi^2$ on the marked modes. Write

$$
A_L(t)=\langle\Psi|e^{-itH}|\Psi\rangle
=1-\sum_{k\le L}p_k(1-e^{-itk^2}),\qquad
S_{N,L}=|A_L(1/N)|^{2N}.
$$

The same Born probability follows by Heisenberg transport of the return projector. Successful projection resets the ray up to phase, so the conditional probabilities multiply. This is an ideal rank-one measurement of the full state, implementable abstractly at finite cutoff by reversing the known preparation and testing the blank labels. Resource, spacetime locality and recording assumptions are separate. For the classical Zeno product background see [Facchi and Ligabò](https://home.ba.infn.it/~facchi/papers/146%20Zenolimit.pdf). Here the calculation is direct.

Fix a finite odd cloud, with no distinctness requirement after grouping. As $N\to\infty$,

| Spectral cutoff | Limit of $S_{N,L}$ |
|---|---|
| $L/N^{1/3}\to0$ | $1$ |
| $L/N^{1/3}\to\ell\in(0,\infty)$ | $\exp[-\alpha\ell^3/(3\pi^2)]$ |
| $L/N^{1/3}\to\infty$, including uncut | $0$ |

**Proof.** Let $X$ and $X'$ independently take values $k^2$ with probabilities $p_k$, including zero. For any $t$,

$$
2p_0\sum_{k>0}p_k(1-\cos(tk^2))
\le 1-|A_L(t)|^2=\mathbb E[1-\cos(t(X-X'))]
\le2\sum_{k>0}p_k(1-\cos(tk^2)).\tag{3}
$$

Keep the terms with exactly one zero for the lower bound. The upper bound drops $|1-A_L|^2$. At $L=o(\sqrt N)$ the middle expression at $t=1/N$ is $\mathrm{Var}(X)N^{-2}(1+O(L^4/N^2))$ by the uniform cosine remainder. For $L\to\infty$, periodic summation gives $\mathbb E X^2=\alpha L^3/(3\pi^2)+O_\mu(L^2)$ and $\mathbb E X=O(L)$. For bounded $L$ the variance is bounded. This proves the first two rows. In the third row restrict the lower bound to $k\le m=\min(L,\lfloor\sqrt N\rfloor)$. Use $1-\cos v\ge v^2/4$ on $[0,1]$. Then $N(1-|A_L|^2)\gg_\mu m^3/N\to\infty$.

More precisely, if $L/\sqrt N\to c\in(0,\infty]$ then

$$
-\log S_{N,L}\ \sim\ \frac{2\alpha}{\pi^2}\sqrt N
\int_0^c\frac{1-\cos(v^2)}{v^2}\,dv .
$$

Indeed $|1-A_L(1/N)|=O(N^{-1/2})$ by splitting at $\sqrt N$. The remaining real part is a Riemann sum on each residue class of $16Q$, using the continuous integrand at zero and the tail bound $2/v^2$. The log expansion and square term cost $O(1)$ in the exponent. At infinity the integral is $\sqrt{\pi/2}$ by integration by parts and the [Fresnel integral](https://dlmf.nist.gov/7.2). This loss occurs even for a point lock.

**A simultaneous limit with the actual conductor.** For odd-grid shells take $Q_B$ a common odd denominator, $L_B/(16Q_B)\to\infty$, $L_B^2/N_B\to0$. Then

$$
-\log S_{N_B,L_B}=(1+o(1))\frac{\alpha_B L_B^3}{3\pi^2 N_B}.
$$

Indeed nonnegative $a_k$ with period $P=16Q_B$ and mean $\alpha_B$ have partial sum error at most $P\alpha_B$, even when $\alpha_B$ is small. Summation by parts gives relative error $O(P/L_B)$ on the weighted second moment. The squared mean is smaller by $O(\alpha_B/L_B)$. Taylor and log errors are uniform. For literal raw BBP records $\alpha_B=15/(16B)$ eventually by [IA-2](ARITHMETIC.md). Thus $N_B\sim L_B^3/B$ yields survival $\exp(-5/(16\pi^2))$. This extremely expensive, resolved limit measures atomic granularity. It makes the same prediction for every list of that many distinct odd-grid sites satisfying the schedule. No claim of Haar follows.

## II-3 · A free return test that does see bias

Here is the operational difference between running to arbitrarily fine support at a fixed exterior and testing a growing exterior. For $j\ge1$ use $N_j=4^j$ measurements over one time unit. Set $S_{B,j}=S_{N_j,L_j}$ on the original raw or cofactor source. Take $L_j=2^{j+1}$, or any larger cutoff including infinity. Use **equal chronological weights**. Then for any fixed threshold $0<\tau<1$,

$$
\boxed{\pi\text{ normal in base }16
\iff\limsup_{J\to\infty}\limsup_{B\to\infty}
\frac1J\#\{1\le j\le J:S_{B,j}<\tau\}=0.} \tag{4}
$$

Integer or dyadic shells work. More strongly, if a fixed bias survives on a subsequence, then on each such late shell a positive fraction of the first $J_B=\lfloor 4L\rfloor+\lceil\log_2 h\rceil$ trials have $S_{B,j}\le\exp(-c_1 e^{c_2 L})$, for **every** diverging depth $16^L\le B^2$ from IB-2. Here $h$ is the witnessing primitive harmonic, and the constants depend on the bias and the chosen threshold in IB-2. At maximal depth the same statement holds for the first $\lfloor 2\log_2 B\rfloor$ trials, since $4L=2\log_2 B+O(1)$ and $h$ is fixed.

**Proof.** Normality gives $Z_\infty(B)\to0$ by fixed-mode convergence and the summable tail. For each fixed $j$, (3) then gives $S_{B,j}\to1$. Conversely nonnormality yields some $h\ge1$, $16\nmid h$, and infinitely many biased shells by [IB-3](BANDS.md). Put $j=4d+\lceil\log_2 h\rceil$. Each $k\in\mathcal K_d$ has $7/15\le |k|/2^j\le16/15$ and is retained. Thus with $c_0=\min_{7/15\le v\le16/15}(1-\cos v^2)/v^2>0$, the lower side of (3) yields

$$
-\log S_{B,j}\ \ge\ N_j(1-|A_{L_j}(1/N_j)|^2)
\ \ge\ \frac{5 c_0}{3\pi^2} E_d.
$$

Distinct absolute frequencies were checked in IB-1. This proves the moving conclusion by IB-2. For the ordered limits in (4), take an arbitrarily large **fixed** $L$ first, then $B$ arbitrarily large on the biased subsequence. Inequality (1) in IB-1 still has $R\ge r$ for all sufficiently large fixed $L$ and sufficiently late biased shells since the two transport errors vanish and the fair tail decays. This yields a positive lower fraction for arbitrarily large fixed $J$ in the inner limsup. The proof applies equally to an invariant non-Haar probability, without any atomic assumption.

**Hostile cases and cost.** Taking $j\to\infty$ first always kills survival for every fixed finite odd cloud by II-2. At the single moving depth, a vanishing fraction of failed trials suffices for normality, but the converse fails by the zero-patch example in IB-3 and the same lower bound (3). Restrict to $L/3\le d\le L/2$ to keep the raw or snapped error per coefficient at $O(1/B)$, as in [IR-4](RAIL.md). The ordered criterion does not require rate-uniform normality. The largest finite experiment at $j\sim2\log_2 B$ uses order $B^4$ projections and a bank of order $B^2$ modes, plus arithmetic access, inverse preparation, phase stability, repeated readout and storage of the outcomes. The entire ladder can instead be evaluated as a mathematical statistic. No native energy allowance or ability to perform these interventions on one cofinal observer trajectory has been established.

**A sparse alternative.** For a fixed $h,d$, drive only the absolute modes in $\mathcal K_d(h)$ and choose $N=(h16^d)^2$. Now (3) sandwiches $-\log S$ between fixed positive multiples of $E_d$. For the upper bound use $|A|\ge 2p_0-1\ge2/3$, so $-\log |A|^2\le (9/4)(1-|A|^2)$, and the continuous factor $(1-\cos v^2)/v^2$ stays bounded above and away from zero on $[14/15,16/15]$. This restriction matters. The full bank can carry diagonal mass of order $2^j/B$ even under seed averaging. The sparse bank has total diagonal $o(1)$ at the proposed depth. [IR-4](RAIL.md) proves summability for almost every shifted seed, and no averaging is allowed at the actual selected seed.

**Next discriminator.** An independent upper bound forcing a vanishing fraction of failed trials along this moving ladder would rule out persistent bias. A mere upper bound on translation loss, control of the atomic slope, or a finite verified collection of high survival probabilities cannot do that. The same distinction enters [the stress estimate](GEOMETRY.md) through the positive term $M_2$ and the signed phase curvature.
