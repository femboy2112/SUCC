# Reconstructing a marked quantum coupling from two curvature records

**Question.** Is there a choice of smooth finite quantum preparation in the actual PONTIS field for which joint *metric* observations identify the coupling left undetermined by every one-sided observation and the global mean stress? The answer is yes within a calibrated, finite code in the linear response of [QI-01](QUANTUM_NOISE_INFLUENCE.md). The result uses an explicit family of compact curvature tests. Its inverse recovers the mode density operator. Geometry, field dynamics and calibration are supplied inputs.

## RE-01 · The preparation and its blind observers — inherited PC results and extension

Use [PO-07–09](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md), [PC-01–06 at #915](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_QUANTUM_PHASE_NOISE.md) and QI-01–04. Choose $d$ real smooth radial profiles $u_i$ in each of two compact disjoint exterior half-collars on the common initial slice, orthonormal within each side in $L^2(dV_\Sigma)$. Each defines one canonical oscillator in the **same** massive KG field. With scales $\nu_i>0$, the complex KG mode $z_i$ has initial data
$$
 (z_i,n z_i)=(u_i/\sqrt{2\nu_i},-i\sqrt{\nu_i/2}\,u_i),
 \qquad \widehat\phi=\widehat\phi_\perp+
        \sum_{i,\text{side}}(z_i a_i+\bar z_i a_i^\dagger).
$$
Here $n$ on the static slice is future unit normal. Use future-directed time in each exterior. As in PC, reset this finite nondegenerate symplectic sector to a chosen density operator $\rho$ supported on
$\mathbb C^d\otimes\mathbb C^d$ (one quantum on each wing) and keep its symplectic complement in its HHI marginal in a product with the selected sector. This changes the initial HHI correlations. The Hadamard extension in PC-02 follows from finite-rank smooth modes and smooth partly smeared HHI contractions. A sharp sign twist on the entire opposite wedge would instead reverse its universal cross-horizon short-distance singularity and fail the Hadamard test of PO-08. No continuum wedge tensor factorization is used.

Compare any two such $\rho,\sigma$ with identical reduced density matrices. Entire wedge restrictions agree by locality of the finite projection and the common complement. All cross-wing two-linear expectations vanish by fixed particle counts, and every same-wing quadratic moment is fixed by its marginal. Therefore the global field one- and two-point functions agree even where the two families later overlap. This extends PC-03 to the full mixed one-per-wing sector. First-order mean metric response is identical for common data. Even the retarded stress polarization agrees for common free evolution by QI-03.

For a real scalar test $l$ in a single exterior, use the weak metric observable $O_l=\int l\mathcal C\,dV_g$ of QI-01. It has source representative $\kappa T(F_l)$. Its mode transition matrix without the factor $\kappa$ is
$$
 M(l)_{ij}=2\int l\,[\,\overline{n z_i}\,n z_j-b\mu^2\bar z_i z_j\,]\,dV_g .
$$
This is a Hermitian matrix. On one-particle states the mode quadratic is $M$ plus a scalar after compression. The pair creation and annihilation pieces have zero compression. For one left and one right test,
$$
 \boxed{\quad
 \frac{\operatorname{Cov}_\rho(O_l,O_r)-\operatorname{Cov}_\sigma(O_l,O_r)}{\kappa^2}
       =\operatorname{Tr}[(\rho-\sigma)M_L(l)\otimes M_R(r)] .\quad}
$$
Use symmetrized covariance of the induced linear observables. The two source tests are spacelike separated, so their stresses commute. In the difference, every term with a single wing's mode quadratic cancels by marginal equality. Products of the two mode-complement cross terms vanish by the zero cross-wing linear moment. Opposite-side modes vanish identically in each test region. This proves the identity by the PC-04 expansion with the new curvature representative. The smooth relative contrast is finite at fixed rank. No unbounded field was evaluated pointwise as an observable.

## RE-02 · Compact curvature tests span the Hermitian matrices — DISCLOSED, every finite rank

Choose the scales pairwise distinct on each side. For every unordered pair $i<j$, put two normalized real smooth radial bumps $f_{ij}^\pm$ in disjoint interior intervals, each with a nonzero constant plateau. Give each $i$ an additional private normalized bump $f_i$. Use disjoint supports throughout this finite list. In $u_i$ and $u_j$ put the same coefficient $\epsilon$ on $f_{ij}^+$ and coefficients $\epsilon,-\epsilon$ respectively on $f_{ij}^-$. Fill the remaining norm of each $u_i$ with $\sqrt{1-2(d-1)\epsilon^2}\,f_i$, taking $\epsilon$ positive and small. Opposite signs in the two patches give exact orthogonality. By finite propagation, sufficiently short open spacetime neighborhoods of a private plateau see one mode, and those of a plus plateau see exactly its designated pair. The construction is on the native spatial volume, including its nonconstant radial Jacobian.

Choose distinct scales all large enough that $\nu_i^2>\sup b\mu^2$ on these compact initial supports. At each private plateau the diagonal integrand is $u_i^2(\nu_i^2-b\mu^2)/\nu_i>0$ initially. Hence a positive bump test there gives a nonzero multiple of $|i\rangle\langle i|$. At a plus plateau put $u_i=u_j=u\ne0$. Write $m_{ij}$ for the integrand of $M_{ij}$ before $l\,dV_g$. The initial values are
$$
 m_{ij}(0)=\frac{u^2}{\sqrt{\nu_i\nu_j}}(\nu_i\nu_j-b\mu^2),\qquad
 n m_{ij}(0)=-i\frac{u^2}{\sqrt{\nu_i\nu_j}}
    (\nu_i-\nu_j)(1+b)\mu^2 .
$$
Indeed the static KG equation gives $n(n z_i)=-\mu^2 z_i$ on the plateau at the initial instant since the spatial derivatives there vanish. Also $n b=0$ in the background. Differentiating both factors gives the second formula. Its nonvanishing needs the actual positive mass, unequal scales and the sign $b>0$ proved from the native material functions.

Time reversal on each static wedge sends $z_i(t)$ to $\bar z_i(-t)$ with the same initial data. Thus the real part of $m_{ij}$ is even and its imaginary part odd. Small real even and odd time tests respectively give a nonzero real and a nonzero imaginary transition. Equivalently, if tests must be strictly to the future, take narrow positive bumps about two small distinct positive times on that plateau. The argument of $m_{ij}$ has nonzero initial derivative. Two point values are then real-linearly independent, and this property persists under sufficiently narrow smooth averaging. Remove the two diagonal entries using the private tests and invert the resulting real two-by-two matrix. We obtain exactly
$$
 X_{ij}=|i\rangle\langle j|+|j\rangle\langle i|,\qquad
 Y_{ij}=-i|i\rangle\langle j|+i|j\rangle\langle i|.
$$
All tests remain smooth and compact. Real linear combinations correspond to signed processing of observations. Neither positive-only readouts nor a rank-independent bound on inverse conditioning is claimed.

Consequently $d^2$ calibrated test combinations on each side suffice. Their $d^4$ cross entries with a reference preparation of the same known marginals (e.g. the product) determine $\rho$ uniquely. Explicitly the basis $B_i$ made of the diagonal units and $X_{ij},Y_{ij}$ divided by $\sqrt2$ on the off-diagonal elements is trace orthonormal. With tests realizing $B_i$, the covariance differences divided by $\kappa^2$ are the expansion coefficients of $\rho-\sigma$ in $B_i\otimes B_j$. Their squared Euclidean norm equals $\|\rho-\sigma\|_{\rm HS}^2$. The identity concerns calibrated covariances, not individual outcomes of a projective qubit measurement. It gives an injection from the quantum coupling into **joint curvature statistics** in the specified weak classical response. The inverse needs a trusted preparation sector, test normalization, repeated preparations and access to both records. No signal can be sent from one wedge to the other.

## RE-03 · Source phases, fidelity and an exact anchor ambiguity — DISCLOSED

Specialize to $|\Psi\rangle=\sum_i\sqrt{p_i}e^{i\theta_i}|i\rangle_L|i\rangle_R$ and the dephased reference $\sigma=\sum_i p_i|ii\rangle\langle ii|$. For each pair combine the normalized covariance differences for $X_{ij}\otimes X_{ij}$ and $X_{ij}\otimes Y_{ij}$ as real and imaginary parts. Using the *unscaled* $X,Y$ above gives
$$
 Z_{ij}=\frac{\Delta\operatorname{Cov}_{XX}+i\Delta\operatorname{Cov}_{XY}}{\kappa^2}
       =2\sqrt{p_ip_j}\,e^{i(\theta_j-\theta_i)} .
$$
Thus equal positive weights on two labels give a full oriented unit phasor. An even-time-only test on each wing misses the sign of this angle. For paired-support mixed states the same expression recovers $2\langle jj|\rho|ii\rangle$. Its partial transpose has the two eigenvalues $\pm |Z_{ij}|/2$ in $\operatorname{span}\{|ij\rangle,|ji\rangle\}$. Nonzero coherence proves entanglement in the trusted paired sector since every separable state's partial transpose is positive ([Peres](https://arxiv.org/abs/quant-ph/9604005)). For the larger one-per-wing sector use the full inversion before applying this witness. A dephased paired state is manifestly separable in the selected modes, regardless of the complement's correlations.

For the actual zero-seeded source let
$$
 U_0=0,\quad U_n=16U_{n-1}+
 \frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},\qquad \theta_n=2\pi U_n.
