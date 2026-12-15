# PRINCIPIA PORTUUM — source-selective prime phase mixing and the remaining CUCC interference
14 December 2026 (local; 15 December UTC). Additive continuation of DISCRIMINIS on PR #929, parent 3003b9760bc955f2818c277d81636fc633b38c14. Mission: prove as much of the genuinely BBP-driven normality mechanism as possible; no claim of π normality, RH, or physical bridge. All logarithms in entropy are natural. Classical inputs: [BBP 1997](https://plouffe.fr/articles/ON%20THE%20RAPID%20COMPUTATION%20OF%20VARIOUS%20POLYLOGARITHMIC%20CONSTANTS%201997.pdf), [Bailey–Crandall 2001](https://www.davidhbailey.com/dhbpapers/bcrandom.pdf), [BGK 2006](https://doi.org/10.1112/S0024610706022721), precise subgroup theorem in [Kowalski, Theorem 1.1](https://arxiv.org/pdf/2401.04756), and the [prime number theorem in fixed arithmetic progressions](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf). The BGK estimate is imported, not proved here.

## PU-01. Chebyshev energy port: the orientation can be eliminated for the final verdict (PROVED LOCAL)
Let e(t)=exp(2πit), B=16, x_n={B^n π}, E(x)=2-2cos(2πx). For integer p>=1 define F_p(E)=2[1-T_p(1-E/2)]. Then E(px)=F_p(E(x)), F_p F_q=F_(pq)=F_q F_p, F_2(E)=E(4-E), F_3(E)=E(3-E)^2. For the rational BBP orbit y_(n+1)={16 y_n+f(n+1)} in DI-05, |E(y_(n+1))-F_16(E(y_n))|<=4π f(n+1), with sum of these defects finite. For x_n the recursion is exact. The symmetric-torus trace fold for more than two phases is not the residue Fourier transform below.

A stronger point than ordinary cosine folding: **base-B normality is equivalent to the energy orbit having all the Haar moments**:
    lim_N (1/N) sum_(n<N) E(x_n)^j = binomial(2j,j), for every integer j>=1.
Indeed the Haar moments are constant coefficients of (1-z)^j(1-z^-1)^j, and the moment problem on [0,4] is determinate by polynomial density. Let μ be any weak subsequential limit of the orbit empirical measures. It is B-multiplication invariant by telescoping. If its E-pushforward is the Haar pushforward (arcsine density 1/[π sqrt(E(4-E))]), then (μ+R_*μ)/2=Haar, where R:x->-x, since any even continuous function factors through E; apply this to the symmetrization of any test function. Thus μ<=2 Haar, so μ has an L¹ density. Invariance gives μhat(h)=μhat(B^j h), which tends to zero for h!=0 by Riemann–Lebesgue. Hence μ=Haar. This proof specifically uses orbit invariance; arbitrary reflected nonsymmetric measures could pass the folded test.

A quantitative finite version is available for every nonzero integer h. Put C_N(l)=N^-1 sum cos(2π l x_n), S_N(l)=N^-1 sum sin(2π l x_n), n=0,...,N-1, and g_K(x)=K^-1 sum_(j=0)^(K-1) sin(2π h B^j x). The telescoping boundary error |S_N(h)-∫g_K dμ_N| <= (K-1)/N. By Cauchy–Schwarz and sin α sin β=(cos(α-β)-cos(α+β))/2,
    (max(0,|S_N(h)|-(K-1)/N))²
      <= 1/(2K²) sum_(j,l<K) [C_N(h(B^j-B^l))-C_N(h(B^j+B^l))].
For each fixed K, vanishing of all nonzero C_N on this finite test yields limsup |S_N(h)|²<=1/(2K). K->infinity removes the odd quadrature. Therefore a Chebyshev/energy-only proof is logically sufficient; a single fixed Chebyshev moment or absence of bright residue source is not. DI-05 transports the fixed continuous tests to y_n with vanishing error.

## PU-02. The actual eight ports, and the two different clocks (PROVED LOCAL)
For f(n)=sum_(r=1)^7 w_r/(8n+r), w=(0,4,0,0,-2,-1,-1,0), use the additive DFT W_k=sum_r w_r exp(-2πikr/8), with normalized amplitude W_k/sqrt(8). Set a=5sqrt(2)/2. The independent entries are:
    W_0=0, W_1=2+a-i(1+a), W_2=-1-3i,
    W_3=2-a+i(1-a), W_4=-6, W_(8-k)=conj W_k.
