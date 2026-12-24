# Addendum — Causal-information shrinkwrapping (VO-08)

Leah's steering: "Energy minimization is probably causal-information
shrinkwrapping over the constrained set." A precise version distinguishes
the **cost of an observer encoding** from the signed Weil form, and
authenticated information from cheap smoothing. Continuing VO-05/06:
a small diagonal residual alone can lose discriminating arithmetic
contacts; the geometry should be compared on equally constrained fibers.

## VO-08a — Minimum deformation with protected linear contacts (PROVED LOCAL)

Finite Hilbert space V, fixed positive definite Hermitian deformation
metric M, A:V→C^r full row rank, prescribed authenticated linear contact
values b. Among Ax=b, minimize J(x)=<x,Mx>. Then

\[
 x_*=M^{-1}A^*(AM^{-1}A^*)^{-1}b,\qquad
 J_*=b^*(AM^{-1}A^*)^{-1}b .
\]

Proof: the displayed x_* meets Ax=b, and Mx_* lies in range A*.
Every feasible x=x_*+h with Ah=0 has zero mixed term
< h,Mx_*>=<Ah,(AM^{-1}A*)^{-1}b>=0. Therefore
J(x)=J_*+<h,Mh>, uniquely minimized at h=0. This is an exact minimum
energy extension, not an identification of M with the Weil form.
E.g. M could be a finite coercive regularizer derived from the existing
inverse-Hamiltonian geometry after the constant/null mode is handled,
but its native arithmetic derivation is a separate hypothesis.

Define the residual susceptibility

\[
 K=M^{-1}-M^{-1}A^*(AM^{-1}A^*)^{-1}AM^{-1}.
\]

It is positive semidefinite: M^(1/2) K M^(1/2) is the ordinary
orthogonal projector onto ker(A M^(-1/2)). Also AK=0.

Now add a *new* scalar contact v x=d (row v). Let r=d-vx_*.
If vKv*>0, the minimum change h meeting Ah=0 and vh=r is

\[
 h=K v^*\,(vKv^*)^{-1}r,\qquad
 \boxed{J_{\rm new}-J_*={|r|^2\over vKv^*}.}
\]

Proof: AK=0, vh=r, and M K v* = v*−A*(AM^(-1)A*)^(-1)AM^(-1)v*;
h is M-orthogonal to every variation in ker A∩ker v. Evaluating its
M-energy uses KMK=K. If vKv*=0, then v vanishes on ker A; the contact
is already determined by Ax=b. It is redundant at r=0 and infeasible
at r≠0. The denominator is a conditional susceptibility, not a truth
probability. This is an exact **residual stress price** for restoring a
contact after shrinkwrapping. Additional consistent constraints never
decrease the minimum of this same fixed J.

Exact hostile example: real M=[[2,1],[1,2]], A=[1,0], b=1 gives
x_*=(1,-1/2), J_*=3/2. Adding v=[0,1], d=1/2 has r=1,
vKv*=1/2, ΔJ=2; new state (1,1/2), J_new=7/2.
A duplicate row [1,0] is redundant at d=1 and infeasible at d=2.
These are tested with rational arithmetic below.

## VO-08b — Distinguish a constrained optimum from a Hodge theorem

The native volume observer contacts are quadratic, not in general
linear amplitude constraints. In a finite legitimate Gram space,
let ρ=|f><f| for ||f||=1, and A_u=(T_u+T_u*)/2 for real contact u,
so C(u)=Tr(A_uρ). Include source marks at their original lengths and
weights and any further retained record operators. Hermitian constraints
Tr(B_jρ)=b_j are affine in the positive trace-one matrix ρ.
Keep the distinction:

- rank-one ρ is the pure observer (nonconvex constraint);
- arbitrary PSD trace-one ρ is a convex relaxation, not an equivalent
  model in general;
- signed completed Weil objective Tr(Wρ) has no a priori positivity;
- positive regularizer Tr(Mρ) is not W.

An information-preserving selection problem can minimize Tr(Mρ)
subject to authenticated linear observations of ρ, or compare energy
among states matching the same contacts. Neither the objective nor
the constraints may be fitted so that m=3 wins, then called an
independent geometric derivation. The VO-05 lower-energy competitor
loses sensitivity to fake6 by VO-06; this motivates a discrimination
constraint, but its required value must come from source closure.
The exact VO-08a contact price concerns *linear amplitudes* with fixed
M; applying it to the density-matrix feasible set requires a new
derivation with the PSD/rank constraints, not a change of notation.

An indefinite quadratic form W can be bounded below on Ax=b even
while W is indefinite globally. If h∈ker A has h*Wh<0, then the
feasible line x+t h sends the signed energy to −∞. If W restricted
to ker A is PSD, the finite-dimensional constrained problem has a
finite attained minimum iff the residual linear term vanishes on
its restricted nullspace (complete the square on its positive range).
For example W=diag(1,−1), Ax=x_2=0 gives a nonnegative constrained
form despite a negative unconstrained direction. A completeness gate
is indispensable: one must not remove precisely the negative directions
needed for testing Weil positivity. VO-07 retains the dense linear span.

**Verdict:** shrinkwrapping is mathematically meaningful as a
minimum-cost extension over a fixed contact fiber with a specified metric.
The extra contact price and covariance selection tests supply falsifiable
targets. Whether native SUCC/FUCC boundary constraints uniquely select
the cubic, or yield a Hodge lower bound, remains OPEN. No RH/Collatz/
normality promotion. New exact proof and independent small rational
regression only; full suite remains incomplete as in VALIDATION.md.
