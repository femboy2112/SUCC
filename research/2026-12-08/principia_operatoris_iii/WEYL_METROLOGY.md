# What can an Oily–Macaroni endpoint observer measure?

The Oily–Macaroni law gives a sharp answer to a quantum estimation problem. For the positive square root of its rank-$r$ Gamma endpoint law, one endpoint measurement estimates an unknown dilation with the smallest variance that quantum theory allows for an unbiased one-copy estimate. The relative variance is $1/r$. A second result puts the dilation and a logarithmic phase probe on the same finite Weyl fibers as a twisted rotor. The clock character, sampling interval and boundary phase determine which rotor appears.

## The source, state and scale

For fixed mixed-lag depth $m$ with every lag sublinear in $n$, the normalized positive endpoint $Y_n=8n(1-t)$ converges in law to $Y\sim\mathrm{Gamma}(r,1)$ with shape $r=m+2$. This is the moving-tail result HG-05. Its proof concerns a positive integral representation of the tail. The estimates below belong to the limiting experiment. The [finite-clock calculation](AFFINE_SEAM.md) proves score convergence and gives the contribution of the first nonaffine term. [Oily–Macaroni source law](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/OILY_LAG.md)

Take $x=\log y$. The unitary map $U\colon L^2((0,\infty),dy)\to L^2(\mathbb R,dx)$ is $(Uu)(x)=e^{x/2}u(e^x)$. The factor $e^{x/2}$ supplies the Jacobian. The normalized positive square root of the endpoint density becomes

$$
 f_r(x)=\Gamma(r)^{-1/2}\exp\!\left(\frac{rx-e^x}{2}\right).
$$

The formulas in this note hold for real $r>0$. Integer $r\ge 2$ is the source case. Use $T_a f(x)=f(x-a)$, $Z_b f(x)=e^{ibx}f(x)$, and the complex inner product conjugate-linear in its first entry. Here $a=\log\lambda$ for the positive dilation factor $\lambda$, and $b$ is angular frequency per unit log endpoint. The self-adjoint generators are $D=-i\partial_x$ on $H^1(\mathbb R)$ and multiplication by $X=x$ on its maximal domain. Both unitaries preserve the norm. On smooth compactly supported functions $[X,D]=iI$, and on all of the space $Z_bT_a=e^{iab}T_aZ_b$.

## A single measured matrix coefficient

$$
 A_r(a,b)=\langle f_r,Z_bT_a f_r\rangle
 = e^{iab/2}\,\mathrm{sech}(a/2)^{r+ib}\frac{\Gamma(r+ib)}{\Gamma(r)} .
$$

Indeed the substitution $y=e^x$ leaves $e^{-ra/2}y^{r+ib-1}\exp[-(1+e^{-a})y/2]/\Gamma(r)$ under $dy$. Applying Euler's integral yields the formula, with the real logarithm used in the complex power of the positive hyperbolic secant. The $a=0$ section is the Mellin character of the endpoint law. The $b=0$ section is the overlap of two dilations. Reversing the operator order multiplies the coefficient by $e^{-iab}$. The relative phase is observable in the comparison of the two ordered matrix coefficients wherever the coefficient is nonzero. For this packet it is nonzero for every finite $a,b$. [Euler integral and nonvanishing of Gamma](https://dlmf.nist.gov/5.2)

## The oriented overlap is accessible on the original BBP kernel

Fix the positive integer lag list and put $W(t)=R(t)\prod_i(1-t^{8a_i})$, with native exponent $N=8n$. In the common coordinate $x_0=-\log t$, write $p_N(x_0)=Z_N^{-1}e^{-(N+1)x_0}W(e^{-x_0})$. The two observers of that same point record the log endpoints $\log(Nx_0)$ and $\log(N'x_0)$. With angular frequency $b$ define

$$
 C_{N,N'}(b)=\int_0^\infty (Nx_0)^{ib}\sqrt{p_N(x_0)p_{N'}(x_0)}\,dx_0 .
$$

