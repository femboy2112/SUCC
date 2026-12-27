# PRINCIPIA ITERATIONIS GAMMAE
## Carry-preserving Gamma feedback, arithmetic sheets and analytic limit obstructions
Research-only child of SUCC #1093, exact parent a23f38194bb3b695d630694637d7c8f43ee4ac70 (2026-12-26). Consolidates CIRCULATIONIS FRACTALIS and CONJUGATIONIS GAMMAE, then derives ITERATIONIS GAMMAE. See [CLAIMS](CLAIMS.md), [SHEETS](SHEETS.md), [ANALYTIC](ANALYTIC.md), [FRONTIER](FRONTIER.md), [VALIDATION](VALIDATION.md). No proof of Collatz claimed.

## 1. Convention and exact Gamma feedback (IG-01)
Positive odd integer x, accelerated T(x)=(3x+1)/2^a, a=v2(3x+1). A_j=sum of first j valuations, P_j=2^A_j, C_0=0, C_{j+1}=3C_j+P_j. With q=3/4, Q_j=P_j/4^j and X_j=Q_j x_j, the exact real lift is X_{j+1}=q X_j+Q_j/4.

For native CCa Gamma Γ_{s,r}=(I-rR)^(-s), R the zero-padded chronological delay on a finite trace, the coefficients are (s)_k r^k/k!; backwards order is conjugation by trace reversal. Define d_k=1_{2^k |3x+1}, b_k=d_k-d_{k+1}. For positive odd x the finite drop impulse lies exactly at a. Then
$$
g(x)=[\Gamma^{\leftarrow}_{1,1/2}b]_0=2^{-a},\quad
T(x)=(3x+1)g(x).
$$
In homogeneous coordinates N=3^j x0+C_j, P=P_j, compute d_k=1_{P2^k |3N+P} without first supplying the next integer. Update Q_{j+1}=Q_j/(4g), X_{j+1}=q X_j+Q_j/4. Fold X/Q only if an exact positive odd integer. N'=3N+P, P'=P2^a preserve all carry, and Q'=P'/4^{j+1}, X'=N'/4^{j+1}. On the diagonal the quotient is exactly T, not rounded.

For a finite trace including j=0,
$$
X=\Gamma_{1,q}(x_0\delta_0+RQ/4),\quad Y=X-Q=\Gamma_{1,q}(x_0\delta_0+(R-I)Q).
$$
The initial boundary term makes Y_0=x0-1. Fractional Gamma composes and inverts exactly on finite nilpotent shifts. Neither the linear resolvent nor its fractional square root independently chooses a; the binary congruence is the nonlinear feedback. See feedback_probe.py.

## 2. Circulation and Oily carry (IG-02)
Use the parent FA-03 finite source report: 2-depth b>=a+1, 3-depth s, other prime depths unchanged. An odd branch sends (b,s) to (b-a,s+1); changes modulus M by 3/2^a, and likewise scales real interval width W. Thus W/M invariant, and an injective source aperture stays injective. The exact marked inverse recovers source reports. Refining b, reopening dyadic real cells, or capping the active 3-depth is a declared observer policy, not an intrinsic orbit requirement. Archive all discarded digits/source reports and signed carry; new prime reports obtained from authentic CCa Talisman paired phases of the known input (not an independently observed unknown source). Never infer arbitrary prime origins from the word.

