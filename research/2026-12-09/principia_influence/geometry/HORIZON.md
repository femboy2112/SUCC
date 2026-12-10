# A regular Oily Killing horizon, distinct from its curvature seam

## Object, provenance and verdict

**PROVED LOCAL:** the Gamma-limit metric already constructed in
[CA-09–10](../../principia_causalis/CURVED_CLOCK.md) has a regular, nonextremal
Killing horizon. Its location differs from the degenerate curvature seam. The
native finite-clock metric has a unique late-clock null characteristic tending
to this horizon, with a computable first displacement. The native scaling
field's norm-zero curve is a different curve and is not null.

Read-only mathematical donor: SUCC PR #780, commit
`fdc7f652c4d60dbba12591d37e44595e3620fa6d`, and PR #778's
[OILY_BOOST.md](../../principia_relativitatis/OILY_BOOST.md). The choice of Hessian
metric and its curvature formula belong to those donors. This file adds the
Killing horizon, static coordinate reduction, affine-parameter distinctions and
native null-characteristic theorem. It does not identify a rational place with
a spacetime point or prove a global black-hole event horizon.

The author's strongest useful reading is: *the source-derived observer geometry
may contain distinct changes in causal accessibility and curvature, and those
should be located by actual metric invariants.* It survives in the explicitly
chosen metric. The statement that any boundary is automatically a singularity
or an event horizon fails the distinct exact witnesses below.

## GH-01. Exact horizon of the limiting metric

Fix `r>1`; the native lag construction has `r=m+2`, where `m>=0` is the number
of fixed lag factors. Put

\[
 a=2r-1,\qquad c=r(r-1),\qquad y_0=\sqrt c,\qquad H=\frac a2.
\]

On `M=R_tau x (y_0,infinity)`, use the donor metric

\[
\begin{aligned}
 g&=r\,d\tau^2+2\,d\tau(dy-y\,d\tau)
       +\frac{r-1}{y^2}(dy-y\,d\tau)^2\\
  &=E(y)d\tau^2+2F(y)d\tau dy+G(y)dy^2,\\
 E&=a-2y,\qquad F=1-\frac{r-1}{y},\qquad G=\frac{r-1}{y^2}.
\end{aligned}
\]

It is Lorentzian because

\[
 \det g=\frac c{y^2}-1<0.
\]

We use positive norm for timelike vectors. All statements about nullness and
regularity are independent of an overall metric-sign convention. No physical
clock unit or asymptotic time normalization is prescribed.

The scaling field `K=partial_tau` is Killing because every coefficient is
independent of `tau`. The hypersurface `mathcal H={y=H}` is a Killing horizon:

\[
 K^2|_{\mathcal H}=0,\qquad
 g^{yy}|_{\mathcal H}=0,\qquad
 K^\flat|_{\mathcal H}=\frac1a\,dy.
\]

The last identity proves that the nonzero Killing vector is both tangent and
normal to the null hypersurface. This is more than identifying a zero of a
metric coefficient. It is regular, since

\[
 H^2-y_0^2=\frac14,\qquad
 \det g|_{\mathcal H}=-\frac1{a^2}\ne0.
\]

The scalar curvature from CA-10 is

\[
 \mathcal R(y)=\frac{2cy}{(c-y^2)^2},\qquad
 \mathcal R(H)=16ca.
\]

It is finite at the horizon and diverges at `y_0`. The original `(tau,y)`
coordinates are smooth through `H`; no extension is needed merely to cross it
at a finite value of `tau`.

**Surface gravity.** Define the oriented quantity by
`nabla_K K=kappa K` on the horizon. The Killing identity gives

\[
 K^b\nabla_bK_a=-\tfrac12\partial_a(K^2)= (dy)_a,
 \qquad \boxed{\kappa=a=2r-1}.
\]

This is the normalization associated with `tau=log N`. Rescaling `K` by a
constant rescales `kappa` by the same constant. It is not a measured temperature
or a normalization-free physical acceleration.

