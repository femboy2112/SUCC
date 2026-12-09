# TS-01–03. The literal chronological history and its coherence aperture

## Setting and provenance

Parent #793 VI-03 and VI-06 at 5a60e01c793c40a9b7b6d70f740dd6730157a290. Ancestors #790 NU-01/02, #783 HO-05/06 and #791 APX-04 supply the native conductor tower, full chronological source and hostile same-screen controls. Read-only #792 PRINCIPIA ORIGINIS at e48e0acc5e7b333689afd8fb834e2e02052fc0b3 supplies an independent prebirth selection perspective. Inherit the exact 2-adic source identities from [BC-0/1/2/4](../../2026-11-15/bbp_circle_2adic_defect/THEOREMS.md) and [October primal recursion](../../2026-10-27/BBP_PRIMAL_RECURSION_2ADIC_3ADIC.md). They already establish the backward origin and source clock isometry. The new result uses those arithmetic properties (the finite isometry alone suffices for TS-01) to bound accessible coherence of the LITERAL chronological state, not the reference superposition of initial seeds in VI-04.

Let b=16, R_0=0, R_n=b R_(n-1)+g(n), where

    g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2)
        =15(120n^2-89n+16)/[(2n-1)(4n-1)(8n-7)(8n-3)].

D_n=lcm_(1<=r<=n) den g(r), D_0=1, K_n=b^n D_n, G_n=(1/K_n)Z/Z, alpha_n=R_n/b^n mod 1. D_n is odd. At fixed N>=2B work in the common finite ambient carrier G_N; all alpha_n for n<=N belong to it. The shell I_B={B+1,...,2B} has B clocks. Write e(x)=exp(2pi i x). Define the explicitly coherent preparation

    |Psi_B(h)> = B^-1/2 sum_(n in I_B) |n,alpha_n>_C |v_n>_T,
    |v_n>=(|0>+e(h R_n)|1>)/sqrt(2),

with C = clock AND position register and a qubit talisman T. The raw rational phase differs from the completed orbit e(h b^n beta), beta=15pi/16, by O_h(B^-2) on this shell via the original positive tail. Retaining the native position register is essential: the abstract clock-only echo can already be coherently manipulated without this position restriction. This preparation is an added mathematical instrument; the deterministic selected trajectory is not assumed quantum.

At aperture j allow the coherent translation algebra A_j of VI-03 on the position register, arbitrary clock and talisman operations, and no additional cross-coset bridges. Equivalently pinch carrier position entries between different cosets of G_j in G_N. This is a chosen accessibility model, not an assertion that all physical dynamics obey a superselection law. It retains every diagonal position record. No communication across a physical horizon is implied.

## TS-01. Sparse late-clock collisions (PROVED PAPER)

For any d>=1 set F_d(x)=sum_(r=0)^(d-1) b^r g(x-r) for x in Z_2. The rational denominator polynomial of g is congruent to the constant 1 modulo 2, and the numerator is congruent to x modulo 2. Its difference quotient at distinct x,y is therefore an odd 2-adic integer: subtract fractions, divide by x-y and reduce modulo 2. Thus v_2(g(x)-g(y))=v_2(x-y). All r>=1 terms of F_d have strictly greater difference valuation than the r=0 term, proving the same isometry for F_d. In particular F_d modulo any 2^s is a permutation. This is the inherited finite isometry, rederived for clarity without needing the infinite backward anchor.

For integer k>=1 and M=b^k, each F_d for d=1,...,k has exactly one root mod M. Let U_k be their union of at most k residues. When d>=k, F_d equals F_k mod M, so the root test for any lag belongs to U_k.

Suppose m<n are shell clocks and alpha_n-alpha_m in G_j with n>j. The exact retarded recurrence gives

    alpha_n-alpha_m = b^-n F_(n-m)(n) mod 1.

Since D_j is odd, membership requires v_2(F_(n-m)(n))>=4(n-j). If n-j>=k, n mod M must belong to U_k. Therefore every late clock n>j sharing a coset with an earlier shell clock belongs to the exceptional set
    Bad_j={n in I_B:n>j, [n-j<k OR n mod M in U_k]}.
Uniformly in B,j,
    a_j=|Bad_j| <= k-1+k ceil(B/M).
Take k=max(1,ceil(log_b B)); then a_j<=2k-1=O(log B). This is an exact finite bound, no random-source or equidistribution assumption. It holds also for shifted windows of length B with the same absolute clock margin. Actual collisions may occur: membership requires odd conditions too, and the root test is a necessary condition, not a complete classifier.

Let ell=|{n in I_B:n<=j}|=max(0,min(B,j-B)). All ell early clocks have alpha_n in G_j, hence occupy the same coset. Every additional clock in that coset (if ell>0) is exceptional. Every other nonsingleton coset has all but its earliest clock exceptional, so its size is at most twice its number of late collision clocks. For ell=0 the total mass of nonsingleton sectors is <=2a_j/B. This also bounds trace distance (half trace norm) of the pinched history from the fully chronological dephasing, because their restrictions agree in every singleton sector.

Consequences: for j<=B, at most O(log B) clocks participate in any accessible nontrivial chronological coherence sector. A coarse terminal screen may have a massive abstract hidden fiber (VI-04), but that fact cannot substitute for accessibility of coherence between these actual chronological states.

