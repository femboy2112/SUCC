# HG-05–06 — Oily–Macaroni on the actual moving tail

Read the authentic #310 two-loop source, #722 PACKETS, #369 TGH and #570 BGEM. Their endpoint rank-two, harmonic–golden contrast and finite part are prior work. The new object is the positive *mixed lag-tail* law of the source, not a stochastic model of the selected real digit orbit.

Let R(t) be the original positive Green kernel and
    u=t-t²/2, v=t²/2,
    P_j(t)=(1-t)/4 sum_(k=0)^j u^k v^(j-k),
    R=sum_(j>=0)P_j.
For positive integer steps a_i and fixed rank m, form J_(n;a)=int_0^1 t^(8n) R(t) prod(1-t^(8a_i))dt as in HG-02. This includes the actual lag-tail theta_(n,h)=T_n-T_(n+h) at m=1, a_1=h, which SP2 approximates by g_(n,h).

## HG-05. The actual moving-lag endpoint Gamma sheet

Put Y_n=8n(1-t), on the normalized positive law of t with the above J kernel, and Jgrade with conditional law P_j(t)/R(t). Suppose a_i/n -> lambda_i in [0,infinity], m FIXED. Define F_lambda(y)=(1-exp(-lambda*y))/min(lambda,1) at 0<lambda<infinity; F_0(y)=y and F_infinity(y)=1 for y>0. Then the limiting normalized Y law is
    density proportional to y exp(-y) prod_i F_(lambda_i)(y), y>0.
Indeed put t=1-y/(8n). After dividing the unnormalized moment by (8n)^-2 prod_i min(a_i/n,1), the integrand tends pointwise to the indicated density. Since R(t)<=1-t and (1-y/(8n))^(8n)<=exp(-y), and each normalized factor is bounded by max(1,y) by Bernoulli's inequality, the dominating function is y exp(-y) max(1,y)^m. For Mellin exponent z on compact subsets of Re z>-2, also for any fixed polynomial/log moments, an integrable dominating bound follows. Normalization is strictly positive. This covers arbitrary diverging sublinear lags or macroscopic lag ratios; no uniform growing-rank limit is claimed.

For all a_i=o(n), the endpoint law is Gamma(m+2,1), and
    J_(n;a) ~ (m+1)! prod_i a_i/(64 n^(m+2)).
For m=1, lambda=h/n>0 finite, Mellin transform is
    E Y^z = Gamma(2+z) [1-(1+lambda)^(-2-z)]/[1-(1+lambda)^(-2)].
Hence its logarithmic mean is
    1-gamma + log(1+lambda)/[(1+lambda)^2-1].
It continuously interpolates between psi(3)=3/2-gamma at lambda=0 and psi(2)=1-gamma at lambda=infinity. This follows by differentiation with the same integrable log domination. Thus the short-lag tail introduces a genuine extra Gamma rank compared to the one-clock tail. For general fixed m and sublinear lags, E log Y -> h_(m+1)-gamma.

The authentic conditional packet weights tend to w_j=(j+1)/2^(j+2) for every fixed j as t->1; the uniform tail <=(M+2)/2^(M+1) is inherited from #310. The joint limit of (Y,Jgrade) is the product of this packet law and the stated Y law, by dominated convergence for each fixed grade and then the summable tail bound. This independence concerns the auxiliary positive integral law, NOT independence of actual BBP clocks or prime residues.

For the earlier *marked* inverse golden reference ell=(sqrt(5)-1)/2 from #369 (not a canonical invariant under regrading), the same-law contrast E log Y-E exp(-ell Y) in the sublinear-lag limit is
    h_(m+1)-gamma-ell^(m+2).
At m=0 this recovers the prior Oily rank-two ell-gamma; at m=1 it is 3/2-gamma-ell³. For macroscopic lambda use the explicit Mellin mean above and Laplace value
    [(1+ell)^-2-(1+ell+lambda)^-2]/[1-(1+lambda)^-2].
These are derived source-conditioned analytic corrections. They are seed-blind because the tail is seed-blind. Do not substitute them for a phase distribution upper bound.

## HG-06. Paid Oily rational local approximants to the moving tube

At grade cutoff M use J^M=int t^(8n) sum_(j<M)P_j(t) prod(1-t^(8a_i))dt. Inherited pointwise positivity gives
    0<J^M<J,  0<J-J^M <= rho_M J, rho_M=(M+2)/2^(M+1).
Every J^M is rational: expand the fixed polynomial and the finite mixed products, integrate monomials. For m fixed and clocks/steps at most O(B), M=O(log log B), numerator and denominator height in bits is O_m(M log B), since each denominator is a power of two times the lcm of O_m(M) positive integers of size O(B+M); coefficients and numerator sizes are bounded exponentially in M times these denominators. The interval lower bound is positive (including n=0). This is a LOCAL tail approximation, not the origin approximation to pi multiplied by b^n, whose critical grade is of order n in #722.

For any fixed A>0, choose M=ceil((A+2)log2 log B) eventually. Then rho_M=O((log B)^-A) and the relative error in theta_(n,h) is at most that. The real bound theta_(n,h)<= C h/B³ (for n in [B,2B), h<B) gives absolute error O(h/[B³ (log B)^A]). This makes a low-height refinement of Codex's moving center. It is not necessarily the same dyadic residue as HG-02's Pascal approximation; polynomial coefficient denominators can include powers of two. The step-two Pascal variant provides the exact binary signature instead, and its real error at fixed K has power decay in B. Keep both raw and transported charts.

A relative error on an actual positive correction is not an occupation bound for phases near that correction. A positive mass may follow the moving tube, as the changed seed in HG-04 demonstrates. The new analytic law and precise rational approximations constrain the source side of that tube; the remaining old-state phase is addressed in MOVING_TUBE.md.