The two null slopes for curves parametrized by `tau` are

\[
 \frac{dy}{d\tau}=s_\pm(y)
 =\frac{-F(y)\pm\sqrt{F(y)^2-E(y)G(y)}}{G(y)}.
\]

At `H`, `s_+(H)=0`, `s_+'(H)=a`, and `s_-(H)=-H/(r-1)`. Thus the horizon is
one entire null characteristic, with nonzero linear transverse rate in this
parametrization. `tau` is not a global time function: `g^{tau tau}=G/det g<0`.
One must choose a time orientation before assigning “future” to other null
curves; increasing `tau` by itself does not classify every causal direction.

**Scope.** The timelike-K static region is `y_0<y<H`; `K` is spacelike for
`y>H`. No asymptotic future boundary has been declared here. Calling `H` a
black-hole event horizon would require a global completion and a specified
notion of escape. The Killing-horizon statement needs neither of those choices.

## GH-02. Static coordinates and two different affine boundaries

On either side of `H`, introduce

\[
 t=\tau+\int^y\frac{F(s)}{E(s)}\,ds,\qquad
 x(y)=\int_{y_0}^y\frac{\sqrt{s^2-c}}s\,ds
 =\sqrt{y^2-c}-\sqrt c\arccos\frac{\sqrt c}{y}.
\]

Then `x'>0` throughout the Lorentzian region and direct substitution gives

\[
 g=E(y)dt^2-\frac1{E(y)}dx^2.
\]

This static chart fails at `H`, while the preceding chart does not. A second
curvature calculation uses

\[
 \frac{dE}{dx}=-\frac{2y}{\sqrt{y^2-c}},\qquad
 \frac{d^2E}{dx^2}=\frac{2cy}{(y^2-c)^2}=\mathcal R(y).
\]

It also gives `|dE/dx|_H/2=a`, agreeing with the connection calculation. These
are different algebraic checks of the same selected metric; they are not
independent evidence for physical gravity.

For a non-horizon affinely parametrized null geodesic with nonzero conserved
Killing energy `epsilon=E dot t`, the null constraint implies

\[
 \dot y^2=\frac{\epsilon^2 y^2}{y^2-c},\qquad
 \left|\frac{d\lambda}{dy}\right|
 =\frac{\sqrt{y^2-c}}{|\epsilon|y}.
\]

Consequently it reaches `y_0` at finite affine parameter. The scalar diverges
there, so a nondegenerate `C^2` extension cannot attach a regular limiting point
at that boundary. This is a genuine curvature obstruction of this *declared
metric*. The underlying native probability density is nonsingular there.
The same affine integral is finite at `H`, with finite nonzero `|dy/dlambda|`.
A null ray intersecting `H` at finite `tau` continues in the existing regular
patch. The other characteristic family can approach a horizon endpoint as
`tau` tends to infinity in magnitude and require the extension below. The
affine distance to `y=infinity` is infinite because the displayed integrand
tends to `1/|epsilon|`.

The horizon generator itself has `nabla_KK=aK`, so an affine parameter is

\[
 \lambda=\lambda_0+C e^{a\tau},\qquad C>0.
\]

The limit `tau -> -infinity` therefore lies at finite affine parameter in the
original patch, despite finite curvature. This endpoint is removable by a
local Kruskal-type extension. To see this without assuming it, put

\[
 x_*'=\frac{\sqrt{y^2-c}}{yE(y)},\quad u=t-x_*,\quad v=t+x_*.
\]

With `z=y-H`, both `t-tau` and `x_*` equal
`-(1/(2a)) log|z|` plus analytic functions near zero. Therefore `u=tau+O(1)`
and `v=tau-(1/a)log|z|+O(1)`. Choose the integration constants compatibly and
set

\[
 U=e^{au},\qquad V=\operatorname{sgn}(z)e^{-av}.
\]

Their product is `z` times a positive analytic factor, with a nonzero derivative
at zero. The metric becomes

