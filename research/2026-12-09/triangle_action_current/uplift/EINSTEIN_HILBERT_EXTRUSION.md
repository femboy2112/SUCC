# Extruding the triangle into an Einstein–Hilbert action

**Status:** classical dimensional reduction with an explicit proof, plus a new
application to the pinned Oily metric. No claim of academic priority, a physical
spacetime, or a pi-normality estimate. The circle, its radius and its connection
below are **additional declared geometry**; the combinatorial Pascal extrusion
does not uniquely provide them.

The inherited metric and its curvature are CA-09/10 at
`fdc7f652c4d60dbba12591d37e44595e3620fa6d`; its static coordinate is DG-01 at
`9e61c4f724dad640d4f0995f168385ee68168d43`. The earlier physical-calibration
boundary in `research/2026-11-14/operational_gr_source_action/RESEARCH.md`
remains in force. The companion [corner-action theorem](../geometry/TRIANGLE_CORNER_ACTION.md)
works directly with the old posterior triangle.

## EX-01. The exact volume factor that converts extrusion into dilaton gravity

Let `(M,g)` be a smooth two-dimensional Lorentzian patch, `Phi>0` a smooth
scalar, and `theta` a circular coordinate of period `ell>0`. All fields are
independent of `theta`. Choose `eps` equal to `+1` or `-1`, and define

\[
 G=g+\epsilon\Phi^2d\theta^2.
\]

Choose the sign matching the intended causal convention; the formulas hold
for either sign. This is a metric construction on a genuine three-dimensional
product patch. It does not equate a redundant statistical parameter with an
extra observable dimension.

The added Christoffel symbols are

\[
 \Gamma^\theta_{a\theta}=\Phi^{-1}\partial_a\Phi,
 \qquad \Gamma^a_{\theta\theta}=-\epsilon\Phi\nabla^a\Phi.
\]

Direct Ricci contraction, with the parent's curvature convention, gives

\[
 \operatorname{Ric}_{ab}[G]=\operatorname{Ric}_{ab}[g]
       -\Phi^{-1}\nabla_a\nabla_b\Phi,
 \quad \operatorname{Ric}_{\theta\theta}[G]
       =-\epsilon\Phi\Box_g\Phi,
 \quad \operatorname{Ric}_{a\theta}[G]=0,
\]

and therefore

\[
 R[G]=R[g]-2\Phi^{-1}\Box_g\Phi,
 \qquad \sqrt{|\det G|}=\Phi\sqrt{|\det g|}.
\]

It follows exactly that the Einstein–Hilbert bulk functional reduces to

\[
 \int_{M\times S^1}\!\sqrt{|G|}(R[G]-2\Lambda)
 =\ell\int_M\!\sqrt{|g|}
       \{\Phi(R[g]-2\Lambda)-2\Box_g\Phi\}.       \tag{EX-EH}
\]

The last term is a divergence. It must be retained for actual boundaries;
for compactly supported bulk variations it makes no contribution. The
reduced bulk action is consequently `integral Phi(R-2 Lambda) vol_g`, with
the overall normalization inherited from the chosen three-dimensional
Newton coefficient and circle period.

This is the exact constructive content of the extrusion idea: a **varying
transverse volume** supplies the scalar multiplying two-dimensional scalar
curvature. A constant radius merely multiplies the original two-dimensional
Einstein–Hilbert action by a constant. The curvature term supplies no local metric equation
because the two-dimensional Einstein tensor vanishes identically; a nonzero
cosmological volume term still has a metric variation.

The scalar and metric equations of the reduced action are

\[
 R[g]=2\Lambda,\qquad
 g_{ab}\Box\Phi-\nabla_a\nabla_b\Phi+\Lambda\Phi g_{ab}=0.
\]

