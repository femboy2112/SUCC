# ST-01–03 — Exact survival pressure and its entropy price

## Notation and existing frontier

Use the odd accelerated map T(n)=(3n+1)/2^{v2(3n+1)}. A valuation word w=(a_1,...,a_m), each a_i>=1, K_j=sum_(i<=j) a_i. theta=log_2 3 is irrational (a rational relation would equate powers of 2 and 3). The strictly coefficient-deficient language D_m consists of K_j<theta j for all 1<=j<=m, equivalently 2^{K_j}<3^j; equality impossible. Put D_0={empty}, q_m=floor(theta m). For m>=1 q_m is computed exactly as bitlength(3^m)-1, no floating comparisons. D_m here is a set, not a relative entropy. Define E(alpha)=alpha log_2 alpha-(alpha-1)log_2(alpha-1) for alpha>=1 with 0 log 0=0, E=E(theta), delta=theta-E. The renewal-v4 dossier's E=1.5056438879..., delta=0.07931861277..., delta/theta=0.05004447... were a null-model target for exact growth, not previously asserted as its theorem. We prove the target with standard combinatorics/fluctuation identities, not an integer source bound.

## ST-01. Two-clock pressure at arbitrary scalar binary weight

For s>=0 put Z_m(s)=sum_(w in D_m) 2^{-s K_m}, Z_0=1. Define endpoint count Q_m(s)=sum_(K=m..q_m) binom(K-1,m-1) 2^{-sK}. For fixed K<=q_m, at least 1/m of compositions have all partial sums below theta j: cyclically rotate the increments theta-a_i to start immediately after a global minimum of the cumulative walk at indices 0..m-1. Every partial sum of the rotated walk is strictly positive (irrational theta), including after wrap since total positive. Rotations preserve total K and weight; each orbit has at most m members. Thus Q_m(s)/m <= Z_m(s) <= Q_m(s).

Stirling, with bounded floor error, gives the exponential endpoint rate
    lim m^-1 log_2 Q_m(s) = max_(1<=alpha<=theta) [E(alpha)-s alpha].
For rigor, upper bound by (q_m+1) times the largest summand and the standard binomial entropy upper bound, lower by one term with K/m approaching the maximizing alpha (alpha=1 uses the all-one composition). Rotation gives the identical rate for Z. Differentiate E: E'(alpha)=log_2(alpha/(alpha-1)), strictly decreasing. Set s*=log_2(theta/(theta-1))>1. Therefore
    P(s)=E-s theta, 0<=s<=s*;
    P(s)=-log_2(2^s-1), s>=s*.
At s=0 the exact growth rate lim |D_m|^(1/m)=2^E=theta*(theta/(theta-1))^(theta-1), about 2.83951. This answers RV4-E4's stated exact exponential-rate question, without using any source height or average integer equidistribution. At s=1 the exponential survival cost is delta bits per accelerated step. No claim that normalized Gram spectra alone see both physical clocks: this pressure is explicitly weighted by K and killed at the sloping boundary theta j. It is not a source-conditioned renewal operator.

## ST-02. Exact fluctuation recurrence and polynomial correction

Classical Sparre Andersen strict-positive fluctuation identity for iid increments X_i:
    sum_(m>=0) P(S_1>0,...,S_m>0) z^m
       = exp(sum_(j>=1) P(S_j>0) z^j/j).
See E. Sparre Andersen, On the fluctuations of sums of random variables II, Math. Scand. 2 (1954), 194–222; accessible statement also at https://knoel99.github.io/master-mva/courses/s2-interactions/index.html (universality of persistence). This standard theorem is an imported ingredient, not a new SUCC probabilistic axiom. Apply it for s>0 to iid a with probability 2^{-s a}/c_s, c_s=sum_(a>=1)2^{-s a}=1/(2^s-1), and increments theta-a. Multiply each coefficient by c_s^m. All finite event weights are polynomials in t=2^{-s} since K<=q_m. Passing coefficientwise to t=1 proves the unweighted version as well. Thus exactly
    Z(z;s)=sum Z_m(s) z^m=exp(sum_(j>=1) Q_j(s) z^j/j),
    m Z_m(s)=sum_(j=1..m) Q_j(s) Z_(m-j)(s).
