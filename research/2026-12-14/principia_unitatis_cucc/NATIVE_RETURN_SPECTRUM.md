# The native reflector and the clock of the missing half

**UNITATIS NS-01–05.** Paper proofs on the fixed massive spherical PONTIS exterior. Use [PO-07–08](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md), [RP-01–04](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_RETURN_AND_UNCERTAINTY.md), and the HM-01, PH-01–05, EP-03–07 and NX/CRL cuts in [the passport](receipts/passport.tsv). These are dependencies. In particular RP already proved all-time return and the missing half on finite affine windows. Here we resolve its time and distribution.

In one sentence, the higher the frequency, the farther the massive outgoing wave can climb before it turns. The exact marked source fixes a distribution of frequencies and starting radii. Its returning half has a limiting profile on a translating Killing-time window.

## NS-01 · The actual wall and its phase convention

Use $d\ge2$, $h=d-1/2$, $C=d(d-1)$, $D=Y^2-C$, $F=2(Y-h)$, $R^2=\beta Y$, $\kappa_H=2h$, $\mu>0$. The tortoise origin and affine scale are tied by $X=e^{\kappa_H s}$ on the initial right slice. Use $v=t+s$ and affine $V_H=e^{\kappa_H v}$. The potential is denoted by $V$ only in this manuscript. For $\chi=\sqrt{4\pi}R\phi$,
$$
H=-\partial_s^2+V,\qquad Y_s=FY/\sqrt D,\qquad
V=2\mu^2(Y-h)+(Y-h)^2/D+2Y(Y-h)(hY-C)/D^2.
$$
Let $a_+=\lim_{s\to\infty} (Y-h)e^{-2s}$ and $B=\mu\sqrt{2a_+}$. Indeed $d\log(Y-h)/ds=2+O(Y^{-2})$ and $Y-h$ grows at least exponentially on a right tail. Integrate once to get a positive finite limit and then $Y-h=a_+e^{2s}+O(e^{-2s})$. Thus
$$
V=B^2e^{2s}+1+O(e^{-2s}),\qquad V(s)=O(e^{4hs})\quad(s\to-\infty).
$$
These expansions can be differentiated twice by the ODE (at the left $Y-h$ is analytic in the regular horizon coordinate). In particular the last turning point is unique at high $k$ and equals $\log(k/B)-1/(2k^2)+O(k^{-4})$.

Use time dependence $e^{-ikt}$ and normalize the real right recessive solution for $k>0$ by
$$
y=2\cos(ks-\delta(k)/2)+o(1)\quad(s\to-\infty).
$$
The incident wave is $e^{iks}$, the return $e^{-iks}$, and $\mathcal R=e^{i\delta}=a/\bar a$ in RP-02. We measure phase delay relative to reflection at $s=0$ with constant phase. A Dirichlet mirror at $s=m$ has $\mathcal R=-e^{2ikm}$, hence delay $2m$. A shift $s'=s+b$ sends $B$ to $Be^{-b}$, $\delta$ to $\delta+2kb$ and $v$ to $v+b$. The clock in the result below transforms accordingly. We report delays of the reflected wave, without assigning trajectories to individual quanta.

## NS-02 · Absolute phase comparison with a controlled error

For a continuous choice modulo $2\pi$ at large $k$,
$$
\mathcal R(k)=\frac{\Gamma(ik)}{\Gamma(-ik)}(B/2)^{-2ik}
 \exp\{iO((1+\log k)/k)\}.
