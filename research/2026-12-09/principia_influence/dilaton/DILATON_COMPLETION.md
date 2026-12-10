# An explicit gravitational action for the limiting Oily metric

## Scope and provenance

**Status: paper derivation in the declared model; exact symbolic checks in
`probe.py`.** This extends CA-09/10 of #780 at
`fdc7f652c4d60dbba12591d37e44595e3620fa6d` and the horizon calculation in
[HORIZON.md](../geometry/HORIZON.md). The starting metric is the **Gamma-limit**
of the normalized-action Hessian, with fixed lag order `r = m + 2 >= 2`.
The native finite-clock metric is not silently replaced by this limit.

The question is constructive: can the metric be a solution of an explicitly
specified generally covariant gravitational model? Yes, locally, by an
inverse construction in two-dimensional dilaton gravity. The action below
is chosen from the metric; it is not independently derived from BBP dynamics.
This logical direction matters for both physical interpretation and the
selected arithmetic problem.

Classical context: Grumiller, Kummer and Vassilevich,
[Dilaton Gravity in Two Dimensions](https://arxiv.org/abs/hep-th/0204253),
Physics Reports 369 (2002), describes this class of models. Our convention,
potential, solution and checks are supplied explicitly here.

## DG-01. Static coordinate and its domain

Write

    c = r(r-1), a = 2r-1, y0 = sqrt(c), H = a/2,
    Q(y) = 1-c/y^2, f(y) = 2y-a.

The Lorentzian domain is `y > y0`. Its stationary metric in `(tau,y)` is

    E = a-2y, F = 1-(r-1)/y, G = (r-1)/y^2,
    ds^2 = E d tau^2 + 2F d tau dy + G dy^2.

On a component with `E != 0`, let

    dt = d tau + (F/E) dy,
    x(y) = sqrt(y^2-c) - sqrt(c) arccos(sqrt(c)/y).

Then `x'(y) = sqrt(Q(y)) > 0`, `x(y0+) = 0`, and

    ds^2 = -f(x) dt^2 + f(x)^(-1) dx^2.                   (DG-STATIC)

We retain GH-01's positive-timelike convention: the Killing field is timelike
where `f<0` and spacelike where `f>0`. The diagonal form is used algebraically
on both sides; it does not designate the `f>0` side as a physical exterior.

Indeed `G-F^2/E = (EG-F^2)/E = -Q/E = Q/f`. The static
coordinates fail at `y=H`, while the original `(tau,y)` metric is regular
there. Statements at the horizon below mean limits of tensor identities
from the nondegenerate static patches, or their expression in the original
regular chart. The signature seam at `y=y0` is a different boundary.

## DG-02. A local bulk variational completion

Take a scalar field `Phi`, compactly supported variations on a patch, and
the bulk action

    I[g,Phi] = (1/2) integral sqrt(-g) [Phi R + V_r(Phi)] d^2z,
    V_r(x(y)) = 2y/sqrt(y^2-c).                          (DG-ACTION)

All quantities here are dimensionless. No physical Newton constant or
conversion from computational clock to physical time is asserted. The
coordinate function `x(y)` is strictly increasing, so it defines a smooth
single-valued potential for `Phi>0`. Boundary actions would be required for
a boundary value variational problem; compact support makes them irrelevant
to the present bulk deduction.

Using the same curvature convention as CA-10, the equations are

    R + V_r'(Phi) = 0,
    g_ab Box Phi - nabla_a nabla_b Phi - (1/2)g_ab V_r(Phi) = 0.  (DG-EQ)

Set `Phi=x` in DG-STATIC. For any smooth nonvanishing `f`, direct calculation
gives

    R=-f'',  Box Phi=f',
    nabla_t nabla_t Phi=-ff'/2,
    nabla_x nabla_x Phi=f'/(2f),
    nabla_t nabla_x Phi=0.

Therefore **every** such `f` solves DG-EQ for `V=f'`. For the particular
Oily metric,

    f' = 2/sqrt(Q) = 2y/sqrt(y^2-c),
    f'' = -2cy/(y^2-c)^2,
    R = 2cy/(y^2-c)^2.

This recovers CA-GAMMA-CURV and proves the asserted completion. It is an
exact local field-equation statement, not just a resemblance of diagrams.

### Why ordinary two-dimensional Einstein gravity is insufficient

The two-dimensional curvature identity `R_ab=(R/2)g_ab` makes the Einstein
tensor vanish identically, including for this nonflat metric. A bare
Einstein-Hilbert term therefore does not determine its local dynamics.
The scalar factor `Phi` in DG-ACTION supplies additional equations. This is
a specified dilaton-gravity model; it does not establish four-dimensional
Einstein dynamics for the rational or adelic carrier.

## DG-03. Conserved charge and a whole family of solutions

Let `J_r'(Phi)=V_r(Phi)` and choose `J_r(x(y))=2y`. Taking the trace of
DG-EQ gives `Box Phi=V`, hence

    nabla_a nabla_b Phi=(V/2)g_ab.

It follows by the product rule that

    C = J_r(Phi) - (nabla Phi)^2,
    nabla_a C = V nabla_a Phi
                -2(nabla^b Phi)nabla_a nabla_b Phi = 0.  (DG-CHARGE)

For fixed `r`, the same potential admits the family

    f_C(x) = J_r(x)-C = 2y(x)-C.

The native limiting metric selects `C=a=2r-1`; the field equations alone
permit every integration constant. When `C>2sqrt(c)`, there is a simple
Killing horizon at `y_H=C/2`. With `K=partial_t=partial_tau`, its positive
surface-gravity magnitude is

    kappa_C = f_C'(x_H)/2 = C/sqrt(C^2-4c).

At the native value `a^2-4c=1`, this reduces to `kappa=a`; the original
regular GH-01 chart gives the positive oriented value on its horizon branch.
The static form by itself does not choose an orientation on both branches
of a bifurcate extension. This conserved
scalar is a charge of DG-ACTION. It is not an electric charge or an
identified prime valuation.

## DG-04. Local entropy expression and an exact differential identity

For the displayed action normalization, evaluation of the Wald local
Noether-charge expression at one horizon bifurcation point gives

    S_W = 2 pi Phi_H,
    T_formal = kappa_C/(2 pi),
    M_parameter = C/2.

If a further global construction includes several disconnected horizon
components, its local contributions must be summed; none is added implicitly.

The entropy expression follows from
`partial L/partial R_abcd = (Phi/4)(g^ac g^bd-g^ad g^bc)` for the scalar
Lagrangian, contracted against a normalized horizon binormal. The local
formula is classical; see Wald,
[Black Hole Entropy is Noether Charge](https://arxiv.org/abs/gr-qc/9307038),
Physical Review D48 (1993). We do not invoke that paper's global canonical
mass assumptions for this uncompleted patch.

Within the fixed-`r` family, `C=J_r(Phi_H)`, so the explicit definitions obey

    d M_parameter = (1/2) dC
                  = (V_r(Phi_H)/2) dPhi_H
                  = T_formal dS_W.                      (DG-FIRST-LAW)

This is an exact differential identity and a local entropy functional in
the chosen theory. It is not evidence of thermal radiation, a measured
temperature, a statistical microstate count, or identification with the
finite-observer entropy of CA-07. A constant shift of the dilaton coupling
adds a topological curvature term and shifts `S_W` by a constant; our origin
`x(y0+)=0` fixes that convention. The distinct entropy constructions require
a transport theorem before they may be equated.

At the native horizon,

    Phi_H = 1/2 - sqrt(c) arccos(2sqrt(c)/(2r-1)) > 0.

Positivity follows directly from `x'(y)>0` and `H>y0`, rather than a floating
evaluation of two nearly cancelling terms.

## DG-05. What the completion distinguishes and what it cannot

The following are now different mathematical claims:

| Statement | Verdict and evidence |
| --- | --- |
| The chosen Oily limit is a curved Lorentzian metric | Inherited CA-10; direct curvature recovery above |
| It has a regular nonextremal Killing horizon | Horizon proof and exact determinant/acceleration checks |
| A covariant gravitational action admits it as a local solution | DG-02, exact field equations |
| That action has a conserved scalar and a local entropy expression | DG-03/04 under the stated normalization |
| BBP arithmetic uniquely forces that gravitational action | OPEN; the inverse construction is insufficient |
| The native finite-clock metric solves this stationary action | Not asserted or tested here |
| Gravitational charge equals prime charge, or entropy equals lost digits | OPEN; no intertwining law supplied |
| This construction proves pi normality | Refuted as a sufficient instrument by the same-forcing lock |

The last receipt is specific: changing `R_0` while preserving all source
increments leaves the positive Oily kernel, `r`, normalized density,
limiting metric, potential, charge and horizon entropy above unchanged.
The completed locked seed has Weyl return tending to one (CA-11 and the
earlier same-forcing control). Thus this entire construction cannot by
itself distinguish the distinguished zero seed from that lock.

The result is nevertheless more than a name change: it supplies equations,
a conserved quantity, a horizon functional, and a controlled example of
the missing logical step from kinematics to dynamics. The next
verdict-changing input would be a **source-derived signed coupling or
boundary condition**, with an independently proved map to the original
BBP Weyl observable. Neither inserting the desired normality conclusion
into the potential nor assigning a probability law to the unique source
would meet that condition.

## Reproducibility and adversarial controls

Run `python probe.py`. It independently contracts Christoffels and Ricci
for a generic static `f(x)`, verifies all bulk equations, then derives the
Oily curvature and conserved charge in `(t,y)` without using the static
curvature formula as its implementation. A linear `f` is the flat positive
control. A constant added to the potential leaves the scalar equation
unchanged but fails the metric equation; this mutation catches checking
only `R+V'=0`. Reversing the potential sign also fails. Exact checks of the
fixed-potential charge family and differential first-law identity are
separate from the physical interpretation. The output is preserved in
`receipt.json`; finite symbolic verification supplements the displayed
general derivation and does not kernel-certify it.
