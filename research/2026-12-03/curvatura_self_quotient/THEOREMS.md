# Theorems — solve the observer's integral by its own form

All proofs are paper deductions under the stated hypotheses. Let b>=2 be an integer radix, S(t)=bt mod 1 on T=R/Z, and lambda Haar. For a probability measure mu define nu=mu*check(mu), the difference distribution of two independent index samples from mu. It is an observational sampling convention, not physical randomness or independence of chronological source events. If mu is S-invariant, so is nu. For m>=0 let K_m=2b^m and define

    g_m(t)=(1-K_m ||t||)_+,
    J_m=int g_m dnu,
    P_m(t)=g_m(S t)-g_(m+1)(t),
    F_m=int P_m dnu.

## SQ-01. Exact repeated form and positive entrance portals (DISCLOSED)
On the support of g_(m+1), multiplication by b stays in the central interval supporting g_m and g_m(S t)=g_(m+1)(t). Elsewhere g_(m+1)=0. Thus P_m>=0 everywhere. It is the sum of the tents on the other b-1 inverse branches centered at k/b, k=1,...,b-1, of radius 1/(2b^(m+1)). These supports have disjoint interiors. Invariance gives J_m=J_(m+1)+F_m. J_m decreases to alpha=nu({0}) by bounded convergence. In particular F_m>=0 and sum_(m>=0) F_m=J_0-alpha.

This is an exact recursive observer law, not an asymptotic approximation. A locked orbit has J_m=1, F_m=0; zero portal flow alone is NOT a success. No source or observer intervention has been introduced.

## SQ-02. Self-resolvent identity and boundary debt (DISCLOSED)
Define I(z)=sum_(m>=0) z^m J_m and A(z)=sum_(m>=0) z^m F_m. For |z|<1:
    I(z)=(J_0-z A(z))/(1-z).
The factor 1-z is the quotient of the same form appearing on both sides. For finite M>=1, I_M=sum_(m=0)^(M-1) z^m J_m, A_M similarly:
    (1-z)I_M=J_0-z A_M-z^M J_M.
If a finite noninvariant observer has e_m=F_m+J_(m+1)-J_m, add z sum_(m<M) z^m e_m to the right side. No division at z=1 without paying the endpoint term.

The Abel limit (1-z)I(z)->alpha as real z increases to 1: write J_m=alpha+(J_m-alpha) and split the convergent-to-zero sequence into a finite prefix and a uniformly small tail. If A has a convergence radius >1, the singularity at 1 in this expression is removable iff alpha=0. If alpha=0 and real z>1 with A(z)<infinity, nonnegative summation of J_m=sum_(k>=m) F_k proves
    I(z)=sum_k F_k (z^(k+1)-1)/(z-1)=(z A(z)-J_0)/(z-1).
This proof avoids subtracting divergent positive integrals. If alpha>0 then I(z)=infinity for z>=1. For Haar, J_m=1/(2b^m), F_m=(1-1/b)/(2b^m), alpha=0 and I(z)=1/[2(1-z/b)] for |z|<b.

## SQ-03. Entropy capacity of the quotient (DISCLOSED)
Assume invariant mu and alpha=0. If A(b^s)<infinity for some 0<s<1, then SQ-02 implies I(b^s)<infinity. For canonical base-b m-word cylinder probabilities p_w, any two points in the same cylinder have distance <=b^-m. For m>=2, g_(m-2)>=1/2 on such pairs (b>=2). Therefore sum_w p_w^2<=2 J_(m-2)<=2 I(b^s)b^(-s(m-2)). Jensen gives H_m>=-log sum p_w^2, so h_mu=inf_m H_m/m>=s log b by stationarity and entropy subadditivity. Hence every fixed k-word law has D_KL(p_k||uniform)<= (1-s) k log b. If A(b^s)<infinity for a sequence s increasing to 1, mu is Haar: h_mu=log b, every block entropy is maximal, every cylinder mass uniform. Conversely Haar has those moments and alpha=0. If mu is non-Haar, either alpha>0 or some subcritical portal moment diverges. This is a self-quotient version of entropy/collision capacity (credit CTC-03, SCE-02, CRE-02); finite-state dimension/entropy precedents: Bourke, Hitchcock, Vinodchandran, TCS 349 (2005), https://www.eecs.uwyo.edu/~jhitchco/papers/erfsd.shtml. It does not pay any selected-source moment estimate.