$$
The two-clock input of PC-04 gives $U_1\bmod1=2/15$ and $(U_2-U_1)\bmod1=106/819$. The oriented imaginary channel is positive with $\sin(2\pi\,106/819)\ge4(106/819)$ by concavity. The conjugate phase flips this channel, alignment gives $Z_{12}=1$, and dephasing gives zero. Replacing $U_0$ by $1/7$ changes the measured phase fraction by $240/7\bmod1=2/7$.

**How much of the seed is actually identified?** For unchanged forcing and a seed change $\delta$, a measured edge $i\to j$ acquires factor $\exp(2\pi i(16^j-16^i)\delta)$. Hence all measured edges agree exactly iff $\delta$ lies in $(1/g)\mathbb Z$ with $g$ the gcd of their positive clock differences in powers of 16, by Bézout. Even *every* edge among consecutive source labels $1,\ldots,N$, $N\ge2$, leaves $g=240$ since the first difference is 240 and all others are multiples. A change by $1/240$ passes every one of these tests while changing the initial seed and every later absolute phase. Including clock zero still leaves $g=15$. These are common-phase aliases of the code. Retain the literal anchor separately or add an independently fixed phase label and the seed clock itself. Neither the optimal covariance inverse nor a pure overlap authenticates a missing input record.