Their trace gives `Box Phi=-2 Lambda Phi`, and hence
`Hess Phi=-Lambda Phi g`. Substitution in the Ricci formulas proves that
these equations are exactly the three-dimensional vacuum equations
`Ric[G]=2 Lambda G` within this ansatz. Both the scalar and metric equations
are required; checking only a curvature scalar does not suffice.

## EX-02. A no-go for the literal untwisted vacuum extrusion

For fixed `r>=2`, put `c=r(r-1)>0`. On the inherited Lorentzian region
`y>sqrt(c)`, the Oily Gamma-limit metric has

\[
 R[g]=\frac{2cy}{(y^2-c)^2},\qquad
 \frac{dR}{dy}=-\frac{2c(3y^2+c)}{(y^2-c)^3}<0.
\]

Thus no positive smooth `Phi`, and no constant `Lambda`, can turn
`g+eps Phi^2 dtheta^2` into a vacuum Einstein metric on any open patch.
EX-01 would require constant base scalar curvature. This is an obstruction
to a precise lift, not to adding matter, changing the base metric, choosing
a different dimension, or constructing another gravitational theory.

## EX-03. Paying for a genuine connection and conserved charge

A natural repair to test is a twisted circle with a one-form `B`:

\[
 G=g+\epsilon\Phi^2(d\theta+B)^2,\qquad F=dB.
\]

The transformation `theta -> theta-lambda`, `B -> B+d lambda` preserves
the metric. Direct contraction now gives

\[
 R[G]=R[g]-\frac{\epsilon}{4}\Phi^2 F_{ab}F^{ab}
                    -2\Phi^{-1}\Box\Phi.             \tag{EX-KK}
\]

After the same divergence payment, its bulk action is

\[
 I=\ell\int_M\sqrt{|g|}
  \left[\Phi(R-2\Lambda)-\frac{\epsilon}{4}\Phi^3F^2\right].
\]

This is a real geometrical coupling in the declared model. Its gauge
curvature must be supplied; commuting likelihood updates or a pure-gauge
arithmetic phase do not automatically supply nonzero `F`.

For clarity, the local equations are

\[
 \nabla_a(\Phi^3F^{ab})=0,\qquad
 R-2\Lambda-\frac{3\epsilon}{4}\Phi^2F^2=0,
\]
\[
 g_{ab}\Box\Phi-\nabla_a\nabla_b\Phi+\Lambda\Phi g_{ab}
 -\frac{\epsilon}{2}\Phi^3
 \left(F_{ac}F_b{}^c-\frac14g_{ab}F^2\right)=0.       \tag{EX-EQ}
\]

In two Lorentzian dimensions write `F_ab=q Phi^-3 eta_ab`, with a chosen
orientation and normalized volume form `eta`. Maxwell's equation makes
`q` constant on a connected patch, and `F^2=-2q^2 Phi^-6`. The scalar and
traceless metric equations imply

\[
 R=2\Lambda-\frac{3\epsilon q^2}{2\Phi^4},\qquad
 \nabla_a\nabla_b\Phi-\frac12g_{ab}\Box\Phi=0.        \tag{EX-CHARGE}
\]

Eliminating the gauge field at **fixed charge** requires a Routhian, with
potential `V(Phi)=-2 Lambda Phi-eps q^2/(2 Phi^3)`. Simply inserting the
Maxwell solution in the action before varying reverses this charge term.
The probe includes that sign check. The charge here is a Kaluza–Klein
integration constant; no equality with a prime valuation has been shown.

## EX-04. Even a charged circle cannot give a vacuum lift of this base

This sharper result keeps the full possible twist in EX-03 and permits an
initially arbitrary `Phi(t,x)>0` and one-form `B(t,x)`.

Away from the regular horizon, use the exact static chart

\[
 g=-f(x)dt^2+f(x)^{-1}dx^2,\qquad
 f=2y-(2r-1),\qquad \frac{dx}{dy}=\sqrt{1-c/y^2}.
\]