## SQ-04. Trapped mass is a separate obstruction (DISCLOSED)
alpha=sum_x mu({x})^2 by product-measure diagonal probability. An atomless mu can still be singular/non-Haar, e.g. a nonuniform iid digit law, so alpha=0 alone is not sufficient. A finite sample has forced diagonal 1/N; exact absence of offdiagonal collisions is not the same as alpha=0 in a weak limit. See ARITHMETIC.md for a stronger same-forcing control. A quotient that erases this boundary can make a locked observer appear to have no defect; it cannot certify normality.

## SQ-05. Translated-grid identity: the quotient has a nonnegative defect (DISCLOSED)
For ANY probability mu (not necessarily invariant), choose a uniformly translated partition of T into K_m equal half-open cells I_c. Conditional on two given points, the probability of lying in the same cell is precisely g_m of their difference, including coincident points; boundaries of the translation parameter have Lebesgue measure zero. Thus J_m is the translation-average of sum_c mu(I_c)^2. Refine each parent into b children I_ca with the SAME origin. Completing squares gives
    G_m=b J_(m+1)-J_m
       = b int_0^1 sum_(c,a) [mu(I_ca)-mu(I_c)/b]^2 d(origin) >=0.
Also J_m>=1/K_m by Cauchy, and J_(m+1)<=J_m pointwise in the tent. Hence r_m=J_(m+1)/J_m lies in [1/b,1]. In the invariant case
    G_m/J_m=b-1-b F_m/J_m,   F_m/J_m<=1-1/b.
Haar saturates this maximal escape quotient. Equivalently, setting delta_m=b r_m-1>=0,
    log(b^M J_M/J_0)=sum_(m<M) log(1+delta_m).
This is an exact normalized defect ledger. Unlike a single fixed digit partition, all translated partitions are integrated, not replaced by an externally randomized seed. No independent source events created. Classical partition-refinement argument extends CTC-02 to translated grids.

## SQ-06. One fixed scale rigidity (DISCLOSED; important new reduction in this dossier)
Use Fourier convention hat(mu)(h)=int exp(2 pi i h t) dmu(t), sinc(u)=sin(u)/u with sinc(0)=1. Since g_m is the normalized self-overlap of an interval of width 1/K_m, its Fourier coefficient is K_m^-1 sinc(pi h/K_m)^2. Absolute summability (O_h(h^-2) at fixed K) justifies integration against nu and termwise subtraction. For K=K_m:
    K G_m=sum_(h in Z) w_(b,K)(h) |hat(mu)(h)|^2,
    w_(b,K)(h)=sinc(pi h/(bK))^2 - sinc(pi h/K)^2.
w>=0, w(0)=0; for nonzero h not divisible by bK it is STRICTLY positive. Proof: put x=pi h/(bK). For sin x !=0, |sin(bx)|<b |sin x|, by the sum of b unit phasors of successive phase 2x and strict triangle inequality unless x is a multiple of pi. For nonzero h divisible by bK both sincs vanish. Thus G_m=0 forces hat(mu)(h)=0 on all nonzero frequencies not divisible by bK.

Now assume S-invariance. Every nonzero integer h=b^v k with b not dividing k, and hat(mu)(h)=hat(mu)(k). Such k is not divisible by bK. Consequently G_m=0 at ANY SINGLE FIXED m iff mu=Haar. No hierarchy limit, all-mode test bank or growth rate premise is needed for the equivalence. Exact countercontrol without invariance: mu uniform on the 2b-point grid has G_0=0, is not Haar, and multiplication by b sends its support to only two points. Also a de Bruijn periodic sequence may balance unshifted finite words but cannot have zero translated-grid gap while invariant. The theorem is NOT a source-specific estimate. It exploits invariant frequency ancestry, not a new arithmetic cancellation law.

