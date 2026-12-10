# CP-01–03 — Causal real/adic precision: a sharp instrument-specific barrier

Parent #751 b4b60ef7ea8ddbe4159644bcb909517833d387f4, on Main XXVII. Concurrent #752 at 0fef4c27bd0191354959e0fa30a7808a6897d35f is a read-only donor (GRID_CENTER, WINDING_BUDGET, OLD_CARRY_OCCUPATION, SIGNED_OCCUPATION, KEMPNER_TENT). Its selected occupation bound is still open. The author asks for quantitative debt accounting inspired by Terence Tao's single-scale equidistribution and differencing methods: https://terrytao.wordpress.com/2010/03/28/254b-notes-1-equidistribution-of-polynomial-sequences-in-torii/ and https://terrytao.wordpress.com/2008/06/14/the-van-der-corputs-trick-and-equidistribution-on-nilmanifolds/. This is an application of that methodological approach, not a claim of Tao's endorsement or a theorem attributed to him.

Use the literal zero seed, b=16, P(t)=4-2t^3-t^4-t^5, R(t)=P(t)/(16-t^8), x=pi/16, U_n=b^n x-T_n, T_n=int_0^1 t^(8n) R(t)dt. Recall 0<R(t)<=1-t on (0,1), H_n=lcm(3,1,3,...,2n-1), log H_n~2n. HG-02/04 and MH-02 are named inherited dependencies.

## CP-01. Mixed differences with an explicit causal budget

Choose positive integer steps s_1,...,s_K (K>=1), S=sum_i s_i, integer A in [0,min(n,S)], F=S-A. The accessible window is [n-A,n+F]. Define
    C=b^A Delta_(s_1)...Delta_(s_K) U_(n-A)/prod_i(b^s_i-1).
This is normalized to retain exactly the homogeneous eigenmode b^n x. The real remainder has a fixed sign:
    C-b^n x=(-1)^(K+1) E,
    E=b^(-F) int_0^1 t^(8(n-A)) R(t)
             prod_i [(1-t^(8s_i))/(1-b^(-s_i))] dt >0.     (CP-1)
Direct expansion of the mixed difference of the genuine moment tail proves this for every finite window, including arbitrary positive mixed odd steps. No mixed odd-step valuation is asserted. For repeated s and shift A the exact binary valuation, by HG-04, is
    v2(C)=4A+K-1+v2(K!)+K v2(s).
For all even steps the mixed formula MH-01 instead gives 4A+K-1+v2(K!)+sum_i v2(s_i). At A=sK this is the strictly backward finite-difference instrument. Unlike the forward approximation, no future source ports can enter its numerator.

## CP-02. Sharp causal exponential rate and unavoidable lookahead

Let u=t^8, u0=16/31, c=-log(u0)=log(31/16), and write the positive measure R(t)dt in u. Its density is continuous and strictly positive in a fixed neighborhood of u0. For every integer s>=1,
    (1-u0^s)/(1-b^-s) >= u0^s.
This is equality at s=1; at s>=2 use u0^-s >=(31/16)^2>2>2-b^-s. Consequently the integrand multiplier in CP-1 at u0 is at least b^-F u0^(n+F).

On a fixed compact neighborhood of u0, the logarithmic derivative of u^(n-A) prod(1-u^s_i) is bounded in absolute value by C0(n+F), with an absolute C0: each summand s_i u^(s_i-1)/(1-u^s_i) is <=s_i/(1-u), and (n-A)+S=n+F. Integrate on a one-sided interval of length comparable to (n+F+1)^-1. This gives a constant c0>0 independent of all steps, n,A,F:
    E >= c0/(n+F+1) exp[-cn-(log b+c)F].                (CP-2)
No lower bound is asserted for other signed linear combinations with cancellations, nonlinear approximations, arbitrary algorithms, or distance to the nearest integer. This is the unwrapped error of this particular positive-remainder normalized mixed-difference family. Circular distance is the same when this unwrapped error is <1/2.

For 0<=F<=15n/16, choose only unit steps, K nearest (15/31)(n+F) with F<=K<=n+F (clamp at a boundary if necessary, changing K by O(1)), A=K-F. The integral multiplier is
    b^-F (15/16)^(-K) u^(n+F-K)(1-u)^K.
For real K=(15/31)(n+F) its maximum occurs at u0 and is exactly b^-F u0^(n+F). Rounding K by O(1) changes the log of the maximum by O(1) uniformly (both proportions bounded away from 0,1 for large n). Multiplication by int R=x gives the corresponding upper bound with an absolute factor. Thus CP-2 is sharp at exponential order throughout this range. In particular with F=0 the optimal rate is log(31/16), not log16 or the chronological conductor rate 2.

If this family achieves E<=1/H_n along all sufficiently large n, or along a subsequence, then
    liminf F/n >= f0=(2-c)/(log b+c)=0.389809698768...
on those n. To justify absorbing log(n+F+1)/n, split off F/n unbounded, which already satisfies the claimed inequality; on any bounded-F/n subsequence the logarithm is o(n). The same necessity holds for a fixed constant times 1/H_n. At the strictly causal optimum unit step K~15n/31, the binary valuation is 6K-s_2(K)-1=(90/31)n+O(log n), while log2 H_n~(2/log 2)n. Since 90/31>2/log 2, it exceeds the required number of bits eventually. This statement is about the number of binary places, NOT recovery of the unknown integer winding or the real conductor address from those places alone.

## CP-03. The unit-step Pareto frontier

With unit steps let A/n->a, F/n->f, K=A+F. In the interior 0<=a<1, a+f>0, f finite, the Laplace maximum and an O(1/n)-width lower integral bound at its interior maximizer give
    -log E/n -> Phi(a,f)
      = f log b +(a+f)log(15/16)
        +(1+f) H((a+f)/(1+f)),
    H(p)=-p log p-(1-p)log(1-p).
The valuation rate in bits is 6a+2f, by Legendre's identity. For fixed f, Phi is concave in a and maximized at a*=15(1+f)/31-f when interior. To obtain both the real exponent >=2 and valuation rate >=2/log 2, maximize over a>=max(0,(2/log 2-2f)/6), a<=1. The infimum of feasible f in the unit-step family is characterized by
    max_(a in [max(0,(2/log 2-2f)/6),1]) Phi(a,f) >=2.
At the first solution the binary constraint is active, and the root is approximately f=0.39178255, a=0.35030416. These decimals are descriptive, obtained by scalar bisection, not certified root intervals; the implicit inequality is the exact statement. To verify the characterization near the first solution, note f>=f0 by CP-2; throughout [f0,0.4] the binary lower limit on a exceeds a*, and is <1. Thus maximize at the binary lower limit. Phi strictly increases there: partial_f Phi=log(15(1+f)/(a+f))>0 and partial_a Phi<=0, while a decreases with f. At f0 the constrained maximum is strictly less than 2 by strict concavity; at 0.4 direct substitution gives >2. Equality of asymptotic rates does not settle polynomial prefactors or exact bit thresholds; strict margins supply them. No optimality claim for arbitrary mixed steps in this joint real/binary optimization.

Proof debt: a successful argument using enough binary bits to select a real cell must also pay real precision and winding information. CP-2 shows that simply moving the forward Pascal observer into the past cannot preserve arbitrary real precision. #752's forward approximants, actual winding measurements and exact grid center resolve a different task. They do not defeat this causal bound. This theorem does not estimate the signed selected occupation or forbid a statistical defect.

