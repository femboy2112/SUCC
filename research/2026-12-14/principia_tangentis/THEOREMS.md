# PRINCIPIA TANGENTIS — arithmetic continuum tangent defect as a relative modular geometry
2026-12-14. Continuation of [GAMMAE / OILY-MACARONI](../principia_gammae/OILY_MACARONI.md) and [MINIMI](../principia_minimi/THEOREMS.md), parent 67161de2f32879ae31035024793e55290a916bf6, draft PR #929. User proposes the gap between virtual-field entanglement and observer geometry as arithmetic continuum tangent defect, possibly a Yoneda/ER bridge. Steelman: identify a genuine quantitative directed defect, its observer-state geometry and phase transport. The model below uses positive exponential mean frames and independent per-step records (declared choices, not inferred from all SUCC carrier physics). It is commutative, no physical entanglement, curvature or wormhole claimed. Classical Gamma normalization [DLMF 5.9, 5.11, 5.15](https://dlmf.nist.gov/5.9); all required identities derived here.

## TA-01. Exact tangent defect is a Bregman and KL discrepancy (PROVED LOCAL)
For f(x)=-log x on x>0, its Bregman divergence B_f(y,x)=f(y)-f(x)-f'(x)(y-x)=y/x-1-log(y/x). For observer frames x=n and y=n+1:

    d_n = B_f(n+1,n) = 1/n-log(1+1/n)
        = int_0^1 [1/n-1/(n+t)] dt > 0.

The tangent of concave log overshoots its chord endpoint; the gap is exact, oriented, and not a metric. Consider exponential densities p_x(t)=x^-1 exp(-t/x), t>=0. These maximize differential entropy among densities on this half-line with fixed mean x (relative entropy to p_x proves it, when entropy defined). Direct integration yields D_KL(p_y||p_x)=B_f(y,x). Fisher metric I(x)=E(∂_x log p_x)^2=1/x²; Fisher line element du=dx/x with u=log x. For distance l_n=log(1+1/n), forward defect d_n=exp(l_n)-1-l_n ~ l_n²/2. Cumulative Fisher length sum l_n=log(N+1) diverges, while sum d_n=H_N-log(N+1)->gamma. Thus unlimited cumulative displacement and finite cumulative directed discrepancy coexist. Endpoint divergence D(p_(N+1)||p_1)=N-log(N+1) diverges: the finite gamma ledger is a sum of *reset* comparisons, not the direct endpoint distance.

## TA-02. Exact complementary directed ledger (PROVED LOCAL)
Take reverse e_n=D_KL(p_n||p_(n+1))=log(1+1/n)-1/(n+1)>0. Then

    d_n+e_n=1/n-1/(n+1)=1/[n(n+1)],
    sum_(n=1)^N d_n=H_N-log(N+1),
    sum_(n=1)^N e_n=log(N+1)-H_(N+1)+1.

Therefore normalized full two-direction sum=1, forward=gamma and reverse=1-gamma. This is a genuine symmetric KL (Jeffreys) ledger, not an energy conservation equation. Unit origin load-bearing: x=n-1+a yields total 1/a, forward log a-psi(a) (OM-01), reverse remaining; multiplying by a normalizes total to 1 but split changes. Gamma-shape alpha with fixed means gives alpha d_n and alpha e_n, showing choice of observation law matters. No universality inferred without selecting mean normalization and observation law from carrier.

## TA-03. Whole-bank Gamma likelihood transform (PROVED LOCAL)
Let Q_N=product_(n=1)^N p_n and P_N=product p_(n+1) on independent coordinate records x_n>=0. Then L_N=dP_N/dQ_N=product r_n(x_n) with r_n=n/(n+1) exp[x_n/(n(n+1))]. For real s<2 (and complex Re s<2), direct integration:

    E_Q r_n^s = n^s (n+1)^(1-s)/(n+1-s),
    E_Q L_N^s = Gamma(2-s) Gamma(N+1)^s Gamma(N+2)^(1-s)/Gamma(N+2-s).

