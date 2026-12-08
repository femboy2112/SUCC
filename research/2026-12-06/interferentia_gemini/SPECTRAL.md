# GEMINI spectral discrimination — values versus derivatives

Parent #705 ZS-03/04 introduced the genuine four-pole spectral family r_s(n), R(s). Let g be a signed density correction as in TWINS.md. Only s=1 is the actual time forcing. Define the lawful Mellin deformation (initially Re s>0)
    delta r_s(n)=8^(1-s)/Gamma(s) integral_0^1
             u^(n-1) (-log u)^(s-1) g(u) du.
This is not a claim about physical energy or the Riemann-zeta zero set. It is a common extension of the original four-pole deformation: using w(u)=sum_i w_i u^(a_i-1)/8, with weights (4,-2,-1,-1), offsets (1,4,5,6)/8, the same formula for w gives exactly r_s(n) of ZS-03 by the elementary Gamma integral. At s=1 it gives the moment perturbation. Cite NIST DLMF 25.11.25 and 5.2(i), https://dlmf.nist.gov/25.11.E25 and https://dlmf.nist.gov/5.2.

## GM-05 — analytic model: finite matched zeta calibrations, sharp next separator

For GM-02/04 analytic g(u)=sum_(j>=0) g_j u^j, coefficients have exponentially summable norm and g(1)=0. In the convergent domain,
    delta r_s(n)=8^(1-s) sum_j g_j (n+j)^(-s),
    delta R(s)=8^(1-s) sum_j g_j zeta(s,j+1)
              =-8^(1-s) sum_j g_j sum_(m=1)^j m^(-s).
The last formula follows from Hurwitz's successor recurrence and sum g_j=0. It extends ENTIRELY by normal convergence on complex compact sets, since the inner sum grows at most polynomially in j there. It also proves that the whole analytic family can be made arbitrarily close to the original on any prescribed compact set by decreasing the coefficient norm, even if the endpoint labels differ.

Since g has zero of order at least K at 1, sum_j j^q g_j=0 for 0<=q<K (falling powers span ordinary powers). For each integer q in [0,K-1], every delta r_(-q)(n)=0. For 0<=q<=K-2 the finite sum of q-th powers is a polynomial in j of degree q+1, hence delta R(-q)=0. At s=1, delta R(1)=integral g/(1-u)=0. In particular K=3 matches #705's R(-1)=-31/16, R(0)=15/8 and R(1)=C exactly. For the single minimal polynomial mode g_L of GM-02, its order of vanishing at 1 is EXACTLY K, so the next special value satisfies
    delta R(-(K-1))=-8^K g_L^(K)(1)/K !=0.
The equality uses the leading coefficient 1/K of sum_(m=1)^j m^(K-1). This is an exact finite separating probe for that single mode. General analytic ladders need not have a nonzero K-th derivative; no universal first separator index is claimed.

For analytic g, if delta R(-q)=0 for ALL q>=0 and g(1)=0, triangular induction with these power-sum polynomials gives all sum j^q g_j=0. All Taylor derivatives at 1 vanish and analyticity forces g=0. Thus the complete negative-integer VALUE tower identifies the correction in this analytic class. Do not extend this rigidity to compactly supported nonanalytic densities.

At s near zero, the first K terms of the Taylor expansion of (n+j)^(-s) in j cancel. For s in a small complex disk about 0, the remainder is bounded by C |s| j^K n^(-Re s-K) (derivative formula, K>=3, real j>=0). Summing against |g_j| and over n gives sup_N |sum_(n<=N) delta r_s(n)|=O(|s|). Hence the original noncommuting boundary scaling R_N(u/log N)->(15/8)(1-e^-u) is unchanged. This is a matched forcing diagnostic, not selected endpoint discrimination.

## GM-06 — compact model: ALL negative-integer values and logarithmic residual are blind

For GM-03/04 compact g on [a,b]=[1/4,1/2], the integral defining delta r_s(n) is entire in s before the reciprocal Gamma factor. It is uniformly O(b^(n-1)) on compact s sets. Therefore the entire correction to the unweighted spectral family is
    delta R(s)=8^(1-s)/Gamma(s) integral_a^b
                 (-log u)^(s-1) g(u)/(1-u) du.
This follows from the convergent geometric sum in n, with locally uniform absolute bounds. Since 1/Gamma(s) is entire with simple zeros at all nonpositive integers,
    delta r_(-m)(n)=0 for EVERY n>=1,m>=0,
    delta R(-m)=0 for EVERY m>=0.
