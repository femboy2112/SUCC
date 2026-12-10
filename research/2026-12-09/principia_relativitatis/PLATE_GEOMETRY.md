# RV-01–03. Collatz-coded plate allocation and its Lorentz geometry

Read-only donors MC-01–05 and MP-01–06 in #777, VA-05–07 in #775. Distinguish prime-value source masks, harmonic masks, clock cuts, and multiplicative phase derivatives. All statements below concern the latter except the Collatz comparison. No physical dynamics or Collatz convergence claimed.

## RV-01. Sharp ternary span, including heterogeneous resource costs

Set b=16. A k-fold positive-gap phase derivative at its latest clock multiplies the exponent by C=prod_i(1-b^d_i). The 3-primary port of reduced conductor 3^a is erased iff sum_i (1+v_3(d_i))>=a, by LTE and the actual charge being a unit. Every d_i is a positive multiple of the label period J. Write u=v_3(J), R=max(0,a-k(1+u)), and R=kq+s, 0<=s<k.

THEOREM. The minimum of D=sum_i d_i is J 3^q(k+2s). Attain it with k-s gaps J3^q and s gaps J3^(q+1). Proof: write d_i=J m_i and r_i=v_3(m_i). Then m_i>=3^r_i, with equality achievable. Trim valuations until sum r_i=R. If r_i>=r_j+2, moving one unit from i to j strictly decreases 3^r_i+3^r_j. Balanced integer allocations are therefore exactly the minimizing exponents, up to permutation. This optimizes the actual minimum span for a single positive cube, not its signed mean. For H_i shift counts, MP-BOX needs the weighted ambient gap sum_i (H_i-1)d_i. More generally for positive weights w_i, the optimum is obtained by allocating R units greedily to the smallest next marginal cost 2J w_i 3^r_i. Each coordinate has increasing marginal costs; selecting the R cheapest from their merged sorted sequences is feasible (ties may be resolved by a fixed order) and optimal. This is an exact heterogeneous alternative to MP-STRIDE's common stride. Taking d_i=L_i times any positive integer cannot decrease any valuation, so these minimum strides certify all positive gaps in their respective shift banks. The 2^k root loss, ambient span and diagonal costs in MP-LEDGER still apply.

## RV-02. Exterior-prime leakage: why Vacui is not the Collatz map

Let D=sum_i d_i and M=prod_i (16^d_i-1)/16^d_i, the positive magnitude of the rational plate multiplier (the cube sign depends on orientation). Then v_2(M)=-4D, v_3(M)=k+sum_i v_3(d_i), 0<M<1. By LTE 5 also contributes k+sum_i v_5(d_i). For every d>=1,
    (16^d-1)/3^(1+v_3(d)) >= 5^d,
with equality only at d=1. Indeed d>=1+2 v_3(d) and log(16^d-1)>=d log16+log(15/16). Subtracting (1+v_3(d))log3 and d log5 gives a lower bound (d-1)log(16/(5 sqrt3))>=0. Thus
    sum_(p!=2,3) v_p(M) log p >= D log5.
Equality requires all gaps one. This is log prime-factor mass, not the number of bits removed from the actual source, and not physical energy. The product formula gives exact redistribution of local dilation. Collatz branch 3^s/2^m has no exterior-prime mass. Vacui necessarily has extensive exterior mass, even if the real multiplier is close to one. A near-identity real multiplier cannot be commuted through a large unwrapped word and reduced mod 1 without charging its winding: take w=16^(t+D)/2 with t+D<=B, so w/16^t is integral but the derivative with odd C has phase -1. The rational multiplier does not preserve real-circle closeness uniformly in the word.

## RV-03. Joint 3–5 plates: exact invariant and discrete rapidity

Both p=3,5 satisfy v_p(16^d-1)=1+v_p(d). For k=2 and target exponents a_3,a_5, put R_p=max(0,a_p-2(1+v_p(J))). A minimum-span pair must have
    d_1=J 3^r 5^s, d_2=J 3^(R_3-r)5^(R_5-s),
    0<=r<=R_3, 0<=s<=R_5 integers.
Indeed all other factors in d_i/J can be removed; independently trim excess 3 and 5 valuations. Each pair has invariant product J^2 3^R_3 5^R_5. Set T=(d_1+d_2)/2, X=(d_1-d_2)/2, K=J 3^(R_3/2)5^(R_5/2). Then
    T^2-X^2=K^2,
    T=K cosh eta, X=K sinh eta,
    eta=(r-R_3/2)log3+(s-R_5/2)log5.
Rescaling d_1,d_2 inversely is a Lorentz boost of (T,X), with accessible rapidities restricted by the integral valuation lattice. The exact minimum span is 2K cosh(delta), where delta is the minimum absolute eta over the finite rectangle of integer allocations. This is a finite arithmetic optimization, not an assumed continuous choice of plate. More generally k positive gaps obey D>=k J (3^R_3 5^R_5)^(1/k) with R_p=max(0,a_p-k(1+v_p(J))), by the product bound and AM-GM.

If both R_3,R_5 tend to infinity, delta->0: log3/log5 is irrational by unique factorization, hence integer linear combinations of log3,log5 are dense in R (e.g. pigeonhole small nonzero differences and their multiples). For each of the four parity pairs of R_3,R_5 fix bounded integer/half-integer offsets approximating zero within any prescribed tolerance. They lie inside the allocation rectangle for all sufficiently large budgets. Thus the lower bound 2K is asymptotically attainable even when exact zero rapidity is forbidden by parity. This is a literal geometry of arithmetic resource allocation, not a Lorentz symmetry of physical spacetime.

For the actual reduced 3 and 5 ports at N=2B+1, fixed nonzero h, Q_3' and Q_5' are both Theta_h(B) by TC-01 and RV-04. With J=1, the minimum 2-plate span is asymptotic to (2/15)sqrt(Q_3' Q_5'), hence Theta_h(B). Two plates cannot erase both deepest ports inside a sublinear horizon. A common stride of 3^max(0,ceil(a_3/3)-1) 5^max(0,ceil(a_5/3)-1) is O_h(B^(2/3)), and three plates suffice. Thus three is the sharp minimum order for simultaneous exact deletion of these two genuine deepest ports with a sublinear positive-gap span. The surviving full conductor obstruction MP-06 still holds; this is not permission to erase all primes.

Crucible: exact integer DP and an independent Fraction/enumeration oracle, brute shorter-pair checks, LTE and exterior leakage tests in the attached receipts. The continuous cosh geometry doesn't grant inadmissible fractional clock gaps. Next: use optimal span schedules only in a signed CS estimate with an actual complementary bound; a smaller horizon alone is not cancellation.
