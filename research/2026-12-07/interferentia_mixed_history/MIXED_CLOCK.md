# MH-01/02 — All-order mixed binary clocks and the exact signed real tail

Pinned parent #742 at e69b8d99ddf4904081341c2993a13238b59f2f3b. Use the literal four-pole source and zero seed. Read #646 BC-0–4 and #742 CH-04; the new result extends the latter from two differences to arbitrary finite orders. The inherited source identity F(n)=U_n is an explicit dependency. No independence or distribution claim is made about the actual real phase.

## MH-01. Exact all-order even-step valuation

Put b=16, x=pi/16, and use
    r(t)=4/(8t-7)-2/(8t-4)-1/(8t-3)-1/(8t-2),
    U_0=0, U_n=b U_(n-1)+r(n),
    F(t)=sum_(j>=0) b^j r(t-j), t in Z_2.

The original r is a restricted power series on Z_2. Its constant coefficient is 16/21, and for i>=1 its coefficients are
    a_i=2^(i-1)+2^(2i-1)+8^i(3^(-i-1)-4*7^(-i-1)).
The first term has uniquely minimal binary valuation, so v_2(a_i)=i-1. Translated r(t-j) has coefficient of degree i of valuation >=i-1, because its coefficient is the convergent sum of a_l binom(l,i)(-j)^(l-i) for l>=i. The terms with j>=1 in the F series gain at least four more binary places. Thus the coefficient b_i of F has v_2(b_i)=i-1 for all i>=1. Expanding about any t in Z_2 retains exactly these valuations: the degree-i coefficient is b_i plus terms with l>i of valuation >=i. This is an all-order restricted-series argument, not an extrapolation from finitely many derivatives.

Write Delta_a f(t)=f(t+a)-f(t). Fix an integer m>=1, any t in Z_2, and any nonzero steps a_1,...,a_m in 2 Z_2. Set
    V=m-1+v_2(m!)+sum_i v_2(a_i).
Expand F at t and apply all m differences. On a monomial of degree l, inclusion-exclusion leaves precisely
    sum_(j_1+...+j_m=l, all j_i>=1) (l!/(j_1!...j_m!)) prod_i a_i^j_i.
The terms of degree l<m vanish. At degree m there is only m! prod_i a_i, and its product with the local coefficient has valuation V. For l>m use
    sum_i v_2(j_i!) <= sum_i(j_i-1)=l-m,
    v_2(l!)>=v_2(m!).
Thus each such term, including its local coefficient, has valuation at least
    (l-1)+v_2(m!)-(l-m)+sum_i v_2(a_i)+(l-m) min_i v_2(a_i)
    >= V+l-m.
All higher-degree terms have strictly larger valuation and the series converges. Therefore
    v_2(Delta_(a_1)...Delta_(a_m) F(t))=V.               (MH-1)
Repeated steps and signed steps are allowed. At natural clocks with all corners nonnegative the identical formula holds for the actual rational U, by inherited BC-0/3a. This is a theorem for even steps; odd-step extrapolation is not claimed. The finite tests include both coincidences and failures for an odd step.

Fix m-1 such steps, call their product of differences M, and let g be a nonzero even step. For the variable lag k in Z_2 set
    Z(k)=[M F(t+gk)-M F(t)]/2^v,
    v=m-1+v_2(m!)+v_2(g)+sum_(i<m)v_2(a_i).
By (MH-1) applied at t+gl with final step g(k-l), Z(k)-Z(l) has valuation v_2(k-l). Consequently Z is an isometry of Z_2 into Z_2, takes zero to zero, and induces a permutation at every modulus 2^j. Compatibility of these permutations gives surjectivity and a continuous inverse. In particular the actual normalized rational lag outputs from any full block of 2^j consecutive permissible integer lag indices have exactly one of each binary residue.

For the compact lag experiment use m=2, a_1=2, g=2:
    D_n^2=U_(n+2)-U_n,
    v_2(D_(n+2k)^2-D_(n+2l)^2)=4+v_2(k-l).
This holds at EVERY natural starting clock n, not just stride four. Dividing by 16 gives an exact lag-index isometry, and the two parity classes carry constant D_n^2 mod 16. The earlier #742 return clock with d=16 and even physical differences follows from the same law. No equality between the real and binary distributions follows.

## MH-02. Sign, size and backward transport of genuine mixed differences

Set
    P(t)=4-2t^3-t^4-t^5=(1-t)(t^2+2)(t^2+2t+2),
    R(t)=P(t)/(16-t^8).
The genuine tail is T_n=int_0^1 t^(8n)R(t)dt, with U_n=b^n x-T_n. The ratio R(t)/(1-t) extends continuously and positively to [0,1] and equals 1 at t=1. Moreover 0<R(t)<=1-t for 0<=t<1: the product in the numerator is at most 15 and the denominator is at least 15.

For arbitrary positive integer steps a_i the exact real identity is
    Delta_(a_1)...Delta_(a_m) U_n
       = b^n x prod_i(b^a_i-1)+(-1)^(m+1) J_(n,a),
    J_(n,a)=int_0^1 t^(8n) R(t) prod_i(1-t^(8a_i))dt>0.  (MH-2)
All signed differences follow by expanding the finite mixed difference of the moment tail, not by treating the forcing as stationary. For all positive steps,
    J_(n,a) <= (m+1)! prod_i(8a_i) / prod_(j=1)^(m+2)(8n+j),
    J_(n,a) <= T_n.
Indeed 1-t^(8a_i)<=8a_i(1-t), and the first bound is the elementary beta integral. For each FIXED m the lower bound J_(n,a)>=c_m n^(-m-2) for n>=1 holds uniformly over all positive integer steps: each factor is >=1-t and R(t)>=c(1-t). For fixed steps the first upper bound is asymptotically sharp, since R(t)/(1-t)->1 and each (1-t^(8a_i))/(1-t)->8a_i as t->1, with mass of t^(8n)(1-t)^(m+1) concentrated at 1. No uniform asymptotic expansion in growing m is asserted.

For even steps, divide MH-2 by 2^V from MH-1. The result is a 2-integral rational lag whose odd denominator is unchanged by this division, and its real completion error is at most J_(n,a)/2^V. This is a precise all-order two-place observable on the original finite source. The next section bounds its odd conductor but does not establish distribution of its real phase.

Claim status: MH-01/02 paper deductions under the literal source and inherited F(0)=0. The finite exact comparisons in mixed_receipt.json test the identities, not their all-depth proof or equidistribution. No physical energy claim.

