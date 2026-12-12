# ST23–24 · What energy buys a visible digit phase?

[PR #896](https://github.com/femboy2112/SUCC/blob/2c7f8354a4dc890f576d8d31e49c59f896ab3179/research/2026-12-11/principia_vacui_compressi/README.md) proves a Gaussian forgetting bound for a squeezed packet and supplies a fixed Gaussian test. We ask which preparations can escape this loss, allowing even non-Gaussian wavefunctions. A shared reference can also change the answer. This concerns one specified position measurement, with momentum in units $\hbar=1$. It is distinct from the energy curvature in [ST19](GAUSSIAN.md).

## ST23 · A sharp energy scale for arbitrary packets

Let $\psi\in H^1(\mathbb R)$ have norm one, $\widehat P=-i\partial_x$, and let $X$ have law $|\psi|^2 dx$. At depth $n$ read only $Y=\{b^n X\}$, $b=16$. Denote $a_h={\bf E}\exp(2\pi i hY)$ and $s=\|(\widehat P-\langle\widehat P\rangle)\psi\|$. Then

$$
 |a_h|^2\le\frac{s^2}{s^2+\pi^2 h^2 b^{2n}}\quad(h\ne0),\qquad
 d_{\rm TV}(\mathcal L(Y),dt)\le\frac{s}{2\sqrt3\,b^n}.
$$

**Proof.** For $V=e^{i\lambda x}$, $\lambda=2\pi h b^n$, the product rule gives $[\widehat P,V]=\lambda V$ on $H^1$. In the expectation of the commutator subtract the means of both operators. Cauchy applied twice gives $|\lambda a_h|\le2s\sqrt{1-|a_h|^2}$, since centering $V$ and $V^*$ on this state gives equal norms. The squared coefficients are summable. Fourier uniqueness and Parseval identify the law's density and bound its squared $L^2$ distance to Haar by $s^2/(3b^{2n})$, using the Basel sum or the Fourier series of $B_2$. Apply Cauchy on the unit interval.

In particular, retaining any fixed character with visibility $|a_h|\ge \eta\in(0,1)$ requires

$$
 E_{\rm kin}=\tfrac12\langle P^2\rangle\ \ge\
 \frac{\pi^2 h^2 b^{2n}}2\,\frac{\eta^2}{1-\eta^2}
$$

in form sense. The order is attained by taking position Gaussian of variance $\tau^2 b^{-2n}$ and real square-root wavefunction. Then $|a_h|=\exp(-2\pi^2 h^2\tau^2)$ and $E_{\rm kin}=b^{2n}/(8\tau^2)$. Thus the cost of constant visibility in this experiment has sharp **order** $256^n$. The commutator is the Heisenberg part of the argument. The Green weight $h^{-2}$ appears when all modes are combined.

This result also holds for a mixture with finite mean kinetic energy, replacing $s^2$ by twice that energy. Indeed the function $x/(x+c)$ is concave for $x\ge0,c>0$. Apply Jensen after convexity of squared modulus. In any family of such preparations with energy $o(256^n)$ the position-only readout tends in TV to uniform for **every** translation sequence. This proves loss of center information even when the translating values are known to follow an exact radix evolution.

## ST24 · Paired measurements and the missing resource

The same single-packet statement cannot be applied separately to two correlated reports and then used to discard their difference. Let $X$ have the original Gaussian density, and set $Y=X+\alpha$ by classical reuse. Marginally both wrapped readings approach Haar. Their difference modulo one after shifting is exactly $\{b^n\alpha\}$. This is a valid arithmetic circuit with a supplied shift, and has a singular joint position law. In the fully rational version translate by $b^{-n}U_n$ and incur only circular error $T_n$.

What if both coordinates really come from a joint wavefunction $\Psi\in H^1(\mathbb R^2)$? Use $V=\exp(i\lambda(y-x))$ and the relative momentum $P_-=(P_y-P_x)/2$. Now $[P_-,V]=\lambda V$. The same proof with $s=\Delta P_-$ applies to the **difference** law, regardless of entanglement. Since
$\|P_-\Psi\|^2\le(\|P_y\Psi\|^2+\|P_x\Psi\|^2)/2$,
the sum of the two kinetic energies must again be $\Omega(256^n)$ to retain any fixed nonzero visibility. A product of a fixed Gaussian in $(x+y)/2$ and a narrowed one in $y-x$ realizes this order. The singular classical joint law lies outside this model. Finite kinetic energy, programmable arithmetic reuse and access to a shared classical reference have different implications.

**Controls and scope.** A centered plane-wave modulation changes mean momentum but leaves all position statistics fixed. Separation of the mean in the proof is essential for a sharp diagnostic. The rational program in ST21 has no assumed preparation of a physical narrow packet. This resource lower bound applies neither to symbolic computation nor to the separately marked response measurement. Testable finite checks on a circle analogue, including the joint relative coordinate and wrong momentum, are in [aperture.py](aperture.py).
