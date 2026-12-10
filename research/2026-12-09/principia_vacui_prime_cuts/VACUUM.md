# PRINCIPIA VACUI — prime-value excision and causal spectral plates

Status: additive research child of Principia Duorum #774, pinned b6227d682bdbd454057a9c9c057495c6aa151228; main pinned a050f794e65363fd52d619068240e853390bd98a. No frozen or canonical file changes. No zero positions used as inputs. RH, restricted GRH and selected base-16 normality remain OPEN. Numbered results below are mathematical derivations in the declared models, not physical conservation laws or a completed proof of any conjecture.

## VA-01. Structural prime excision and exact observer horizon

In a coordinate Hilbert space with normalized address kets, let P be the orthogonal projector onto prime addresses and C=I-P. Keep the underlying addresses and multiplication/successor maps. C is not Euler-factor removal (which erases multiples); C^2=C. Repetition without a specified evolution yields no new information. Nor does applying a fixed contraction imply RH.

For a nonzero completely multiplicative complex amplitude f, f(p)=f(p^3)/f(p^2). In the finite carrier [1,N], N>=8, retaining all composites gives f(2)=f(8)/f(4), and f(p)=f(2p)/f(2) for every p<=N/2. For any p>N/2, its amplitude may be changed independently to any nonzero value, keeping all composite readings and all multiplication identities within the observed carrier. This proves the sharp horizon N/2. It is backward reconstruction from surviving descendants, not a chronological claim before their arrival. All such fields regenerate regardless of the analytic properties of zeta; exact repair is insufficient for RH. The BBP registers are not assumed completely multiplicative.

## VA-02. Prime-only spectral aperture: an RH-equivalent stability test

Let theta(x)=sum_{p<=x} log p and E(x)=theta(x)-x. The prime-only cut is the atomic measure sum_p log p delta_{log p}; the smooth reference is the prime number theorem background. Define ||f||_sigma^2=int_1^infty |f(x)|^2 x^{-2sigma} dx/x. For Re s>1 define G(s)=sum_p log p p^{-s}. Exact Euler differentiation gives

    -zeta'(s)/zeta(s) = G(s) + sum_{k>=2} G(ks).
    M_E(s) = G(s)/s - 1/(s-1).

The higher-power sum converges locally uniformly and absolutely for Re s>1/2, by comparison with sum_n log n n^{-2sigma} and a geometric series. Thus G has a single-valued meromorphic continuation there; no zeros of zeta in that region can be hidden by deleting only primes, and the pole at s=1 cancels in M_E.

THEOREM: RH iff ||E||_sigma<infty for every sigma>1/2. Forward: classical von Koch bound for psi and the elementary prime-power error O(sqrt(x) log^2 x) give E=O(sqrt(x) log^2 x). Reverse: for Re s>sigma, Cauchy-Schwarz bounds the Mellin integral by ||E||_sigma/sqrt(2(Re s-sigma)), and gives local holomorphy by domination. By identity with the displayed continuation, an off-line zero to the right of 1/2 would give a nonremovable pole, since its residue in G is minus its positive multiplicity. Functional equation symmetry excludes the other side. No Gamma/pole completion is discarded: the symmetry is the classical completed-zeta functional equation; the pole at 1 is explicitly subtracted.

Critical seam: unconditionally ||E||_(1/2)=infty. Near s=1/2, G(s)=-zeta'/zeta(s)-G(2s)-sum_{k>=3}G(ks) is meromorphic. The latter tail is analytic there, zeta(1/2) is nonzero (positive alternating eta divided by 1-sqrt(2)), and G(2s) has residue +1/2 at s=1/2. Hence M_E has residue -1 at 1/2. Finite critical L2 energy would imply M_E(1/2+delta)=O(delta^-1/2) by Cauchy-Schwarz, contradicting the pole. This is the unavoidable prime-square boundary, not evidence for an off-line zero. Do not demand bounded critical total energy even under RH.

## VA-03. Exact multiplicative plate contrast, inverse and stability

Fix a>1, D_a(x)=theta(ax)-a theta(x)=E(ax)-a E(x). On a Mellin mode x^s the multiplier is a^s-a. It kills the leading background s=1 but not any s in 1/2<Re s<1. By PNT E=o(x), telescope the equation forward to obtain the exact future-scale inverse

    E(x)=-sum_{j>=0} a^{-j-1} D_a(a^j x).