Reverse Oily carry beta=C_n/P_n=sum_{k=0}^{n-1}3^k/2^(sum of last k+1 valuations) satisfies beta mod3^n=x_n mod3^n. For a=1, x'+1=3(x+1)/2 so the (v2,v3,cofactor) mark goes to (v2-1,v3+1,same). For exit a>=2 set e=a-1, c=(x+1)/2, z=T(x), alpha=v2(z+1), D=3c+2^e-1. Next exit c'=3^(alpha-1)D/2^(e+alpha); with beta3=v3(D), v3(c')=alpha-1+beta3. If 1+v3(c) differs from v3(2^e-1), beta3 is their minimum; equal depths may give extra cancellation. This is exact TG-01/02/03 from the source referenced in SOURCE_BLOBS.txt. A step following archived local transport is checked independently against direct Collatz. No trajectory change: reduced ternary depth 2 adds 19,37 after the 29-containing bank for initial seeds 837799 and 1048575 under this aperture policy.

## 3. Conjugation of the binary skeleton and signed correction (IG-03)
For finite word w, B_w=sum_{j=0}^n 2^A_j; includes terminal marker. B_empty=1 and B_{av}=1+2^a B_v. Every positive odd finite B uniquely decodes by (B-1)/2^v2(B-1) to 1. This assertion is about finite code, not positive integer Collatz. Dropping the terminal marker without retaining A loses the last gap. The full odd 2-adic parity vector B(x)=sum_{j>=0}2^A_j has the classical Bernstein-Lagarias inverse x=-sum_{j>=0}2^A_j/3^{j+1}; derive also by rearranging the exact affine equation and letting P_j/3^j times the odd 2-adic terminal go to 0.

Write Z(b)=2b, O(b)=2b+1, I_a=O Z^{a-1} in low-bit-first orientation. In pushforwards of finite signed measures on Z2, operators Z,O have norm <=1 and do not commute. For finite alphabet 1..K, K>=2, let r_K solve sum_{a=1}^K r_K^a=1. Then the normalized prefix transfer
$$
\mathcal L_K=r_K\mathcal O(I-r_K\mathcal Z)^{-1}(I-(r_K\mathcal Z)^K)
$$
has exact geometric cancellation. Abelian excess-depth generating function H_K(t)=r_K(1-(r_K t)^K)/(1-r_Kt); H_K^s has Gamma times a signed correction. The fractional factors in Z converge in operator norm since r_K<1; cannot split fractional powers of the full noncommuting L_K. K=2 gives r=1/phi, bounded binary fractal dimension log2 phi (parent FA-04). A nonnegative convolution square root of this Bernoulli law on N_0 is impossible (positive coefficient at 1 forces positive at 2). For this dimension-measure reference, mean log2(3/2^a) is positive for K2 and negative for K3: E a=1+r^2<1.4 for K2; K3 r<0.544, E a=3-2r-r^2>1.6; 1.4<log2 3<1.6 by integer fifth powers. These are not selected orbit probabilities.

For infinite word G_x(t)=sum 2^A_j t^j converges 2-adically at all t in Z2. G_x(1)=B(x), G_x(1/3)=-3x. G_1(t)=1/(1-4t); finite vacuum sums (4^n-1)/3, B(1)=-1/3. D_x(t)=(1-4t)G_x(t)-1 has zero vacuum; G_x=1+2^a t G_T(x) gives
$$
D_{T(x)}(t)=(t^{-1}D_x(t)+4-2^a)/2^a.
$$
At t=1, D=-3B-1, at 1/3, D=x-1. The identity is formal after canceling t in D and in Q2 at unit t, not an identification of real convergence. For finite word define E_w(u)=sum_{j<n}u^(n-1-j)P_j(4-2^{a_{j+1}}); E_wa=uE_w+P_n(4-2^a); E(1)=3B_w+1-4P_n and E(3)=C_w+3^n-P_n. See conjugation_probe.py.

## 4. Native dissipation and sharp obstruction (IG-04)
For every positive odd integer orbit,
$$
X_n+\frac14\sum_{j<n}Q_j(x_j-1)=x_0.
$$
Since x_j>=1, X nonincreases, strictly at nonvacuum. If x_j avoids 1, j>=1 implies x_j>=5 (odd, coprime to 3), so X_{j+1}/X_j=(3+1/x_j)/4<=4/5. On hitting 1 the remaining a's all equal 2 and X=Q>0 is constant. Thus X_infty>0 iff hits1. This is a rigorously derived detector equivalent to termination, NOT a proof that X_infty>0. Both hypothetical nontrivial cycles and divergent orbits dissipate fully. On x=2^{m+1}-1 there are m initial a=1 growth steps although X decreases; defeats uniform finite descent and conflation of normalized with actual energy.

A stronger exact deterministic certificate: suppose x0,...,x_(n-1) are pairwise distinct and avoid 1. Then
$$
M_n=X_n/q^n=x_0\prod_{j<n}(1+1/(3x_j)),\quad
\left[\frac{M_n}{x_0(1+1/(3x_0))}\right]^9\le 3n-2.
$$
Proof: sorted x1..x_(n-1) have kth smallest >=3k+1 (odd coprime6, excluding1; actual list 5,7,11,13,...). Use (1+t)^9 <= (1-9t)^(-1) at t=1/(9k+3) (bound binomial coefficients by 9^i), yielding (3k+1)/(3k-2); product telescopes. Therefore a strict sufficient descent test is
$$
(2^{A_n}/3^n)^9>(3n-2)(1+1/(3x_0))^9.
$$
No finite Monte Carlo assumption. Along any nonperiodic infinite genuine trajectory, distinctness holds, x_n→infty, M_n=O(n^{1/9}), and x_n=O(n^{1/9}3^n/2^A_n). Hence limsup A_n/n<=log2 3. The target remains proving enough selected excursions across this moving barrier (not mere Haar drift).

Let H_n=sum 1/x_j and R_n=log(M_n/x0)-H_n/3. Each increment log(1+t)-t for t=1/(3x_j) lies in [-t²/2,0] by integration. On distinct prefixes sum x_j^-2<=sum odd k^-2=π²/8, so R_n is decreasing and >=-π²/144. For nonperiodic paths R_n has finite limit; log correction differs from reciprocal occupation by a bounded quantity. No claim reciprocals are summable.
