# Recovering the native metric from labeled relative entropies

**UT-01–04 · DISCLOSED within the stated inverse problem.** A family of scalar entropy readings can recover geometry here. Two independent labels are essential to this construction: which localized pulse went in and at which horizon cut one compares the states. We do not identify a single number called entanglement with a distance.

Use the [fixed free-field round-cut theorem UL-01–05](GENERALIZED_ENTROPY_LEDGER.md) on original PONTIS with positive mass. In addition to the PH bank allow **controlled calibration preparations** of the same free field. In the common Killing and tortoise coordinates, for each of two real normalized harmonics $\ell=0,1$, set the reduced field to zero at $t=0$ and its time derivative to a real compact smooth pulse $p(s)$. Measure
$$
S_p(a)=S_{\mathfrak B(\mathcal W_a)}(\omega_p\Vert\omega_H),\qquad
\mathcal W_a=\{U<0,\ V>a\}\times S^2,
$$
where $\omega_p$ is the coherent displacement, not the centered mixture. The readings are the mathematical Araki relative entropies of specified states. We assume access to those numbers with specified precision, without assuming a single-copy device measuring them. UL fixes the affine origin and scale, $\kappa_H$, and the spherical decomposition. Absolute amplitude calibration can be unknown.

For comparison, [Daudé and Nicoleau](https://arxiv.org/abs/1004.1466) use stationary partial-wave scattering in a different inverse metric problem. [Hollands and Ishibashi](https://arxiv.org/abs/1904.00007) study coherent relative entropy and geometric flux. Neither supplies the inverse experiment below. The reconstruction uses the characteristic wave equation and the native constitutive family. No historical priority claim.

## UT-01 · The causal front fixes the missing sign

Write $V_\ell(s)$ for the effective potential in UL-05. Put $u=t-s$, $v=t+s$. For a smooth pulse the actual derivative at the future horizon has triangular form
$$
g_p(v)=\tfrac12 p(v)+\int_{-\infty}^v K_\ell(v,y)p(y)\,dy,\qquad
\boxed{K_\ell(v,v)=-\tfrac14\int_{-\infty}^v V_\ell(s)\,ds.}
$$
**Proof.** The reduced solution is $\int_{-u}^v R(u,v;y)p(y)dy$, where for $u\ge-y,\ v\ge y$,
$$
R(u,v;y)=\tfrac12-\tfrac14\int_{-y}^u d\alpha\int_y^v d\gamma\,
 V_\ell((\gamma-\alpha)/2)R(\alpha,\gamma;y).
$$
This follows by substitution into d'Alembert with the potential term and exchanging the integration order. The kernel and its first two derivatives in the finite coordinates are locally bounded uniformly as $u\to\infty$ for $y,v$ in a fixed compact set, $y\le v$. Indeed the suprema over the compact $\gamma$ range of the potential and its first two derivatives have an integrable exponential tail in $\alpha$. Iterating the integral produces an exponential series by ordering the $\alpha$ variables. Differentiating the limits first gives bounded boundary integrals, and the same Volterra bound for the derivative in $y$. Repeating once uses only these bounded derivatives and differentiated potential factors. The lower moving endpoint $-y$ stays compact.

Differentiate in $v$ and let $u\to\infty$. The upper endpoint gives $p(v)/2$ and
$$
K_\ell(v,y)=-\tfrac14\int_{-y}^\infty V_\ell((v-\alpha)/2)R(\alpha,v;y)\,d\alpha .
$$
At $y=v$ the inner integration width defining $R$ is zero. Thus $R=1/2$ there and the change of variable supplies the factor two in the claimed diagonal. This is an exact wave identity even when reflection is strong.

UL-02 gives, for $a=e^{\kappa_H v}$,
$$
D_p(v):=\frac{\kappa_H a^2}{\beta_H}\partial_a^2 S_p(a)=|g_p(v)|^2 .
$$
For arbitrary signed control pulses, polarization of $D$ recovers the product $g_p(v)g_q(v)$. Choose $q$ supported in a shrinking neighborhood of $v$, uniformly bounded with $q(v)=1$. The direct term forces $g_q(v)\to1/2$. Thus signed response, even in the presence of destructive interference, can be recovered in the calibrated convention. A common flip of the physical field convention is immaterial. The next result avoids the full polarization experiment.

## UT-02 · Two widths remove an unknown local gain

Fix a nonnegative smooth compact template $\vartheta$ supported in $(-1,1)$, equal to one on $[-1/2,1/2]$. Set $m=\int_{-1}^0\vartheta>0$. For each center $v$ and width $r$ ask for
$$
p_{v,r}(s)=b_\ell(s)\vartheta((s-v)/r).
$$
Here $b_\ell$ may be any fixed unknown smooth nowhere-zero real gain, different between harmonics. This includes using a normal momentum per proper volume with the correct smooth conversion to reduced momentum. The gain must be shared across widths. Denote the central reading $D_{p_{v,r}}(v)$ by $D_r$. The cut derivative is taken with the **prepared pulse held fixed**. By UT-01,
$$
D_r=b_\ell(v)^2\big(\tfrac14+rm K_\ell(v,v)\big)+O(r^2),
\qquad
K_\ell(v,v)=\lim_{r\downarrow0}\frac{D_{2r}-D_r}{4rm D_r}.
$$
The error is uniform on compact interior intervals since the kernel and gain are smooth there. The pulse energy is $O(r)$, so this experiment has a vanishing signal and increasing spatial resolution. The information price appears in UT-04. Width-dependent gains break the theorem. Replacing the gain at $2r$ by $(1+\lambda r)b_\ell$ shifts the inferred diagonal by $\lambda/(2m)$ even in the limit.

## UT-03 · Reconstruction from the monopole and one dipole

Recover $V_\ell(s)=-4\,dK_\ell(s,s)/ds$. In the native class, write $L=(V_1-V_0)/2$. Then
$$
 L=\frac{F_{\rm stat}}{R^2}=\frac{2(Y-h)}{\beta Y},\qquad
 \frac{L'}{L}=\frac{2h}{\sqrt{Y^2-C}},\qquad C=h^2-1/4,\quad h=\kappa_H/2.
$$
The second equality for the derivative follows from the native $Y_s$ equation. Both $L$ and $L'$ are positive on the open exterior. Therefore on **any** open calibrated tortoise interval admitting these probes one recovers
$$
\boxed{
Y=\sqrt{C+(2hL/L')^2},\qquad
F_{\rm stat}=2(Y-h),\qquad R^2=F_{\rm stat}/L,\qquad
\beta=R^2/Y.}
$$
In these coordinates the metric is $F_{\rm stat}(-dt^2+ds^2)+R^2d\Omega^2$. Even the unknown squared mass follows from $(V_0-R_{ss}/R)/F_{\rm stat}$, with $R_{ss}/R$ evaluated algebraically by NS-01. The constancy of $\beta,\mu^2$ and the native $Y_s$ equation provide overdetermined checks on held-out centers. They can reject a wrong chart or a wrong model. Within the family the recovered parameters also fix $A_H=4\pi\beta h$, though Newton's constant must be independently calibrated for entropy units.

This inverse uses the choice of a prepared radial **coordinate**, angular momentum labels, clocks, and a declared family of metrics. It is not a reconstruction from the HHI entanglement spectrum. Whole-wedge coherent relative entropy for momentum-only pulses at fixed reduced calibration equals $\beta_H\|p\|^2/2$ on *every* such wall at fixed $h$. Varying $\beta$ while retaining the strict native inequality changes the area and leaves every one of those readings unchanged. Also UR-09's action mutation keeps **all** these free probes unchanged while altering gravitational stability. No matter-action identification follows.

## UT-04 · A finite difference price

On a compact interior subinterval with a fixed margin, assume each $S$ reading has absolute error at most $\delta$. Constants below depend on the margin, gain bounds including its positive absolute lower bound, and smooth background and template norms. Use nondimensionalized coordinates. Replace the cut derivative by a centered second difference of affine step $\eta=c_0r$ with $c_0$ small enough that all samples remain within the flat top in Killing coordinates. For each fixed pulse, $S_p^{(4)}$ is bounded uniformly there. Indeed UL gives $S_p''$ as a smooth factor times $g_p^2$, and in UT-01 the first two derivatives of the direct term involve only the fixed gain on this plateau. Derivatives of the upper integral endpoint involve at most the first derivative of that same gain and bounded kernel derivatives. Thus the error in $D_r$ is $O(r^2+\delta/r^2)$ and the diagonal estimate costs $O(r+\delta/r^3)$. This is why the pulse must stay fixed while varying the cut.

Set $r=\delta^{1/4}$ for small positive $\delta$. Apply centered first and second spatial differences to each estimated **diagonal function** with spacing $d=\delta^{1/16}$. Smoothness of its exact integral in UT-01 gives errors bounded by $O(d^2+\delta^{1/4}/d^2)=O(\delta^{1/8})$ for both derivatives. On the indicated compact interval all algebraic inverses in UT-03 are locally Lipschitz with finite constants. This yields the same order of reconstruction error with two harmonics, three centers, two widths and three cuts per pulse, **36 readings per point**. This is a sufficient deterministic continuity estimate. No optimality, many-copy resource bound or stability up to either asymptotic end is claimed.

The [probe](probes/entropy_inverse.py) tests the exact finite algebra and finite-difference exponents with altered-gain and angular-normalization controls. It also solves the UT-01 integral at two grades and grid sizes and inverts the resulting squared fronts. It starts from the second-derivative data, so it does not test numerical differentiation of raw entropy measurements. It does not implement an entropy measurement on a quantum field. The next operational test is how rapidly the required preparations and state comparisons grow as $\delta$ decreases. The arithmetic source alone does not supply the calibration family.