$$
The comparison problem $V_0=B^2e^{2s}$ has recessive solution $K_{ik}(Be^s)$. Its two small-argument coefficients are $\Gamma(\pm ik)(B/2)^{\mp ik}/2$ by the defining series and connection formula ([DLMF 10.25, 10.27](https://dlmf.nist.gov/10.27)). [Stirling](https://dlmf.nist.gov/5.11) gives the corresponding phase $2k(\log(2k/B)-1)-\pi/2+O(1/k)$.

**Proof of transfer.** Put $W=V-V_0$, $V_\lambda=V_0+\lambda W$, $0\le\lambda\le1$. $W$ is bounded and integrable on the left half-line. Write $a=1-V_\lambda/k^2$ (local notation) and
$$
E=y'^2/k^2+a y^2,\qquad E'=a'y^2,\qquad E(-\infty)=4.
$$
All bounds are uniform in $\lambda$. Up to $S=\log(k/B)-1$ we have $a\ge1/2$ for large $k$ and $\int_{-\infty}^S|a'|=O(1)$. Gronwall bounds $E,y^2$ there. On $[S,\infty)$, $-a'\ge c_0>0$ and $E(\infty)=0$, so the entire tail, turning region included, satisfies $\int_S^\infty y^2\le E(S)/c_0$. Hence $\int |W|y^2=O(1+\log k)$.

For clarity on endpoint differentiation, fix a right endpoint farther into the forbidden region with potential strictly above $k^2+1$ throughout its tail, locally uniform in parameters. Normalize to one there, solve by a smooth compact extension of the boundary value corrected with the Dirichlet tail resolvent. The inverse is bounded there and differentiable in $k,\lambda$ by the resolvent identity since $W$ is bounded. The solution and derivatives have finite tail form norm. This suffices to drop the right Wronskian via a common vanishing subsequence and integrability of its derivative. Likewise $E$ tends to zero by monotonicity and form integrability. Left Jost differentiation is allowed by exponential moments, with errors bounded by a polynomial in $|s|$ times an exponentially small term on any compact positive frequency band. Normalize by the nonvanishing incident modulus as in RP-02. Integrating
$$
(y\partial_\lambda y'-y'\partial_\lambda y)'=Wy^2
$$
gives $2k\partial_\lambda\delta=-\int Wy^2$. Integrate from zero to one. This gives an absolute phase comparison without an unwrapped branch ambiguity along the interpolation.

## NS-03 · Wigner delay including its constant

**Theorem.** On the native wall,
$$
\boxed{\delta'(k)=2\log(2k/B)+o(1).}
$$
The derivative is with respect to Killing frequency. One cannot differentiate the remainder in NS-02 by fiat. For instance $k^{-1}\sin(k^3)$ tends to zero while its derivative is unbounded.

**Proof.** The same Wronskian with $\partial_k$ has derivative $-2ky^2$. Evaluation at $-L$ gives
$$
\int_{-L}^\infty y^2\,ds=2L+\delta'(k)-\sin(-2kL-\delta)/k+o_{L\to\infty}(1)
$$
for each $k$. On $s\le0$ the left Volterra equation bounds the difference from the cosine by $O(k^{-1}\int_{-\infty}^s V)$ uniformly at large $k$. This error is integrable in $s$ there. Consequently $\delta'=\int_0^\infty y^2 ds+O(k^{-1})$.

Set $T=\log(k/B)$ and stop first at $S=T-\epsilon$ for fixed $0<\epsilon<1$. On $(-\infty,S]$, $a=1-V/k^2$ is bounded below by a positive constant depending on $\epsilon$, and $|a'|,|a''|$ have uniformly bounded integrals and suprema. As before $E$ is bounded. The elementary identities
$$
J=yy'/k^2=O_\epsilon(1/k),\quad J'=E-2ay^2,\qquad
(E/\sqrt a)'=-a'J'/(2a^{3/2})
$$
give $E=4\sqrt a+O_\epsilon(1/k)$ uniformly by integration by parts. A second integration of $y^2=(E-J')/(2a)$ gives
$$
\int_0^S y^2 ds=2\int_0^S (1-e^{2(s-T)})^{-1/2}ds+O_\epsilon((1+\log k)/k)
$$
using bounded $W$. The omitted tail costs at most $E(S)/\inf_{s\ge S}(-a')=O(\sqrt\epsilon)+o_{k\to\infty}(1)$ for small fixed $\epsilon$, since the denominator is bounded away from zero. The same bound holds for the model integral from $S$ to $T$. Take $k\to\infty$ first and then $\epsilon\downarrow0$. The full integral is $2\operatorname{arcosh}(e^T)=2T+2\log 2+o(1)$. This establishes the constant without a WKB ansatz across the turning point.

With $e^{-ikv}$ synthesis, multiplication by $\mathcal R$ conjugates the time observable $-i\partial_k$ to $-i\partial_k+\delta'$ on smooth compact positive frequency bands. This is an exact first-moment identity. A narrow incident pulse starting near $s_0$ contributes the extra $-s_0$ to the horizon time. For broadband Haar profiles the next two sections prove a measure statement instead of substituting a central frequency.

## NS-04 · Frequency law of the original marked cells

Use the HM-01 factorial layout $L=i!$ with children in increasing digit order, $N=1/(-\log\rho)\to\infty$, $L/N\to c$. We also allow a subsequence of this layout. The normalization by $N$ matters at $c=0$. Use the **original proper-volume** coordinate $z$ of PH-01 on the full collar. On its right half $1/2<z<1$ let
$$
s=s(z)=\kappa_H^{-1}\log X(z),\quad J=ds/dz,\quad
P(s)=\sqrt{4\pi}\kappa_H X R\sqrt A\,\alpha/\sqrt{V_b}.
$$
Then $p_i(s)=P(s)(F_\rho-P_L F_\rho)(z)$ is the right RP momentum, prior to smoothing. $P^2J=\alpha^2\kappa_H X\sqrt A$ by the volume chart. This vanishes linearly at the bifurcation. Take the EP seam-cut smooth bank with $o(1)$ error in proper momentum norm and uniformly bounded collar. Its $L^2(ds)$ error is also $o(1)$. Component norms below sum the mean excess flux in PH-03. They describe a mean, not one draw from a Gaussian ensemble.

Here is a finite positive measure $d\mathcal M$ on starting point, clock and signed frequency. It is given directly by the source. For $0<c<\infty$ put
$$
d\nu_c(t)=\frac{e^{-t}1_{(0,c)}dt}{1-e^{-c}},\quad
d(z,t)=\frac{J(z)e^{-t}}{1-e^{-c}},\quad
l_j=(1-e^{-c})e^{-cj},\qquad
w_c(u)=\sum_{j\ge0}|j\rangle(1_{[1-e^{-cj},1-e^{-c(j+1)})}(u)-l_j1_{[0,1)}(u)).
$$
For $c=0$ instead use $d\nu_0=e^{-t}1_{t>0}dt$, $d=Je^{-t}$ and $w_0=1_{[0,1)}$. Use $\widehat w(\eta)=(2\pi)^{-1/2}\int e^{-i\eta u}w(u)\,du$ and write
$$
\boxed{d\mathcal M=W_E P(s)^2 J\,dz\,d\nu_c(t)\,
          d(z,t)\|\widehat w_c(d(z,t)\xi)\|^2\,d\xi .}
$$
Here $W_E$ is exactly the unknown NX weight of nonrepeating positive histories. For $c=\infty$ use zero measure. There is no assertion $W_E>0$. For finite $c$, $\int\|w_c\|^2=2/(1+e^c)$, including 1 at zero. Thus $\mathcal M(1)=\lim\|p_i\|^2$ and $\beta_H\mathcal M(1)/4=H_*$ of RP-04.

**Cell proof and meaning.** The periodic plus transient part has vanishing norm by NX-04/PH-05 and dominated convergence. On every remaining individual history, the successive full edges are all distinct. Consequently different coarse cells are orthogonal **even at different spatial arguments**. Inside a cell of residue $r<L$, the labels at $r+jL$ realize a copy of the basis above with common weight squared $W_E$. For $c>0$ their conditional masses are geometric with ratio $\rho^L$. The first $i+1$ children of the factorial refinement are arranged in increasing order. Mass belonging to later digits $j\ge i+1$ totals $(\rho^L)^{i+1}\to0$. For each fixed $j$ its actual terminal interval therefore converges in rescaled position to the indicated interval. Truncating at any fixed large $j$ first gives $L^2$ convergence of the entire centered unit-cell profile to $w_c$, uniformly in $r$. For $c=0$ the **projection itself** has squared norm $W_E(1-\rho^L)/(1+\rho^L)\to0$ on this sector. Use individual terminal intervals of masses $(1-\rho)\rho^j$ instead. These are orthogonal across $j$, even within a coarse cell. This explains the different $w_0$.

At $c>0$ use $t=r/N$ with probability equal to the coarse interval length, and at zero use $t=j/N$ with the terminal mass. Their joint limit with interval location is $dz\,d\nu_c(t)$. To prove this, fix a finite factorial prefix $m!$. In each specified residue modulo $m!$, the weighted sums against a continuous compact $t$-test are Riemann sums of mesh $m!/N$ with factor $1/m!$. The prefix blocks tend to the corresponding equal-length intervals, in the declared spatial order. Approximate continuous position tests by constants on these blocks and then let $m$ grow. At zero, the exponential tail removes the compact restriction. This factorization is a property of the particular clock ordering, with no independence assumption on orbit samples.

On compact interior $z$ and bounded $t$, each resulting interval has left coordinate $s_j$ and $s$-width $D_j$ satisfying $ND_j=d(z_j,t_j)+o(1)$ uniformly. Replacing the smooth multiplier by its left value and straightening the coordinate changes the input by $o(1)$ in $L^2$ summed over cells. Indeed the rescaled coordinate tends uniformly to the identity with Jacobian tending uniformly to one, so first use continuous approximations to the fixed $L^2$ profile. End cells and excluded collars cost arbitrarily little by the bounded proper profiles and $P^2J$ bound. This yields an orthogonal sum of blocks with Fourier factors
$$
\sqrt{W_E}\,P(s_j)D_j e^{-iks_j}\widehat w_c(kD_j)
$$
in their own label spaces. Thus $\xi=k/N$ has the displayed joint intensity when each block retains its start and clock label. This auxiliary labeling is justified because **cross-cell inner products vanish**, even after applying the same scalar wave operator to every column. On compact subdomains $ND_j$ stays bounded away from zero and infinity, so spectral tails and a neighborhood of $\xi=0$ cost uniformly little by Plancherel and absolute continuity. Removing the spatial and clock truncations gives tightness and no zero-frequency atom. No random dephasing step was used.

## NS-05 · A moving observer recovers the returning half

Let $g_i=\partial_v\chi_{H,i}$ be the RP-03 horizon derivative. Use $\mathcal R(-k)=\overline{\mathcal R(k)}$ and the unitary synthesis
$\mathcal F^{-1}_-G(v)=(2\pi)^{-1/2}\int e^{-ikv}G(k)dk$.
Then in $L^2(dv)$ with the component norm,
$$
g_i(v)=\tfrac12 p_i(v)+\tfrac12 q_i(v)+o(1),\qquad
q_i=\mathcal F^{-1}_-[\mathcal R(k)\widehat p_i(k)].
$$
Indeed on compact $s$-support the normalized left Jost approximation to RP-02 has error $O(1/k)$ uniformly for $k\ge1$. Insert it into RP-03, with $2\theta=\delta$. The squared transform error on $k>K$ is at most $C\|p_i\|^2/K$ by Cauchy–Schwarz. On bounded bands the true transform localized to the compact interval is compact as a **scalar** operator. For example the low spectral projector maps into $H^1$ by positivity of $V$, hence restriction is compact by Rellich and so is the adjoint. Its extension to all labels need not be compact. Nevertheless its summed squared output tends to zero on the orthogonal blocks: for each finite-rank row $f$, the bound is $\sup_j\int_{I_j}|f|^2\,\sum_j\|p_{ij}\|^2$ where $I_j$ here denotes the $s$-block. Approximate in operator norm. The free low band vanishes by NS-04. Finally remove the collar truncation by the RP isometry and Plancherel.

Define
$$
\tau(z,\xi)=2\log(2|\xi|/B)-s(z),\qquad
U(z,\xi)=e^{\kappa_H\tau(z,\xi)} .
$$
**Return theorem.** The positive measures $\|q_i(2\log N+x)\|^2 dx$ converge weakly as finite measures on the line to $\tau_*\mathcal M$. For the actual Hawking-weighted flux $dH_i=\beta_H\|g_i\|^2dv$,
$$
\boxed{(V_H/N^{2\kappa_H})_*dH_i\ \Rightarrow\
 H_*\delta_0+\tfrac{\beta_H}{4}\,U_*\mathcal M.}
$$
In particular for each $a>0$ the limiting flux up to $aN^{2\kappa_H}$ is $H_*+(\beta_H/4)\mathcal M\{U\le a\}$. This is a finite-cut prediction at a growing aperture. The returned mass has no atoms. Its scale is $N^{4h}$, with the declared Killing normalization and fixed $\mu>0$.

**Proof.** Test the translated square by $e^{i\omega x}$. Plancherel pairs the spectrum at $k+\omega$ with its conjugate at $k$, times $e^{-2i\omega\log N}$. On $\epsilon<|k|/N<1/\epsilon$, NS-03 and the fundamental theorem of calculus give uniformly
$$
e^{-2i\omega\log N}\mathcal R(k+\omega)\overline{\mathcal R(k)}
=\exp(2i\omega\log(2|k/N|/B))+o(1).
$$
The cell phase supplies $e^{-i\omega s_j}$. Translation by $\omega D_j$ in the unit profile Fourier argument costs $o(1)$ by $L^2$ continuity, uniformly on the truncated family. Use NS-04, then Cauchy–Schwarz to remove the discarded bands. The characteristic functions converge to the transform of the stated finite measure including its total mass, proving weak convergence (zero mass is immediate). The prompt squares converge in unshifted time to $s_*\mathcal M$ by the same NS-04 block calculation with a continuous position test, hence are tight. The return squares are tight in shifted time. Their cross term vanishes in $L^1$ by splitting at $v=\log N$ and applying Cauchy–Schwarz on either side. This proves the assertion for the physical flux. Absolute continuity in $\xi$ proves the assertion at every positive cut.

**A further tail test.** The affine law need not even have a finite mean. With positive loading, restrict to any compact rectangle of interior $z,t$ having positive measure. There $U$ is comparable to $|\xi|^{2\kappa_H}$. Each $w_c$ has at least one scalar coordinate with a nonzero step jump. That coordinate is outside $H^1$ by its distributional derivative. Hence its Fourier second moment diverges and so does the first moment of $U$ since $2\kappa_H>2$. This is a statement about the limiting law. It does not infer any particular finite-regulator tail or a uniform time of return. An $o(1)$ momentum error controls total flux and all bounded windows, not this moment.

**Crucible.** A fixed mirror passes perfect-reflection tests but gives $\delta'=2m$ and no moving profile. Setting $\mu=0$ loses the confining end. Replacing repeated labels by fresh ones spuriously turns even the constant history into a loaded source. Arbitrarily permuting the fine spatial cells can change the spectral law. Keeping only $W_E$ and the half-flux identity would miss the dependence on $w_c,J$ and the affine calibration. For a general cofinal chain the digit layout needs a separate profile limit. This theorem uses the factorial option explicitly allowed by HM-01. The other exterior is treated with its own positive future clock. Neither an escaping positive orbit nor an all-time backreacted metric is assumed or deduced.
