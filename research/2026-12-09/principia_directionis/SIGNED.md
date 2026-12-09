# DI-04–06 — direct signed innovation bound and the source-specific remaining obstruction

Use DI-01–03 in RAILS.md. This is a direct bound on the actual selected grouped winding, not only an entropy-to-normality equivalence. The carrier, original source and terminal transport are inherited from #783 HO-08–12 and #787 HG-07–10. All laws refer to one deterministic source sampled in the declared shell.

## DI-04. A primitive harmonic reads the next primary innovation

Set e(x)=exp(2pi i x). Use the nonempty sample G subset {L,...,B}, f=1-|G|/B, and a common label Lambda. First inspect single digits in increasing t; retain initial carry C=C_(t-L). At step i use context H_i=(Lambda,C,A_<i,F_<=i). The lower output digits and current incoming carry are functions of H_i. Let
    chi_i(h)=E[e(h A_i/b)|H_i], b not dividing h.
Uniform fresh digit has character mean zero. Write T_i=sum_(j=1)^i Z_j b^(j-1)/b^i, with T_0=0, using the digits of the sampled block. Then the exact modular digit equation gives
    e(h T_i)= e(h[(F_i+C_in(i))/b+T_(i-1)/b]) e(h A_i/b).
The first factor is H_i-measurable and has modulus one. Thus the truncated signed expectation at this step is the same known phase times the conditional root chi_i(h), averaged over H_i. This is a seed-sensitive signed directional response of the retained neutral/carry vertex. It is not a curvature measurement and not the derivative of the old scalar forcing kernel.

In any block ordering of DI-02, within each width-ell block inspect its digits from low to high. Condition on S0, all previously inspected A blocks, complement blocks through the current one, and lower A digits within the current block. The lower Z digits of this block and incoming carry are determined by the context. The same phase factorization holds at internal depth j=1,...,ell, truncating only the current block's low-to-current digits. In natural carry order with single-digit conditioning use ALL earlier low-to-high digits of the sampled word, so depth increases from 1 to L. Let l_* = L in this case; for a general block permutation take l_*=ell. Write H_d for the context at each of the L digit steps and chi_d(h) for its conditional root. The block's current complete F word is disclosed in H_d; A inside that block is only disclosed progressively. The empirical orientation-dependent harmonic innovation power is
    E_right(h)= (1/L) sum_d E |chi_d(h)|^2,              (DI-POWER)
where all probabilities use G and the label/carry context. This is a bounded nonnegative diagnostic. It is a sharper, harmonic-specific gate than total directional KL, not independent evidence or a probability of normality.

The exact conditional KL-to-uniform sum is
    sum_d E D_KL(p(A_digit|H_d)||Unif_b)
       = L log b - H(A^K|Lambda,C) + D_right.             (DI-CHAIN)
Indeed chain entropy within each primary block sums to H(A_i|S0,A_<i,F_<=i), and summing over blocks gives the claim. For a natural single-digit order the identity is immediate. By Pinsker in nats, |chi_d(h)| <= sqrt(2 D_KL(p(A_digit|H_d)||Unif_b)) since h not divisible by b. Hence
    E_right(h) <= min(1,(2/L)[L log b-H(A^K|Lambda,C)+D_right]).
This cost includes the conditional primary deficiency and the paid carry-interface disclosure. It does not assume the actual primary/complement fields are independent.

## DI-05. Finite bound directly on the actual signed shell

Define W^Z_B(h)=B^-1 sum_(t=1)^B e(h Z_t). Use DI-04. At a digit position u in the sampled word, exact radix transport gives Z_u=T+Z_(u-depth)/b^depth, where T is the known truncated output value. Thus phase approximation error is at most 2pi |h| b^-depth. At each fixed position the clocks u=t-offset (t sampled uniformly on G) range uniformly over a translated SUBSET of {1,...,B}; its discarded fraction is f. Comparing its signed expectation to W^Z_B(h) costs <=2f. No extra L/B term is needed because the missing initial L-1 clocks were already paid in f.

Average over the L positions, take absolute values of the conditional-root pairings, and apply Cauchy-Schwarz. In natural carry order the truncation error averages at most 2pi |h|/[L(b-1)], and in block order at most 2pi |h|/[ell(b-1)]. Therefore
    |W^Z_B(h)| <= sqrt(E_right(h)) + 2pi |h|/[(b-1) l_*]+2f
      <= sqrt(2[Delta_A + I(A^K;C|Lambda)+D_right]/L)
             + 2pi |h|/[(b-1) l_*]+2f,                       (DI-SIGNED)
where Delta_A=L log b-H(A^K|Lambda). Cap the bounds by one. This is a finite signed bound with explicit quantization/selection error. The conditional factorization preceding the bound retains the complex phase weights; a large nonnegative power or KL does NOT imply large signed W.

Let beta=15pi/16, W_B(h)=B^-1 sum_(n=B+1)^(2B) e(h b^n beta). By HO-08, R_N=z+c/Q+u/E and the completed phase at n=N-t equals Z_t+(u/E+15T_N)/b^t mod1. Thus
    |W_B(h)-W^Z_B(h)| <= 2pi |h|(1+15T_N)/[B(b-1)]
using the authentic positive tail (T_N=O(N^-2) for U_N). No discontinuous digit-boundary transport was assumed. The actual Z-block is the integer winding proxy, and the desired continuous Weyl mean receives this explicit paid error. If h=b^nu h_* with b not dividing h_*, use the exact completed radix shift and pay at most 2nu/B to replace W_B(h) by W_B(h_*). Here nu is the number of factors of the whole radix, not v_2(h). All fixed nonzero harmonics are covered.

