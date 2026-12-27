# PRINCIPIA EMBEDDINGIS SELECTIVAE
## Native selected-embedding rigidity from the dyadic and odd-prime rails

Research stack: DG (#1035), CA, IU, VS, VA, SC, SA. No changes to inherited sources. Here "embedding" means the **selected real circular address and its lift of an authentic rational reference**, not a nontrivial field embedding of Q, nor a different conjugate chosen in a cyclotomic trace. The real irrational source remains a shared unknown in a certified interval.

### ES-01 — exact odd conductor envelope and birth packet

Use the original radix b=16 and zero-accrual source. In the inherited notation let A be the infinite normalized BBP source, A_J the first J terms, delta_J=b^(-J) r_(J+1)/15, and B_J=A_J+delta_J. All four lanes (4,-2,-1,-1) are retained. VA proves U(J)=b^J B_J is a 2-adic unit and DG proves its modular lag and protected odd-prime birth marks.

Define the odd denominator envelope

    L_J = lcm( oddpart(8n+a) for 0<=n<J, a in {1,4,5,6};
               15*oddpart(8J+a) for a in {1,4,5,6} ).

Then the denominator of B_J divides b^J L_J. This is an envelope, not a claim that every prime survives the numerator. For p>5, the prime-packet conditions inherited from DG at r=0 are

    P1: p=1 mod 4, 2(J+1)<p<=8J
    P3: p=3 mod 4, 3p>8J+6, p<=4J.

Write P_J for their product, M_J=L_J/P_J. Every packet prime divides L_J exactly once, with a single original pole at p or 2p before the upper correction. In particular gcd(P_J,M_J)=1. If the birth pole is a_p p, occurs at tick n_p, and has signed lane coefficient w_p, then p B_J mod p equals

    rho_p = w_p * inverse(a_p,p) * inverse(b^n_p,p) mod p.

No choice of a new phase is licensed.

**Disclosed:** log L_J=(6+o(1))J. Proof: for p=1 mod 4 the prime support includes all p<=8J (the poles p) and is contained below 8J+6, apart from the harmless factor 15. For p=3 mod 4 all p<=4J appear as 2p, and no p>4J+3 occurs because the first possible multiple is 2p. Prime powers beyond their first exponent contribute O(sqrt(J) log J); the extra 15 contributes O(1). The fixed-modulus PNT-AP gives theta(x;4,1)~x/2 and theta(x;4,3)~x/2. Thus the first prime powers contribute 4J+2J+o(J). DG's packet gives log P_J=(11/3+o(1))J, so

    log M_J = (7/3+o(1))J < (log 16)J   eventually.

The strict exponential margin is log16-7/3 ≈ 0.439255. This is a denominator-lattice theorem, not a claim of randomness or equidistribution of primes or π. Classical input: [PNT-AP, §9](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33).

### ES-02 — two arithmetic rails, one selected address

Fix integers s>=0,k>=1; m=b^k-1. At chronological row j>=1 let J be the inherited critical cut for q_j=m b^(s+j), i.e. q_j delta_J>=1>q_j delta_(J+1). Work with positive J. Write

    x_j = m(b-1)b^s B_J mod 1,
    H_i = (b^j-b^i)/(b-1)    (0<=i<=j),
    p_ij = H_i x_j mod 1,    H_j=0, H_i-H_(i+1)=b^i.

This is the native VA selected upper reference, not an arithmetic substitute. Its denominator divides D L_J, D=b^max(J-s,0). The exact 2-primary component is m(b-1)U(J)/D in residue notation (zero if D=1), using CA's modular Gamma evaluator. Each selected odd-prime component equals

    [m(b-1)b^s rho_p mod p]/p,   p in P_J.

Keep even a vanishing mark: that is a multiplier-annihilated authenticated coordinate, not an omitted prime. Sum the dyadic and packet components, modulo one, into x_0. The entire feasible arithmetic fiber is exactly

    x = x_0 + t/M_J mod 1,  t in Z/M_J.

Proof: decompose the finite cyclic rational group of denominator dividing D P_J M_J by CRT; fixing its D and P_J primary coordinates leaves the M_J group. No integer winding or odd residual is inferred from the packet alone. This is a full candidate space, not just a Galois orbit.

### ES-03 — a real source screen that is not the desired rational reference

VA certified g_J=(B_J-A)/delta_J in [g_lo,g_hi], a rational analytic interval of width O(J^-2). Retain a separate certified A in [A_K,A_K+delta_K] at K=J+2 ceil(log_b(j+1))+4. The real observer's screen for B_J is

    c = A_K + delta_K/2 + delta_J (g_lo+g_hi)/2,
    e = [delta_K+delta_J(g_hi-g_lo)]/2.
    B_J in [c-e,c+e].

This formula does not evaluate B_J in the decoder. It uses future source information at the explicitly declared finite horizon K, and is not an independent empirical measurement of π. All four signed unresolved lane boxes at K remain in the receipt. The real screens for p_ij have centers c_i=q_ij c and radii e_i=q_ij e, with q_ij=m(b^(s+j)-b^(s+i)); the last screen is zero. On a critical row q_j delta_J is bounded and J=j-2 log_b j+O(1) for fixed s,k by SC's two critical inequalities. Also delta_K/delta_J<=b^(-(K-J)) by decreasing forcing. Consequently R=max_i e_i=O(j^-2). The correction from this rational reference to the actual selected source phase is still -q_ij delta_J g_J with one shared g_J, not independent noise.

### ES-04 — consecutive-screen selected-embedding rigidity

General theorem: suppose x,x' are in a fixed fiber x_0+Z/M with gcd(b,M)=1 and both fit the same circular screens for H_i x, H_i x' on i=a,...,a+ell, with maximum radius R. If

    4R(b+1)<1,                 4 R M < b^(ell-1),

then x=x' mod 1. Proof: d=x'-x has denominator dividing M; triangle inequality gives ||H_i d||<=2R and ||b^i d||<=4R for the ell edges. Choose the nearest lifts w_i of b^i d. Then w_(i+1)-b w_i is integral, with absolute value at most 4R(b+1)<1, so is zero. Hence |w_a|<=4R b^(-(ell-1)). If d!=0 then invertibility of b modulo M implies |w_a|>=1/M, contradiction. This includes M=1 as a trivial fiber. No assumption on phase statistics, local smoothness of the odd marks, or prime-gap distribution.

**Native corollary (Disclosed):** for fixed s,k, every sufficiently late row has a unique selected rational embedding in its protected CRT fiber, using its authentic real screens on the full row. In fact, any consecutive block of ell edges with ell >= (7/(3 log 16)+eta)J suffices eventually, for any fixed eta>0 for which such blocks exist. The asymptotic fraction is about 0.84157, not a finite exact threshold or an optimized bound. More generally any subset of protected prime marks suffices if its product P obeys 4R L_J/P < b^(ell-1) and the wrap condition holds. This is the exact three-rail information budget. A single short screen need not select anything. If all eligible primes were omitted, the same exponential bound would fail; that does not prove failure of every possible decoder.

**Decoder:** take directed differences of consecutive screen arcs. Each gives an interval I_i around (c_i-c_(i+1)) mod 1 of radius e_i+e_(i+1) containing a lift of b^i x. Starting from the last edge, if the refined next interval is [l',u'] and I_i=[l,u], the integral wrap must lie in [b l-u', b u-l']. Under the wrap inequality there is at most one integer, and the actual source ensures existence. Intersect I_i with [(l'+n)/b,(u'+n)/b]. After ell-1 steps the width is <=4R/b^(ell-1). Intersect it with b^a x_0+Z/M, recover the sole lattice index (if any), invert b^a modulo M, and verify every original screen. Return a status if insufficient or inconsistent rather than a guessed phase. All arithmetic is Fraction/integer. Raw winding is separately recovered by intersecting x+Z with the unwrapped generator screen; report a winding interval if not unique. The decoder does not call the direct B_J evaluator; the audit does so only after reconstruction. This is constructive identifiability, **not** a reduction in source-computation cost.

### ES-05 — native fixed-depth Gamma-lag sewing

For actual rows j,j' at cuts J,J+r, take i'=i+r, with fixed depth d=J-s-i. Decoding each row and its raw winding gives raw p=q_ij B_J, p'=q_i'j' B_(J+r). The signed lag h(p'-p) is now a particular real lift, not an arbitrary conjugate. The parent identity for the odd packet at r and CA modular lag applies verbatim. In particular when d>0,

    phase2(h(p'-p)) = -h m [U(J+r)-U(J)] / b^d mod 1

where the numerator is read modulo b^d; the DG signed odd-prime birth marks use the actual multiplier h m [b^(j-i)(b^(j'-j)-1)-(b^r-1)]. The original Gamma evolution is preserved:

    B_(J+r)-B_J = -sum_(t=J)^(J+r-1) gamma_force(t)/b^(t+1),
    p' = b^r p + (q'-b^r q) B_J
                  - q' sum_(t=J)^(J+r-1) gamma_force(t)/b^(t+1).

The implementation checks this identity against the decoded endpoints, keeping each signed lane force. It also preserves the actual irrational lag correction h(q delta_J g_J-q' delta_(J+r) g_(J+r)) in a certified signed enclosure. These gaps are coupled through the common A. The interval subtraction is an outer bound, not an independence assumption. A plateau or duplicate cut is not removed by this identity; parent CA/DG chronological cohort/exception records apply unchanged. The probe uses a specified pair of actual critical rows, not a claim that all lag visits are first representatives.

### Obstruction audit / next theorem

The two finite arithmetic rails plus a native coarse real source screen determine the selected **rational reference** eventually, with no phase re-randomization. This does not prove π normality. Uniqueness of an embedding does not bound its angles' collective discrepancies. The real screen was constructed from the same source, not an independent observer with new random information. A strong inverse estimate is not a signed Fourier estimate. DG's missing signed weighted antipode / native Q_r correlation cancellation remains unresolved, and IU's original Green-energy equivalence still requires a limit, not a pointwise identity.

The next falsification target is a deterministic bound on the *prevalence* of selected reconstructed lattice indices in a prescribed real collision arc along native fixed-depth chronology, with signed Gamma kicks and common source corrections intact. One must control the dependence of the recovered t on the birth windows and the real screens; uniformity of t cannot be posited. The locked stream remains a negative control for normality, distinct from a null-information seed. Nothing here equates the rational identification with a physically complete CUCC or proves EHHS/GR dynamics. No extra causal observer or oracle added.

Re-run: `python research/2026-12-24/principia_embeddingis_selectivae/probe.py` and `python -m unittest discover -s tests -p test_principia_embeddingis_selectivae.py`. See CLAIMS, VALIDATION, SOURCE_BLOBS, exact compressed receipt and SHA256SUMS.