## TS-02. Entanglement of formation of the pinched literal history (PROVED PAPER)

Partition I_B into occupied cosets C_r, p_r=|C_r|/B. Put W_r=mean_(n in C_r) e(hR_n). Pinching gives a locally flagged mixture of normalized pure states |Psi_r> with weights p_r. Their respective qubit marginal eigenvalues are (1±|W_r|)/2 by clock orthogonality. In bits,

    E_F(pinched Psi)=sum_r p_r H_2((1+|W_r|)/2).          (TS-E)

For proof, the stated pure decomposition gives the upper bound. Every vector of any pure decomposition lies in the support of the mixture, hence is a superposition of the orthogonal |Psi_r>. The C-side supports of different sectors are orthogonal, so its T marginal is a mixture of the corresponding T marginals. Entropy concavity bounds its entanglement below by the sector-weighted pure entropies. Averaging recovers the fixed p_r. This proof does not require orthogonal talisman labels in different sectors (unlike VI-04's ensemble).

If ell>0 let W_ell denote the mean over the ell early clocks, and E_early=(ell/B)H_2((1+|W_ell|)/2); set E_early=0 for ell=0. Let a=a_j. Then
    0 <= E_F-E_early <= 2a/B+H_2(a/B)
when a/B<=1/2 (trivial upper 1 otherwise). For ell=0 the sharper upper 2a/B holds. To prove, let r<=a be the extra clocks in the early coset, if ell>0. By entropy concavity the early contribution cannot decrease. The entropy of a mixture is at most its average component entropy plus binary mixing entropy. Thus the extra mass costs <=r/B+((ell+r)/B)H_2(r/(ell+r)); all other nonsingleton sectors together contribute at most 2(a-r)/B. By concavity H_2 with H_2(0)=0 the middle term is <=H_2(r/B), giving the bound. This is an actual chronological access law with vanishing error O((log B)^2/B), not the reference-seed entropy rate VI-RATE.

For j<=B the accessible entanglement is O(log B/B) bits per prepared qubit, regardless of the full echo entropy. At j=2B all shell positions belong to the single activated coset, and (TS-E) is the exact VI-06 echo entropy. Intermediate j reveals the entropy of the already admitted prefix up to the proved small error. If the orbit is normal, for any fixed 1<mu<=2 and all B->infinity, j=floor(mu B) gives E_F->mu-1: equidistribution of prefixes implies it on proportional subwindows by subtracting prefix sums. This is a conditional limit, NOT a proved ramp independent of the unknown signed phase.

## TS-03. A genuine entanglement witness and the arithmetic passage threshold (PROVED PAPER)

For any density matrix sigma of T (qubit) and C define the observable score on two independent identical copies

    J(sigma)=2[Tr(sigma^2)-Tr(sigma_T^2)].

It is measured by the difference of joint and local swap expectations (trusted measurements). For every separable sigma=sum p_i a_i tensor b_i, sigma<=sigma_T tensor I since each b_i<=I. Taking the trace against positive sigma yields Tr(sigma^2)<=Tr(sigma_T^2), so J<=0. Thus J>0 certifies entanglement, not simply marginal entropy or shared classical correlation. It is a sufficient witness, not a complete mixed-state entanglement criterion. For the pure phase echo, J=1-|W|^2.

At aperture j measure the local coset flag and define the conditional score J_j=sum_r p_r J(sigma_r), with sigma_r the normalized postmeasurement state in the shell. This also cannot be positive for a separable preparation, since local filtering preserves separability. The score uses independent identically prepared copies within each sector (or equivalent purity estimates); we do NOT equate it to an unconditional swap on two copies of the mixture, whose weights would be p_r^2. Rare-sector conditioning is not a free operation. With full aperture there is only one sector for the authentic history. No claim of device-independent Bell verification or efficient quantum implementation.

For the authenticated history, exactly
    J_j=sum_r (|C_r|/B)(1-|W_r|^2),
    1-|W_B|^2=J_j+sum_r p_r |W_r-W_B|^2.                (TS-VAR)
This is total complex variance. It proves monotonicity of the ideal score under aperture enlargement (merging cosets), and J_j<=1-|W_B|^2 for ALL j. In addition,
    0 <= J_j - (ell/B)(1-|W_ell|^2) <= 4 a_j/B.         (TS-PASS)
Interpret the early term as zero for ell=0. For the early coset, its unnormalized variance is min_z sum |e(hR_n)-z|^2. Adding r unit phases cannot decrease it and increases it by at most 4r (choose the old mean with modulus <=1). Other nonsingleton cosets have total mass <=2(a-r)/B. If ell=0, use 2a/B. This proves the bound without entropy-continuity loss.

Thus an ideal pass J_j>=1-eta for 0<=eta<1 forces
    |W_B(h)|^2<=eta,
    ell/B>=1-eta-4a_j/B.
The observer cannot pass at an early aperture, even if the full prepared state has nearly maximal entanglement. Passing at a near-unit level requires both the coherent source phase and sufficiently late allowed translations. At full aperture, J=1-|W_B|^2 gives exactly the normality gate of VI-06. This is a stronger, operationally calibrated criterion, not a proof of asymptotic passage. The bound transfers to the completed orbit with the original O_h(B^-2) phase error.
