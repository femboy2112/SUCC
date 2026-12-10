# CJ-04–05. Exact evaluated flux and what independent calibration means

Use CJ-02's full-exterior geometry. To avoid circularity, denote the coefficients used to design the matter action by kappa_*,Lambda_*. The measured calibration variables below are kappa,Lambda. Recovering the starred values in a simulated solution is a consistency test, not measurement or a derivation of their numerical values.

## CJ-04. Boundary volume, curvature, and a focusing calibration

The scalar curvature of the declared lift is
    R4=2cy/D^2+2/(beta y)-4y/D+F(y^2+c)/D^2-F/(2D).
This is the warped-product identity R4=R2+2/rho^2-4 Box rho/rho-2|grad rho|^2/rho^2. In the (v,x) ingoing chart epsilon_G=rho^2 dv wedge dx wedge omega_2, where omega_2 is the unit sphere oriented volume. Define the three-forms
    A=v rho^2 dx wedge omega_2,
    B=-v R4 rho^2 dx wedge omega_2.
Then dA=epsilon_G and dB=-R4 epsilon_G exactly. These are actual smooth primitives on the displayed product patch (omega_2 is global on the sphere). They solve the two-form-potential constraints of IN-01 with a=1/(2kappa_*), lambda=Lambda_*/kappa_*. All equations of the parent action with the new matter action hold. For local nonstationary lifts CJ-03, Poincare lemma supplies analogous local top-form primitives; no global exact volume form on compact closed manifolds is claimed.

For a rectangular tube with v duration Delta v and y endpoints y1,y2, including the unit sphere, put
    I_V(y)=beta/2 [y sqrt(D)-c log(y+sqrt(D))],
    I_R(y)=(2-3 beta)sqrt(D)-2 sqrt(c) arccos(sqrt(c)/y)
           -beta h log(y+sqrt(D))+beta(4hy-6c)/sqrt(D).
Additive constants and the unit used inside the logarithm cancel in differences. Direct differentiation gives I_V'=beta sqrt(D) and I_R'=beta sqrt(D) R4. These derivatives are checked symbolically; an initial SymPy branch ambiguity in the arccos derivative was resolved by the actual domain y>0,y^2>c. Thus
    V_D=4 pi Delta v [I_V]_(y1)^y2,
    F_D=integral_boundary B=-4 pi Delta v [I_R]_(y1)^y2.
The matter trace is computed *from the matter action*: T=-K F(y')^2-4V, the Maxwell trace is zero. The parent law then evaluates to
    4 Lambda_* V_D=kappa_* integral_D T epsilon_G-F_D.
The curvature primitives are geometrical, the trace integrals are independent stress quantities when the matter law and its normalization have been fixed independently. They cannot be considered independent measurements if the trace is inferred from curvature.

**A nondegenerate two-region instrument.** R4 at the horizon is 32 c h+2/(beta h)-16h>0 for r>=2, and R4->0 as y->infinity. Hence its average differs on suitably chosen disjoint small near-horizon and far-exterior tubes. With the chosen action the corresponding trace means differ by the trace identity. The two-region calibration of IN-02 is therefore nondegenerate in this family. With t_i=(integral_Di T epsilon_G)/V_i and b_i=F_i/V_i, independent flux data must give
    kappa=(b_1-b_2)/(t_1-t_2), Lambda=(kappa t_1-b_1)/4.
A third region is a consistency holdout, not another adjustable parameter. The symbolic proof covers every tube of the constructed solution; the exact rational probe checks pointwise analogues at finite y samples and two-point recoveries, NOT numerical tube integrations or actual carrier flux measurements.

**Directional calibration with no trace ambiguity.** The null vector k=partial_x in the ingoing chart is affine (Gamma^a_xx=0). Choose the orientation of the integration parameter x explicitly; reversing the vector leaves its quadratic contractions unchanged. The radial screen area is A_s=4 pi beta y. Its logarithmic expansion is theta=A_s'/A_s=1/sqrt(D); the radial congruence has zero shear and twist in the spherical geometry. Direct differentiation gives the exact focusing identity
    -theta'-theta^2/2=(y^2+c)/(2 D^2)=Ric_xx.
Therefore
    integral_(x1)^x2 Ric_xx dx
     =theta(x1)-theta(x2)
      -(1/(2sqrt(c)))[arccos(sqrt(c)/y)]_(y1)^y2.
On the constructed matter solution T_xx=K(y)(y')^2>0; the magnetic and metric-proportional terms make zero contribution. Integrating this *matter* null flux yields the operational calibration
    kappa= [theta(x1)-theta(x2)-(1/2)integral theta^2 dx]
           / integral T_xx dx.
For any finite nonzero interval in the regular exterior the denominator is positive. At the horizon the affine expansion is finite (theta=2). This is a Raychaudhuri integral using the actual inherited x(y), not an assumed thermodynamic horizon law or Unruh measurement. It is meaningful if x, the area, and T_xx are independently normalized. It provides a geometry/field route that does not first use the trace of Einstein's equation to define the stress.

The independent angular-null ratio in x>0 is
    kappa_perp=N_perp/(Z q^2/rho^4).
The radial ratio is kappa_rad=Ric_xx/[K(y)(y')^2]. Both are kappa_* on the specified solution; scaling only the kinetic coupling by two produces different ratios, an exact mutation control. Nine calibrated null contractions throughout a connected smooth region and stress conservation give the inherited IN-06 tensor closure. Null tests cannot see a constant metric-proportional term; one trace/volume measurement then determines Lambda. The full solved metric supplies free boundary data; no stress flux alone fixes all Weyl curvature.

## CJ-05. Why this is a calibration instrument, not a native determination

There are two separate degeneracies that no extra number of same-type geometry tests removes.

(1) Multiply the entire matter action by a positive constant s and replace kappa_* by kappa_*/s. Its Euler equations and the metric with the same fields still solve Einstein, with Lambda_* unchanged. T scales by s; the geometric curvature and all its fluxes are unchanged. The dual-form constants change a->s a, lambda->s lambda, so the full action scales by s; dA,dB and their primitives do not change. This is an exact classical normalization non-identifiability for fixed source fields and geometry, not a claim that quantum interference with fixed hbar is invariant. A separate calibrated matter response, energy scale or phase action measurement is necessary to distinguish s. Similarly the constant vacuum-energy shift of IN-02 changes Lambda with a compensating potential offset. The positive posterior gives no absolute calibration. Beta also remains free over an interval; area measurement distinguishes choices of beta even when the base geometry is identical.

(2) The original four-pole Q, the normalized posterior, its clock derivatives and all constructed metric-only coefficients above are identical under a change of the homogeneous seed of R_(n+1)=16R_n+g(n+1). The selected arithmetic orbit need not have the same statistics. Thus not even a complete observer reconstruction of this geometry identifies the actual signed BBP state. The exact phase transport in QUANTUM.md distinguishes seed shifts; it is a distinct authenticated observation, not a proof that those shifts gravitate as a prescribed field. To claim native GR, a single independently defined constitutive law must transport this signed phase/winding/reaction into local fields, pay its units and conservation, and match actual directional fluxes on multiple carrier regions without fitting those coefficients to curvature. To claim pi normality, additionally control the original selected complementary signed current. No energy-condition or field-existence theorem implies that decay.

Status: CJ-04 exact integral and ratio identities on the declared solution, and CJ-05 exact non-identifiability deductions are DISCLOSED. Native independent physical fluxes and coupling selection remain UNVERIFIED. The stationary spherical exterior is not a model of observed astrophysical matter by declaration. No global cosmological prediction or observed Newton constant is claimed.
