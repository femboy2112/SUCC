# Uniform energy control of the forced spherical response

**UR-10–12 · DISCLOSED** for the *linearized* CJ-02 exterior with fixed magnetic and electric charges, native scalar response and added radial massive field. This sharpens [UR-06–07](EHHS_RETARDED_RESPONSE.md). We remove the logarithmic cost from the **metric bound**, while the same logarithm remains necessary for the total weighted dwell of the massive field. At a fixed detector, a bounded metric variation can thus coexist with arbitrarily long return times. There is no claim of a common relaxation time or a uniform bound on classical curvature or quantum covariance.

Use all conventions of UR-01–07 and the [RP-01–03 spectral resolution](https://github.com/femboy2112/SUCC/blob/903a9425eebd82c6adbd8cab4df8c757f9949598/research/2026-12-12/principia_quadraturae/PONTIS_RETURN_AND_UNCERTAINTY.md). Begin with a smooth compact finite bank in the right tortoise coordinate, $v=\sqrt{4\pi}r u_1$, $v(0)=0$, $v_t(0)=p_0$, zero charge on the horizon side initially. Norms sum the real components. The other static exterior uses its own future time. Constants below may depend on native parameters including $\mu>0$, and on a fixed coordinate origin. They are independent of bank size, frequency, support and regulator.

## UR-10. Which part of the massive energy acts for a long time?

Let $m_*=B/r$, $V_m=\mu^2 F+r_{ss}/r$ and define the strictly positive weights

$$
\omega=\min(1,e^{hs}),\qquad \sigma=\omega/(1+e^s),\qquad
\nu=\omega(1+V_m).
$$

Then the following sharper spacetime estimate holds:

$$
I_{\rm loc}(t)=\int_{\mathbb R}
\big[\sigma(|v_t|^2+|v_s|^2)+\nu|v|^2\big]\,ds,\qquad
\int_{\mathbb R} I_{\rm loc}(t)\,dt\le C\|p_0\|_2^2 .
$$

**Proof.** As in UR-06, use temporal Plancherel. We need
$\int[\sigma(k^2\phi^2+\phi_s^2)+\nu\phi^2]ds\le C k^2$
for the RP-02 normalized eigenfunctions. At small and bounded frequencies this follows immediately from UR-06. For high frequencies use its fixed $s_0>0$ and $s_1$ with $V_m(s_1)=k^2/2$. Left of $s_0$ the same bound suffices by the left Jost estimate. On the whole right tail the virial estimate there already proves $\int_{s_0}^\infty (1+V_m)\phi^2\le C k^2$. The segment $[s_0,s_1]$ had length of order $\log k$, but there $\phi_s^2+k^2\phi^2\le Ck^2$ and $\int_{s_0}^\infty\sigma\,ds<\infty$. The remaining unweighted tail derivative and kinetic integrals are $\le Ck^2$ by UR-06. This proves the estimate, including the turning region. The argument extends by band exhaustion. An unweighted derivative bound on the whole outer tail would generally fail exactly by the logarithmic dwell law.

A useful consequence is

$$
\|\sqrt\omega\,v\|_\infty^2\le C I_{\rm loc}(t).
$$

On $s\le0$ apply the ordinary half-line Sobolev estimate to $e^{hs/2}v$. For $s\ge0$ integrate $(|v|^2)_s$ towards $+\infty$ and use $2|v||v_s|\le\sigma |v_s|^2+\sigma^{-1}|v|^2$. Here $\sigma^{-1}\le C\nu$ on the right by the massive outer growth. This derivation works directly for the Hilbert norm over components.

## UR-11. A moving static profile removes the large forcing

Write $\mathcal D$ for the field part of the energy completion in UR-05, with norm squared $\int(|D_*\psi|^2+\mathcal P|\psi|^2)ds$. The constraints and KG equation give

$$
Q_t=G\langle v_t,v_s-m_*v\rangle,\quad
0\le Q\le Q_\infty=G\|p_0\|_2^2/2,\qquad
\psi_{tt}+H_\chi\psi=D_Q Q+J_m ,
$$

$$
D_Q=-2B(rb)'/r,\qquad J_m=-\kappa\mu^2 F b |v|^2/(8\pi).
$$

The first identity uses $\partial_r u_1=(v_s-m_* v)/(\sqrt{4\pi}\,r B)$ in UR-02. All primes in $D_Q$ denote radius derivatives. The raw force $D_Q(Q-Q_\infty)$ can stay active for a long time. We instead bound the cost of **changing** the charge profile.

First, $\|J_m(t)\|_2\le C I_{\rm loc}(t)$ because $F b\le C\sqrt{\omega\nu}$ on the full line and UR-10 supplies the needed supremum. This uses $b=O(1/r)$ at large radius and $F=O(e^{4hs})$ near the horizon.

Second, point evaluation in $\mathcal D$ satisfies

$$
|\varphi(s)|\le C(1+\sqrt{|s|})\|\varphi\|_{\mathcal D}.
$$

Indeed $|(\log w_*)_s|\le C\sqrt{\mathcal P}$ by the explicit UR-05 factor, since the numerator is $O(e^{4hs})$ on the left, and $\mathcal P$ is asymptotic to a positive constant times $e^{4hs}$ there and tends to $4/\beta$ on the right. Consequently $\|\varphi_s\|_2\le C\|\varphi\|_{\mathcal D}$. Use the trace bound at $s=0$ from local $H^1$ and integrate the derivative. In particular for scalar $q(s)$ define $\Phi[q]$ by the Riesz solution of $H_\chi\Phi[q]=D_Q q$ whenever the following bound is finite:

$$
\|\Phi[q]\|_{\mathcal D}\le C\int(1+\sqrt{|s|})|D_Q(s)q(s)|\,ds .
$$

This is a field energy inverse on a specified range, with no spectral gap required. By UR-06, $(1+\sqrt{|s|})|D_Q(s)|\le C\sigma(s)$, and this majorant is integrable. Put $\Psi(t)=\Phi[Q(t,\cdot)]$. Then

$$
\sup_t\|\Psi(t)\|_{\mathcal D}\le C\|p_0\|_2^2,\qquad
\|\Psi_t(t)\|_{\mathcal D}\le C I_{\rm loc}(t).
$$

For the derivative use the exact flux law and $m_*$ bounded, $\sigma\le\nu$. The estimates hold by direct differentiation for smooth finite data, or by the fundamental theorem of calculus in the weighted $L^1$ domain of $\Phi$ and the bounded linear Riesz map.

Now set $X=(\psi-\Psi,\psi_t)$, deliberately keeping **total momentum** as the second coordinate. With $\mathsf U$ the UR-05 wave group,

$$
X(t)=\mathsf U(t)X(0)+\int_0^t\mathsf U(t-\tau)
       \big(-\Psi_t(\tau),J_m(\tau)\big)\,d\tau .
$$

Indeed the time derivative of the first coordinate is the second minus $\Psi_t$, and $H_\chi\Psi=D_Q Q$ cancels the static part in the second equation. One may justify this directly in energy by spectral truncation to $1/n\le H_\chi\le n$, where the generator is bounded and the weak elliptic equality becomes an operator equality. Remove the truncation by strong convergence of these projections on $\mathcal D\oplus L^2$ and integrability of the displayed forcing. The unshifted equation itself has $D_Q Q$ in $L^2$ uniformly, so the argument holds on every finite time interval. No second time derivative of the flux, artificial damping, or acausal initial datum enters. The instantaneous elliptic profile is an auxiliary decomposition. The physical field still obeys UR-01/04 with the same initial constraints.

The free group is isometric. UR-10 gives the all-time bound

$$
\boxed{\sup_{t\ge0}\|(\psi(t),\psi_t(t))\|_{\mathcal E}
\le\|(\psi_0,\pi_0)\|_{\mathcal E}+C\|p_0\|_2^2 .}
$$

For each fixed smooth bank $\Psi(t)\to\Phi[Q_\infty]$ in $\mathcal D$ by UR-07, bounded charge and dominated convergence. The new free scattering datum is $X(0)+\int_0^\infty\mathsf U(-\tau)(-\Psi_t,J_m)d\tau$ in the same energy space. It agrees with UR-07's datum by uniqueness since the two profile differences vanish in energy. The uniform estimate has no logarithmic derivative cost.

## UR-12. Observable meaning, completion and tests

On each compact exterior interval $K$ the constraint reconstruction yields

$$
\sup_{t\ge0}
\left(\|p\|_{H^1(K)}+\|p_t\|_{L^2(K)}+
\|n\|_{L^\infty(K)}+\|n'\|_{L^1(K)}+\|\lambda'\|_{L^1(K)}\right)
\le C_K\left(\|(\psi_0,\pi_0)\|_{\mathcal E}+\|p_0\|_2^2\right).
$$

Here $p=\delta\chi|_r$, while $p_0$ denotes the initial velocity of the **added** massive field in UR-06. Use UR-02, $|P|\le\rho$, and the bound on the integral of $\rho$ from total Killing energy on $K$ where $A,f,r$ are bounded away from zero. The estimate covers areal mass and relative lapse, including bounded variation in radius. It gives no bound on pointwise second derivatives.

For PH-07/EP-06 data one can keep the extension rule of UR-06 uniform. On a fixed enlarged proper collar the anchored linear initial ODE has bounded smooth coefficients and forcing bounded by the squared proper-momentum norm density. The original PH approximants have uniformly bounded integrated proper energy by construction, so $R,R'$ are bounded there. On a fixed exterior annulus beyond the source, multiply the initial $p=-bR$ by a fixed smooth cutoff to zero, and solve for $n$ by preserving $Q$. Near the seam $\partial_s=\sqrt F\,\partial_\ell$ and $\sqrt F$ decays exponentially. Thus $\psi_0=-rbR$ has bounded $\mathcal D$ norm uniformly even as the seam cut shrinks, since the derivative is square integrable with this decaying weight and the left potential is integrable. The initial velocity vanishes. This pays uniform initial-data cost for the actual prescribed sequence. The zero-centered retarded problem with a different preparation would require its own constraint and energy checks.

For fixed independent native energy data the result extends to all $p_0\in L^2(ds)$ by density. Indeed the source-dependent solution is quadratic over the real velocity space. Polarize the uniform quadratic estimate, rescaling each input to unit norm before polarization, to obtain a bilinear bound $C\|p_0\|\|\tilde p_0\|$ uniformly in time. Thus the scattering datum, physical solution and charge estimates pass to the completion, as does local convergence for each fixed input by approximation. The density extension compares data at the same fixed mass and in the same component space, allowing zero-padding. Convergence for fixed inputs says nothing about convergence along a moving sequence of ever finer inputs at times chosen with the regulator.

**Discriminators.** Replacing $Q_t$ by $Q$ in the integrable flux estimate fails even for a static nonzero homogeneous charge. Dropping the massive outer growth breaks the bound on $\sigma^{-1}/\nu$. Dropping the spatial localization of the kinetic terms runs into UR-06's actual logarithmic dwell. For the physical positive-loading sequence the mass itself retains UR-03's delayed half at the horizon. The same family can still violate bounded quantum variance by UR-08 and QI-06. These distinct tests separate uniform classical amplitude control, relaxation time, and quantum covariance. The next issue is whether any comparably uniform estimate survives nonlinear native feedback. The present proof freezes the added-field dynamics at the correct linear order and does not control higher orders.
