# The old triangle has an exact curvature corner action

## Result and boundary

**PROVED LOCAL in the explicitly declared metric.** At each fixed grade of
the original extruded triangle, the normalized posterior defines the same
type of Lorentzian Hessian metric used in CA-09/10. Its two-dimensional
Einstein--Hilbert integral over a coordinate cell is **exactly a signed
four-corner rapidity difference**. This equality is finite and exact; no
continuum mesh limit or inverse-designed gravitational potential is needed.
Tiling cancels all internal corner terms.

The first source-specific correction also detects the authentic fourth
pole that the old three-pole shadow hides. Its rapidity gap is of order
`a^-2`, with a precisely identified curve where that leading discriminator
vanishes. These facts give the triangle a concrete gravitational-action
interpretation. They do not select a unique physical metric or dynamics,
and do not estimate the selected BBP Weyl current.

### Source pins

- The archived finite-path/posterior/observation triangle is
  `research/2026-10-30/spacetime_triangle/RESEARCH.md`, ST-01/02. Its positive
  latent observer is distinct from the selected zero-seed arithmetic orbit.
- Exact original per-word extrusion and the fixed-address three-pole shadow:
  DD-05/06 in
  `research/2026-12-08/dodeca_triangle_quadrilateral/THEOREMS.md`, read from
  commit `6578d74d3fba4998d4dae30e40403003f7865d96` (#760). This is a read-only
  donor, not an implied ancestor. The density and residual identities below
  are rederived explicitly.
- The general normalized-action Hessian metric and curvature formula are
  CA-09/10 in `research/2026-12-09/principia_causalis/CURVED_CLOCK.md`, at
  parent `fdc7f652c4d60dbba12591d37e44595e3620fa6d` (#780).
- The inverse dilaton completion in
  `research/2026-12-09/principia_influence/dilaton/DILATON_COMPLETION.md`,
  baseline `9e61c4f724dad640d4f0995f168385ee68168d43` (#782), remains intact.
  This note supplies a direct triangle/corner identity and an action-selection
  obstruction, not a relabeling of that inverse construction.

External context only: Grumiller, Kummer and Vassilevich,
[Dilaton Gravity in Two Dimensions](https://arxiv.org/abs/hep-th/0204253v9),
discusses why a scalar coupling matters in dimension two. Hayward,
[Gravitational action for spacetimes with nonsmooth boundaries](https://doi.org/10.1103/PhysRevD.47.3275),
derives gravitational joint contributions. The exact source-dependent cell
formula here is proved below rather than inferred from either reference.
No worldwide novelty claim is made.

## TC-01. Recover the actual extrusion and its effective dimension

For `n>=1`, integers `m>=j>=0`, put

    a=8(n+m-j)-7,
    Q4(x)=4-2 exp(-3x)-exp(-4x)-exp(-5x),
    rho_j(x)=Q4(x)(1-exp(-8x))^j,       x>0,
    Z_j(a)=integral_0^infinity exp(-a x)rho_j(x) dx,
    p_(a,j)(x)=exp(-a x)rho_j(x)/Z_j(a).

The original measure is the numerator in the last expression. This is a
per-word measure; a binomial factor counting words cancels upon normalization
within one grade. Increasing `n` by one or increasing `m` by one has exactly
the same effect on this measure at fixed `j`. These are different history
labels with the same retained posterior, not two independent posterior
directions.

For an exact dimensional check, allow the declared analytic interpolation
`a>0`, `eta>-2` and replace `j` by `eta`. The density is integrable because
`Q4(x)~15x` and `1-exp(-8x)~8x` at zero and it has an exponential tail at
infinity. All moments of `x` and `log(1-exp(-8x))` needed below are finite.
The genuine Fisher tensor on this **parameter surface** is

    F = [[Var(x), -Cov(x,log(1-exp(-8x)))],
         [-Cov(x,log(1-exp(-8x))), Var(log(1-exp(-8x))) ]].

It is strictly positive definite. Otherwise a nonzero linear combination
of `x` and `log(1-exp(-8x))` would be constant almost surely. The density is
strictly positive on the whole positive half-line, so continuity makes it
constant everywhere. Sending `x` to infinity forces the coefficient of `x`
to be zero; nonconstancy of the logarithm forces the other coefficient to
be zero too, a contradiction.

In the continuous label coordinates `(n,m,j)`, its pullback is

    F_pull = J^T F J,       J=[[8,8,-8],[0,0,1]].

It has rank exactly two and kernel exactly `span{(1,-1,0)}`. Thus the
literal posterior extrusion does **not** supply a nondegenerate third
metric dimension. This conclusion is about the retained posterior, not a
claim that the underlying labeled histories are identical.

The Lorentzian metric in the next section is a different instrument: it
lives on **clock plus sample coordinate** `(a,x)`, with fixed grade. It
must not be confused with the positive Fisher tensor just computed.

## TC-02. Native fixed-grade normalized-action geometry

Fix an integer `j>=0`. Declare the flat affine connection in `(a,x)`, the
reference density measure `dx`, and the normalized negative log density

    S(a,x) = a x - log rho_j(x) + log Z_j(a).

Define `g=Hess_(a,x) S`. Explicitly,

    A(a)=(log Z_j)''(a)=Var_(a,j)(x)>0,
    C(x)=-(log rho_j)''(x)>0,
    g=[[A,1],[1,C]],             det g=AC-1.               (TC-METRIC)

The first equality follows by differentiation under the exponentially
integrable density. For the second inequality,

    -(log Q4)''=(Q4'^2-Q4 Q4'')/Q4^2 >0,
    -(log(1-exp(-8x)))''=64 exp(8x)/(exp(8x)-1)^2 >0.

Here `Q4>0`, `Q4'>0`, `Q4''<0`; each follows directly from the displayed
sum of positive `1-exp(-k x)` terms. Therefore `C>0` for every `x>0`.

On any open region `0<AC<1`, the metric is Lorentzian with signature
`(+,-)`. Such regions exist: at every fixed `a`, `C(x)->0` as `x->infinity`.
Near zero, `C(x)~(j+1)/x^2`; hence there is at least one degeneracy seam
between the small- and large-`x` regimes. Global uniqueness is not needed.

Use the inherited curvature convention
`R^i_(jkl)=partial_k Gamma^i_(lj)-partial_l Gamma^i_(kj)
 +Gamma^i_(ka)Gamma^a_(lj)-Gamma^i_(la)Gamma^a_(kj)`.
The only nonzero Christoffel symbols of the first kind are
`Gamma_aaa=A'/2`, `Gamma_xxx=C'/2`. Direct contraction gives

    R = A'(a) C'(x) / [2(AC-1)^2].                        (TC-CURV)

This is CA-10's general identity, now applied to the actual old triangle
instead of only its Oily specialization. The accompanying probe derives
the Ricci tensor directly, independently of inserting this formula.

This Hessian is defined relative to the declared affine connection. After
it is defined it transports as a tensor. Recomputing a Hessian of a changed
coordinate density would in general define another instrument; it is not
an invariance theorem.

## TC-03. Einstein--Hilbert density is an exact rapidity defect

**Theorem.** Let `A(a)>0`, `C(x)>0` be smooth on a coordinate rectangle
`D=[a0,a1] x [x0,x1]`, and suppose `AC<1` throughout its closure. For the
metric (TC-METRIC), define

    alpha(a,x)=arcosh(1/sqrt(A(a)C(x)))
              =atanh(sqrt(1-A(a)C(x))).

Then

    sqrt(-det g) R = -2 partial_a partial_x alpha.        (TC-DENSITY)

Consequently the dimensionless bulk functional with the declared factor
`1/2` satisfies

    I_EH(D) := (1/2) integral_D sqrt(-det g) R da dx
             =-[alpha(a1,x1)-alpha(a1,x0)
                 -alpha(a0,x1)+alpha(a0,x0)].             (TC-CORNER)

This is a finite identity for every such cell, not an approximation.

**Geometric meaning.** The two unit coordinate vectors are timelike and
may be given the same time orientation:

    e_a=partial_a/sqrt(A), e_x=partial_x/sqrt(C),
    g(e_a,e_x)=1/sqrt(AC)=cosh(alpha).

Thus `alpha` is their actual Lorentzian rapidity separation. The signs in
(TC-CORNER) are the specified oriented mixed difference. They are not four
unsigned angles. A coordinate rectangle is an integration domain; its
oriented boundary is not asserted to be a future-directed causal loop.

**Proof.** Put `z=AC`. For every smooth one-variable `f`,

    partial_a partial_x f(AC)=A'C'[f'(z)+z f''(z)].

For `alpha(z)=atanh sqrt(1-z)`,

    alpha'(z)=-1/[2z sqrt(1-z)],
    (z alpha')'=-1/[4(1-z)^(3/2)].

Combining this with (TC-CURV) gives (TC-DENSITY), and twice applying the
fundamental theorem of calculus gives (TC-CORNER). This proof also fixes
the sign and factor, which the mutation controls explicitly challenge.

For stable evaluation as `z` becomes small, use instead

    H(z)=-2 log[(1+sqrt(1-z))/2],
    sqrt(-det g)R=partial_a partial_x H(AC).              (TC-H)

Indeed `H(z)=-2alpha(z)-log z+2log2`; the mixed derivative of
`log z=log A+log C` vanishes. This is an explicit change of boundary
primitive, not a change in curvature or action.

### Exact tiling and the missing bulk variable

For any rectangular subdivision of `D`, summing (TC-CORNER) over cells
cancels all internal corner contributions and leaves the same outer four
corners. This holds for every mesh, including a refinement into cells
subsequently split into triangles (where the integral remains additive).
No Regge edge-length assignment or Regge deficit-angle equivalence is
silently claimed for arbitrary triangles.

The nonzero local curvature is compatible with a boundary expression for
the two-dimensional bulk integral. The general two-dimensional identity
`Ric=(R/2)g` makes the Einstein tensor zero. Compactly supported metric
variations of bare `integral sqrt(-g)R` therefore have no Einstein bulk
equation. Boundary terms are needed for a boundary value variational
problem; the cell formula alone is not such a prescription.

A nonconstant scalar weight `Phi` changes the situation. Direct product
rule gives

    Phi H_ax
      = partial_a(Phi H_x)-partial_x(Phi_a H)+Phi_ax H.   (TC-WEIGHT)

Thus a varying coupling supplies a bulk contribution; a constant weight
does not. This identifies the mathematical place for a dilaton or an
extrusion size field. It does not select one from the arithmetic.

## TC-04. Two natural source scalars fail to supply the missing dynamics

Consider specifically the vacuum class already used in DG-02,

    I[g,Phi]=(1/2) integral sqrt(-g)[Phi R+V(Phi)].

On a solution, its trace and metric equations imply
`nabla_a nabla_b Phi=(V/2)g_ab`; the scalar equation is `R+V'=0`.
In (TC-METRIC), all mixed Christoffel symbols vanish.

1. **No nonconstant clock-only dilaton.** If `Phi=phi(a)`, the mixed
   equation is `0=V/2`. The `xx` equation is
   `C' phi'/(2(AC-1))=0`. On a product patch where `C'` is nowhere zero,
   this forces `phi'=0`. Any proposed nonconstant clock-only posterior
   depth, clock variance, or normalization scalar therefore fails this
   particular vacuum action class on that patch.
2. **The normalized log action itself is not a dilaton solution on a
   curved open patch.** If `Phi=S`, its mixed Hessian is `S_ax=1`, so
   `V(S)=2`. On the open image of each noncritical patch of `S`, this
   implies `V'=0` and hence `R=0`. Since `S_ax=1`, the noncritical points
   are dense; continuity extends `R=0` to the whole patch. Thus a region
   with nonzero curvature cannot solve these equations with `Phi=S`.

These are exact, restricted no-go statements. They do not cover dilaton
kinetic terms, other matter, a different metric, or fields depending on
both coordinates. They explain why choosing a plausible source scalar
does not by itself turn the corner identity into derived gravitational
dynamics. The inverse construction in #782 uses a different scalar and
is not contradicted.

## TC-05. The hidden fourth pole becomes a second-order rapidity signal

Use the positive fixed-address shadow from DD-05:

    Q3(x)=(1/3)(1-exp(-3x))+(7/2)(1-exp(-4x)),
    R3(a)=23/(6a)-1/[3(a+3)]-7/[2(a+4)].

The original `R4(a)=4/a-2/(a+3)-1/(a+4)-1/(a+5)` obeys exactly

    R4(a)-R3(a)=10/[a(a+3)(a+4)(a+5)],
    log[Q4(x)/Q3(x)]=x^2/9+O(x^3).                      (TC-SOURCE)

Partial fractions prove the first identity. For the second, both densities
have expansions `15x-(59/2)x^2+...`, while their cubic coefficients differ
by `10/6`; dividing by `15x` gives `1+x^2/9+O(x^3)`.
These positive source identities are inherited DD-05/06 facts. Their
transport into the action is the new statement below.

For each fixed `j>=0`, form `Z_(k,j), A_k, C_k, alpha_k` exactly as before
with `Qk`, `k=3,4`, and put `r=j+2`, `c=r(r-1)`. Uniformly for `y` in
any fixed compact subset of `(sqrt(c),infinity)`, as `a->infinity`,

    A4(a)-A3(a) = [2r(r+1)/3] a^-4 + O(a^-5),
    C4(y/a)-C3(y/a) = -2/9 + O(a^-1),                  (TC-GAP)

and

    alpha4(a,y/a)-alpha3(a,y/a)
      = [y^2-3(r^2-1)]
         /[9(r-1)a^2 sqrt(1-c/y^2)] + O(a^-3).         (TC-RAPIDITY-GAP)

The chosen compact set eventually lies in the Lorentzian regions of both
metrics. Neither the grade nor `y` is allowed to grow with `a` in this
claim, and the estimate is not uniform up to the degeneracy seam.

**Proof with error control.** Near zero,

    rho_(3,j)(x)=15*8^j x^(r-1)[1+O(x)],
    rho_(4,j)(x)-rho_(3,j)(x)
          =(15*8^j/9)x^(r+1)[1+O(x)].

Taylor expansion on a fixed small interval, integrated against `exp(-a x)`,
and an exponentially small tail give a full inverse-power expansion of
each Laplace transform and each of its fixed-order `a` derivatives.
The remainder follows by bounding a Taylor remainder by a constant times
the next power of `x`; the tail has exponential decay. Therefore

    log(Z4/Z3)=r(r+1)/(9a^2)+O(a^-3),
    partial_a^q remainder = O(a^(-3-q)), q=0,1,2.

Twice differentiating proves the first line of (TC-GAP). Twice
differentiating (TC-SOURCE) with respect to `x` proves the second. Both
background metrics have

    A_k(a)=r/a^2+O(a^-3),
    C_k(y/a)=(r-1)a^2/y^2+O(1).

Thus the product gap at the same scaled location is

    z4-z3 = (2r/9a^2)[3(r^2-1)/y^2-1]+O(a^-3).

Taylor expanding `alpha(z)` about `c/y^2`, whose derivative is bounded on
the stated compact domains, gives (TC-RAPIDITY-GAP). All remainders are
uniform there. This uses the same signed original four-pole source;
`Q3` is an explicitly changed-source control.

### A calibrated blind curve

The leading rapidity signal vanishes at

    y_blind = sqrt[3(r^2-1)].

It lies strictly outside the degeneracy seam because
`3(r^2-1)-r(r-1)=2r^2+r-3>0` for `r>=2`. On the two sides the leading
signal changes sign. A single rapidity probe placed on that curve loses
the order-`a^-2` source discriminator even though `Q4!=Q3` everywhere.
This is a probe-design warning with an exact receipt, not an inference
that the sources have become identical. An off-curve probe or the next
asymptotic coefficient is the required lamp.

Applying the oriented corner difference in TC-03 to (TC-RAPIDITY-GAP)
gives the corresponding source-sensitive Einstein--Hilbert cell action
difference for uniformly scaled cells whose four corners stay in the
stated compact Lorentzian domain. Additional cancellation can occur in
that signed four-corner combination; the single-corner coefficient must
not be reported as an automatic lower bound for every cell action.

## Claim ledger and next discriminator

| ID | Earned claim | Status and boundary |
| --- | --- | --- |
| TC-01 | Exact rank-two Fisher posterior surface and null label extrusion | PROVED LOCAL; canonical Fisher is positive, not Lorentzian |
| TC-02 | Original fixed-grade triangle supports the inherited Hessian metric | PROVED LOCAL; affine connection and density reference declared |
| TC-03 | EH bulk cell integral equals signed rapidity corner difference | PROVED LOCAL; exact finite cells inside `0<AC<1` |
| TC-04 | Clock-only and normalized-action dilatons fail the stated vacuum class | PROVED LOCAL restricted obstruction; not all actions ruled out |
| TC-05 | Hidden fourth pole gives second-order rapidity gap and a blind curve | PROVED LOCAL fixed-grade asymptotics; no seam-uniform claim |
| TC-06 | This positive geometry implies selected zero-seed cancellation | REFUTED as a sufficient instrument by the inherited same-forcing lock |
| TC-07 | Arithmetic uniquely selects a covariant action and signed coupling | OPEN; no construction or discriminator supplied here |

For TC-06, change only the homogeneous seed in `U_n=16U_(n-1)+r(n)`.
Every `Qk`, `rho`, `Z`, Fisher tensor, Hessian metric, corner action, and
source-shadow comparison above is unchanged, whereas the completed
same-forcing locked orbit is nonnormal. The same-forcing control is not
a counterexample to normality of pi; it is a counterexample to sufficiency
of these seed-blind data.

The strongest outcome here is a genuine **action identity plus a
source-sensitive geometric discriminator**. A next verdict-changing
addition must tie an independently derived signed/initial-state field to
this action and recover the actual selected BBP current. Varying a free
potential until the desired metric is a solution cannot supply that arrow.

## Verification

`python research/2026-12-09/triangle_action_current/geometry/corner_probe.py`
performs independent tensor contraction, exact source and asymptotic
coefficient checks, Fisher rank algebra, positive/flat controls and sign,
factor, source-order and blind-curve mutations. It also records numerical
quadrature/corner and off-/on-blind-curve holdouts as **diagnostics**, not
interval certificates. The generated `corner_receipt.json` preserves the
actual executed script hash and outputs. The proofs above carry the
universal mathematical claims; symbolic and numerical checks supplement
them and are not Lean/kernel certificates.
