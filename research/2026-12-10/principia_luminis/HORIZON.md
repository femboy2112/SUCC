# Relative clock shifts at the native Einstein–Rosen seam

## L8 · What the exterior states cannot determine — PROVED LOCAL under PO-07/08

Return to the **existing** [Pontis PO-07/08](../../2026-12-09/principia_pontis/NATIVE_BRIDGE.md) geometry. This part uses neither a plane-wave horizon nor a tensor product of two continuum Hilbert spaces. The inputs are a smooth four-dimensional static bifurcate Killing horizon, a fixed identification of the two sides across the bifurcation surface, surface gravity $\kappa_s>0$, and a stationary Hartle–Hawking–Israel (HHI) Hadamard state $\omega$ for a free real massive scalar. In the native normalization $h=d-1/2$, $\kappa_s=2h$. Existence is inherited under the hypotheses in [Sanders](https://arxiv.org/abs/1310.5537) and [Gérard](https://arxiv.org/abs/1608.06739). The paper calculation below is conditional on those background inputs.

On the algebra of the **disconnected open wedges** apply Killing flow with rapidity $s$ (time $s/\kappa_s$) on the left and identity on the right. Write $\omega_s$ for the resulting state. Each exterior marginal remains exactly the same by stationarity. This relative action is legitimate on the wedges, which are causally disjoint in the fixed domain. For compactly supported probability $\mu$ on rapidity let $\omega_\mu=\int\omega_s\,d\mu(s)$. A mixture need not be quasifree. All claims about extension use its two-point function.

Take matched points at proper distances $a>0$ on opposite sides of the time-symmetric slice near one fixed bifurcation point, at the same angular coordinates. Write $W_\mu(a,t)$ for their cross two-point function with an added left comparison boost $-t$. For each fixed $t$,

$$
\boxed{\qquad
\lim_{a\downarrow0}16\pi^2a^2 W_\mu(a,t)
= \int \operatorname{sech}^2((s-t)/2)\,d\mu(s) =: B_\mu(t).
\qquad}
$$

**Proof.** The linearized Killing action at the bifurcation point is a Lorentz boost in the normal plane. This follows directly from $K=\kappa_s(V\partial_V-U\partial_U)$ in PO-07. In a local orthonormal frame the leading right coordinates are $(0,a)$ and the transformed left coordinates $(-a\sinh(s-t),-a\cosh(s-t))$, up to orientation of time. The leading squared spacelike interval is $4a^2\cosh^2((s-t)/2)$. For bounded rapidities the small-separation expansions are uniform, and the coefficient is bounded away from zero after dividing by $a^2$. The four-dimensional Hadamard leading term at spacelike separation is $1/(4\pi^2\,{\rm distance}^2)$ in the canonical scalar normalization. The smooth coefficient tends to one and the logarithmic and smooth remainders vanish after multiplication by $a^2$. Integrate the uniform limit. See [Fewster, The art of the state, §2](https://arxiv.org/pdf/1803.06836) for the local form and smooth difference property.

**Rigidity.** $\omega_\mu$ can extend as a Hadamard state across this fixed seam **if and only if** $\mu=\delta_0$. An extension would differ from the reference by a smooth two-point function near the bifurcation point. At $t=0$ it must give $B_\mu(0)=1$. The kernel is bounded above by one, strictly less for every nonzero shift. Conversely $\delta_0$ recovers the reference. In particular

$$
1-B_\mu(0)=\int\tanh^2(s/2)\,d\mu(s)
\ \ge\ \tanh^2(\epsilon/2)\,\mu\{|s|\ge\epsilon\}.
$$

Any fixed nonzero shift, however small, fails this test. The conclusion addresses relative shifts of one whole exterior **with geometry, points and gluing held fixed**. It does not prohibit smooth evolution of globally prepared states, changes of slicing or a distinct geometry with a different identification. A global common Killing translation gives the original state. No claim about traversability, holographic complexity or a singularity produced by a local operation follows.

**Recovering the signed shift distribution.** The zero-offset reading is even. The complete scan in $t$ is injective on compactly supported laws. Put $x=e^s$, $z=e^{-t}$. For small $z>0$ the integral of $4zx/(1+zx)^2$ has the absolutely convergent expansion $4\sum_{m\ge1}(-1)^{m-1}m z^m\int x^m\,d\mu$. The zeroth moment is one. Equality of scans yields equality of all moments on a common compact interval, hence equality of pushforwards by polynomial approximation. The logarithm recovers the laws. This proves identifiability with ideal data, without promising stable moment inversion. For example shifts $\pm\log2$ both give $8/9$ at zero, but give $1$ and $16/25$ at comparison offset $\log2$.

## L9 · One signed program, two geometrical comparisons — PROVED LOCAL as an encoding

For each actual stage $n$ prepare a mixture on the disconnected wedges using precisely the active labels and durations $p$ of [L4](OPTICS.md). Use rapidity $s=2\operatorname{artanh}(a_{n,k,r,s'}/2)$ at a label $(k,r,s')$, with unused mass placed at zero. All rapidities are bounded by $\log3$. This calibration is **chosen**, not derived from the Einstein equations. No normality oracle is needed. The same mixture can be defined by finite frequencies and conditional preparations in a mathematical comparison experiment.

$$
\boxed{\quad
4(1-B_{\mu_n}(0))=S_n
=\frac{n^2}{G}\int_n^{n+1} V(u)\,du .
\quad}
$$

The first equality follows from $\tanh(s/2)=a/2$ and the second from the pulse integral. Bounds would suffice. Any continuous shift function of the signed covariance with its sole zero at zero gives the same vanishing criterion by compactness and the positive fixed weights.

It follows that the following are equivalent for the selected source.

* $\pi$ is normal in base 16.
* $\mu_n$ converges weakly to $\delta_0$.
* Every weak limit of the rapidity laws defines a wedge mixture admitting a Hadamard extension through the fixed seam.
* The calibrated dyadic Heisenberg transfer in L7 tends to its vacuum value.

For the middle equivalence use compactness and L8. Extension is tested on **limit laws**. If $S_n>0$, the corresponding finite-stage wedge mixture already fails smooth extension. This construction never sends a non-Hadamard source through the semiclassical Einstein equations. Indeed, requiring a smooth global extension of every finite-stage mixture would incorrectly demand exact empirical independence at every stage.

The aperture limit also matters. At fixed positive separation the two-point function of a weakly vanishing shift law tends locally to the reference for matched spacelike points. At any fixed nontrivial law the unscaled difference is singular as $a\downarrow0$. The scaled leading coefficient is the stated diagnostic. No uniform convergence of unscaled stress or exchange of differentiations with this limit is claimed.

## Interpretation and next falsifier

[Maldacena and Susskind](https://arxiv.org/abs/1306.0533) motivate investigating which entanglement patterns can support a common geometry. [Susskind](https://arxiv.org/abs/1411.0690) distinguishes the information in an entanglement amount from that in time evolution and complexity. Here the exterior restrictions stay fixed while the relative clock can be reconstructed from joint data. The precise statement concerns this marked shift family. Neither a complexity law nor a universal ER=EPR identity is proved.

The two calculations share the same input by design. Their agreement is therefore **one encoding with two responses**, not independent evidence that physical gravity enforces arithmetic scrambling. A decisive next test would derive a native reciprocal coupling, including its controller stress, which produces the relative comparison without specifying it in boundary data. Test the locked input with that same coupling. A law that forces identical smooth extension for both inputs has lost the dependence channel.
