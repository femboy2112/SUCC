# DA-08–10 — A source-authenticated signed polynomial filter beyond the positive Pascal family

Use the exact original zero-seeded BBP source, x=pi/16, b=16,
    U_j=b^j x−T_j, T_j=int_0^1 t^(8j) R(t)dt, R(t)>0, int R=x.
Let u=t^8. HG-02 and CP-01 are normalized polynomial filters of the chronological shift E with the eigenvalue b. Their positivity of the remainder gave a sharp family-specific causal barrier in CP-02. The boundary-polynomial viewpoint suggests widening the class rather than trying to violate that proof. Prior #289 source Krylov/resolvent work is a donor; no priority over classical polynomial approximation asserted.

## DA-08. A better explicit signed family and its exact binary precision

Write T_m^Ch for the ordinary Chebyshev polynomial of the first kind, and
    Q_m(X)=T_m^Ch(2X−1)=sum_(j=0)^m c_(m,j) X^j,
    A_m=Q_m(16)=T_m^Ch(31).
Define for target clock n, order m>=1,
    C_(n,m)=16^n sum_(j=0)^m c_(m,j) U_j/A_m.
Its exact real homogeneous normalization is 16^n. By substituting the genuine state formula,
    C_(n,m)−16^n x
       = −16^n/A_m int_0^1 Q_m(t^8) R(t)dt.
For u in [0,1], |Q_m(u)|<=1. Thus
    |C_(n,m)−16^n x| <= 16^n x/A_m.
No sign or lower bound for this signed integral is inferred. At m=n this uses only clocks 0,...,n, with no future lookahead. It requires rational coefficients of high order and all retained source states; it is not a claim of cheap bit complexity.

The scalar recurrence A_0=1,A_1=31,A_(m+1)=62A_m−A_(m−1) gives odd positive A_m, and
    A_m=(rho^m+rho^(-m))/2, rho=31+sqrt(960)=(4+sqrt(15))².
This is an exact reciprocal quadratic-unit pair. The corresponding algebraic expression 2 A_m=rho^(-m)(1+rho^(2m)) is a second, plus-sign cyclotomic-type normalizer, not an Euler product. Thus
    |C_(n,m)−16^n x| <= 2 x exp(n log16−m log rho).   (DA-1)
At m=n, the guaranteed real exponent is log rho−log16=1.35428541555..., strictly better than CP-02's positive-family optimum log(31/16). The different sign class invalidates neither prior theorem. Classical Chebyshev alternation proves the SUP-NORM estimate is optimal among degree<=m polynomials Q normalized Q(16)=1: if its sup norm on [0,1] is smaller than 1/A_m, subtract Q_m/A_m at the m+1 alternating extrema. The difference has m distinct interior roots and another at 16, impossible at degree m. This does NOT make the actual weighted integral error optimal; cancellations can improve it.

**Exact binary theorem.** For every n>=0,m>=1,
    v2(C_(n,m)) = 4n+1+2 v2(m).                        (DA-2)
Use the inherited authentic clock isometry v2(U_j)=v2(j) for j>=1 (#646, #744). U_0=0. The standard coefficient formula (also follows by differentiating the Chebyshev differential equation) is
    c_(m,k)=(-1)^(m−k) 4^k m² prod_(j=1)^(k−1)(m²−j²)/(2k)!, 1<=k<=m.
Indeed T_m satisfies (1−x²)T''−xT'+m² T=0; differentiation at x=1 gives T_m^(k)(1)=m² prod_(j<k)(m²−j²)/(2k−1)!!, and the change of variable gives the displayed coefficients. The sign at −1 is from T_m(−x)=(-1)^m T_m(x). Consequently c_(m,1)=(-1)^(m−1)2m². For k>=2,
    v2(c_(m,k)/c_(m,1)) = s_2(k)−1+sum_(j=1)^(k−1) v2(m²−j²)>=0.
For even k, U_k has valuation >=1; for odd k>=3 the product includes both j=1 and j=2, at least one with the same parity as m, so the ratio is even. Therefore in the sum c_(m,j)U_j the j=1 term is uniquely minimal at 2, since U_1 is a unit. Multiplication by b^n and division by odd A_m proves DA-2. This is an exact source-specific binary formula, not a numerical precision fit.

## DA-09. Paid lookahead and fresh-prime port

Recall log H_n~2n. Take m=n+F with F/n->f>=0. The bound DA-1 gives error o(1/H_n) for every
    f > (2+log16)/log rho−1 = 0.15646578085...
where the strict inequality pays the o(n) in the conductor and fixed multiplicative constants. DA-2 provides at least 4n+1 binary places, more than log2 H_n~2.88539 n, at every such order. Compared with CP-02's necessary 0.38980969... future ratio for the positive mixed-difference family, this proves a strictly cheaper sufficient simultaneous real/binary error scale for an enlarged signed filter class. It does NOT guarantee exact rounding of a center near a cell boundary; winding and seams still require their own observations. Neither number is a universal algorithmic lower bound.

At a genuine latest-clock fresh P-active prime p>4m at address p in (8(m−1),8m] with p=1 mod4, each U_j for j<m is p-integral and v_p(U_m)=−1. The leading coefficient c_(m,m)=2^(2m−1) is a p-unit. Therefore
    v_p(C_(n,m))=−1−v_p(A_m).
The filter retains the newest actual prime and records any extra denominator depth introduced by its normalization. For m=n this is a causal birth-port theorem. For m>n it is a port at clock m, not at n. This distinction is required for any CRT triangularity argument. No assertion about older ports or joint real distribution is made.

For comparison, a shifted seed a contributes a b^j to U_j, so the new filter returns C_(n,m)+a b^n. It does not distinguish the actual zero seed from a different seed without the original source passport. The coherent lock retains the same analytic remainder. This is the same selection barrier as HG and CP, not evaded by sharper approximation.

## DA-10. The remaining proof bill

The arithmetic of normalized difference factors, their actual periodic aliases and finite-field supports, the real Mellin cell cancellation, and the cheaper signed source filter are exact connections. They do not make the statistical law of the selected BBP orbit uniform. At fixed physical Fourier frequency the new real error is readily paid, but CP-05's auxiliary frequency projection still does not control its zero modulation. For the high modulation D_B/P_B=exp((8+o(1))B), the sufficient uniform error strategy via DA-1 requires m log rho > n log16+8B with a margin; it is not a necessary lower bound on the actual signed integral. A stencil of that span cannot blindly retain causal prime ports at n. An actual proof must establish selected signed cancellation, not just swap normalizers.

Next discriminating research: exploit orthogonality to the exact rational source moment measure P(t)dt with finite moments r(j), compare rational Padé or Jacobi filters with this signed uniform bound, and separately price the denominator, real remainder, binary depth and fresh-port loss. Check whether any resulting complete-to-incomplete frequency transport uses the original selected phase instead of a comparison average. Do not silently import a completed Weil form or confuse the prime zeta functional equation with BBP phase selection. TARGET PS, R0/R1, pi normality and RH remain OPEN.