Squared unnormalized amplitudes k=0,...,4: 0,30+15sqrt(2),10,30-15sqrt(2),36. Parseval gives sum |W_k|²=176=8*22. All seven dark ports are occupied. The residue multiply clocks U_g|r>=|gr mod8> for g=3,5 permute the additive Fourier ports (g=g^-1 mod8): 3 exchanges 1:3, 2:6, 5:7; 5 exchanges 1:5, 3:7 and fixes 2,4,6. These are exact linear reindexing maps, not multiplication of the completed π phase by 3 or 5.

The multiplicative unit group mod8 is C2×C2. Write χ_(a,b)(3)=a, χ_(a,b)(5)=b, a,b=±1, extending by zero on even integers for Dirichlet characters. On the odd orbit {1,3,5,7}, the coefficient in the unnormalized character basis is (4-b)/4. On the orbit {2,6}, write w_(2j)=-1/2+χ_(-,+)(j)/2 for j odd. Residue 4 carries -2 in the principal sector; residue 0 is zero. For the entire eight-dimensional vector use P_(a,b)=(I+a U_3)(I+b U_5)/4. The exact projected energies for (+,+),(+,-),(-,+),(-,-) are 27/4,25/4,11/4,25/4. They sum 22. In particular, additive bright zero does NOT mean multiplicative principal zero; neither the 3 nor the 5 clock selects a lone eigencharacter.

For Re s>1 the UNWEIGHTED arithmetic Dirichlet lift is
    D_w(s)=sum_(m>=1) w_(m mod8)/m^s
     =(3/4-2^(-s-1)-2*4^(-s)) L(s,χ_(+,+))
      +(3/4+2^(-s-1)) L(s,χ_(-,+))
      +(5/4)[L(s,χ_(+,-))+L(s,χ_(-,-))].
At s=1 the principal coefficient vanishes, but its finite limit against L(s,χ_(+,+))=(1-2^-s)ζ(s) is (5/8)log2, not zero. The ordinary convergent series D_w(1)=sum_n f(n)=-(1/8)sum_r w_r ψ(r/8). This is the digamma/character connection, **not the BBP value**. Confusing these two summations loses the inverse-radix clock.

## PU-03. Actual BBP weighted readout and analytic-pole discriminator (PROVED LOCAL)
Put R=16^-1/8=1/sqrt(2), a_r=w_r R^-r for r=1,...,7, a_0=0. Then
    π=sum_(m>=1) a_(m mod8) R^m/m
     =-(1/8)sum_(k=0)^7 A_k log(1-R exp(2πik/8)),
    A_k=sum_r a_r exp(-2πikr/8).
The power-series log is unambiguous (R<1). The actual weighted bright amplitude A_0=-16: the odd terms 4sqrt(2),-4sqrt(2) cancel but the even terms -8,-8 do not. Thus BBP is sourced from a dark unweighted vector, but is read through a nontrivial biased resolvent. The real-place integral retaining both clocks is
    f(n)=∫_0^1 t^(8n) P(t) dt,
    P(t)=4-2t³-t⁴-t⁵=(1-t)(t²+2)(t²+2t+2),
    π=∫_0^1 P(t)/(1-t^8/16) dt.
The four literal residue poles of f(n) and the poles of the integrated radix resolvent are distinct objects; the source is the displayed original numerator and radix resolvent. The positivity yields 4/[(8n+1)(8n+2)]<=f(n)<=15/(8n+1)^2.

Hostile fixed rational-function sources are arbitrarily close even with exact folded port matching. For integer J>=1 let C_J(z)=1-((z-1)/15)^J=sum_(j=0)^J c_j z^j and f_J(n)=sum_j c_j f(n+j)=∫ t^(8n) P(t) C_J(t^8) dt. All of the following hold:
* C_J(1)=1, so folding shifted residue labels modulo 8 gives exactly w, every additive and multiplicative port, not merely the same squared amplitudes. The shifts change unfurled source pole positions.
* C_J^(k)(1)=0 for 1<=k<J and C_J(16)=0. The source is positive for t∈[0,1]. For every n,
      0<f_J(n), |f_J(n)-f(n)| <= 15^-J f(n),
      |f_J(n)-f(n)| <= 15^(1-J)8^J (J+1)! / product_(l=1)^(J+2)(8n+l).
  The second bound follows from P(t)<=15(1-t), (1-t^8)^J<=8^J(1-t)^J and the beta integral. Thus any prescribed finite order of the tangent expansion can be matched, and total L¹-in-n defect can be made arbitrarily small.
