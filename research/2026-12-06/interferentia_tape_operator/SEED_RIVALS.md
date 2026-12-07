# TO-06–09 — Rational seed aliases, finite observation concentration and cofinal fixed-point splices

This extends ST's tape variables and credits #727's related finite rational splice/observer-relative rival work (read-only). The new construction fixes each rational tape under the actual horizon observer map and simultaneously anchors its real and binary values. It never changes the genuine four-pole program. None of the comparison seeds replaces the selected s=0.

## TO-06. Exact finite rational seed spectral alias

On a fixed time set I of size N let
    W_(I,h)(s)=N^-1 sum_(n in I) a_n e(u b^n s),
where for state means a_n=e(h U_n), u=h, and for fixed-lag returns a_n=e(h(U_(n+d)-U_n)), u=h(b^d-1). Fix a nonzero integer h. On the real seed circle, orthogonality gives norm squared 1/N. On the rational seed grid j/q with q=b^K-1, K>=1, the exact character orthogonality instead gives
    q^-1 sum_(j=0)^(q-1) |W(j/q)|^2
      = N^-2 sum_(r mod t) |sum_(n in I,n=r mod t) a_n|^2,       (TO-10)
    t=ord_(q/gcd(q,u))(b).
Use t=1 when the modulus is one. Indeed two seed frequencies collide iff q divides u b^m(b^(n-m)-1), equivalent to equality of n,m modulo t. This is an exact identity of phase sums, not an assertion about the actual coefficients. The finite probe checks it as equality of formal sums of rational root-of-unity exponents, not numerical equality. For fixed u and sufficiently large K, t=K: it divides K, and if t is a proper divisor then t<=K/2 but q/gcd(q,u)>=q/|u|>b^(K/2)-1 eventually. If no two times lie in the same residue the mean-square is exactly 1/N. If t=1 all seed responses differ only by a common phase and their magnitudes equal the selected |W(0)|. More generally |W(0)|>=epsilon implies the grid mean square is at least epsilon^2/min(t,N) by Cauchy–Schwarz. This accounts for the aliases rather than declaring every rational grid to be an independent seed ensemble.

## TO-07. Exponential conditional seed concentration, not a selected zero estimate

For a uniformly sampled real seed s, factor u=b^v u_0 with v>=0 and b not dividing u_0. The random variables a_n e(u_0 b^(n+v)s) are reverse martingale differences when read from the latest n backward. Conditional on all seed digits after position n+v+1, the digit at that position is uniform, and its root-of-unity sum is zero. Each real/imaginary part is bounded by one. This remains true when conditioning on any fixed initial base-b prefix of length <=min_(n in I)(n+v). Azuma–Hoeffding in each coordinate and a union bound give
    Prob(|W(s)|>=epsilon | anchored prefix)
          <=4 exp(-N epsilon^2/4).                      (TO-11)
Classical reference: van Handel, Probability in High Dimension, Corollary 3.9, https://web.math.princeton.edu/~rvan/APC550.pdf. The digit filtration argument supplies its hypotheses. The finite probe checks the exact conditional root-of-unity cosets. This is a seed ensemble bound independent of a_n.

It also has a rational periodic-seed version. Couple the uniform real interval [j/b^K,(j+1)/b^K) to j/(b^K-1). Their distance is <=b^-K. Hence the maximum difference of W is <=2 pi |u| b^(max I-K). Restrict to the unique grid seeds j=0,...,b^K-2, discarding the duplicated circle endpoint of the full K-digit word bank. Each anchored prefix with length L<K has b^(K-L) available words, except the final prefix where one is removed. Conditional grid probabilities are at most twice the corresponding continuous-prefix probabilities after allowing the stated phase error. If K>=max I+guard with 2 pi |u| b^-guard<=epsilon/2, the fraction of those rational seeds with |W|>=epsilon is at most 8 exp(-N epsilon^2/16). This holds with the same prefix restriction as in (TO-11). All these seeds are rational odd-denominator tapes. Every FIXED such seed has the same eventual normality truth as x=pi/16 by rational translation invariance (RO-04). Small finite-window exceptional fractions, even exponentially small ones inside the prefix containing zero, cannot license selection of the zero seed. The proof is an ensemble result, not a statistical model of the original digits.

## TO-08. Cofinal rational fixed-point splices with the exact original source

Fix a horizon N and integers L,K>=1, L+K<N. Put x=pi/16, A=floor(b^L x), R=U_N mod b^K (least nonnegative representative in the 2-adic residue ring; odd denominator is invertible). For any word C of length N-L-K, interpreted as integer in [0,b^(N-L-K)), form
    J=A b^(N-L)+C b^K+R,
    s_(N,C)=(J-U_N)/(b^N-1).
This is a rational seed with odd denominator. Direct calculation proves
    O_N(s_(N,C))=s_(N,C)+J,
    s_(N,C)=0 mod b^K in Z_2.                           (TO-12)
Thus the seed is a fixed point of the horizon map on the circle and, when embedded diagonally, on Sigma (the difference is diagonal integer). Its completed endpoint y=x+s is
    y=(J+T_N-x)/(b^N-1).