\[
 g=-\frac{E(y)}{a^2UV}\,dU\,dV,
\]

whose coefficient extends analytically and nonvanishingly across `UV=0`.
The implicit function theorem supplies `y=y(UV)`. Extending to `U=0` adds the
missing finite-affine endpoint and the second horizon branch locally. This
proves that finite affine incompleteness of the original chart was not itself
a curvature singularity. It does not assert a maximal global extension.

## GH-03. Native metric: norm-zero is not null, but a late null branch exists

Fix the actual lag list and let

\[
 D=\frac{7+\sum_i k_i}{2}>0,\qquad N=e^\tau,\qquad v=y/N.
\]

The donor's native source has a positive analytic expansion

\[
 \rho(v)=C_0v^{r-1}(1-Dv+O(v^2)),\qquad C_0>0.
\]

Its exponential tail permits Laplace expansion after multiplication by each
fixed power of `v`. Expanding the resulting raw moments, rather than formally
differentiating an uncontrolled remainder, gives

\[
 A(N)=\frac r{N^2}-\frac{2rD}{N^3}+O(N^{-4}),\qquad
 C(v)=\frac{r-1}{v^2}+O(1).
\]

The same expansions hold with the derivatives needed below, uniformly on each
fixed compact positive `y` interval. The real-analytic local source factor and
exponential tail justify this finite-order differentiated expansion.

The exact native metric in `(tau,y)` has coefficients

\[
\begin{aligned}
 E_N&=N^2A(N)-2y+\frac{y^2}{N^2}C(y/N)
     =a-2y-\frac{2rD}{N}+O(N^{-2}),\\
 F_N&=1-\frac{y}{N^2}C(y/N)=F(y)+O(N^{-2}),\\
 G_N&=\frac1{N^2}C(y/N)=G(y)+O(N^{-2}).
\end{aligned}
\]

`K=partial_tau` is no longer Killing. By the implicit function theorem, its
norm-zero set has the unique local graph

\[
 y_K(N)=H-\frac{rD}{N}+O(N^{-2}).
\]

The tangent `T_K=partial_tau+(dy_K/dtau)partial_y` satisfies

\[
 g_N(T_K,T_K)=\frac{2rD}{aN}+O(N^{-2})>0
\]

for all sufficiently large `N`. Thus that curve is timelike in the declared
sign convention, not null. A vanishing norm of a chosen coordinate field is
insufficient to establish a horizon in a nonstationary metric.

Nevertheless a precise native continuation of the limiting null branch exists.
For all sufficiently large `tau` and `y` in a fixed neighborhood of `H`, solve
the null ODE using the branch continuous from `s_+(H)=0`:

\[
 \frac{dy}{d\tau}
 =-\frac{E_N}{F_N+\sqrt{F_N^2-E_NG_N}}.
\]

The denominator is bounded away from zero there. For `z=y-H`, smooth expansion
gives

\[
 z'=az+arD e^{-\tau}+R(\tau,z),\quad
 |R|\le C(z^2+e^{-\tau}|z|+e^{-2\tau}),\quad
 |\partial_zR|\le C(|z|+e^{-\tau}).
\]

On a late interval `[T,infinity)`, impose `z(tau)->0`. Equivalently,

\[
 z(\tau)=-\int_\tau^\infty e^{a(\tau-s)}
       [arD e^{-s}+R(s,z(s))]\,ds.
\]

On a sufficiently large ball for the norm `sup_(tau>=T) e^tau |z(tau)|`, this
map preserves the ball and is a contraction when `T` is large. Its linear
term integrates exactly to `-arD e^-tau/(a+1)`. The remainder is `O(e^-2tau)`.
Since `a+1=2r`, the solution is

\[
 \boxed{y_{\rm null}(N)=H-\frac{HD}{N}+O(N^{-2}).}
\]

Uniqueness holds among solutions that remain in this local neighborhood at
late times and tend to `H`: a difference satisfies `delta'=(a+o(1))delta` and
cannot tend to zero unless identically zero. In particular,