* Yet α_J=sum_n 16^-n f_J(n) is rational: C_J(z)/(1-z/16)=(16/15) sum_(i=0)^(J-1)((z-1)/15)^i is polynomial, so its integral against P(t) is rational. Equivalently, Σ c_j16^j=0 cancels the π term in the finite shift formula.
* |α_J-π|<=15^-J π. Since π is irrational, these controls can match any prescribed finite hexadecimal prefix for sufficiently large J. Rational α_J cannot be normal.

This is a refutation of generic proof rules depending ONLY on folded ports, any finite set of tangent jets, positivity and small source perturbations. It does not refute π normality or a theorem restricted to the precise unfolded source (the analytic pole cancellation is a concrete discriminating receipt).

## PU-04. Genuine first-prime rail isolation and persistence (PROVED LOCAL)
Use y_n={sum_(k=0)^n 16^(n-k) f(k)}. For integer N sufficiently large define the exact observation interval I_N=[M,N]∩Z, M=ceil(3N/4), T=N-M+1. Choose p prime in (5N,6N] with r=p mod8 in {1,5}. The source index κ=(p-r)/8 lies in [0,M]. Because 2p>8N+7, p occurs in exactly one denominator among all original terms through time N; no p² occurs. Its coefficient is w_r=4 or -1, nonzero mod p. Define the rational prime rail
    X_p(n) = {w_r 16^(n-κ)/p}, n∈I_N.
Then the p-primary component of y_n in Q/Z is EXACTLY X_p(n): y_n-X_p(n) mod1 has reduced denominator coprime to p, whereas the reduced denominator of y_n is divisible by p exactly once. Proof: remove the single term; all other denominators are p-free, and integer reduction mod1 preserves primary components. This is the direct-sum CRT decomposition of rational phases, with no independence assumption.

For any fixed J and large enough N (p>4(N+J)+3, κ>=J), the shifted masked source f_J has all its p-denominator terms at time κ-j, 0<=j<=J. Their combined residue in y_n^(J) is w_r 16^(n-κ) Σ c_j16^j=0. The denominator 15^J of the coefficients is p-free for p>5, as are all remaining source denominators. Thus this same rail is exactly canceled in the rational pole-removal controls. This verifies a source-native distinction not detected by folded ports or finite tangent jets.

## PU-05. Unconditional Haar mixing of individual genuine prime rails on the actual windows (PROVED LOCAL + imported BGK/PNT-AP)
Let d_p=ord_p(16), H_p=<16>⊂F_p^×. Call a prime in PU-04 good if d_p>p^(1/4). There are asymptotically N/(2 log N) eligible primes by PNT-AP. The bad prime count is O(N^(1/2)/log N): each bad prime divides product_(j<=ceil((6N)^(1/4))) (16^j-1), whose logarithm is O(N^(1/2)), and each such prime exceeds 5N. In particular the fraction good tends to 1. No unproved Artin primitive-root assertion is needed.

BGK: for every δ>0 there exists ν>0 and a uniform constant such that any subgroup H⊂F_p^× of size >p^δ satisfies |Σ_(x∈H) e(ax/p)|<=C |H| p^-ν for a!=0 mod p. We use δ=1/4. For any character χ on H, distinguish the temporal Fourier mode from a Dirichlet character mod8. Squaring and writing x=t y gives
    |Σ_(x∈H) χ(x)e(ax/p)|²
      = Σ_(t∈H) χ(t) Σ_(y∈H) e(a(t-1)y/p).
The t=1 term is |H|, all others bounded by BGK. Thus for η=min(1/8,ν/2)>0 the normalized twisted sum is O(p^-η), uniformly in χ, good p and a!=0 mod p. This proves all temporal Fourier modes of
    u_(p,h)(j)=e(h w_r 16^j/p), j mod d_p
are O(p^-η) in magnitude (h not divisible by p), with DFT normalization 1/d_p. This is a proved transfer of BGK, not an invocation of independence between clocks.

For any interval of T consecutive integers, geometric summation gives the standard bound
    sum_(j=0)^(d-1) |T^-1 sum_(n∈I) exp(2πijn/d)| <= 1+ O((d/T) log(2d)).
For j!=0 use |sum|<=1/|sin(πj/d)| and sum d/min(j,d-j). In our actual interval d_p<=p-1<=6N and T>=N/4, so completing the temporal Fourier series yields, uniformly for good p,
    |T^-1 Σ_(n∈I_N) e(h X_p(n))| <= C' N^-η log(2N), p∤h.