For two pure phase choices on the same distribution, the trace-orthonormal covariance distance in RE-02 gives
$$
 \|\rho-\rho'\|_{\rm HS}^2
 =2\left(1-\left|\sum_i p_i e^{i(\theta'_i-\theta_i)}\right|^2\right).
$$
For $\theta'_i-\theta_i=\tau a_i$, division by $2\tau^2$ and passage to zero gives $\operatorname{Var}_p a=\sum_{i<j}p_i p_j(a_i-a_j)^2$. This is the pure-state Fubini–Study form and one quarter of pure phase quantum Fisher information (differentiate the normalized ket and project out its own ray). It is also a complete graph Dirichlet form on labels. Thus a specific information geometry is recovered by a calibrated **covariance-space** metric. Its weights come from the code. There is no identification with pointwise spacetime distance or optimal classical Fisher information of a noisy detector. Uniform weights on longer BBP prefixes and the aligned reference merely re-express a selected exponential sum. No decay estimate follows.

## RE-04 · Countermodels and next probe

A single covariance cannot certify the mechanism. For example displace HHI by two smooth real radial solutions supported initially in the two wings, with amplitudes $\epsilon_L\sqrt{A},\epsilon_R\sqrt{B}$ where the signs are fair and independent of each other and of the nonnegative pair $(A,B)$. Compare laws with identical marginals, one with $A=B$ equally taking $0,2$, another independent, and another with $B=2-A$. Both global field two-point and mean stress are insensitive to the coupling of the squared amplitudes. The added cross covariance relative to independence equals $\operatorname{Cov}(A,B)$ times the two classical projected stresses, since the linear cross terms average to zero. The factors can be chosen nonzero using initial normal velocity and zero field. Scaling gives either sign and arbitrary magnitude for a single scalar contrast via classical preparation randomness, without encoding the finite paired quantum state. The HHI reference can itself be entangled. The trusted finite-sector inversion excludes this substitute by its input hypotheses, not by the sign of a bare correlation.

The response does not distinguish an unrecorded simultaneous change of oscillator phase convention and coefficients. Its orientation and calibration must accompany the record. Replacing the modes by pointlike or sharp wedge twists, taking unbounded rank without the PC-06 energy budget, or inserting a new polarization into Einstein's equations changes the theorem. The next discriminating test is a bound on the smallest singular value under **fixed** apparatus energy, aperture, bandwidth and repeated-trial budget, including the absolute common HHI noise and the effects of state-dependent gravitational feedback. The [probe](probes/verify_quantum_response.py) tests the finite exact algebra and anchor controls, not a laboratory measurement. No new causal connection, horizon topology or spacetime emergence from entanglement is implied.