If `q=0`, EX-02 already rules out a solution. If `q!=0`, EX-CHARGE and the
fact that `R=R(x)` force `Phi=Phi(x)`: differentiating that scalar equation
in `t` gives `partial_t Phi=0`. The `tt` component of its traceless
Hessian equation is

\[
 \nabla_t\nabla_t\Phi-\frac12g_{tt}\Box\Phi
                  =\frac{f^2}{2}\Phi''.
\]

Thus `Phi=alpha x+beta` on the patch; nonconstant curvature requires
`alpha!=0`. Consequently **every candidate** charged vacuum lift of this
static base would satisfy

\[
 R(x)=2\Lambda+\frac{K}{(\alpha x+\beta)^4},\qquad
 \mathcal I[R]:=5R'R'''-6(R'')^2=0.                  \tag{EX-TEST}
\]

Here derivatives refer to the displayed static radial coordinate, fixed
up to affine changes compatible with the time normalization. The vanishing
of `mathcal I` is preserved by such affine changes. It is a necessary
test, not a sufficient characterization of all Einstein metrics.

For the Oily base, use `d/dx=(1-c/y^2)^(-1/2)d/dy`. Direct differentiation
gives instead

\[
 \mathcal I[R]=\frac{4c^2y^2}{(y^2-c)^{10}}
 \left[-c^4+105c^3y^2+141c^2y^4+615cy^6+36y^8\right]>0.  \tag{EX-OBSTRUCTION}
\]

The sign is exact: writing `z=y^2-c>0`, the bracket becomes

\[
 896c^4+2376c^3z+2202c^2z^2+759cz^3+36z^4.
\]

All coefficients are positive. Therefore the inherited Oily base admits
**no circle-invariant three-dimensional vacuum Einstein lift of the form
EX-03**, even with a connection, nonzero conserved charge, and arbitrary
initially allowed radius field. A smooth lift on a neighborhood containing
the horizon would restrict to a prohibited nonhorizon open patch, so that
does not evade the obstruction.

This is a useful failure with a receipt. The freely reverse-engineered
dilaton potential in DG-02 cannot be identified with this pure
Einstein–Hilbert reduction. To obtain dynamics for the original base one
must pay for a different matter/field content, higher-dimensional ansatz,
or a different metric construction. We do not select one by fiat or call
an arbitrary effective Einstein tensor an independently derived source.

## Calibration, provenance and next probe

`python probe.py` checks the full three-dimensional Ricci contraction for
generic static `f, Phi, B=a(x)dt`, both fiber signs, the divergence term,
Maxwell and scalar variations, the fixed-charge sign and the obstruction
polynomial. It also directly verifies all nine Einstein components for
the nontrivial charged vacuum controls

\[
 \Phi=x,\quad B=-\frac{q}{2x^2}dt,\quad
 f=-\Lambda x^2+\frac{\epsilon q^2}{4x^2}+3.
\]

Flat/constant-curvature controls satisfy the differential test, and
reversing the Maxwell sign or dropping the radius divergence is detected.
The proof supplies the general quantifiers; the symbolic checks calibrate
the implementation. The executed result is [receipt.json](receipt.json).

Primary context: Bagchi, Grumiller, Salzer, Sarkar and Schöller,
[*Flat space cosmologies in two dimensions*](https://arxiv.org/abs/1408.5337),
Phys. Rev. D 90 (2014), section 2.2, equations (15)–(17), gives the classical
circle reduction. That paper uses Euclidean signature there; our Lorentzian
signs and both fiber choices are derived and checked above. Grumiller,
Kummer and Vassilevich,
[*Dilaton Gravity in Two Dimensions*](https://arxiv.org/abs/hep-th/0204253),
reviews the larger class of two-dimensional actions. Neither source asserts
the particular SUCC obstruction; EX-04 is the application proved here.

The next verdict-changing probe is a source-derived matter action or a
specific different lift whose equations this base actually satisfies.
The gravitational and arithmetic tasks remain separate until that action
also supplies an authenticated map to the selected signed BBP observable.