For s=0, Q_j(0)=binom(q_j,j) by the hockey-stick identity. At s=1 Q_j is a geometric negative-binomial endpoint probability. The formal series and derivative formula need no analytic convergence assumption.

Fix 0<=s<s*. At K=q_m the final summand in Q_m is Theta(m^-1/2 2^{(E-s theta)m}), by Stirling with q_m-theta m bounded. The ratio of the preceding summand to the current at K is 2^s (K-m)/(K-1) for K>m; this ratio increases with K for m>1 and its maximum at q_m tends to 2^s(theta-1)/theta<1. Therefore the full endpoint sum has that same two-sided order (constants may depend on s). Write lambda=2^{E-s theta}; a_j=Q_j(s)/(j lambda^j). Then a_j=Theta(j^-3/2). Coefficients of Z(z/lambda;s)=exp(sum a_j z^j) are nonnegative, lower bounded by a_m. For upper, b_j=j^-3/2, j>=1; splitting convolution at m/2 gives (b*b)_m<=D b_m, D=2^(5/2) zeta(3/2). Hence a^{*l}_m<=C^l D^{l-1} b_m whenever a_j<=C b_j, by induction. Sum over l>=1 with 1/l! from exponential; finite constant. Therefore
    Z_m(s)=Theta_s(m^-3/2 2^{(E-s theta)m}), 0<=s<s*.
No claim of a single limiting prefactor (the irrational floor can oscillate). At s=0 this is two-sided cardinality; at s=1 it is exact order of Haar-odd coefficient survival. The proof closes the symbolic pressure question more strongly than an exponential Chernoff estimate. The polynomial proof is not applied at s=s* (geometric ratio approaches one). The infinite sum theorem is classical; finite probes only verify coefficient implementation.

## ST-03. Conditional entropy and tight endpoint slack

Define Q_{m,s}(w)=2^{-sK(w)}/Z_m(s) on D_m. For 0<=s<s*, terminal slack Y=theta m-K>=0 has uniformly bounded exponential moment at every 0<t<s*-s:
    E_(Q_ms) 2^{tY}=2^{t theta m} Z_m(s+t)/Z_m(s)=O_(s,t)(1).
This follows from ST-02; numerator and denominator have the same polynomial order and exactly cancel exponents. Consequently Pr(Y>=R)<=C 2^{-tR} and mean slack uniformly bounded. This is for the conditioned symbolic ensemble, NOT the actual integer surviving orbit. It is a strong calibrated alternative to a guessed independent genealogy law.

For s=1 let Q_m be conditioned Haar geometric word law, p(a)=2^-a, and q(a)=theta^-1 r^(a-1), r=(theta-1)/theta, the geometric law with mean theta. All entropy logs in this section base 2. Then
    D(Q_m||p^m)=-log_2 Z_m(1)=delta m+(3/2)log_2 m+O(1),
    H(Q_m)=E_Q K+log_2 Z_m(1)=E m-(3/2)log_2 m+O(1).
This relative entropy is exactly conditioning cost, not thermodynamic entropy production or a bound on algorithmic complexity of individual integers. Let t0=log_2(1/(2r))=s*-1>0. For each word, log_2(p^m/q^m)=-delta m-t0 Y. Thus
    D(Q_m||q^m)=(3/2)log_2 m+O(1)
using bounded mean slack. Moreover
    D(Q_m||q^m)=sum_i D(Q_{m,i}||q)+[sum_i H(Q_{m,i})-H(Q_m)].
Both terms nonnegative. The total excess information over the critical product reference is logarithmic; average marginal KL and total correlation per step vanish. No claim of independent conditioned letters, pointwise convergence at every position, or conditional law for bounded integer seeds. This gives a sharp entropy ledger in the full Haar comparison: delta m is the drift cost and (3/2) log m is the additional finite-depth survival price. Any source-conditioned excess cost can be large enough to cancel it; ST-05 makes this explicit.

External scope: Bernstein–Lagarias, The 3x+1 conjugacy map (1996), https://websites.umich.edu/~lagarias/doc/bernstein.pdf (classical parity bijection). Tao, Almost all orbits of the Collatz map attain almost bounded values, https://doi.org/10.1017/fmp.2022.8 (logarithmic density, not all integers; its difficult 3-adic transport estimates are not proved by these word counts). No assertion of academic priority for the pressure calculation.