The unweighted s=1 value is also exactly unchanged by integral g/(1-u)=0. Thus the original finite-clock negative-integer readings, the complete nonpositive-integer continued VALUE tower, the s=1 cumulative forcing calibration, all original time-source pole data and all inverse-power forcing asymptotics can coexist with opposite endpoint normality, literal zero seed, and rational forcing at every clock. This is a class-relative genuine obstruction, not a claim that the Riemann zeta function is unknown on those values. It depends on the declared Mellin deformation for the enlarged source class.

Uniformly near s=0, sup_N |delta R_N(s)|<=C |s| by the Gamma zero and the bounded support away from u=1. Therefore the full original logarithmic boundary layer of #705 is unchanged for ALL compact twins:
    lim_(N->infty) R_(g,N)(v/log N) = (15/8)(1-e^-v), v>=0.
The calibration alone is not truth-bearing. A proof applying only to those matched observations cannot decide endpoint normality on the enlarged class.

## GM-07 — a real separating lamp: derivatives at the same spectral zeros

Let v(u)=1/(-log u), which is continuous strictly increasing on the compact interval. For any compact correction g as above, differentiation at the simple Gamma zeros gives
    D_m := delta R'(-m)/(8^(1+m)(-1)^m m!)
         = integral_a^b v(u)^(m+1) g(u)/(1-u) du,
         m=0,1,2,...
The sign and factorial follow from the residue Gamma(s)~(-1)^m/[m!(s+m)]. These are moments of the signed measure rho, the pushforward under u->v of v(u)g(u)/(1-u)du. The support is [1/log4,1/log2]. If all D_m vanish, polynomials are dense in continuous functions on this interval, so rho=0, hence g=0 a.e. This identifies the compact source correction; it does NOT prove the original endpoint normal.

The actual endpoint difference can be recovered directly by a transported observer:
    delta x=integral f(v) d rho(v),
    f(v)=(1-exp(-1/v))/(v(16-exp(-1/v))).
For any degree-M polynomial P(v)=sum p_j v^j,
    |delta x-sum_(j=0)^M p_j D_j| <= ||rho||_TV ||f-P||_infinity.
On this compact positive interval f is Lipschitz. For example use the Bernstein polynomial after affine rescaling of the interval [v0,v1]. A binomial variance bound gives ||f-P_M||<=Lip(f)(v1-v0)/(2 sqrt(M)), by interpreting the Bernstein sum as the expectation of f of a binomial proportion. This is a checkable finite error budget with explicit known Lipschitz supremum or an elementary upper bound; ||rho||<=v1/(1-b) integral |g|. With exact or sufficiently accurate derivative observations, every NONZERO endpoint difference can therefore be separated at some finite depth. Positive error budgets on D_j must be multiplied by |p_j| and added. No claim of conditioning independent of depth. Full tower equality of derivatives is stronger than all value equality; equality of the entire analytic family on an open set would also force g=0 by the identity theorem.

## GM-08 — finite derivative tests also have a null space

Fix a finite bank of source moments, unweighted sum, and any finite subset of the normalized D_m. On [a,b] these are real linear functionals of g with kernels u^j, 1/(1-u), and v(u)^(m+1)/(1-u). The endpoint kernel 1/(16-u) is NOT in their finite linear span: these other kernels continue meromorphically along the positive real axis through a punctured neighborhood of u=1 (use principal log on C excluding the negative real axis), and are analytic at u=16. The endpoint kernel has a pole there; equality on an interval would extend by the identity theorem on the connected domain away from the isolated poles, a contradiction.

Choose a continuous weight chi>=0 supported on [a,b], positive on the interior, vanishing at endpoints (e.g. (u-a)^2(b-u)^2 there). In L^2(chi du) project the endpoint kernel orthogonally onto that finite span, subtract it to form h. The residual is continuous, not zero, and orthogonal to every probe. Then g=epsilon chi h annihilates every prescribed finite probe while delta x=epsilon ||h||^2 has a nonzero interval of values. For small epsilon positivity and compact support hold. Pick normal/nonnormal endpoints in the interval as in GM-04. This variant permits real coefficients; do NOT assert that all rational moments are preserved here. Its purpose is the finite-probe obstruction even after adding the derivative lamp. The full infinite derivative tower resolves this source-map ambiguity, but identification and proof of normality remain distinct.

Status: GM-05–08 are classical analytic tools assembled as exact scoped source comparisons. They establish neither an original-source all-B bound nor logical independence of normality. The key boundary is analytic density vs compact-supported density; the first admits VALUE-tower rigidity and the second requires derivatives or other instruments.