Here convergence is telescopic, not assumed absolutely pointwise. For 1/2<sigma<1, ||D_a(a^j .)||_sigma<=a^{j sigma}||D_a||_sigma. The geometric series converges in weighted L2 and yields ||E||_sigma<=||D_a||_sigma/(a-a^sigma) whenever the latter norm is finite (a.e. agreement with the pointwise telescopic inverse follows from a convergent subsequence). The forward bound ||D_a||_sigma<=(a+a^sigma)||E||_sigma is immediate. Consequently RH iff, for every epsilon>0, the critically normalized binary shell sequence d_k(u)=2^{-k/2} D_2(2^k u), u in [1,2], satisfies

    sum_{k>=0} 2^{-2epsilon k} int_1^2 |d_k(u)|^2 du/u < infinity.

Indeed the integral weight u^{-1-2epsilon} in ||D_2||_(1/2+epsilon)^2 is bounded above and below by positive constants on [1,2]. It suffices to take epsilon in (0,1/2), hence every epsilon>0. A nontrivial mode x^(beta+i gamma) has multiplier a^(beta-1/2+i gamma) per scale after critical normalization; the dilation contrast is nonzero on any off-critical zero in the strip. This is a spectral-response characterization, not a proof of stability. An off-line defect need not break recursive identities; it breaks the stated energy threshold. At sigma=1/2 the norm of D_a is infinite by VA-02 and the inverse (the inverse works for any sigma<1). Pure contractivity, idempotent repair, and ordinary PNT decay are insufficient.

## VA-04. Literal BBP prime-value mask exposes four Euler channels

The actual r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2) has prime addresses ONLY in lanes j=1,5, with weights +4,-1. Do not remove prime powers, all multiples, the odd-primary registers, or any successor link. The exact difference in terminal R_N=15 U_N after masking the individual prime-address forcing summands is 15 sum_{n<=N}16^(N-n) [4*1_P(8n-7)/(8n-7)-1_P(8n-3)/(8n-3)]. This is an intervention on forcing, not a projection of terminal CRT charges. Its log-weighted prime-address measure has weight w on residues (1,3,5,7) modulo 8 equal to (4,0,-1,0), and w(2)=0. It admits the exact Fourier decomposition on (Z/8)^*:

    w = (3/4)(chi_0+chi_-4) + (5/4)(chi_8+chi_-8).

The character rows in the same residue order are (1,1,1,1),(1,-1,1,-1),(1,-1,-1,1),(1,1,-1,-1). Every coefficient is STRICTLY POSITIVE even though one source lane is negative. Define theta_w(x)=sum_{p<=x}w(p) log p, E_w=theta_w-(3/4)x. For each character define G_chi(s)=sum_p chi(p)log p p^-s, so

    G_chi(s)=-L'(s,chi)/L(s,chi) - sum_{k>=2}sum_p chi(p)^k log p p^(-ks).

The latter tail is holomorphic in Re s>1/2. All off-line zero residues in the weighted sum G_w are negative multiples of the positive Fourier coefficients, so even coincident zeros CANNOT cancel. Only the principal pole at 1 contributes the smooth reference 3/4; the imprimitive factor at 2 has no zero in the open strip. For these real characters the completed primitive L functional equations reflect nontrivial zeros about 1/2. Thus, by the same Mellin argument and the classical fixed-modulus GRH Chebyshev bounds, ||E_w||_sigma<infty for every sigma>1/2 iff RH holds for the four primitive L-functions of conductors 1,4,8,8 corresponding to the above rows. PNT in the fixed residue classes gives E_w=o(x), so VA-03 also works with theta_w. This is a restricted four-function GRH-equivalent criterion, stronger than merely proving the zeta RH as a requested target; no logical strict separation of the conjectures claimed. It is not the statement that this family is all GRH. Log weighting is a specified measurement, not the raw exponentially weighted BBP carry. No inference from this spectral criterion to selected BBP cancellation without a new transport estimate.

Classical sources: Clay RH problem status and description https://www.claymath.org/millennium/riemann-hypothesis/ ; Jan Buethe, Math. Comp. 85 (2016), 2483–2498, https://doi.org/10.1090/MCOM/3060 ; NIST DLMF 25.15 Euler products, imprimitive factors, functional equations https://dlmf.nist.gov/25.15 ; standard von Koch and fixed-modulus Dirichlet explicit-formula estimates (e.g. Davenport, Multiplicative Number Theory, 3rd ed.). The weighted L2 and dilation equivalences here are derivations/reformulations, not a novelty or priority claim.
