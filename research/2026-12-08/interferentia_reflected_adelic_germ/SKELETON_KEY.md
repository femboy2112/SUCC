# RG-04–05 — From integer locks back to all negative-integer zeta evaluations

This is a new triangular inverse to EG-08/09. It establishes a source-attested way to recover the negative-integer zeta values from the weighted BBP germ, without inserting those special values as construction inputs. The genuine zeta continuation and its residue at one are classical premises, not proved here.

Use X(-m) and G(y) as in REFLECTION.md. The unweighted address generating function of #705 is
    K(y)=yP(y)/(1-y^8).
The exact boundary transport is
    K(y) = [(16-y^8)/(1-y^8)] G(y).                 (RG-2)
The multiplier has a simple pole at y=1; G has a simple zero there. Consequently K is analytic at y=1, and the germ needed for its order-m jet is the order-(m+1) jet of G. This is the precise one-grade J*0 debt between the weighted and unweighted fields. It is not a new global Euler product for X.

For the unweighted R(z)=sum_n r_z(n) in its grouped convergence domain Re z>0, its Mellin identity is
    Gamma(z)R(z)=int_0^infinity t^(z-1) K(exp(-t)) dt.
It follows first by absolute termwise integration on Re z>1, then extends on Re z>0 since K(exp(-t)) is bounded near zero. Taylor subtraction at t=0 meromorphically continues the integral to all z, with residues the Taylor coefficients at -m. Using the classical Gamma residue (-1)^m/m!, we obtain
    R(-m)=[(y d/dy)^m K(y)]_(y=1).                 (RG-3)
This derivation does NOT insert any negative zeta or Hurwitz value. It is the source-native analytic continuation, agreeing with EG-08 and #705 by the identity theorem. References: https://dlmf.nist.gov/5.2, https://dlmf.nist.gov/25.2.

Write f(t)=G(exp(t))=sum_m X(-m)t^m/m!. Then K(exp(t))=f(t)C(t), with
    C(t)=(16-exp(8t))/(1-exp(8t))
        = -15/(8t)+17/2-10t+O(t³).
The coefficients are obtained by ordinary Taylor division, not by assuming zeta(-1). Therefore
    R(0)=-15 X(-1)/8=15/8,
    R(-1)=-15 X(-2)/16+(17/2)X(-1)=-31/16,
    R(-2)=-5 X(-3)/8+(17/2)X(-2)-20 X(-1)=-41/8.
All three come from the original negative integer endpoints (0,-1,-7,-55) and the missing-unit multiplier.

EG-09, using only the zeta pole of residue one to pay the missing coefficient, gives
    R(-1)=-15 zeta(0)-151/16,
    R(-2)=-240 zeta(-1)+151 zeta(0)+403/8.
Solving the first equation gives zeta(0)=-1/2; solving the second then gives zeta(-1)=-1/12. These are classical values recovered through a noncircular finite-germ calculation: neither value was fed into RG-2/3 or the residue rule. The proof is dependent on the genuine zeta continuation framework, and not a new proof of its existence.

More generally, put M_j=sum w_i c_i^j as in EG-08, with M_1=15. For m>=1 the coefficient A_1(-m)=-15 m 8^(m-1) is nonzero, and
    zeta(1-m) = [R(-m)-kappa_m-sum_(j=2)^m A_j(-m)zeta(j-m)]
                  /[-15 m 8^(m-1)].                 (RG-4)
Thus the exact weighted BBP integer evaluations through order m+1, known address moments through order m+1, and the genuine simple zeta pole determine all zeta values down to 1-m recursively, including the negative even trivial zeros. Conversely the same triangular relations give the weighted evaluation germ from these values and the fixed X(0)=0. All transforms are finite at each order, and no uncharged pole evaluation occurs. This is a precise meaning of the 'skeleton key': the -1 value is one grade of a full triangular chain. The classical functional equation transports the negative odd values to the positive even Euler products (https://dlmf.nist.gov/25.4); it does not select nontrivial zeros or prove RH.

The weighted exponent family locks at every nonpositive integer, while zeta has its different trivial-zero pattern. RG-4 explains how the two are connected without identifying them. Recovering special values, even all of them, is not an occupation estimate for the selected BBP orbit at z=1. No claim that arbitrary functions sharing a scalar or finite jet share this continuation.

