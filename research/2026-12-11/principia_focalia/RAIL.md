# One rail, one clock, two different meanings of continuation

**IR-1 through IR-4 · PROVED LOCAL within the declared classical matter and ray model.** We give the proposed infinite loop a strong test. The apparatus returns to its starting internal ray, keeps the same gain, carries a monotone clock whose stress is included and accepts the signed four-pole data one shell at a time. The entire spacetime solution continues to arbitrarily late affine time even on the lock. One extra condition on a calibrated family of neighboring rays rules out every persistent bias.

This uses the [Luminis plane wave and logarithmic expansion](../../2026-12-10/principia_luminis/OPTICS.md), [Angustiae clock and characteristic-data boundary](https://github.com/femboy2112/SUCC/blob/8e1ca57e439e364bb8ead56323f430699832367a/research/2026-12-11/principia_angustiae/STREAMING_AND_CLOCK.md), [IG-1](GEOMETRY.md) and [IB-2](BANDS.md). The advance is the signed, sparse, increasing frequency bank. It makes a persistent bias too expensive in a **single** doubling interval at fixed gain, without requiring nonzero limiting optical slope or an explicitly programmed value of the bias.

See [IW-1–4](WINDING.md) and [ITC-1–3](TAILS.md) for two exact criteria that continue through focal points. The fixed-gain program below retains its original, stronger hypothesis.

## IR-1 · Prescribed coherent cycle without computing the score

For $j\ge4$ take $B=2^j$, $L=\lfloor 2\log_{16}B\rfloor$, $1\le h\le j$, $16\nmid h$, $1\le d<L$ and $k\in\mathcal K_d(h)$ of IB-1. Use the original $B$ raw records or the $B$ cofactors, consistently. Put

$$
\mathcal E_j=\sum_h 2^{-h}\sum_{d=1}^{L-1} E_d(h),\qquad
w_{hdk}=\frac{2^{-h}}{\pi^2 k^2},\qquad D=\sum_{h,d,k}w_{hdk}\le 1/6 .
$$

Keep colliding labels from different $h$ in distinct ports. The inequality follows from distinct absolute values within each $h$. The weights are determined before data acquisition. The following are finite ideal unitary operations in the current window. One may take a fixed countable Hilbert space with an inert vacuum and orthogonal, finitely supported registers, locally finite in time.

1. Beginning at the vacuum, rotate to vacuum amplitude $\sqrt{1-D}$ and amplitudes $\sqrt{w_{hdk}/(2B)}$ on each label $(h,d,k,\sigma,n)$, $\sigma=\pm1$, $n\in I_B$. This is one rotation in the plane of the vacuum and a known unit vector. A second register is blank.
2. Impose $e^{-2\pi i\sigma k y_n}$ using the acquired records. Apply the unitary clock DFT of sign $-\sigma$ in each block. At clock port zero the two amplitudes are $\sqrt{w_{hdk}/2}$ times conjugate empirical coefficients. Copy the post-transform basis label into the inverse wing with opposite orientation as in IG-1. Both phases and all failed ports stay in the unitary description.
3. On these paired labels turn a phase $e^{i\sigma k x}$ **only** at clock port zero, with $x$ making a fixed smooth nonconstant excursion from zero back to zero. Signed means cancel. In the projected Hilbert metric the squared speed on this stage, with any parameter $\tau$, is exactly
$$
Q_{\tau\tau}^{\rm turn}=\dot x^2\sum_{h,d,k}k^2w_{hdk}|\widehat\nu_B(k)|^2
=\dot x^2\mathcal E_j/\pi^2 .
$$
4. Undo step 2 and then step 1. Each shell finishes in the same vacuum. A phase-blind reading of the reduced density histories during the turn misses the excursion completely. Storing a second copy of $n$ before the DFT would replace $|\widehat\nu_B(k)|^2$ by $1/B$ even for the point lock. That mutation breaks the detector.

Use the one affine window $[2B,4B]$ after acquiring $[B,2B)$, with $\tau=\log(u/(2B))\in[0,\log 2]$. Assign preparation, phase input, DFT, label copy, turn and their reversals fixed disjoint subintervals, using smooth profiles constant near endpoints. Every finite unitary admits a Hermitian logarithm of norm at most $\pi$ by diagonalization. Use such interpolations on non-turn stages, leaving unused labels fixed. Hence their sum of instantaneous squared speeds is bounded by one constant $C$ independent of $j$. This prices their **ray motion**. It does not bound the number, locality or implementation cost of the underlying logical gates. In particular the phase input uses the actual residues modulo one. An oracle for those residues is an input to this construction.

Choose one gain $0<g\le1$ for all shells by keeping a separate inert reference of amplitude $\sqrt{1-g^2}$ and the whole cyclic branch at amplitude $g$. Denote the resulting normalized ray by $\Phi$. For a derivative on the cyclic branch the projected squared speed is at most $g^2$ times its squared Hilbert speed, with equality in the zero-mean turn. Thus for constants $c_x=\pi^{-2}\int\dot x^2\,d\tau>0$ and $C_x=\pi^{-2}\sup\dot x^2$ fixed by the profile,

$$
\int Q_{\tau\tau}^{\Phi}\,d\tau\ge g^2 c_x\mathcal E_j,\qquad
\sup Q_{\tau\tau}^{\Phi}\le g^2(C+C_x\mathcal E_j). \tag{5}
$$

The same finite Hermitian paths solve the Schrödinger equation, with the Heisenberg observables evolving by conjugation. In a horizontal phase gauge the instantaneous mean is zero and the variance is the projected squared speed. Even a vanishing expectation and exact cyclic return leave the variance term in (5). The underlying action unit remains a choice.

## IR-2 · A classical reacting solution with the clock paid

Use the Einstein–Hilbert action of IG-3 with matter target the product of a real canonically normalized scalar $\chi$ and the projective ray space with its positive Fubini–Study metric in IG units. On each bounded $u$ interval only finitely many components occur. Finite projective subspaces are totally geodesic, or check the null-field equations directly. Take $\chi(u)=\ell\log u$ for $u\ge1$ with $0<\kappa\ell^2/2<1/4$. A single clock increment $\ell\log2$ marks one doubling. Its growth is far slower than a fixed displacement per source tick. This clocks the windows, without claiming an internal tick-by-tick computation. Extend smoothly to earlier $u$ by cutting off the logarithm away from $u=0$, with the apparatus idle before its first window.

In Brinkmann coordinates set

$$
ds^2=-2du\,dv+dX^2+dY^2-V(u)(X^2+Y^2)du^2,\qquad
V(u)=\frac{\kappa}{2}\left[\chi'(u)^2+Q_{uu}^{\Phi}\right].
$$

The only Ricci component is $\mathrm{Ric}_{uu}=2V$, since minus one half the transverse Laplacian of $-V(X^2+Y^2)$ equals $2V$. Both matter equations hold because the inverse metric has $g^{uu}=0$, $g^{vu}=-1$, the volume density is constant and the fields depend only on $u$. Their full conserved stress in this action is null and agrees exactly with the curvature. The backreaction changes the transverse geodesic equation. The characteristic matter path itself remains free data, even with the clock. No clock-triggered gate or quantum stress expectation follows from this null ansatz.

**Continuation theorem.** Every record tape, including a persistent lock, gives a geodesically complete metric after the smooth extension just described. On any geodesic $u$ is affine. With nonzero $u$ speed use $u$ as parameter and solve $X''=-V X$, $Y''=-VY$. Linear equations with smooth locally bounded coefficients continue on every finite interval, and the conserved speed then gives $v$ by quadrature. For constant $u$ all other coordinates are affine. In particular the central null observer can keep going even when an initially neighboring bundle meets it. There need be no common bound on the late curvature. Plane fronts have infinite transverse extent. This is no claim about globally finite energy or asymptotic flatness.

## IR-3 · When the same loop excludes a biased source

Fix the transverse Jacobi scale $R(1)=R'(1)=1$, $R''=-VR$ in the above metric. This is a specified, initially expanding family in the two transverse axes, with deviation vectors $R e_X,R e_Y$ in a parallel frame along the central ray. Ask whether it has **no focal zero** for $u\ge1$. Then

$$
\boxed{
\exists\, g>0\ \text{fixed for all cycles with }R(u)>0\ \forall u\ge1
\quad\Longleftrightarrow\quad
\sup_j\mathcal E_j<\infty
\quad\Longrightarrow\quad
\text{normality of the completed source}.}
$$

**Necessity.** While the scale remains positive it is concave. Positivity on the entire future implies $R'\ge0$ and $R-uR'\ge0$ by the initial data and differentiation. Write $F=uR'/R\in[0,1]$. With dot denoting differentiation in log time,

$$
\dot F=F(1-F)-u^2 V.
$$

Integrate on one window. Equations (5) and the positive clock stress give

$$
\frac{\kappa}{2}\big[\ell^2\log2+g^2 c_x\mathcal E_j\big]
\le\int_{\log(2B)}^{\log(4B)} u^2 V\,d\log u
\le 1+\tfrac14\log2 .
$$

This bounds each bank regardless of the limiting slope. It remains necessary with additional nonnegative null stress in the same optical equation. A nonzero fixed bias at one primitive $h$ would force $\mathcal E_j\ge 2^{-h}\exp(cL)$ for some $c>0$ along a subsequence by [IB-2](BANDS.md), since eventually $h\le j$. This proves the last arrow. On the literal seed that conclusion is base-16 normality of π. The same implication holds for a variable gain with $\log(1/g_j)=o(j)$, by the exponential lower bound in $L\asymp j$. For this necessity statement reserve an idle subinterval at each window start to smoothly rotate the reference and vacuum amplitudes to the new gain before preparation. Its additional nonnegative stress can be dropped from the lower bound. No lower bound on $R'$ at infinity is used.

**Sufficiency for this model.** If the scores are bounded, (5) allows a single sufficiently small $g>0$ making $u^2 V\le1/4$ on every window, including the preparation, the clock and the gaps. The Riccati vector field at $F=1/2$ points inward, and at $F=1$ it points down or is tangent. Thus $1/2\le F\le1$, so $\sqrt u\le R(u)\le u$ and no first focal zero is possible. In fact the clock alone prevents a positive limiting slope. If $R'\to a>0$, then $R\ge au$ and $-R''\ge\kappa a\ell^2/(2u)$, a contradiction after integration.

## IR-4 · The two implications that fail, and a positive calibration

* **Continuation alone fails.** Take $U_0=-\pi/16$ with the original four poles. Then $z_n=0$ and $y_n$ lies within $O(B^{-2})$ of zero. Even the $h=1$ banks with $d\le L/2$ have all coefficients tending uniformly to one in modulus. The score diverges. The spacetime, central null observer, clock and ideal cyclic return all continue. Every fixed gain forces a focal zero. A zero of this calibrated transverse Jacobi map is compatible with a smooth metric and indefinite continuation of the observer.
* **Normality alone does not imply the bounded score.** The sparse zero-patch comparison of IB-3 has diverging score on a subsequence. For raw and snapped versions use just $L/3\le d\le L/2$ where per-coefficient completion error is $O(1/B)$ and the comparison modulus is $\gg1/\log B$. These histories are obtained by changing the initial seed. Thus demanding global optical regularity of this specific readout is stronger than proving normality.
* **The passing class is nonempty.** For Lebesgue-almost every fixed homogeneous seed $s$ in $[0,1)$ the scores are even summable over $j$. In the raw chart $U_n(s)=U_n(0)+16^n s$, so every nonzero character has exact mean power $1/B$ over $s$ by integrating distinct integer frequencies $k16^n$. Thus $\int\mathcal E_j(s)\,ds\le 3^{L-1}/B$ and the geometric series converges since $2\log_{16}3<1$. For snapping use $|e(ky_n)-e(kx_n)|\le 2\pi |k|/H_B$, $|k|\le j B^2$, the exponential growth of $H_B$, and $|v+w|^2\le2|v|^2+2|w|^2$. Nonnegative integration proves the assertion. This average supplies a control class. It gives no bound at the distinguished seed zero.

**Open physical and arithmetic inputs.** The source-conditioned susceptibility now has a precise role. The actual observer would have to generate the clocked gates from autonomous interactions, supply the records and phase reference, protect the inverse labels, and realize a reason that the marked Jacobi map stays nonsingular at this gain. None follows from Einstein evolution, reversibility or zero mean alone. Conversely a direct sparse upper bound on the authentic bank would suffice without the spacetime model. This is an angular interference test at each span, with the same ordered pair through the entire product in IB-3. It does not replace the weaker canonical [TARGET PS](../../../docs/principia/PROOF_SPINE.md).
