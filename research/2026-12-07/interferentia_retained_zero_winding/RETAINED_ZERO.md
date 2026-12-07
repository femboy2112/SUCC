# RZ-01–03 — Reciprocal primitive, retained differential and the two circles

Parent #733 at 04911ab7a8b73fa06dac26ecf128141b9b07cfab. Authorial direction: the observer's scalar parameter map must retain the construction that makes circle information available at a null report; trial-and-error fitting should have a mathematically justified separating probe. Read #646 BC-0, #707 PATHS, #710 SL-07 (oriented Cayley/Gamma mixed zero), #714 TA-01–04 (retained radial germ), #690 T1/T2 (endpoint-null path and target-relative rank), #730 normalized twin and #733 BP-01–04. This is a new use of retained-zero jets, not a redefinition of every historical SUCC object J*0. The ordinary product of zero with a linear map is still zero.

## RZ-01. Two exact jets at the zero boundary identify the parameters

Let P=4-2t^3-t^4-t^5 and Z=8-8t-4t^2-8t^3-2t^4-2t^5+t^6. Retain the rational degree <=6 grammar W(t)=sum_i w_i t^i of BP-01. For u in Z_2 define the reciprocal primitive by its convergent series
    J_W(u)=-sum_(j>=0) sum_(i=0)^6 16^j w_i u^(8j+7-i)/(8j+7-i).
Convergence is uniform on Z_2 since each positive denominator has binary valuation at most two. Termwise differentiation is valid there, or on a slightly larger disk where |16 u^8|_2<1. The derivative and endpoint are
    J'_W(u)=u^6 W(1/u)/(16u^8-1),
    J_W(1)=sum_(j>=0)16^j r_W(-j)=F_W(0).
The expression at u=0 is interpreted by its numerator polynomial. This is an analytic primitive in the chosen binary domain, not a real path integral through the poles of the reciprocal form.