Here positive real powers use real logs on densities; no branch ambiguity. Gamma ratio asymptotics gives limit Gamma(2-s). For the infinite bank, Q=product p_n and P=product p_(n+1). Under Q independent Z_n=x_n/n~Exp(1), log L_N=sum[Z_n/(n+1)-log(1+1/n)]. Mean series converges to gamma-1, variance sum_{n>=1}1/(n+1)^2 finite. Centered independent series converges almost surely and L² by the square-summable variance theorem. Thus L_N -> L in (0,infinity) Q-a.s. For any 1<r<2 the displayed finite moment uniformly bounded (Gamma ratio limit); L_N is uniformly integrable Q-martingale with E_Q L_N=1, hence L1 convergence, E_Q L=1, P=LQ (agree on finite cylinder sets). Positive L gives equivalence. For any real s<2, choose p>1 with ps<2 for positive s (any p>1 if s<=0), uniform moment bound implies UI for L_N^s; similarly for complex s via modulus, s=0 trivial. Therefore

    E_Q L^s=Gamma(2-s),     Re s<2,
    E_P L^s=Gamma(1-s),     Re s<1.

These equalities also follow in distribution from L=1/Y with Y~Gamma(shape 2, rate 1) under Q, using characteristic uniqueness on log L. Under P the density tilt L changes Y to Exp(1). Thus log L under P has CDF exp(-exp(-z)), standard Gumbel; under Q CDF (1+exp(-z)) exp(-exp(-z)), second-extreme law. Independent derivation: under P log L_N=sum Z_n/n-log(N+1); exponential memorylessness gives sum Z_n/n law of maximum of N independent Exp(1), CDF (1-exp(-y))^N; under Q sum Z_n/(n+1) is second largest of N+1 such exponentials, CDF (1-exp(-y))^(N+1)+(N+1)exp(-y)(1-exp(-y))^N. Centered limiting CDFs are exactly as above. This is a legitimate bridge between cumulative tangent comparisons and Gamma spectral law, not just an analogy.

KL P||Q=E_P log L=gamma, reverse=-E_Q log L=1-gamma (integrable under both by log moments, or direct independent sums). Variance of log L: under P sum 1/n²=zeta(2), under Q zeta(2)-1. This directly identifies zeta(2) as a fluctuation constant of this comparison model, not a physical vacuum capacity proof. E_Q L²=infinity already from first coordinate; a naive full-bank likelihood amplitude in L²(Q) fails. The correct square-root state below is normalized.

## TA-04. Bra-ket real gap and relative modular phase (PROVED LOCAL)
On H=L²(Q), let |Q>=1, |P>=sqrt L, with norms 1. The commutative observable algebra acts by multiplication. The relative modular operator (P relative to Q, in standard multiplication representation) Delta=M_L, positive possibly unbounded; functional calculus yields a unitary Delta^(it). This is relative spectral evolution, not nontrivial modular automorphism of the abelian observable algebra (the latter is trivial). Exact correlators from TA-03:

    <Q|Delta^(it)|Q>=Gamma(2-it),
    <P|Delta^(it)|P>=Gamma(1-it),
    <Q|Delta^(it)|P>=Gamma(3/2-it).

The normalized state overlap is Gamma(3/2)=sqrt(pi)/2, squared fidelity pi/4, squared Hilbert gap ||P-Q||²=2-sqrt(pi). Complementary orthogonal innovation P=<Q|P>Q+sqrt(1-pi/4) |perp>; innovation squared norm 1-pi/4. This is an explicit surviving distinction even after the entire reset walk, under declared model. It is NOT entanglement entropy or neck area. Finite squared overlap product prod_{n=1}^N 4n(n+1)/(2n+1)² tends pi/4, consistent with classical Wallis product. Under restriction to first N coordinates, E_Q[L|F_N]=L_N, hence all P/Q response maps on bounded finite-coordinate probes are compatible, define an inverse system of records, and extend by the probability measure. This supplies a precise relational comparison of states, not a proved Yoneda reconstruction of spacetime.

## TA-05. Distinguish geometric candidate from physical claim (HYPOTHESIS / REFUTED naive identification)
The tangent gap is the curvature of a convex potential (second derivative 1/x²) integrated with Bregman weight. Fisher geometry in one dimension is flat in log coordinate, so d_n is not Riemann curvature. The record algebra here is abelian; all observable commutators vanish, and no physical cross-wing retarded response or ER bridge follows from overlap. Even complete Gamma spectral data in this model are generated by classical independent likelihoods. This is a decisive control against inferring emergent spacetime from scalar discrepancy alone. The user's virtual-field stretching picture receives an exact model of nonzero relational gap with a finite complementary ledger; the actual ER=EPR interpretation requires noncommutative observer ports, independent stress response and dynamical geometry. Next probe: transport these likelihood-state matrix elements through the existing real Haar HSMI and marked interaction dynamics, compare against classical identical likelihood control and IF curvature correlators, with fixed normalizations. Identify actual physical source for independent resetting and exponential law, or reject model if incompatible. No RH/Collatz or physical ER=EPR proof.