If a=J/b^N, then y-a=(a+T_N-x)/(b^N-1), and |y-a|<3 b^-N since 0<x<1 and 0<T_N<=x. The finite word a shares the first L digits of x. Hence
    |s_(N,C)| <= b^-L+3 b^-N.                           (TO-13)
The middle word is freely chosen. The trailing word is an exact binary anchoring charge from the source, not an approximate carry. For fixed rational observation clocks n and fixed real/2-adic precision, taking L,K->infinity makes s_N tend to zero in both places and O_n(s_N) approach O_n(0). The actual completed x is irrational, so any fixed finite prefix of its digits eventually agrees, with no assumption about its normality. For finite exact rational equality of seeds, or full real source observation, these comparison seeds are of course distinguishable.

Take N=2B and L=K=floor(sqrt(N)), and consider the actual shell B<=n<2B. For C=0 and L<=n<=N-K, the finite word satisfies dist_circle(b^n a,0)<=b^(n+K-N). Therefore the raw actual state U_n(s)=b^n y-T_n has
    dist_circle(U_n(s),0) <= 4 b^(n+K-N)+T_n.
Sum this bound over the interior using the geometric series and charge the final K clocks their full mass. For each fixed h,
    |B^-1 sum_(B<=n<2B) e(h U_n(s_(N,0)))-1|
          =O_h((K+1)/B+B^-2) ->0.                       (TO-14)
The same holds on a fixed progression, and for fixed-lag returns (use both endpoints and charge d extra clocks), for every fixed frequency. This is a family of rational tapes approaching the actual blank seed in both observation directions while making their advancing shell almost locked, WITH EXACTLY THE ORIGINAL SOURCE. It realizes the observer-anchored escaping form at cofinal finite horizons. It is NOT one alternate infinite history having the literal zero seed.

For the other direction choose C to be the first N-L-K digits of a fixed base16 normal number z, e.g. the classical Champernowne concatenation of the positive integers written in base16. Then for L<=n<=N-K the same source bound holds on the circle between U_n(s) and b^(n-L) z, because the inserted word fixes that entire interior prefix. Sum the geometric error and charge K final starts. On [B,2B) the latter shifted normal sequence has vanishing fixed-mode means since B-L and 2B-L tend to infinity and L=o(B). On a fixed stride the finitely many possible residue classes each have the same normality verdict by the base-power theorem. Thus this second family has vanishing selected shell means at every fixed nonzero frequency, including fixed-lag returns, while its real and binary seed anchors agree in the same cofinal sense and its horizon fixed point identity is exact. This is a sharp nonuniformity counterexample to inferring the selected zero response by uniform continuity in a growing neighborhood. Both families are MOVING rational seeds. Every fixed seed in either family still has the same eventual normality truth as x. The limit in seed parameter and the limit in observation horizon cannot be exchanged without an additional estimate. The two families say nothing about whether the actual selected shell mean tends to zero.

## TO-09. Minimum denominator of a rational horizon-fixed tape

Let U_N=a_N/D_N in reduced terms, M=b^N-1. Every rational circle fixed seed of O_N is (j D_N-a_N)/(M D_N) for some integer j. The numerator is coprime to D_N, and at each p dividing D_N it is a unit. Thus it cannot cancel any factor of M at such a prime. Conversely let M_c be the largest divisor of M coprime to D_N. Choose j congruent to a_N D_N^-1 modulo M_c. Then every remaining possible factor of M cancels. Therefore the minimum possible reduced denominator of any rational horizon-fixed tape is EXACTLY
    q_min(N)=D_N product_(p|D_N) p^v_p(b^N-1).           (TO-15)
All fixed seed denominators are multiples of it. Adding an integer to the seed does not affect its denominator or fixed-point property. The construction uses only the original finite rational state and CRT, not pi's digit statistics. Since log D_N=(6+o(1))N by inherited CC-04, even this minimum grows at least exponentially. No fixed rational seed can be exactly horizon-fixed for arbitrarily large N: its denominator would need to be divisible by D_N. This is an actual source-sensitive rigidity/height bound on the specified fixed-point counterexample form, not a lower bound on general seed computation or an exclusion of approximate fixed points.

For the special unwrapped fixed center s_N^*=-U_N/(b^N-1), the real limit is -x, with s_N^*+x=(T_N-x)/(b^N-1). In the arithmetic binary direction,
    v_2(s_N^*-U_N)=4N+v_2(N)
by the inherited exact source isometry and odd denominator b^N-1. Thus on all sufficiently late complete clock blocks the moving centers have the same finite binary permutation law as U_N even though their real coordinates approach the coherent locking seed -x. This special family does not approach the blank real seed; that is why TO-08 uses the more general circle fixed point and word splice.

Status: TO-06–09 scoped finite identities and all-horizon paper deductions. TO-11 uses a probability law on comparison seeds, TO-14 uses horizon-dependent rational seeds, and TO-15 excludes only exact fixed points with bounded denominator. None supplies an upper bound on the selected zero-seed Weyl coefficient. The source-specific next question is whether a hypothetical fixed-frequency nonnormality witness forces a coherent moving counterexample into a forbidden bounded-height or bounded-cost class. No such implication has been established. Exact selected source reconstruction alone is not that theorem.

