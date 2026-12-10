# A reacting carrier must relinquish its native scale or pay for the signal

## L15 · Comparison with the actual native radial equation — PROVED LOCAL

This continues [Demonis DM-08](https://github.com/femboy2112/SUCC/blob/de473294581745f31646e45e6569cdcc7ac37e17/research/2026-12-10/principia_demonis/FOCUSING.md), a parallel branch. The comparison keeps the kinetic function of [Incarnationis IC-02/03](../../2026-12-09/principia_incarnationis/NATIVE.md) and the reference exterior of [CJ-02](../../2026-12-09/principia_coniunctionis/GEOMETRY.md). DM-08 bounds the integral of detector stress times the **actual** radius. We obtain a different bound using the **reference radius squared**, allowing the actual native scalar, radius and initial expansion to change.

### Domain and theorem

Match two affine parameters $u\ge1$ once, with fixed origins and units. The reference is an outgoing radial null ray with positive Killing energy $E$ in the static exterior. $E$ is only a reference calibration. Write $c=d(d-1)>0$, $d\ge2$, $\beta>0$ as in CJ-02, $Y_0$ for its scalar, $\rho$ for its radius, and $D=Y_0^2-c$. Then

$$
Y_0'=\frac{E Y_0}{\sqrt D},\quad \rho^2=\beta Y_0,\quad
V_0=-\frac{\rho''}{\rho}=\frac{E^2(Y_0^2+c)}{4D^2}.
$$

These identities follow by differentiating the native radial chart with $X'=E$. Since $Y_0'\to E$, $\rho^2\sim\beta E u$ and $u^2 V_0\to1/4$. This is the critical inverse-square coefficient from L6.

Now consider **any** future affine radial ray in a reacting solution with $r>0$, $Y>\sqrt c$ throughout, obeying the null Einstein equation

$$
-\frac{r''}{r}=\Phi'(u)^2+V_{\rm extra}(u),\qquad
\frac{d\Phi}{dY}=\sqrt{\frac{\kappa K(Y)}{2}}
=\frac{\sqrt{Y^2+c}}{2Y\sqrt{Y^2-c}},\qquad V_{\rm extra}\ge0 .
$$

Here $\Phi'(u)$ means $d\Phi(Y(u))/du$. The kinetic function is exactly $K(Y)=(Y^2+c)/(2\kappa Y^2(Y^2-c))$. A separate detector contribution $0\le V_{\rm det}\le V_{\rm extra}$ must be part of the actual null contraction. Potentials proportional to the metric do not contribute. The equation follows in the canonical radial model when all remaining null stresses are nonnegative. No static relation $r^2=\beta Y$ for the reacting solution is imposed. Assume classical regularity for the identities below, for example $C^2$ positive radii and $C^1$ scalar fields.

**Claim.** There is a finite constant $C$ independent of the endpoint $U$ such that

$$
\boxed{\quad
\frac{Y(U)}{Y_0(U)}\le
C\exp\left[-\frac{1}{w(1)}\int_1^U \rho^2 V_{\rm det}\,du\right],
\qquad w=\frac{\beta E\,Y_0\sqrt{Y_0^2+c}}{2(Y_0^2-c)} .
\quad}
$$

In particular even $\limsup_{u\to\infty}Y/Y_0>0$ forces a finite reference-weighted detector charge. This is weaker than requiring the reacting scalar to track the reference at every late time. The radius need only stay positive. The constant may depend on initial data and calibration.

### Proof

Set $\Delta=\Phi(Y)-\Phi(Y_0)$, $\Phi_0=\Phi(Y_0)$, and
$z=\rho^2(r'/r-\rho'/\rho)$. Then $V_0=\Phi_0'^2$ and $w=\rho^2\Phi_0'$. Differentiating the two logarithmic derivatives gives the exact identity

$$
z'=-z^2/\rho^2-\rho^2(\Delta'^2+V_{\rm extra})-2w\Delta'.
$$

The square terms quantify the cost of radius and scalar response. This is also the ground-state transformation with relative amplitude $r/\rho$ and time $d\tau=du/\rho^2$, which runs to infinity logarithmically. After integration by parts,