\[
 y_{\rm null}(N)-y_K(N)=\frac{D}{2N}+O(N^{-2}).
\]

This is a late-clock null characteristic. It is not an asserted finite-clock
Killing horizon, global event horizon or null curve through a specified early
arithmetic state. Its construction uses the same positive source preparation
as the original metric and remains insensitive to the homogeneous BBP seed.

## Crucible, controls and boundary

The accompanying `horizon_probe.py` computes Christoffels, Ricci and scalar
directly, checks the static-coordinate route separately, verifies the native
first-order coefficients and preserves exact results in `horizon_receipt.json`.
The following controls were specified before running that instrument.

An exactly solvable finite-clock positive control uses
`rho(v)=v^(r-1)exp(-Dv)`. The affine coordinate translation `M=N+D` reduces its
metric exactly to the Gamma model, so its horizon in `y=Nv` coordinates is
`H N/(N+D)`. Direct substitution into its null equation verifies this identity
to all orders and recovers both the `-HD/N` displacement and the `D/(2N)` gap
from the norm-zero curve. This control is distinct from the native Oily source;
it calibrates the deformation algebra without a numerical integration.

| Rival assertion | Discriminating probe | Verdict |
|---|---|---|
| The curvature seam is the horizon | Compare `H^2-c` and `det g(H)` | **REFUTED:** `1/4` and `-1/a^2` |
| A Killing horizon requires nonzero curvature | Gamma-family control `r=1` | **REFUTED:** flat metric `(1-2y)d tau^2+2d tau dy` has a regular horizon at `y=1/2` |
| Surface gravity is insensitive to orientation | Reverse the sign of the mixed coefficient | **REFUTED:** oriented `kappa` changes from `a` to `-a` |
| Native norm-zero and null curves coincide | Compare tangent norm and first displacement | **REFUTED:** norm-zero tangent is `2rD/(aN)+O(N^-2)` |
| These geometric invariants force actual-source normality | Change only the homogeneous BBP seed | **REFUTED as a source-identification argument:** every displayed metric quantity remains unchanged while completed phase changes |

The `r=1` control is an auxiliary Gamma model, not a native lag order. The
last row invokes the exact same-forcing seed obstruction preserved in CA-10;
it is not an empirical claim that an uncomputed particular alternative seed
has any specified digit statistics.

In two dimensions, direct curvature algebra gives
`Ric=(R/2)g`, hence the Einstein tensor vanishes identically. This probe checks
that identity for the displayed metric as well. Vacuum Einstein equations
alone therefore do not select this geometry or supply a source-backreaction
law. A separately declared action with extra fields can provide a gravitational
toy completion; an inverse-designed action is still different evidence from
deriving it from the arithmetic source. No entropy area law, thermodynamic
temperature or physical charge follows from this calculation.

**Next falsification opportunity.** Transport the actual *signed* selected
phase readout into this geometry with an explicit map and quantify what the
null characteristic controls that the positive preparation did not already
control. A candidate that stays invariant under the seed lock cannot establish
the missing selected cancellation. The new horizon is intrinsic theorem value
for the declared observer metric; the arithmetic bridge remains **OPEN**.

## External references and exact attribution

- David Tong, *General Relativity*, chapter 6,
  <https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S6.html>:
  standard distinctions between regular horizons, curvature singularities and
  coordinate extensions. Those definitions are used here; our metric and
  horizon formulas are derived above, not claimed to appear in that source.
- D. Grumiller, W. Kummer and D. V. Vassilevich, *Dilaton Gravity in Two
  Dimensions*, <https://arxiv.org/abs/hep-th/0204253>:
  reference for gravitational models with additional fields in two dimensions.
  The elementary Einstein-tensor identity used here is explicitly derived and
  checked, independent of importing an unexamined model from that review.

Primary-source pages checked on 2026-12-09. No claim of novelty in general
relativity is made. The contribution is the exact specialization to the pinned
SUCC metric and its native asymptotic deformation.