By BP-02, J_W(1)=0 iff W=lambda P+mu Z (rational parameters). At u=1 ordinary differentiation of the reciprocal rational integrand gives
    J'_W(1)=W(1)/15,
    J''_W(1)=(6 W(1)-W'(1))/15-128 W(1)/225.
Since P(1)=0, P'(1)=-15, Z(1)=-15, Z'(1)=-52, on the exact kernel these become
    J_W(1)=0,
    J'_W(1)=-mu,
    J''_W(1)=lambda+6mu.                             (RZ-1)
Thus the first derivative measures the real-null path, the second after subtracting its effect measures the real-period direction:
    mu=-J'_W(1), lambda=J''_W(1)+6 J'_W(1).
The retained scalar anchor has rank zero on the kernel, adding the first derivative has rank one, and adding the second completes rank two. The displayed jet matrix is unimodular on the integer coefficient lattice of the kernel. In particular the three normalized observations J(1)=0, J'(1)=0, J''(1)=1 select the actual P without supplying its real period. The authentic P has an exact double zero in this reciprocal variable, with second derivative one. The exact null Z has a simple zero, and -P has second derivative -1. These are orientation/scale-sensitive reports, not a claim that the value zero gives pi. The independent real source identity of #707 then identifies the selected endpoint.

This is not the old Mellin derivative F'(0) of #714, nor the old Cayley coordinate x=t-1 in #710. Here the variable is u in the reciprocal primitive. On W outside the exact anchor kernel the same two jets need not identify the real period. See BLOCKS.md for a finite-precision hostile control preserving both jets.

## RZ-02. A finite arithmetic instrument for recovering the jets

Assume integer W in the exact kernel (then lambda,mu are integers: mu=w_6 and lambda=-w_4-2mu). Rational W can be treated after clearing denominators and charging their valuations. The Taylor coefficients of J'_W(1+h) are 2-integral, because its denominator has constant term 15 and integer coefficients. Hence the local primitive expands as
    J_W(1+h)=J_W(1)+sum_(l>=1) c_(l-1) h^l/l, c_j in Z_2.
For h=2^s, s>=2, define
    A_s=[J(1+h)-J(1-h)]/(2h),
    B_s=[J(1+h)+J(1-h)-2J(1)]/h^2.
The odd terms in A_s with l>=3 have valuation >=(l-1)s >=2s. In B_s the even l>=4 terms have valuation >=1+(l-2)s-v2(l) >=2s-1: equality is the conservative worst bound at l=4, and later terms only increase the bound. Therefore
    v2(A_s-J'(1))>=2s,
    v2(B_s-J''(1))>=2s-1.                            (RZ-2)
Given each primitive report to absolute binary precision k+2s (or higher), both quotients are known modulo 2^k: the first denominator has valuation s+1, the second 2s. If evaluations are made using the always-integral 4J series, use precision k+2s+2 on 4J instead. With 2s-1>=k the estimates -A_s and B_s+6 A_s recover the exact parameter pair modulo 2^k. This is an explicit paid observer refinement, not a derivative estimated by unverified floating arithmetic. The sufficient error bound need not be sharp on every specific kernel row.

The predeclared modular probe evaluates the literal reciprocal series at the signed integer arguments, with exact odd-denominator inverses and exact geometric truncation. It retains the configurations at which smaller s fails the requested accuracy; a fortuitously correct residue when 2s-1<k is not a theorem. For bounded integer parameters, sufficiently many certified bits distinguish all admissible values; unbounded parameter fitting needs additional information about heights. The all-depth scalar anchor is a separate input; no finite resolution of it is silently treated as an exact zero.

## RZ-03. The retained winding makes the circle constructible; it does not make the digits uniform

Use the inherited factorization from PF-01, f1=2-t^2, f3=t^2-2t+2, and set
    C(t)=(1+i(t-1))/(1-i(t-1)),
    L_f(t)=f1(t)/f3(t).
The literal forms satisfy
    P/(16-t^8) dt = (1/(8i)) d log C +(1/8) d log L_f,
    Z/(16-t^8) dt = (1/2) d log L_f.
The real arc on t in [0,1] has C(0)=-i, C(1)=1. The normalized arc i C(t) lies in the first quadrant, is positively oriented by d arg C/dt=2/(1+(t-1)^2), and ends at i. The radial factor L_f is positive there with both endpoints one. Thus the source's real path contains an oriented quarter-turn and a closed logarithmic radial path. Its period is I(W)=lambda*pi/16. This recovers the real period from the rationally identified coefficients and algebraically retained path, not from the scalar p-adic zero alone.

In the reciprocal binary variable define
    M(u)=-C(1/u)=(-u-i(1-u))/(u-i(1-u)),
    L(u)=(1-2u^2)/(1-2u+2u^2).
Both equal one at u=0 and equal -1 at u=1. Their denominators are units for u in Z_2 (in Q_2(i) for M), and M-1 and L-1 have binary valuation >=1. The binary logs defined by their convergent series are analytic on the stated unit domain. Inverting the differential forms and matching the constant at zero gives
    J_P(u)=-(1/(8i)) log_2 M(u)-(1/8) log_2 L(u),
    J_Z(u)=-(1/2) log_2 L(u).                         (RZ-3)
The factors at u=1 are torsion and their binary logs vanish. This supplies a second exact route to the zero anchor, retaining the torsion endpoint labels as well as derivatives. The binary observer does not literally walk on a real arc: the positive real and reciprocal binary realizations use the same rational differential and specified, different domains. At u in [0,1] in the real chart M describes the lower half-circle from 1 to -1, whereas L crosses zero and its real log would require a branch/singularity treatment; do not substitute the real reciprocal path for the binary series. The real FORWARD path above has no such singularity.

A particularly important firewall: the geometric angular circle has circumference 2*pi, while the radix digit circle has circumference ONE. On the exact completed P state 16^n*pi/16 the first is identically the identity for n>=2, yet the second gives precisely the unknown pi orbit {16^(n-1) pi}. The real angular report exp(i 16^n I(P)) and the digit character exp(2*pi*i*h*16^n I(P)) are different observations. Forgetting the angular winding allows differences 2*pi*k, whose residues modulo one are dense by irrationality of pi. There is no map induced by the identity of real lifts from R/(2*pi Z) to R/Z. Retaining the lifted winding and the unit conversion recovers the digit value but supplies no distribution estimate. Similarly additive irrational rotation is known to mix in the equidistribution sense, but multiplying a phase by 16 successively is a different action. This is precisely where the virtual geometric circle becomes a real arithmetic construction without importing a spurious normality proof.

The all-depth parameter theorem and jets certify constructability. A persistent real Weyl witness is a statistic of the selected tape, not yet a rational source parameter. The retained-zero result does not convert one into the other. The next section extends the parameter theorem to cofinal dyadic source grammars and locates the finite observation cost.

