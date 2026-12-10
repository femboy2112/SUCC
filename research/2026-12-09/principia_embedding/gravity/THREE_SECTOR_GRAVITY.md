# Three embedded sectors: stress exchange and a finite stationary-lift obstruction

## Outcome and scope

There are exactly three material sectors: observer **O**, talisman **T**,
and the actual remaining carrier systems **R**. An observer's reconstruction
is a register within O; it is not R itself. Interactions are terms in one
action, not a fourth independently energized subsystem.

Two kinds of result are separated here:

1. **CLASSICAL, specialized explicitly:** a covariant O/T/R action gives
   a conserved total stress tensor and generally nonconserved sector tensors.
   Assigning interaction energy to the sectors is a convention; the complete
   stress tensor is unaffected. Freezing a varying talisman while retaining
   its force on O and R leaves a computable Ward-identity residual.
2. **PROVED LOCAL/CONDITIONAL extension of the repository frontier:** arbitrary
   positive-kinetic scalar matter and arbitrary interaction potentials cannot
   repair the inherited Oily metric as a regular full-exterior stationary
   spacelike-circle Einstein lift. This holds for nonaffine radius fields and
   nonzero twist charge. The field equations force the radius to leave the
   positive smooth class within a specified finite radial-coordinate budget.

The second result is stronger than the parent's vacuum-lift obstruction and
different from the sibling's affine-radius spherical obstruction. It is not
a no-go for dynamical observer/talisman systems, all matter, four-dimensional
GR, the grade-active ambient metric, or local patches shorter than the bound.
No physical stress tensor is obtained merely by renaming information.

### Provenance and novelty audit

- Direct parent #786: `048920ba0355d5bbef4f283d35471b1eaef06540`, particularly
  `triangle_action_current/uplift/EINSTEIN_HILBERT_EXTRUSION.md`, EX-01--04.
- Oily source metric and regular horizon: #780/#782, as pinned in that parent.
- Read-only #785: `f007b8ef67b5088decd32c7872850cf1664a81cb`,
  `principia_extrusionis/GEOMETRY.md`, EX-02/03. That donor treats a
  four-dimensional spherical lift and an affine-radius NEC obstruction;
  it does not prove the nonaffine three-dimensional matter statement below.
- Read-only #784: `003f389870eb606c5c99d8d2fd41063d40c6d54f`,
  `principia_extrusionis/AMBIENT.md`, EX-05--08. Its grade-active Hessian
  ambient metric is a different declared extension. Our circle-lift theorem
  does not identify it with a Kaluza--Klein metric or rule it out.
- `research/2026-11-14/operational_gr_source_action/RESEARCH.md`, OGS-01--08,
  already records source/energy normalization debt, observer tensor recovery
  and conditional Jacobson closure. Those results are credited rather than
  repackaged as new discoveries.

