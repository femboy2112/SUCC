# CVL-01–05 — A faithful epistemic loop

## CVL-01. Cofinality alone is insufficient (DISCLOSED countermodel)

Prior IC-06C lock is terminal-specific. Take a single compatible reverse-depth comparison rail: fixed Q=15, c=1, x_t=1/(Q16^t), t>=0. T(x)=16x mod1 satisfies T x_t=x_(t-1). All exact denominators grow with depth; packet numerators restrict from the unique compatible address 1 in Z/(Q16^t), and complementary words Q^-1 mod16^t are compatible under restriction. Each finite state and transition is exactly computable. For e(15 x_t) all binary denominator exponents are 4t, so IC-06A gives normalized trace energy exactly 1/B. Yet x_t->0 and selected mean e(15 x_t)->1. Cofinal compatibility, complete finite structural resolution, reversible address extension with marks and increasing Galois orthogonality do not imply Haar. This is a fixed reverse rail, not the original forward zero-seeded source.

Separate forward same-forcing control: alpha=pi/16, unscaled U_0(s)=s=1/5-alpha. Exact affine evolution U_n(s)=U_n(0)+16^n s completes to 16^n/5, with fractional orbit fixed at 1/5 (16=1 mod5). Local forcing decompositions and inverse affine maps exist indefinitely, but the authentic rational zero boundary rejects this seed. This does not refute a theorem specific to actual zero. A fixed rational seed cannot be assumed to realize that lock. In a reversible model the bilateral digit shift is bijective and can transport every extracted digit from future to past register with no loss, on any stationary digit law, including all-zero and biased laws. A biased independent product law with positive symbol probabilities even permits every finite word, but not uniform frequencies. Complete knowledge of deterministic states is not maximal entropy of empirical observations. Zero change of talisman internal stored energy does not imply positive irreversible work, finite observer budget or selected scrambling.

## CVL-02. The null fixed point (DISCLOSED)

On circle T(x)=b x mod1, b>=2. Equal-weight inverse-branch lift L* of a probability nu evaluates f by integral of (1/b) sum_(j=0)^(b-1) f((y+j)/b) against nu. Define signed mass-zero Green norm ||sigma||_G²=sum_(h!=0)|sigmahat(h)|²/(2pi²h²), with Bernoulli kernel B2(u)=u²-u+1/6. For probabilities J(mu)=||mu-Haar||_G², equivalent to double integral B2({x-y}) against mu. Absolute convergence and Fourier uniqueness give J=0 iff Haar. L* preserves Haar; its h Fourier coefficient is zero unless b|h, then nuhat(h/b). Hence J(L*mu)=b^-2 J(mu), and triangle/reverse triangle give

    (1-1/b)sqrt(J(mu)) <= ||mu-L*mu||_G <= (1+1/b)sqrt(J(mu)).

Haar is the unique probability fixed point. Iterating L* on a comparison law is not an operation on the authenticated selected source. A lock can be artificially converted to a Haar-like reference by averaging every inverse branch. No normality proof from that replacement.

## CVL-03. Source-preserving reverse-branch defect (DISCLOSED)

Let P mu=L* T_*mu. Directly P=(1/b)sum_j translation by j/b, acting on Fourier modes by indicator b|h. It is an orthogonal projection in Green norm on mass-zero measures. Define actual branch detail

    D_b(mu)=||mu-P mu||_G²
           =sum_(h!=0,b not dividing h)|muhat(h)|²/(2pi²h²)
           =J(mu)-b^-2 J(T_*mu).

The successor is the ACTUAL selected successor law, not independent sampling. For a T-invariant probability, D_b=(1-b^-2)J. Any invariant law balanced against its equal-weight inverse lift is Haar. For a chronological shell mu_{a,B}=B^-1 sum_(n=a)^(a+B-1) delta_(T^n x), T_*mu-mu=(delta_(T^(a+B)x)-delta_(T^a x))/B. Feature norm C=sqrt(1/6) bounds sqrt(J(mu))<=C and ||T_*mu-mu||_G<=2C/B. Therefore

    |D_b(mu)-(1-b^-2)J(mu)| <= 4 C²/(b² B).

