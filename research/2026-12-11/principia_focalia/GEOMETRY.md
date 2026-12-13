# A paired Green field with an explicit cost for changing resolution

**Scope.** IG-1 through IG-5 are local mathematical proofs for specified instruments. The spacetime is classical. The register pair lives at one event, the two factors can have distinct access rules, and the action does not posit a direct coupling across spacelike separation. No wormhole topology, physical Planck constant, native preparation or selected cancellation is inferred.

The question is whether a fixed finite exterior leaves a dynamical interior. Keep every clock port, including failures. The field cost of changing resolution then has an exactly calculable part that even the best separate operations on the two observers cannot supply. The field cost of rotating the successful port retains the **unnormalized** arithmetic signal. These are different experiments.

**Provenance.** The [source and selected criterion](../../../docs/principia/PROOF_SPINE.md) are Main XXVIII, base `129234ac`. This extends [IN-07, PR 870](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/SOURCE.md), [IN-03/04](https://github.com/femboy2112/SUCC/blob/717610682d2aab1f63a4b139eddc6d8ef7b02186/research/2026-12-11/principia_incertitudinis/GEOMETRY.md), [DY-03/04](https://github.com/femboy2112/SUCC/blob/354b464a8d806a4deac9db1a2574949e96b0d2a3/research/2026-12-11/principia_dyadis/INTERACTION.md) and [AN-02/04](https://github.com/femboy2112/SUCC/blob/8e1ca57e439e364bb8ead56323f430699832367a/research/2026-12-11/principia_angustiae/THEOREMS.md). The filter replaces the real-line dilation in IN-03. No exact affine dilation of the circle lattice is assumed.

## IG-1. An isometry with the full source-dependent Green signal

Take the actual shell of $B$ records $y_j=v_{B+j}$, $0\le j<B$, or the raw $y_j=\{U_{B+j}\}$ throughout. Here $U_0=0$, $U_n=16U_{n-1}+4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$, $v_n=\lfloor H_n\{U_n\}\rfloor/H_n$, $H_n=\mathrm{lcm}(3,1,3,5,\ldots,2n-1)$. The fixed-cloud calculations also allow arbitrary lists on a common odd grid. Use $k\ge1$, $16\nmid k$, $k\le L$, $s\ge0$. Write $\sum_k$ for this bank. An infinite bank requires $s>0$ for differentiated formulas. Put

$$
c_{k\ell}=B^{-1}\sum_{j=0}^{B-1}e^{-2\pi i(k y_j+j\ell/B)},\quad
w_k=\frac{e^{-2sk}}{\pi^2 k^2},\quad
M_r=\sum_k k^r w_k|c_{k0}|^2,\quad
D_r=\sum_k k^r w_k.
$$

The selected power is $Z=M_0$, the whole bank has weight $D_0\le1/6$, and $\sum_\ell|c_{k\ell}|^2=1$ by orthogonality. For each $a=(\sigma,k,\ell)$, $\sigma=\pm1$, pair it with $\bar a=(-\sigma,k,-\ell\bmod B)$. Use $c^+_{k\ell}=c_{k\ell}$ and $c^-_{k\ell}=\overline{c_{k\ell}}$ in those matched labels. $x,\theta$ are angles in radians. With a separate vacuum label $o$ define

$$
|\Psi\rangle=\sqrt{1-D_0}|o,o\rangle+
\sum_{\sigma,k,\ell}\sqrt{w_k/2}\ c^\sigma_{k\ell}\,
e^{i\sigma(\theta+kx)\mathbf1_{\ell=0}}|a\rangle_S|\bar a\rangle_F .
$$

Preparation at finite cutoff requires known spectral weights, a uniform record index, controlled signed phase from the authenticated $y_j$, and a signed Fourier transform on the record index. Copy the resulting **basis label** reversibly into a blank conjugate register and apply the marked phases on one wing. Data workspaces have to be uncomputed. Orthogonality of the copied labels proves the isometry. There is no postselection, cloning of unknown rays, or need to supply $Z$ in advance. These are ideal gates with paid input access. Retaining an independent copy of the original index before the clock Fourier transform would suppress the required interference.

The zero clock port excluding $o$ has probability $Z$. Its two signs have equal mass and opposite phases. Either reduced density is diagonal with the same spectrum, independent of $x,\theta$. Yet the joint overlap under a pure phase shift $t$ is $1-Z+Z\cos t$. For a $\pi$ shift it is $1-2Z$. This is a phase-sensitive measurement missed by both marginal spectra.

**Comparison with [Curvaturae CV-01/02](https://github.com/femboy2112/SUCC/blob/ece554edb9102be76a539e2c1cdfd44ca6de1734/research/2026-12-11/principia_curvaturae/README.md).** Its Green branch has $S_0=Z/2$ in these conventions and a subsequently normalized reference. Here unused ports stay explicit. The positive angular metric coefficient at $d\theta=ds=0$ is $M_2$, and
$$
4\int_0^\infty s M_2(s)\,ds= Z(0).
$$
Integrate each nonnegative term using $4\int_0^\infty s k^2e^{-2ks}ds=1$. Thus a weighted integral of the unconditioned angular response returns the Green mass itself, whereas the CV-01 normalized metric integral returns $\log(1+Z(0)/2)$. Both are exact for their respective preparations. High pointwise curvature or metric growth can coexist with finite weighted response.

## IG-2. Exact quantum metric and the least joint generator

Use the positive chart $Z>0$ with at least two distinct occupied successful frequencies. Define

$$
\beta=M_1/Z,\qquad V=M_2/Z-\beta^2,\qquad
M=ZV,\qquad W=D_2+D_1^2/(1-D_0),\qquad
\eta=d\theta+\beta\,dx.
$$

The two signs cancel the total Berry form $-i\langle\Psi|d\Psi\rangle$. Differentiate the nonvacuum amplitudes in $s$ to get $-k$ times each amplitude, and the vacuum amplitude to get $D_1/\sqrt{1-D_0}$. The phase tangents are imaginary multiples of the same coefficients. Consequently the real projected Gram metric in the convention without a factor four is

$$
h=W\,ds^2+M\,dx^2+Z\eta^2,\qquad
\beta'=-2V,\qquad d\eta=-2V\,ds\wedge dx .
$$

Here $\eta$ is the conditional positive-sign phase connection on the marked port. The opposite sign has $-\eta$. The entire pair has zero Berry curvature. The connection $\eta$ still enters the full metric. $4W$ is also the classical Fisher information in either full Schmidt label distribution for varying $s$, by differentiating the squared amplitudes on their support. The coefficient $W$ includes all failed ports. Dropping them would change the geometry.

For any differentiable finite-bank path use $\hbar=1$ in declared action units, $\rho=|\Psi\rangle\langle\Psi|$. On the S labels let $A$ have entries $k$ and vacuum entry $-D_1/(1-D_0)$, and let $C$ have entries $\sigma(\dot\theta+k\dot x)\mathbf1_{\ell=0}$ and vacuum entry zero. Tensor each with identity. Then

$$
H=-C-i\dot s[A,\rho],\qquad
i|\dot\Psi\rangle=H|\Psi\rangle,\quad
\langle H\rangle=0,\quad
\operatorname{Var}(H)=h(\dot\Phi,\dot\Phi),\quad \Phi=(s,x,\theta).
$$

Indeed $\langle A\rangle=\langle C\rangle=0$, $[A,\rho]|\Psi\rangle=A|\Psi\rangle$, and the real cross term vanishes. This is a Hermitian lift of a given field path. With its unitary $i\dot U=HU$, $d(U^*OU)/dt=U^*(\dot O+i[H,O])U$. No external Hamiltonian selecting that path has been derived.

**Minimum joint cost.** For any Hermitian $H'$ producing this ray velocity, allowing any common phase,

$$
\inf_{K_S,K_F\ \mathrm{Hermitian}}
\|(H'-K_S\otimes I-I\otimes K_F)|\Psi\rangle\|^2=W\dot s^2 .
$$

To see the lower bound, project onto the matched labels including the vacuum. Separate generators can only multiply each matched coefficient there by the sum of two real diagonal entries. The relative imaginary tangent in $H'|\Psi\rangle$ from $-i\dot s A$ survives, with squared norm $W\dot s^2$. Subtracting $-C$ and the common phase attains it. The interaction in the displayed lift has rank at most two. An independent positive result for $\dot s=0$ is exact local generation of both angular changes. Thus moving the filter has a strictly positive joint cost whenever $\dot s\ne0$, although every displayed mean generator vanishes. The norm is state-relative. It does not bound the total energy of a laboratory implementation or the time to synthesize the interaction from elementary local devices.

## IG-3. Reciprocal dynamics and an exact comparison at identical marginals

Choose the classical action with spacetime signature $(-+++)$, $\kappa>0$, zero cosmological constant and unit matter normalization,

$$
S=\int\sqrt{-g}\left[\frac{R_g}{2\kappa}-\frac12 g^{ij}Q_{ij}\right]d^4z,
\qquad Q_{ij}=h(\partial_i\Phi,\partial_j\Phi).
$$

Variation gives $\mathrm{Ric}_{ij}=\kappa Q_{ij}$ by trace reversal, $T=Q-g\,\mathrm{tr}_g Q/2$, and the wave map equation $\Box_g\Phi^A+\Gamma^A_{BC}(h)\nabla\Phi^B\cdot\nabla\Phi^C=0$. Metric compatibility gives $\nabla^iT_{ij}=0$ on solutions. The cyclic phase equation is $\nabla_i(Z\eta^i)=0$. In particular the filter equation includes the derivatives of *all* angular coefficients. This is a local classical matter target parameterized by entangled states. The Hermitian lift is internal transport along paths of this target. It is not a separately quantized stress tensor.

For any two tangent vectors $u,v$, expand the Gram determinant in the three coframe minors. Since $W\ge D_2\ge M_2\ge M$,

$$
\mathrm{Ric}_{uu}\mathrm{Ric}_{vv}-\mathrm{Ric}_{uv}^2
\ \ge\ \kappa^2 W M [(ds\wedge dx)_{uv}]^2
\ =\ \frac{\kappa^2 Z^2}{4}\frac{W}{M}[(d\eta)_{uv}]^2 .
$$

This bound is sharp for horizontal incoming data, $\eta_u=\eta_v=0$. For the plane-symmetric double-null system of DY-03, on the incoming $u$ axis vary $s$ alone with initial speed $a$, and on the $v$ axis vary $x$ with initial speed $b$ and $\theta_v=-\beta b$ at fixed $s$. The smooth positive target above admits the same local characteristic construction. In brief, with $g=-e^{2\lambda}du\,dv+r^2(dy^2+dz^2)$ take $\lambda=0$ on both axes and solve $r_{ii}=-\kappa r Q_{ii}/2$ there. The mixed equations are
$$
(r^2)_{uv}=0,\qquad D_u\Phi_v=-(r_u\Phi_v+r_v\Phi_u)/r,\qquad
\lambda_{uv}=r_u r_v/r^2-\kappa Q_{uv}/2.
$$
On a small positive rectangle the twice-integrated wave map right side is Lipschitz on a bounded $C^1$ ball with contraction constant $O(\Delta u+\Delta v+\Delta u\Delta v)$. Solve for the map, then integrate $\lambda$. The constraints $E_i=r_{ii}-2\lambda_i r_i+\kappa r Q_{ii}/2$ propagate by $\partial_v E_u=-r_v E_u/r$ and its exchange, using metric compatibility. At the corner the phase equation gives $\partial_u\eta_v+\partial_v\eta_u=0$, since both incoming components vanish there. The curl gives
$$
\partial_u\eta_v=-Vab,\qquad \partial_v\eta_u=Vab.
$$
Reversing one input reverses the response. Either missing input kills the mixed term. Neither the extent of this patch nor its optical calibration is uniform in the cutoff.

**An exact one-direction experiment.** Use $g=-2du\,dv+r(u)^2(dy^2+dz^2)$ with $r(0)=1$, $r'(0)=0$. Any smooth target path depending only on $u$ solves the wave map equation since $g^{uu}=0$ and the coefficients are independent of $v$. Only $\mathrm{Ric}_{uu}=-2r''/r$ survives. At fixed $s,x$ take $\theta=\omega u$ with nonzero fixed $\omega$. The opposite choice $\omega=0$ has exactly the same two reduced density histories. The first experiment has

$$
\mathrm{Ric}_{uu}=\kappa\omega^2 Z,\qquad
r=\cos(|\omega|\sqrt{\kappa Z/2}\,u),\qquad
u_* = \frac{\pi}{|\omega|\sqrt{2\kappa Z}}.
$$

The static control has $r=1$. The mark $u_*$ is the first focal time of this congruence, a zero of the Jacobi scale, with no assertion of curvature singularity. The solution is used for $0\le u<u_*$. A one-frequency or zero-port degeneracy can instead be treated directly by the one-field angular action with coefficient $Z$, taking $u_*=\infty$ when $Z=0$. Time here is the common affine coordinate of the crossing rays. Retiming each paired launch arbitrarily would destroy this comparison.

On the selected shells, for **any** $s_B\to0$, $L_B\to\infty$, $u_*(B)\to\infty$ iff $\pi$ is base-16 normal. Indeed $Z$ tends to zero exactly when all fixed primitive shell characters vanish. Each eventually retained weight tends to a strictly positive number and the tails are uniformly bounded by $1/(\pi^2 K)$ past $K$. Apply the [proof spine, §§3–4](../../../docs/principia/PROOF_SPINE.md) to transport to the completed orbit and the other modes. Even a common finite fixed $s>0$ works with $L_B\to\infty$. These are separate exact experiments compiled from the source, without a theorem that their focal times diverge. No free selection estimate or causal connection between distant observers follows.

## IG-4. A singular metric at finite distance

For a fixed finite odd-grid law let $d$ be the sum of squared masses after grouping equal sites. Write $c=15/(16\pi^2)$ and $N=\sum_{1\le k\le L}e^{-2sk}$ over **all** positive integers up to the cutoff. As $s\to0$, $L\to\infty$ in any order or jointly,

$$
D_2=cN+O(1),\qquad M_2=cdN+O_{\mu}(1),\qquad
D_1,M_1=O(1+\log N),\qquad
\frac{M}{W}\to d .
$$

For the first two statements use periodicity of $\mathbf1_{16\nmid k}$ and $\mathbf1_{16\nmid k}|c_{k0}|^2$. Their means are $15/16$ and $15d/16$ by finite Fourier orthogonality and coprimality of the common grid denominator to 16. Summation against decreasing $e^{-2sk}$ costs at most a bounded partial-sum error. Split the first moments at $\lfloor N\rfloor$ to bound the high part by a constant. The fixed law has $Z\to Z_0>0$ by the positive periodic mean. Subtracting $M_1^2/Z$ and adding $D_1^2/(1-D_0)$ leave the leading terms unchanged. Thus the horizontal translation stress relative to the filter stress records the collision mass, including for a completely locked cloud where $d=1$. For $B$ distinct points this ratio tends to $1/B$. The periodic error depends on the cloud.

In the infinite filtered bank $N=(e^{2s}-1)^{-1}$. The remaining distance on a radial path is $z(s)=\int_0^s\sqrt{W(t)}\,dt\sim\sqrt{2cs}$. The naked pair has a well-defined Hilbert limit by dominated convergence. A unit-speed path $z(s(u))=z(s_0)-u$ at fixed $x,\theta$ has unit joint squared cost and $r(u)=\cos(\sqrt{\kappa/2}\,u)$, reaching the metric boundary before focusing for sufficiently small $s_0$. The target solution is claimed only up to that boundary. In contrast, a nonzero constant $ds/du$ to zero has logarithmically divergent integrated $Q_{uu}$ since $W\sim c/(2s)$. Changing resolution at fixed speed in $s$ and at fixed speed in the state metric makes different predictions. The infinite positive mode moment by itself does not put the state at infinite distance.

## IG-5. Persistent arithmetic bias can be invisible to signed phase curvature

**Joint-limit theorem.** Suppose a subsequence of actual shells has $Z(B,s_B,L_B)\ge\delta>0$ with $L_B\to\infty$, $0\le s_B\le\epsilon_B\to0$. Then uniformly over $0\le s\le\epsilon_B$ at these cutoffs,

$$
Z\ge\delta/2\ \text{eventually},\qquad M_2\to\infty,\qquad
M/M_2\to1,\qquad \beta/\sqrt M\to0.
$$

For $L=\infty$ take $s>0$. The first assertion follows by truncating the summable $k^{-2}$ majorant uniformly. If $M_2$ stayed bounded on any further sequence of filter choices, extract a weak limit $\mu$ of the shell laws. It is invariant for $T:y\mapsto16y$ since the completed orbit telescopes up to two endpoints and the selected transport errors vanish. Its primitive coefficients are square summable by the finite partial-sum bounds, while its primitive Green mass is at least $\delta/2$.

Let $\mathcal L^*$ lift each point uniformly to its sixteen inverse branches. The Fourier coefficients of $\mu-\mathcal L^*\mu$ are exactly the primitive ones, by invariance. Square summability makes this difference absolutely continuous by the Fourier $L^2$ isometry and uniqueness of Fourier coefficients of finite measures. The lift preserves both absolutely continuous and singular measures, since it is a finite average of affine branch pushes. The singular part $\sigma$ of $\mu$ thus satisfies $\sigma=\mathcal L^*\sigma$. Iterating the Fourier relation kills every nonzero coefficient, making $\sigma$ a multiple of Haar, hence zero by singularity. An absolutely continuous invariant $\mu$ is Haar, by $\hat\mu(k)=\hat\mu(16^j k)$ and decay at infinity. This contradicts positive primitive mass. Finally, for fixed $K$, Cauchy–Schwarz on the tail gives $M_1\le D_1^{(\le K)}+\sqrt{M_2/(\pi^2 K)}$. First send $B$ to infinity and then $K$ to infinity. This proves $M_1/\sqrt{M_2}\to0$ and the assertions.

On any fixed calibrated double-null rectangle with fields in this filter band, let $E_B=\int(Q_{uu}+Q_{vv})\,du\,dv$ and let $\chi$ be a smooth compactly supported real test. Integration by parts, $d\eta=d(\beta dx)$ and $M(x_u^2+x_v^2)\le Q_{uu}+Q_{vv}$ give

$$
\left|\int\chi\,d\eta\right|\le
\sup_s\frac{\beta}{\sqrt M}\,\|\nabla\chi\|_2\sqrt{E_B}.
$$

Thus bounded stress implies weak disappearance of this signed curvature **even on a hypothetical biased subsequence**. The same bound with the sup factor tending to zero holds for a fixed finite odd cloud by IG-4. A nonzero fixed signed response would instead force an unbounded stress integral. Local normalized curvature need not disappear in the fixed-cloud limit. On horizontal orthonormal inputs, $Z|d\eta|=2\sqrt{M/W}\to2\sqrt d$. A fixed integrated observable and a pointwise test with shrinking support ask different questions.

**Quantitative version from [IB-2](BANDS.md).** Put $R_B=\min(B^2,L_B,1/\epsilon_B)$ with $1/0=\infty$, and $D_*=(1-16^{-2})/6=85/512$. For every $0<a<\eta_0<\sqrt{\delta/D_*}$, a finite $K$ with $\eta_0^2D_*+1/(\pi^2K)<\delta$ leaves a uniform gap. Some primitive $h\le K$ has completed modulus at least $\eta_0$ eventually, by uniform transport on this finite list. Take depth $m=\lfloor\log_{16}(R_B/K)\rfloor$. All frequencies from the IB-2 banks have absolute value at most $R_B$ and attenuation $e^{-2s|k|}\ge e^{-2}$, and their absolute values are distinct. IB-2 gives the exponential lower bound already on the raw or cofactor coefficients. The finite list of $h$ permits uniform thresholds. Let $a$ increase to the endpoint after taking the lower logarithmic limit. Thus

$$
M_2\ge R_B^{\gamma-o(1)},\qquad
\gamma=I(\sqrt{\delta/D_*})/\log 16,\qquad
\sup_s\frac{\beta}{\sqrt M}\le R_B^{-\gamma/2+o(1)} .
$$

For the last bound split $M_1$ at $\lceil M_2\rceil$ to obtain $M_1=O(1+\log(1+M_2))$ and use eventual monotonicity of $(1+\log(1+t))/\sqrt t$. Consequently a nonvanishing fixed signed test in this chart would require $E_B\ge R_B^{\gamma-o(1)}$ along the biased sequence. This quantifies the sensitivity loss and supplies no upper estimate on the selected moments.

**Verdict and next probe.** The relative phase can react, the marginal histories can coincide, and the filter can encounter an unbounded momentum scale at finite state distance. An interpretation equating vanishing signed curvature alone with Haar has no discrimination against the fixed locked control. A decisive next test is an autonomous, phase-preserving common clock implementing the IG-3 angular readout with independently fixed affine scale and a proved cofinal geometric bound. Its weights, acquisition, uncomputation, stress and losses must be counted. The current launches have prescribed data. Neither a normality theorem nor a physical ER=EPR correspondence is claimed. The accompanying [finite checks](geometry_probe.py) test identities and controls, not the limits.