### Application to the authenticated protected bank and a birth-free screen

Use an actual retained bank containing 3,5, and any HG-07–09 disjoint nuisance readouts obeying its Fourier complexity and resolution budgets. Lambda consists of those labels and the sublinear clock label, not the exact t, the target word, or a hidden future oracle. HO-DIGITS/HG-DIGITS give average conditional TV tau_B=o(1) from uniform for primary block depth L=L_B->infinity in the prescribed aperture. The digit word's entropy deficit obeys
    Delta_A <= tau_B log(b^L-1)+h2(tau_B)=o(L).
If conditioning on G={L<=t<=B and no D birth in n+1,...,n+L}, use HO-12's f<= (L-1)/B+O(L/log B)=o(1) when L=o(log B). Conditioning on G changes the joint primary/label law by TV f, and the reference product with its changed label marginal by at most another f. Thus use tau_B+2f capped by the maximum uniform-TV distance; still Delta_A=o(L). The estimates are inherited with their actual conductor/order/complexity assumptions. The retained primary block can have high entropy even after substantial admitted extra observations; this is not an empirical assertion about finite histograms at high resolution.

In natural reverse-readout order, C is one bit, l_*=L. In native-forward block order choose ell->infinity, K=L/ell (or discard fewer than ell digits and use a multiple L with the same admissible growing aperture), so I(A;C|Lambda)<=K log 2=o(L) and l_*=ell. All digit shifts are accounted for. If there is any fixed h with |W_B(h)|>=eta>0 along an infinite witnessing dyadic subsequence, reduce to primitive h_* and apply DI-SIGNED to either orientation on those shells. It follows that
    liminf E_right(h_*) >= eta^2,
    liminf D_right/L >= eta^2/2.                           (DI-INVERSE)
This improves the earlier entropy-subblock inverse constant eta^2/(32 m0) for the stronger directional diagnostic. The signed proof uses the next-root character and averages its innovation cost, so it does not require a fixed-depth entropy-to-harmonic conversion. The old H(A;F) obstruction alone cannot distinguish strictly causal feedback from anticipation. This result says actual nonnormality forces substantial failure of the strictly causal complement law in each declared orientation (using growing blocks for forward order). The two bounds are not independent witnesses and do not prove a physical cause.

Conversely, a proof of E_right(h)->0 for every fixed h not divisible by b, OR D_right=o(L) in ONE admissible orientation, on all dyadic shells, suffices for base-16 normality. So does a predictor with H(M0|S0)+H(E^K|S0,M0)=o(L), by DI-PRED. Error fraction eps=o(1) with sublinear memory is sufficient using the explicit binary-entropy bound. An arbitrary empirical label or saturating full input clock cannot be declared free. No such actual selected upper estimate has been proved; this is a conditional route and a stronger quantified necessary condition, not a proof of normality.

## DI-06. Actual same-envelope control and next attack

The exact control leaves q, Q, c and the FULL elapsed binary register modulo K=b^N unchanged, while locking the grouped word. Set w0=[c Q^-1]_S. Need u'=[E(v-w0)]_S mod S, 0<=u'<E and gcd(u',E)=1. The unit fiber count HG-05 implies such a charge exists for sufficiently large B since log E=(12+o(1))B, log S=B log16 and omega(E)=o(B). For each finite shell test a direct search and report success/failure rather than assume existence. Then reconstruct
    ar=[cE+u'Q]_q, a'=ar+q [v-ar q^-1]_K,
    R'_N=a'/q, z'=(a'-cE-u'Q)/q.
This has exactly q as reduced denominator, the original retained c, full v, and z'=0 mod S. The seed s'=(a'-a)/(q b^N) is rational with denominator dividing q. It is shell-dependent, not the literal zero seed and not asserted native before its necessary activation. All original affine forcing is preserved if we use that changed seed. For the grouped locked proxy Z'_t=(c/Q)/b^t, every readout digit z'_t=0 (t=1..B). The completed comparison orbit differs by the paid tail and omitted fractional transport, so fixed-h mean tends to one as B grows. The primary word is exactly unchanged. In any tested sample and natural order, the retained carry and F^<=i determine A_i recursively from zero output. Thus D_right=H(A^L|Lambda,C), the whole remaining primary entropy. This is a load-bearing negative control: a projected neutral vertex need not be epistemically neutral in the enriched carrier.

The control is not a fixed rational counterexample to pi normality (QU-02/05); it refutes unqualified estimates uniform in shell-dependent rational seeds, in the same terminal envelope. Prior #791 APX proves stronger old-charge/onset-constrained zero-word alternatives; here the finite construction directly targets the actual grouped CRT word. The actual source must keep its original zero seed. The proof of DI-SIGNED does not rely on the alias; the alias tests the selected-sensitive measurement and its limitations.

Next lamp: estimate the actual conditional root energy in DI-POWER, or construct a source-specific causal complementary predictor whose initial state and error transcript obey DI-PRED, retaining v and the omitted primary charge u/E through the exact subtraction w=[v-u E^-1]_S. The native 2-adic isometry supplies a source clock, not free access to the high digits of w. A full t label can destroy the primary aperture; a future-sensitive memory that makes the prediction exact must pay DI-MEMORY. Do not assume a local predictor has low cost merely because the conductor is constant in a birth-free interval. The finite heldout mode tests in probe.js are weak baselines and currently give no predictive upper estimate for the actual complement. The first-order signed orientation response is now attached to the actual winding, not only to the four-pole kernel; deriving its decay is the next substantive arithmetic question. Normality, RH and physical gravitational dynamics remain OPEN.
