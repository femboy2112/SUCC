# PO-05–06 — Selected BBP entanglement redistribution and the virtual curvature response

Keep the actual literal four-pole source r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), U_0=0, U_(n+1)=16 U_n+r(n+1). In parent TT-09/DF-02, D_n={U_(n+1)-U_n}; the completed relative phase is d_n={15 x_n}, x_n={16^n pi/16}. The cubic error ||D_n-d_n||_T<=1/[4(n+1)^3] is inherited. Use actual named shell B<=n<2B, no averaging over source seeds. Finite exact odd common denominator through 2B and reversible source permutation as DF-02. The sign symmetrization is an explicit comparison preparation, NOT a physical new source of randomness or a new arithmetic orbit.

## PO-05. The clock-pair purification

For a nonzero integer harmonic h define theta_n=2pi h D_n, a finite clock/reference Hilbert space K with basis |n,s>, s=+1,-1, and normalized states
    |u>=(2B)^(-1/2) sum_(n,s)|n,s>,
    |v>=(2B)^(-1/2) sum_(n,s) exp(i s theta_n)|n,s>.
Their overlap is the exact selected cosine mean
    <u|v>=C_(B,h)=B^(-1) sum_n cos(theta_n).
Prepare a Bell pair L,R and coherently apply the source-labelled phase to its |11> branch:
    |Xi>=(|u>|00>+|v>|11>)/sqrt(2).
This is a finite source-controlled state preparation. A finite address-superposition register, reversible evaluation of the original prefix through n+1, controlled phase and workspace uncomputation implement it (or a finite precompiled history bank); all supplied addresses, denominator, source and phase precision must be paid. No future irrational tail used. It does not claim a local physical gate realization in the native spacetime. For mixed or unknown source inputs the preparation contract changes.

Trace K. The resulting LR state is EXACTLY the rho(C) of GEOMETRY.md. In particular each single endpoint stays I/2, and
    N_L:R=|C|/2,
    Tr rho_LR^2=(1+C^2)/2,
    tau_K:LR=2(1-Tr rho_LR^2)=1-C^2,
    4 N_L:R^2 + tau_K:LR=1.
Here tau is the explicitly defined pure-state linear-entropy quantity for the rank-at-most-two bipartition, not a generic multipartite monogamy formula. The eigenvalues are (1+C)/2,(1-C)/2. S(K)=S(LR)=binary_entropy((1+C)/2) in nats. Tracing R gives 1/2 |u><u| tensor |0><0| + 1/2 |v><v| tensor |1><1|, separable; likewise tracing L. When C=0 the clock states are orthogonal, so Xi is locally isometric on K to GHZ, while its reduced LR pair is separable but classically correlated. When |C|=1 the clock states are parallel, the clock separates and LR is a maximally entangled Bell pair with possible relative sign. This is exact redistribution of correlation structure between a direct pair and a multipartite state involving the retained history. It is NOT general physical loss of energy or spacetime collapse.

For every C in [-1,1], the deficit of clock-pair entanglement from log 2 is
    DeltaS=log 2-S(K)= [(1+C)log(1+C)+(1-C)log(1-C)]/2
          =sum_(j>=1) C^(2j)/[2j(2j-1)].
The series follows by integrating atanh C, including endpoints by continuity and monotone convergence. Therefore C^2/2<=DeltaS<=log 2 C^2. The direct reduced pair's fidelity-Laplacian conductance is k_B,h=4N^2=C^2. The sign of C is separately observable through <X_L X_R>=C (with the fixed phase reference); the conductance and entropy lose that sign. Without sign symmetrization the complex overlap is the raw Weyl mean and its phase needs both quadratures as in CBR-02.

Put w_h=3/(pi^2 h^2), h!=0. By TT-09,
    sum_h w_h k_B,h=4 sum_h w_h N_L:R^2=6 J(tilde nu_B^+).
By IC-07 of #837 the exact calibrated curvature Hessian ratio in its separate classical Einstein–matter model is ALSO
    D_selected,h''(0)/D_ref,h''(0)=C_(B,h)^2=k_B,h