Primary classical context: David Tong,
[General Relativity, sections 4.5.1--4.5.3](https://www.damtp.cam.ac.uk/user/tong/gr/grhtml/S4.html),
derives matter coupling, the Hilbert tensor and its conservation.
Bagchi et al.,
[Flat space cosmologies in two dimensions](https://arxiv.org/abs/1408.5337),
provides classical circle-reduction context. All signs and the new
source-metric obstruction are derived here; neither source asserts our
Oily application. No claim of worldwide novelty is made.

## TG-01. A faithful three-sector action and exact exchange identities

Let `(M,G)` be a declared Lorentzian spacetime with mostly-plus signature,
and let `o,s,z` be real scalar proxies for O, T and R. A sector can instead
contain a multiplet. The model does not assert that an actual BBP source
has already been embedded into these continuous fields. Its action is

    I = (1/(2 kappa)) integral sqrt(-G) (R[G]-2 Lambda)
        - integral sqrt(-G) [ sum_(i=O,T,R) (1/2)(grad phi_i)^2
                             + sum_i V_i(phi_i) + W(o,s,z) ],
    kappa>0.                                             (TG-ACTION)

The metric describes shared carrier geometry, not a fourth material sector.
The observer's internal records belong among the O fields. `z` denotes the
actual remainder, regardless of what O can reconstruct from its couplings.
The interaction potential `W` may contain O--T, T--R, O--R or genuine
three-field terms. Its coefficients, physical units and arithmetic origin
are **not** determined by the three sector names.

Define the free sector stress tensor and Euler expressions by

    T^i_ab = grad_a phi_i grad_b phi_i
          - G_ab [ (1/2)(grad phi_i)^2+V_i(phi_i) ],
    E_i = Box phi_i - V_i' - W_i,
    W_i = partial W/partial phi_i.

Direct differentiation gives the off-shell identities

    nabla^a T^i_ab = (E_i+W_i) grad_b phi_i,
    T^total_ab = sum_i T^i_ab - G_ab W,
    nabla^a T^total_ab = sum_i E_i grad_b phi_i.           (TG-WARD)

For example, the product rule in the first line cancels
`(grad^a phi_i) nabla_a nabla_b phi_i` against the derivative of its kinetic
scalar. The potential derivative leaves the displayed Euler expression.
The interaction contribution has divergence `-grad_b W`, which cancels
`sum_i W_i grad_b phi_i` exactly. This also derives the result without
assuming that each sector conserves stress separately.

On all three field equations, total stress is covariantly conserved and is
compatible with the contracted Bianchi identity in
`Einstein[G]+Lambda G=kappa T^total`. These are local stress identities.
A globally conserved scalar energy requires further time-translation or
boundary structure; it is not automatically supplied by covariance.

## TG-02. Interaction allocation is not a new source of energy

For any constants `alpha_O+alpha_T+alpha_R=1`, define exactly three assigned
sector tensors

    T^(i,alpha)_ab = T^i_ab-alpha_i G_ab W.

Their sum is always the same `T^total`. On shell their exchange currents are

    J^(i,alpha)_b = W_i grad_b phi_i-alpha_i grad_b W,
    sum_i J^(i,alpha)_b=0.                               (TG-ALLOCATION)

Changing `alpha_i` changes which sector is credited with the interaction
energy, but changes neither the equations nor total gravitational sourcing.
This is a two-parameter family of bookkeeping conventions, not a new gauge
symmetry of the spacetime or a claim that all operational energy assignments
are meaningless. A concrete subsystem/interface definition can choose a
convention and must state it.

**Exact energy-exchange control.** In a flat homogeneous model take

    W=(o-s)^2/2+(s-z)^2/2,    V_i=0,
    (o,s,z)=(1,0,0),         (dot o,dot s,dot z)=(0,1,0)

at one time. The actual coupled accelerations are `(-1,1,0)`. The three
free-energy derivatives are `(0,1,0)` and `dot W=-1`; total energy is
conserved. Allocating W entirely to O gives assigned derivatives
`(-1,1,0)`, whereas allocating it entirely to T gives `(0,0,0)` at that
same instant. Thus sector exchange labels are not fixed by the total
trajectory alone. The second convention's instantaneous zeros do not
prove that those three assigned energies conserve for all times.

## TG-03. A frozen talisman leaves an exact forcing residual

Suppose O and R satisfy their coupled equations, but a varying talisman is
externally constrained to satisfy only its uncoupled equation
`Box s-V_T'=0`. Then `E_T=-W_T`, and (TG-WARD) becomes

    nabla^a T^total_ab = -W_T grad_b s.                   (TG-FROZEN)

If this covector is nonzero, the displayed matter stress cannot by itself
source Einstein's equations: the Bianchi identity would require it to
vanish. One must retain the stress of the enforcing mechanism, or change
the dynamical coupling. Such a mechanism belongs inside T or the actual
remainder R; this does not require inventing a fourth material sector.

In the control above, replacing the true talisman acceleration `ddot s=1`
by the frozen uncoupled value `0` makes total energy derivative `-1`.
The missing stress divergence has time covector component `+1`, exactly
matching (TG-FROZEN) in the mostly-plus convention. Omitting interaction
stress is likewise detected by a nonzero residual.

The statement is deliberately scoped. Constant talismans, vanishing
interaction forces along a special trajectory, constrained field models,
and protected coordinates within a larger dynamical T state can behave
differently. Root's symplectic completion treats the last possibility.
If, within this potential-only class, one demands the uncoupled talisman
equation for **all independent O/T/R field values** while s varies, then
`W_T` must vanish identically and the potential is independent of s. That
restricted universal demand removes potential-mediated talisman readout.
It does not rule out all physically protected records or all interactions.

## TG-04. The covariant three-sector extension of the circle action

Now specialize to three spacetime dimensions and the stationary ansatz

    ds_3^2 = -f(x)dt^2 + f(x)^(-1)dx^2
                  + Phi(x)^2[dtheta+b(x)dt]^2,
    Phi>0,                 phi_i=phi_i(x).               (TG-LIFT)

The circle is spacelike. The new matter model fixes mostly-plus signature
and works on `f>0`; this makes the kinetic sign and exterior convention
explicit. The inherited scalar-curvature formulae are unchanged algebraic
identities. No physical identification of this chosen matter convention
with arithmetic observer time is asserted.

The three fields are neutral, independent of theta and stationary; their
total potential is `U=sum_i V_i+W`. For the stronger version, replace the
three canonical kinetic terms by a smooth positive-definite target metric
`H_ij(phi)` on their field coordinates. Define

    K=g^ab H_ij partial_a phi_i partial_b phi_j,
    Q(x)=H_ij phi_i'(x)phi_j'(x)>=0,
    K=f Q.

The circle reduction, including its radius multiplier on **matter**, is

    I_2/ell = integral sqrt(-g) [
        (1/(2 kappa)) {Phi(R-2Lambda)-(1/4)Phi^3 F^2-2 Box Phi}
        -Phi { (1/2)K+U(phi) } ],     F=d(b dt).          (TG-REDUCTION)

The divergence is retained before taking compactly supported bulk
variations. In particular the matter term is `-Phi[(1/2)K+U]`; dropping
Phi would change the higher-dimensional theory.

The connection equation makes

    q=Phi^3 b'             constant,
    F^2=-2q^2/Phi^6.                                    (TG-CHARGE)

The scalar-radius and traced metric equations are

    R-2Lambda+3q^2/(2Phi^4)=kappa K+2kappa U,
    Box Phi=-2(Lambda+kappa U)Phi-q^2/(2Phi^3).           (TG-RADIUS)

The traceless metric equation gives

    Hess Phi-(1/2)g Box Phi
      =-kappa Phi[H_ij dphi_i dphi_j-(1/2)g K].

Using `g=-f dt^2+f^(-1)dx^2`, its `tt` component is exactly

    Phi''=-kappa Phi Q<=0.                              (TG-CONCAVITY)

Eliminating `U`, `Lambda` and `Q` from (TG-RADIUS), using `R=-f''`, gives
the potential-independent identity

    2f Phi''+f' Phi'-f'' Phi = -2q^2/Phi^3.              (TG-ISOTROPY)

This is where arbitrary exchange potentials cease to be an escape: they
cancel from a necessary combination of Einstein equations. These identities
hold for any number of such scalar components arranged in the three
sectors. Merely adding more canonical scalar coordinates does not remove
the sign constraint.

There is also a direct tensor derivation. The horizontal radial null vector
is `N=(1/f,1,-b/f)` in `(t,x,theta)`. Direct Ricci contraction gives
`Ric(N,N)=-Phi''/Phi`; the scalar stress gives `kappa Q`. Comparing the
horizontal time and circle Einstein components gives (TG-ISOTROPY).
The probe checks these full three-dimensional contractions separately from
the reduced-action algebra.

## TG-05. Finite radial budget for a regular Oily horizon

**General theorem.** Suppose the ansatz and matter hypotheses of TG-04 hold
on `0<x<L`, with `f>0` there, and extend to a regular nonextremal horizon
at `x=0` with

    f(0)=0, f'(0)>0, f''(0)<0,
    Phi(0)=Phi_H>0,

and `Phi` twice continuously differentiable through the horizon in a regular
chart. The coordinate x is the static radial coordinate continued through
an ingoing regular chart; smoothness is not asserted for the diagonal time
coordinate itself.

Taking the limit in (TG-ISOTROPY) gives

    Phi'_H/Phi_H = f''_H/f'_H-2q^2/(f'_H Phi_H^4)<0.

Concavity yields the tangent bound

    Phi(x)<=Phi_H+Phi'_H x.

Consequently no such positive-radius solution can extend beyond

    L_* = f'_H/[ -f''_H+2q^2/Phi_H^4 ].                 (TG-BUDGET)

More precisely, a solution remaining in the hypotheses must have
`L<=L_*`; by that radial budget it must lose positive radius or some
other stated assumption. This conclusion does not label a zero-radius
axis a physical curvature singularity without further analysis.

**Application to the pinned Oily Gamma-limit metric.** Put

    c=r(r-1), a0=2r-1, r>=2,
    f=2y-a0,  dx/dy=sqrt(1-c/y^2),
    y_H=a0/2,             x(y_H)=0.

The exterior `y>y_H` has unbounded x, and exact differentiation gives

    f'_H=2a0,
    f''_H=-16c a0.

Therefore

    L_* = 1/[8c+q^2/(a0 Phi_H^4)] <= 1/[8r(r-1)].       (TG-OILY)

Thus the regular full-exterior Oily base admits **no stationary
spacelike-circle Einstein lift with positive radius and the stated
positive-kinetic three-sector scalar matter**, even with nonaffine radius,
twist charge, arbitrary scalar interactions, and arbitrary cosmological
constant. This is a dimensionless bound in the displayed radial coordinate,
not a bound on proper distance or physical lifetime.

The parent's vacuum statement ruled out every circle radius and connection
without matter by a curvature invariant. This theorem is different: it
allows matter and nonaffine radius but uses stationarity, positive kinetic
sign, regular positive-radius horizon and extension length. It is not a
local no-go on every small patch. The sibling's four-dimensional spherical
affine-radius obstruction is also a different statement.

### What could change this verdict

The theorem leaves genuinely time-dependent field configurations,
theta-dependent/winding or charged fields, nonminimal curvature couplings,
different fibers/dimensions, different base metrics, and finite exterior
patches outside its conclusion. A change to indefinite kinetic signature
also invalidates the sign proof, without being an endorsed physical model.
No escape has been shown to implement the actual source-authenticated
observer/talisman interaction. That correspondence remains the next task.

## TG-06. Controls with actual fields and interactions

These are declared comparison models, not fitted claims about arithmetic.
They show that the equations and sign test admit real nontrivial solutions.

### Charged regular-horizon control

For `kappa=1`, `Lambda=-1`, constant scalar fields and `U=0`, let

    Phi=x, b=-q/(2x^2), f=x^2-M+q^2/(4x^2).

The probe verifies all nine equations `Ric_3=-2G` directly. With parameters
that have a nonextremal outer root, this is the usual rotating-BTZ-form
comparison metric. The charge sign in (TG-ISOTROPY) is fixed by this
control; reversing it fails.

### Nonaffine regular-horizon scalar control

For `kappa=1`, `Lambda=q=0`, use one scalar in R (O and T constant):

    Phi=sqrt(x), f=x-sqrt(x), phi_R=(log x)/2,
    U(phi_R)=-exp(-2 phi_R)/8,                    x>1.

Here `Phi''<0`, the radius is positive through the regular horizon `x=1`,
and `f''(1)=1/4>0`, so the negative-horizon-curvature hypothesis of TG-05
fails. Full Einstein and scalar equations hold. This is a nonaffine
countercontrol to the false stronger claim that all canonical scalar
circle completions are impossible. Its potential is negative; the
positive-kinetic theorem imposes no potential-sign hypothesis.

### Active three-sector positive-potential control

For `kappa=1`, `Lambda=q=0`, define one fixed theory

    U(phi_O,phi_T,phi_R)=exp[-2(phi_O+phi_T+phi_R)]/32.

It has the exact solution on `x>0`

    Phi=x^(1/4), f=sqrt(x), phi_O=phi_T=phi_R=(log x)/4.

All three interaction derivatives are nonzero, and mixed derivatives such
as `U_OT=4U` are nonzero. Thus this is a genuine three-field coupling, not
three renamed decoupled fields. The probe verifies all nine Einstein
components and all three scalar equations. The potential is positive and
the target kinetic metric is the identity. At `x=0`, however, `Phi` tends
to zero and `f'` diverges. It does not satisfy the regular positive-radius
horizon hypotheses and is correctly not excluded by TG-05.

The control theory was chosen as a solvable comparison family. It is not
presented as the matter law of the Oily carrier or a normality mechanism.

## Claim ledger and next lamp

| ID | Verdict | Exact scope |
| --- | --- | --- |
| TG-01 | CLASSICAL, explicitly rederived | Three-sector Hilbert stress and off-shell Ward identity |
| TG-02 | PROVED bookkeeping statement and exact control | Interaction allocation alters sector currents, not total stress |
| TG-03 | PROVED restricted obstruction | Frozen varying scalar source leaves residual `-W_T d phi_T` |
| TG-04 | CLASSICAL reduction plus exact specialization | Canonical stationary circle matter forces concavity and isotropy equations |
| TG-05 | PROVED conditional extension | Finite positive-radius budget, including arbitrary interaction potentials and twist |
| TG-06 | VERIFIED exact comparison solutions | Charged vacuum, nonaffine regular scalar horizon, and active three-field potential |
| TG-07 | OPEN | Derivation of an O/T/R action or source-to-field map from the authenticated BBP carrier |

The verdict-changing constructive target is a specific source-authenticated
coupling with retained backreaction that lies outside TG-05's restricted
ansatz and satisfies its full field equations. Assigning the Einstein
tensor of a desired metric to an unspecified effective source is not that
construction. The observer-relative encoding of R remains an output of
the coupling; the actual R systems remain in the carrier throughout.

`gravity_probe.py` produces `gravity_receipt.json`. Universal quantifiers
are carried by the displayed derivations. Exact symbolic probes challenge
the tensor and variation signs; no finite run establishes physical GR or
the selected arithmetic estimate.