Exchanging the reference clock gives an **exact** orientation law, $C_{N',N}(b)=(N'/N)^{ib}C_{N,N'}(b)$. This identity follows from a change of measurement units. At $b=0$ it returns the native Hellinger affinity. For $N'/N\to c>0$ and $N\to\infty$,

$$
 C_{N,N'}(b)\longrightarrow
 \left(\frac{2\sqrt c}{1+c}\right)^r
 \left(\frac2{1+c}\right)^{ib}\frac{\Gamma(r+ib)}{\Gamma(r)}
 =A_r(-\log c,b).
$$

To see this, use $y=Nx_0$ in all three integrals defining the normalized overlap. At the origin $e^{-x_0}W(e^{-x_0})\sim (\prod_i 8a_i)x_0^{r-1}$, and it is bounded by a constant times $x_0^{r-1}$ on the entire positive axis. The exponential rates in $y$ approach $1,c,(1+c)/2$. The mark $y^{ib}$ has modulus one. Dominated convergence followed by Euler integration gives the displayed limit. Increasing the native clock compresses the endpoint, fixing the minus sign in $A_r(-\log c,b)$. The finite identity compares two marks of the same preparation. The Weyl operator realization is exact for the limiting packet.

The replay integrates the original rational kernel $R(t)=(4-2t^3-t^4-t^5)/(16-t^8)$ in both clock orientations for three fixed lag lists, including the unmarked case and two signed nonzero frequencies. These marks retain the source clock labels. They carry the same information for seeds that share the forcing.

## Quantum benchmark I. Optimal single-copy scale estimation

The family $f_{r,a}=T_a f_r$ defines normalized pure states. Its ordinary endpoint distribution in the original variable is Gamma with shape $r$ and scale $\lambda=e^a$. The coordinate score for $a$ is $Y/\lambda-r$. The pure-state tangent is $(Y/\lambda-r)f_{r,a}/2$, orthogonal to the state. Therefore

$$
 F_Q(a)=4\big(\|\partial_a f\|^2-|\langle f,\partial_a f\rangle|^2\big)
       =r=F_{Y}(a),\qquad F_Q(\lambda)=F_Y(\lambda)=r/\lambda^2.
$$

For completeness, for any POVM with effects $E_i$, write $p_i=\langle f,E_i f\rangle$ and choose the state phase to make its tangent $g$ orthogonal to $f$ at the parameter of interest. Cauchy–Schwarz on $E_i^{1/2} f,E_i^{1/2}g$ gives $(\partial p_i)^2/p_i\le4\langle g,E_i g\rangle$ for $p_i>0$. Summation, or integration for a continuous measurement, gives $F_{\rm measurement}\le4\|g\|^2$ under the usual regularity assumptions. The explicit endpoint measurement attains the bound. The classical score identity and Cauchy–Schwarz then give $\mathrm{Var}(\widehat\lambda)\ge 1/F_Y(\lambda)$ for a regular unbiased estimate, with the analogous bound for every measurement. In this model

$$
 \widehat\lambda=Y/r,\qquad \mathbb E\widehat\lambda=\lambda,
 \qquad \frac{\mathrm{Var}(\widehat\lambda)}{\lambda^2}=\frac1r .
$$

Thus equality holds at every $\lambda>0$ for the same measurement and estimator. The limit $4[1-|A_r(a,0)|^2]/a^2\to r$ recovers the information from fidelity. The operational quantity $1/r$ refers to relative error in the dilation factor. The information for a rescaled parameter changes by the square Jacobian. [Braunstein and Caves, *Statistical distance and the geometry of quantum states* (1994)](https://doi.org/10.1103/PhysRevLett.72.3439)

**A phase-sensitive failure control.** Give the zero-scale amplitude phase $e^{ic e^x}$, and dilate that entire amplitude. At scale $\lambda$ the phase is $e^{icY/\lambda}$. The score of the endpoint distribution is unchanged. The component of the log-scale tangent orthogonal to the chirped state has multiplier $(1/2-ic)(Y/\lambda-r)$, so $F_Q(a)=r(1+4c^2)$, while $F_Y(a)=r$. At $r=3,c=1/2$ these are 6 and 3 respectively. The source probability law alone leaves this phase choice undetermined. A parameter-independent phase applied *after* dilation would give a different orbit and preserve the information.

### Discriminating adjacent native clocks

Does an endpoint reading also optimize a one-copy binary decision? Prepare either native clock $n$ or $n+1$ with equal prior probabilities and the same fixed lag list. The quantum observer receives the positive pure lift. An endpoint-only observer receives a sample from its probability law. The [affine calculation](AFFINE_SEAM.md) gives their affinity $H=1-r/(8n^2)+o(n^{-2})$. The two-pure-state Helstrom formula, obtained by diagonalizing the difference on their span, gives

$$
 P_{\rm coherent}=\frac{1+\sqrt{1-H^2}}2
 =\frac12+\frac{\sqrt r}{4n}+o(n^{-1}).
$$

For the endpoint observer, let $Y=Nx_0$ under $p_N$. The likelihood ratio of the next clock to this one is $L=e^{-Y/n}/E[e^{-Y/n}]$. The optimal classical rule chooses the larger density at each measured point. Its success is $1/2+E|1-L|/4$. Since $0\le n(1-e^{-Y/n})\le Y$ and $0\le Y-n(1-e^{-Y/n})\le Y^2/(2n)$, the bounded second moments and the Gamma limit give $n E|1-L|\to E|G-r|$ for $G\sim\mathrm{Gamma}(r,1)$. Direct integration above the mean gives $E|G-r|=2r^r e^{-r}/\Gamma(r)$. Hence

$$
 P_{\rm endpoint}=\frac12+\frac{2r^r e^{-r}}{4n\Gamma(r)}+o(n^{-1}).
$$

Cauchy–Schwarz gives $E|G-r|<\sqrt r$ strictly, since $|G-r|$ is nonconstant. The native endpoint measurement exhausts the Fisher information for the real lift, yet its single-copy binary decision loses a definite fraction of the leading advantage. At the original rank $r=2$, the two coefficients of $1/n$ are $\sqrt2/4$ and $2e^{-2}$. The replay computes both advantages directly from the original four-lane probabilities. [Watrous, theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

## Which finite rotor represents these operators?

Fix $q\ge2$, $a>0$, and $b=2\pi/(qa)$. For $0\le s<a$, $0\le\kappa<2\pi$, and $0\le j<q$, use

$$
 (\mathcal Z f)_j(s,\kappa)=
    \sum_{\ell\in\mathbb Z} f(s+(q\ell+j)a)e^{-i\ell\kappa}.
$$

For compactly supported continuous $f$ the sum is finite pointwise. Parseval in the index $\ell$, followed by the disjoint partition of the real line, gives $\int_0^a\int_0^{2\pi}\sum_j |(\mathcal Z f)_j|^2\,d\kappa\,ds/(2\pi)=\|f\|^2$. Inverse Fourier coefficients reconstruct each $f(s+(q\ell+j)a)$. Hence the extension is unitary onto the direct integral of ordinary counting-norm $\mathbb C^q$ with measure $ds\,d\kappa/(2\pi)$. The Fourier series for a general $L^2$ state is understood in $L^2$. The finite rotor's uniform-probability norm is obtained from the counting norm by multiplying vector entries by $\sqrt q$, with the same matrices and traces.

On a fiber, the clock is $e^{ibs}\operatorname{diag}(e^{2\pi i j/q})$. The shift sends $v_j\mapsto v_{j-1}$ in output component $j\ge1$, and has output $e^{-i\kappa}v_{q-1}$ in component zero. These formulas follow by shifting the summation index at the wrap and using $bqa=2\pi$. In particular $S_\kappa^q=e^{-i\kappa}I$. Already on the line, $T_a$ has no nonzero $L^2$ eigenfunction for $a\ne0$, since its modulus would be periodic. Every nonzero finite-dimensional invariant subspace would furnish an eigenfunction. This explains why an individual fiber represents a generalized boundary condition. The full source packet occupies a direct integral. [Zak's discrete Weyl–Heisenberg transforms](https://doi.org/10.1063/1.531603)

**Unit test for an intrinsic grid.** Write $X_r=\log(Y/r)$ and $G=D/r$. Using a unit radian of $X_r$ and a unit flow step of $G$ gives the Weyl phase $e^{i/r}$. If $U,V$ were invertible matrices of finite size $q$ with $UV=e^{i/r}VU$, determinants would require $e^{iq/r}=1$. This is impossible for positive integer $q,r$ by irrationality of $\pi$. Selecting the turn character $e^{2\pi iX_r}$ instead gives $e^{2\pi i/r}$, with the $r$-dimensional fibers above for source ranks $r\ge2$. Both use the same endpoint. Identifying rank and grid size therefore requires specifying which periodic observation and log-scale step the source selects.

## Quantum benchmark II. Uncertainty for unitary phase probes

Massar and Spindel's Theorem 1 applies directly to $Z_b,T_a$. For $q>2$ put $A=\tan(\pi/q)$, $u=1-|\langle Z_b\rangle|^2$, $v=1-|\langle T_a\rangle|^2$. Their published inequality is

$$
 (1+2A)uv+A^2(u+v)\ \ge\ A^2 .
$$

For $q=2$, its limit is $u+v\ge1$. The matrix coefficient above supplies both observer readouts directly. They are $u=1-|\Gamma(r+ib)/\Gamma(r)|^2$ and $v=1-\mathrm{sech}(a/2)^{2r}$. This also tests a genuine quantum theorem that needs bounded operators only. A qubit in the $+1$ eigenstate of Pauli $Z$, with shift Pauli $X$, attains equality. Replacing the shift by the identity gives $u=v=0$ on the same state and violates the proposed bound by one unit. The failed Weyl hypothesis is detectable. Four additional source-packet settings in the receipt satisfy the inequality with strict slack. [Massar and Spindel, theorem 1 and equation (19)](https://arxiv.org/pdf/0710.0723)

## Boundary phases change the Green trace

Put $H_{q,\kappa}=q^2[I-(S_\kappa+S_\kappa^*)/2]$, using the unit-circumference energy convention of the finite rotor. Its eigenvalues are $2q^2\sin^2[(2\pi j-\kappa)/(2q)]$ for $0\le j<q$. For $\kappa\notin2\pi\mathbb Z$,

$$
 \operatorname{Tr}H_{q,\kappa}^{-1}
    =\tfrac12\csc^2(\kappa/2).
$$

Differentiating $\sum_{j=0}^{q-1}\cot(z+\pi j/q)=q\cot(qz)$, obtained by logarithmic differentiation of the sine multiplication formula, gives the sum. As $\kappa\to0$, subtract the exact $j=0$ eigenvalue reciprocal $1/[2q^2\sin^2(\kappa/(2q))]$. The remainder tends to $(1-q^{-2})/6$ by the Taylor expansion at zero, recovering the periodic zero-mode-deleted trace of #762. At $\kappa=\pi$, the inverse trace is $1/2$ at every grid size. Averaging the ordinary inverse trace over all twists diverges. Thus the periodic finite-grid trace cannot be assigned to the full dilation representation. [Finite rotor and Green normalization](https://github.com/femboy2112/SUCC/blob/9a071699945287b45766278ca533e8a5953e8d59/research/2026-12-08/rotor_shuffle/FINITE_ROTOR.md)

## Replay and scope

Run `python3 weyl_metrology.py` from this directory. The [probe](weyl_metrology.py) and [recorded output](weyl_metrology_receipt.json) compare direct log-coordinate quadrature against a shifted Stirling evaluation of complex Gamma, finite-difference state and probability tangents against both Fisher informations, a compactly supported wave against transformed fibers, and dense pivoted matrix inverses against the trace formulas. Exact Pauli controls and a reversed matrix-coefficient phase test catch errors that comparison of moduli alone would miss. The extra real shapes stress the formulas beyond the integer source ranks. Assertions use stated numerical tolerances. The universal assertions above follow from their derivations.

These results allow the use of dilation estimation, Weyl transport and finite-unitary uncertainty under the stated hypotheses. The selected arithmetic source enters through a different observable, the signed law of the two BBP paths. Its decay still calls for a source-specific estimate. [Selected scalar criterion](https://github.com/femboy2112/SUCC/blob/dea76c7754b8c3da4869f2fd80805b5ef2457fe0/research/2026-12-08/interferentia_ternary_shuffle/SCALAR_SHUFFLE.md)