when its nonzero bright reference and paid matter-subtraction contract hold. This is equality of three independently specified response formulas for the SAME authenticated phase history. It is NOT equality of an actual quantized metric and a Bell bond; the entangled phase preparation and classical emitter have not been jointly embedded as a single coupled quantum system. No inference of area in Planck units from this dimensionless identity.

Consequently pi base-16 normality iff the weighted direct-pair conductance tends to zero along dyadic B, equivalently the weighted clock-pair entanglement deficit tends to zero. For each fixed h the pair negativity vanishes iff C tends to zero; all harmonics are needed. A growing finite symmetric bank has omitted weight <=6/(pi^2 H). The normalized weighted statistic must be maintained when emitter/measurement sensitivity changes. This is a reduction, not a proof that the selected response vanishes. Same-forcing locked seed gives C->1, full direct conductance and no clock-pair entanglement in this model. Uniform odd grid 17 kills low harmonics but h=17 bright. A dephased classical preparation of Xi in its Schmidt basis retains both K and LR marginal spectra, yet loses the global coherent structure; the preparation and state purity are load-bearing. Generic dephasing of the pair by a lab operation is not evidence of selected normality.

## PO-06. Causal clock filtration and emergence at finer apertures

For dyadic B=2^m the clock n mod 2^k gives equal-size classes. On K's uniform finite label set define f_h(n,s)=exp(i s theta_n), conditional projection P_k onto n mod 2^k (does NOT reveal s). These are nested orthogonal projections, not arbitrary subspace cuts. Within each class the normalized conditional Xi preparation gives the same formulas with C_{k,j}=average_{n in class j} cos(theta_n). Hence
    E_h(k)=||P_k f_h||_2^2=2^(-k) sum_j C_{k,j}^2
          = average conditional direct-bond conductance.
E_h(0)=C^2, increments E_h(k)-E_h(k-1)=||(P_k-P_(k-1)) f_h||^2>=0. At k=m the actual clock n is fully resolved but the deliberately retained +/- label still remains; E_h(m)=mean cos^2(theta_n). Revealing that label as one final stage gives E_h(m+1)=1, with increment mean sin^2(theta_n). This is an exact orthogonal ledger, distinct from physical unitary time evolution or destruction of entanglement by local measurement. The full feature norm is one at every shell. Hidden phase information remains; the coarse pair reduction cannot stand for the whole carrier.

For completeness the fixed-depth equivalence on the actual source: if pi is normal, empirical d_n tends to Haar and for every fixed q=2^k and fixed positive integer L, average shifts by jq within each clock class. For completed phase f(n)=exp(2pi i h d_n), the mean error per class is at most q(L-1)/B by endpoints, and Jensen over the clock cells gives
    ||P_k f||_2 <= q(L-1)/B
       + [integral | L^(-1) sum_(j=0)^(L-1) exp(2pi i h 16^(jq) d)|^2 d nu_B(d)]^(1/2).
The Haar integral is 1/L by distinct nonzero frequencies and character orthogonality. Fix q,L, send B->infty, then L->infty. Taking the real part contracts the norm, as does sign symmetrization. Replacing completed by actual raw phase costs <=2pi|h|/[4(B+1)^3] in norm by the inherited cubic tail, so E_h(k)->0. Conversely k=0 for every h suffices by TT-09. Summable harmonic weights transfer the fixed-depth statement to the weighted ledger; it does not justify arbitrarily fast growing depths. Entanglement deficit bounds above also give equivalent fixed-depth entropy saturation. In the declared full finite preparation, normality means observable direct pair connectivity escapes every fixed clock aperture while the global phase word remains coherently encoded. No numerical fixture or primary-rail Haar law (#834/#836) proves this limiting decay.

Next probe: use actual complementary arithmetic to bound the direct-bond conductance on all late shells, retaining the literal root; prove a local quantum emitter/receiver that realizes the SAME correlation algebra and the full covariant stress, not just matching the scalar response.