$$
\int_1^U\left(\frac{z^2}{\rho^2}+\rho^2\Delta'^2+\rho^2 V_{\rm extra}\right)du
=z(1)-z(U)+2w(1)\Delta(1)-2w(U)\Delta(U)+2\int_1^U w'\Delta\,du.
$$

There are three bounds that make this useful in the actual native chart.

1. Future positivity and $r''\le0$ force $r'\ge0$ everywhere. Thus $-z\le\rho\rho'=\beta E Y_0/(2\sqrt D)$ is bounded above.
2. $w$ decreases to $w_\infty=\beta E/2>0$. Indeed the derivative of $Y\sqrt{Y^2+c}/(Y^2-c)$ in $Y$ is $-c(3Y^2+c)/((Y^2-c)^2\sqrt{Y^2+c})$. Hence $|w'|=O(u^{-3})$ at infinity.
3. $\Phi(Y)-\frac12\log Y$ is bounded throughout $Y>\sqrt c$. Its derivative is integrable at the lower endpoint by an inverse square-root bound, and is $O(Y^{-3})$ at infinity. In particular $\Delta\ge-C_1-\frac12\log(1+u)$ for a constant $C_1$ since $Y$ is bounded below and $Y_0=O(1+u)$. Thus $\int_1^U w'\Delta$ is bounded **above** uniformly, even if the scalar falls far behind.

The identity now gives $\int_1^U \rho^2 V_{\rm det}\le C_2-w(U)\log(Y(U)/Y_0(U))$. Enlarge $C_2$ to be positive, divide by $w(U)\in[w_\infty,w(1)]$ and exponentiate. This proves the bound. The same argument controls the entire nonnegative left-hand side. On the unchanged reference all squares and excess terms vanish.

**Matched initial data.** If $z(1)=\Delta(1)=0$ and $Y\ge Y_0$ at every later time, even a single nonzero extra pulse is impossible on a positive-radius infinite ray. Indeed $w'\Delta\le0$ and $w\Delta\ge0$. After such a pulse the integrated identity would imply $-z(U)\ge b+\int_{U_*}^U z^2/\rho^2$ with $b>0$. The positive right side $J$ satisfies $J'\ge J^2/\rho^2$. Integrating $(1/J)'\le-1/\rho^2$ contradicts $\int^\infty du/\rho^2=\infty$. This is why demanding no lag at all would be too strong even for a normal stream with finite transient response.

## L16 · Consequence and falsifiers — CONDITIONAL for the actual BBP observer

Suppose on one such history the detector achieves, for some $g>0$ and all sufficiently late $n$,

$$
\int_n^{n+1} V_{\rm det}\,du\ge g S_n/n^2-\eta_n,\qquad
\eta_n\ge0,\qquad\sum n\eta_n<\infty .
$$

A positive limsup of $Y/Y_0$ now gives $\sum S_n/n<\infty$ by $\rho^2\sim\beta Eu$. Therefore the source is normal by L4–L6. Equivalently if the source is nonnormal, any future positive-radius ray meeting these calibration and positivity assumptions must have $Y/Y_0\to0$. A sustained constant lock would even force a polynomial upper bound on the ratio. Total unweighted detector focusing could be finite throughout. This strengthens the test one can attempt on a reacting native solution. It does not assume a conserved Killing energy for that solution.

**Exact controls.** A constant mismatch of initial optical slopes contributes only a boundary term. Replacing the actual solution by the frozen reference and adding a positive detector while retaining $r=\rho,Y=Y_0$ violates the equation immediately. Conversely take the radial equation alone on a sufficiently late tail, put $\Phi(Y)=\Phi(Y_0)/2+C_3$ and use the locked L5 pulses as $V_{\rm extra}$. Choose the constant to stay in the field range. Then $Y/Y_0\to0$ by the logarithmic asymptotic. The total potential obeys $u^2 V\le u^2 V_0/4+10/64<1/4$ eventually. Starting with $ur'/r=1$, the L6 barrier gives positive radius indefinitely despite the lock. This is a comparison for the radial equation, **not** an existence assertion for the other native Einstein–matter equations. It shows why a bound on relative scalar lag matters.

**Outstanding dynamics.** The plane wave realizes the pulse stress in its own model. Transplanting it to the radial model would require an actual coupled solution with the stated coverage and control of all other fields. No such transplantation is inferred. A strong next test is whether the native characteristic constraints and evolution imply recurring $Y\ge\epsilon Y_0$ for any $\epsilon>0$ while maintaining the detector's gain. A timelike observer surviving forever, an apparently neutral talisman or a complete geodesic with caustics supplies none of those guarantees by itself.