Proof: difference of squared norms <=2C times norm difference. This applies to prefixes and all dyadic shells. D_b->0 on all covering dyadic shells, or all prefixes, iff base-b normality by Weyl. A one-digit balanced histogram alone is insufficient (periodic all digits 0..b-1 has deterministic successor). The detail is selected energy, not IC trace. Replacing mu by P mu before measuring makes D vanish on every lock; preserve actual signed difference and original marks.

## CVL-04. Conditional branch information (DISCLOSED)

Sample uniform clock from actual finite shell. Jdigit=floor(b x), Y=T x, V_L=floor(b^L Y). Let p(j,v) be actual joint law. Define

    Delta_L=log b-H(Jdigit|V_L)=KL(p(j,v)||Unif_b tensor p(v)),
    X_L=b sum_(j,v:p(v)>0) p(j,v)^2/p(v)-1.

X_L is Pearson chi-square divergence in [0,b-1]. Both vanish iff branches are uniformly distributed given the observed suffix. If b does not divide h, the grid phase e(h(j+v/b^L)/b) has zero reference expectation by root sum; its difference from actual phase is <=2pi|h| b^(-L-1). Cauchy-Schwarz against reference (or Pinsker) gives

    |W_B(h)| <= sqrt(X_L)+2pi|h| b^(-L-1),
    |W_B(h)| <= sqrt(2 Delta_L)+2pi|h| b^(-L-1).

For h divisible by b, shift forward by v=max{v:b^v|h}, paying <=2v/B endpoints. Thus if every fixed L has actual X_L or Delta_L->0 on all dyadic shells then normality; one growing L_B->infinity with decay suffices by monotonicity under conditioning. Conversely normality gives uniform fixed joint blocks and fixed-L decay; diagonalization gives some slowly growing L_B. No claim all growing apertures estimable: sparse counts inflate defects. This is a one-predecessor balance gate related to Ramificationis's growing-block entropy-rate criterion. "0 could be anything" now means equally probable predecessor labels conditional on selected future, not an undefined number.

## CVL-05. Finite-resource implication in log causal time (CONDITIONAL)

Prefix mu_N, feature mean psi_N, d_N=sqrt(D_b(mu_N)). For m>=n,

    |d_m-d_n| <= ||psi_m-psi_n|| <= 2C(m-n)/m.

Direct convex decomposition and projection contraction prove it. If sum_(N>=1) D_b(mu_N)/N<infinity, then d_N->0: otherwise infinitely many n with d_n>=eta>0; for m in [n,(1+eta/(4C))n] the bound gives d_m>=eta/2. Each such interval contributes a fixed positive amount to harmonic-weighted sum once n large. Select disjoint intervals, contradiction. More generally any nonnegative gains a_N satisfying liminf_n sum_(N=n..floor((1+epsilon)n))a_N>0 for every epsilon>0 suffice. This is persistent sensitivity in log time, not mere nonsummability. Summable gains can miss a constant lock.

Suppose a declared model has nonnegative observer available resource P_N, irreversible escaped charge L_N>=0, replenishment R_N>=0, exact balance P_(N+1)=P_N-L_N+R_N, and independently established inequalities

    sum R_N<infinity, sum epsilon_N<infinity,
    L_N >= gamma a_N D_b(mu_N)-epsilon_N, gamma>0.

Then sum L_N<=P_1+sum R_N finite, weighted D finite, D->0 and normality. This refines TT-07's conditional dyadic-block budget by prefix continuity. Not a physical derivation of calibrated irreversible work. Normality need not imply any summable rate. A neutral talisman does not establish these hypotheses: conservative return, vanishing gain, external work and blind detector can all pass neutrality while a lock persists. No physical mass/energy identification or actual autonomous coupling established. The missing native theorem is actual branch balance or signed detail decay, or independently established physical resource law with faithful source readout.