For any fixed primitive k (b not dividing k), pairing +/-k gives |hat(mu)(k)|<=sqrt(K G_m/(2w(k))). At m=0, K=2, the coefficient lower bound for every k not divisible by 2b is
    w(k)>=4[b^2 sin^2(pi/(2b))-1]/(pi^2 k^2)>0.
This follows from the explicit sine formula, integer residues modulo 2b and strict sin(pi/(2b))>1/b for b>=2. No uniform positive lower bound independent of frequency is claimed.

## SQ-07. Normality equivalent to ONE signed BBP statistic (DISCLOSED; selected limit OPEN)
Use authentic lag d>=1, stride p>=1, residue a, b=16^p, I_B=[B,2B) intersect (a mod p), N=|I_B|. Let V_n=frac(U_(n+d)-U_n), and mu_B the empirical law on I_B. The completed return R_n=frac((16^d-1)16^n pi/16) obeys S. Its shell empirical law differs from its S-pushforward by at most one deleted and one added point (TV<=1/N). Raw/completed distances tend uniformly to zero on shells. Thus every cluster of mu_B is S-invariant. By UD-08 in parent #697, Haar convergence of the return-stratum law is equivalent to pi normal in base 16. All tents are continuous, so cluster limits preserve J and G. SQ-06 proves for any chosen fixed m, in particular m=0:
    pi normal iff lim_(B->infty) G_(B,m)=0
    iff lim_(B->infty) F_(B,m)/J_(B,m)=1-1/b,
where finite F uses actual raw multiplication by b, and finite boundary debt tends to zero by SQ-08. The ratio is safe because J>=1/K. The explicit one-scale signed rational target at m=0 is
    G_B=(1/N^2) sum_(i,j in I_B)
       [ b(1-2b||V_i-V_j||)_+ - (1-2||V_i-V_j||)_+ ] = o(1).
It is always nonnegative, includes the diagonal (b-1)/N, and requires only two tent scales, not proving separate convergence of the two terms. This is the literal self-quotient reduction asked for. A fixed-scale criterion is not automatically easier to prove; all sufficiently large B are still required. A signed offdiagonal version differs by the known diagonal term; it need not be nonnegative.

Finite Fourier certificate on completed return: for h=b^v k, b not dividing k, 
    |W_B^R(h)| <= sqrt(K G_(B,m)^raw/(2 w(k))) + 2v/N + 2 pi |k| H_B,
where H_B=T_B-T_(B+d) (SQ-08), by primitive-ray recursion and paid raw phase transport. This controls RETURN harmonics, not an unproved finite quantitative inverse of multiplication by 16^d-1 on the original pi orbit. UD-08 supplies the asymptotic implication. A normality proof still needs the selected limit of G_B, not a positive-semidefinite or telescoping identity.

## SQ-11. Recursive SUCC meaning (conditional design)
The carrier is fixed, the first return observer is V, its pair observer is nu, the next observer refines the same tent probe and transports by S. The two operations have an exact self-reproducing branch and an explicit remainder. Normalize by J_m to quotient the observer's own current unresolved mass, not the source anchor or the distinction between chronological vs counterfactual reports. PC-04/07/12 and UD-01/10 retain proof provenance, source reference, word/legal clock, causal receipts and header information cost. For an invariant non-Haar limit, one-scale G>0 witnesses a missing primitive direction and non-maximal escape. For a normal source the G residual tends to zero because this PARTICULAR Haar reference is correct; a restrictive pre-observation automaton still has compulsory violations as in UD-02/03. Do not confuse those two signs of defect. Repeated source-independent model postprocessing cannot turn an unavailable arithmetic estimate into an acquired source fact. No physical time, backaction, or unrestricted self-certification claim.