This is a real cancellation theorem on the actual BBP observation interval, not a synthetic full-period/random CRT sampler. It remains true for intervals of length comparable to N within the activation gap. For every fixed nonzero h, eventually p∤h, and so every good rail's empirical law tends to Haar uniformly over the good primes. By the classical Erdős–Turán discrepancy inequality, taking H=floor(N) (<p) also gives uniform star discrepancy O(N^-1+N^-η log²(2N)). For fixed digit-block length k, the marginal histogram entropy deficit therefore vanishes uniformly; quantitatively for q=16^k, D(P_X||U_q)<=4q² discrepancy² by D<=chi-square. This allows some growing k proportional to log N (with constant depending on η).

The SUCC Green pin of the individual empirical rail μ_(p,N) has squared norm
    J(μ_(p,N))=Σ_(h!=0) |μhat_(p,N)(h)|²/(2π²h²)
             = O(N^(-2η)log²(2N)+N^-1),
by splitting at h=p and bounding the tail trivially. This is an unconditional Hilbert whitening theorem for the **source-derived individual prime rails**. It is not whitening of their coherent sum.

## PU-06. Source-faithful complementary phase and one-bit entropy bridge (PROVED LOCAL; remaining estimate OPEN)
For n uniform on I_N, take X=X_p(n) exactly as above and Y={x_n-X_p(n)} where x_n={16^n π}. The complementary rail equals the rational p-free phase plus the exact analytic BBP tail mod1; the tail is kept, not dropped. The source's CUCC readout is x={X+Y}. For q=16^k write A=floor(qX), B'=floor(qY), Z=floor(qx), and C=floor({qX}+{qY})∈{0,1}. Then
    Z=(A+B'+C) mod q,
    D(Z||U_q) <= D(A||U_q)+I(A;B')+H(C)
                 <= D(A||U_q)+I(A;B')+log 2.
Here I(A;B')=D(P_AB'||P_A⊗P_B') is mutual information, no independence assumed. Proof: the map (A,B')->(A+B' mod q,B') is bijective, so H(A+B' mod q)>=H(A|B')=H(A)-I(A;B'). Because Z and C determine A+B' mod q, H(Z)>=H(A+B' mod q)-H(C). Combining proves the inequality. This is an exact entropy ledger of the phase seam. The carry correction cannot silently disappear. Bra-ket realization: |Ψ>=Σ_ab sqrt(P_ab)|a,b>, |Φ>=Σ_ab sqrt(P_A(a)P_B'(b))|a,b>; the mutual information is <Ψ|log Δ|Ψ> for diagonal Δ=P_ab/(P_A P_B') on the support, not a physical entanglement entropy. Addition including the carry register is the reversible permutation |a,b,c> -> |a+b+c mod q,b,c>. Tracing b,c is an observation. The tangent bank of DI-04 has directional KL γ; a common observation realizing this joint comparison (or a limiting one, preserving support and errors) would suffice to bound I independently of k. This is conditional, not established by the Haar theorem.

**A precise sufficient normality criterion, now with the prime marginal paid.** Let G_N be the good primes. If
    lim_(k->infinity) (1/k) limsup_(N->infinity) [ (1/|G_N|) Σ_(p∈G_N) I_(p,N,k)(A;B') ] = 0,
then π is normal in base 16 and therefore base 2. A uniform finite upper bound in k is more than enough. Even a suitable single prime per window with that sublinear debt works. Proof: average the above inequality. For each fixed k the rail marginal debt tends uniformly to zero by PU-05; hence the true digit-block deficit in I_N has asymptotic upper bound log2 plus the averaged information. For fixed L>=k, partition each length-L block into floor(L/k) consecutive k-blocks and a remainder. Translation of the starting interval by j*k changes any fixed block histogram by at most jk/T in TV, so in the limit its entropy changes by o(1) for fixed L. Subadditivity as in DI-04 implies limsup_N D_(I_N,L)>=floor(L/k) limsup_N D_(I_N,k). Divide the assumed upper bound for L by floor(L/k) and send L->infinity. Thus all fixed k block deficits tend to zero on I_N. The full prefix follows by iterating the decomposition [0,N]=[0,M-1]∪I_N: after m stages the leftover fraction tends to (3/4)^m; take N->infinity for fixed m, then m->infinity. This proves the criterion with the order of limits exposed. This mutual-information condition is sufficient, not asserted necessary.

A matching spectral instrument: b_(p,h)(n)=e(hY(n)), u_(p,h)(n-κ)=e(hX(n)); define folded B_p(j)=(d_p/T) Σ_(n∈I_N, n-κ≡j mod d_p) b_(p,h)(n). With DFT 1/d_p, the exact transported-phase identity is
    T^-1 Σ e(hx_n)= Σ_(l mod d_p) uhat_(p,h)(l) Bhat_p(-l),
    |mean e(hx)| <= C N^-η ||Bhat_p||_1   (fixed h and good p).
Parseval gives ||Bhat_p||_2²<=1+d_p/T by counting the visits per residue. Thus the generic l1 bound is O(sqrt(d_p)); it gives no useful cancellation with the small BGK exponent. A proved low-band/compressibility bound ||Bhat_p||_1=o(N^η) would suffice, but the finite diagnostic trends are not favorable to that easy mechanism. The actual problem is phase alignment of the broadband complement with the individual rail. The exact spectral and entropy formulations concern the same sum but are distinct sufficient probes, not claimed equivalent quantitative estimates.

## PU-07. Orthogonal prime support is NOT orthogonal information (PROVED LOCAL adversarial)
A uniform X can have Y=-X mod1, making X+Y identically zero and consuming one full digit word's worth of mutual information (up to a boundary/carry bit). Such a complement is not ruled out by local whiteness, Parseval or CRT factorization.

More hostile: all odd-primary components of the *authentic BBP rational shadows* can survive in a nonnormal, positive, exponentially source-close engineered sequence. This is deliberately NOT a fixed rational-function source. Let S_n=sum_(k<=n)16^(n-k) f(k), T_n=16^n π-S_n in [0,(8n+9)^-2]. Choose K=4, L=n+K, and the explicit dyadic feedback
    q_n=16^-L floor(16^L [S_n-3*16^n+Σ_(j=1)^L 16^-j f(n+j)]),
    q_(-1)=0, g_n=f(n)-q_n+16 q_(n-1).
Only finite rational BBP evaluations are used. The omitted weighted tail plus floor error implies |q_n-16^n(π-3)|<2*16^(-n-K). Telescoping gives Σ_(k<=n)16^(n-k)g_k=S_n-q_n=3*16^n-T_n+O(16^(-n-K)). Thus the resulting BBP-style value Σ 16^-n g_n is exactly 3, and its rational shadows approach circle zero. Nevertheless q_n is dyadic, so every odd-primary component of the shadows is IDENTICAL to the genuine source, including every individual BGK rail. For n>=1 |g_n-f(n)|<=514*16^(-n-K). This is smaller than 4/[(8n+1)(8n+2)] for all n>=1 (check n=1 and compare successive ratios); g_0>0 since q_0<=π-3<1 and f(0)>3. Therefore g_n>0 and all asymptotic jets of f are preserved. The difference is an engineered time-dependent dyadic feedback; it is not a counterexample within the literal four-pole rational source. It shows why mere survival of local prime information, even with tiny perturbation, does not force its observed sum to be Haar. No independent randomization of the CRT rails is licensed by Hilbert orthogonality or source positivity.

## PU-08. Probe plan, receipts, and remaining mountain
Pass to prove π normal: a genuine source bound on the normalized joint information in PU-06 (sublinear in observation resolution, fixed k first), or a proved transported off-diagonal Weyl estimate for the true complementary rails, or the folded energy moments PU-01. Fail: the arguments also certify the fixed polynomial masks in PU-03 or the adaptive dyadic-feedback variant in PU-07 without exposing the changed source class and correlation. Ambiguous: finite MI decline, individual prime mixing, independent residue sampling, or finite source closeness.

The exact instrument is now source-specific: the prime marginals' normalization and Haar limit are paid by original BBP denominators plus BGK, and the remaining information is precisely the off-diagonal record across the prime/complement seam. The tangent Γ-bank can be used as a comparator only if a common source-faithful observation or domination controls this joint correlation with unbounded resolution; data processing alone cannot construct such a map. A future attack should exploit the literal analytic pole with Chebyshev temporal transport to rule out dyadic-like cancellation (including amplification and carries), not import independence. The two controls expose separate debt: global analytic source identity and genuine cross-rail arithmetic coupling. This is a pathway/probe gap, not a proof of impossibility.

Probe: run probes/probe.py (Python 3 + numpy). All eight additive modes in exact cyclotomic ring Z[z]/(z^4+1); commuting 3,5 projector checks; six rational masks, all eligible annulus primes through N=256 checked against exact rational shadows and three masks, dyadic feedback to n=80; exact integer-certified hexadecimal prefixes through N+24=8216, rational rail and complementary bin certification, exact integer carry entropy inequalities, and a numerical FFT comparison on 12 prespecified primes at each N=512,2048,8192. The empirical mutual information estimates at k=2 are strongly limited by sparse sampling of 65,536 joint cells; do not mistake finite-sample MI or marginal discrepancy for a rate. The Fourier/Wiener diagnostics are numerical, while the bin counts and finite carry inequalities are exact. See receipt.json for the raw results. No full root-suite execution in connector-only scratch. Draft research; no main integration.
