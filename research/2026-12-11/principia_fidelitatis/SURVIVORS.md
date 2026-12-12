# FD-04–07 — Protected chronology, opposite precision and survivor-conditioned power

## FD-04. Exact protected gate and two-ended arithmetic code (PROVED LOCAL)

Use accelerated positive odd Collatz. For w=(a_1,...,a_m), a_i>=1, K_j=sum_{i<=j} a_i, K=K_m, theta=log_2 3, H_j=theta j-K_j. D_m is the strictly coefficient-deficient/survivor language H_j>0 for all 1<=j<=m, as in ST-01. H_0=0. No assertion that D_m captures all actual non-descending paths; additive carry can matter. Let

    C(w)=sum_{i=0}^{m-1}3^{m-1-i}2^{K_i},
    2^K y=3^m x+C(w).
    x_w=3^{-m}(2^K-C(w)) mod 2^{K+1},
    Y_m(w)=2^{-K} C(w) mod 3^m.

x_w denotes the least positive odd residue (CNJ-06); every positive lift is legal. Partition the word into disjoint length-four blocks aligned to its END, leaving the initial m mod4 letters fixed. In each block of type (1,1,1,2) or (1,1,2,1), make the final two letters a free gate. Both variants have the same total 5 and at starting height h>=0 the minimum possible intermediate heights at each of the four steps are h+theta-1, h+2theta-2, h+3theta-4, h+4theta-5, all positive (3^j>2^{corresponding sum}). All outside prefix heights unchanged. Gate status invariant under all swaps. Define a skeleton by retaining all letters except these final pairs, replacing each by a marked two-option slot. Every nonempty skeleton fiber is a full cube {0,1}^g. At fixed skeleton all total clocks and the reference weight 2^{-sK} are identical.

Let a gate's final pair end at one-based index e and let L be the total binary clock before that pair. Its two affine numerators for that pair are 9z+3+2^a with a=1 or 2, divided by 2^3. Changing only that pair changes the full C by ±3^{m-e}2^{L+1}. Since all other pair slopes are fixed, differences for many swapped gates add exactly. The binary exponents L+1 are distinct and increasing; the ternary exponents m-e are distinct and decreasing. For any two different cube words, the first differing gate has a unique least binary valuation in the sum; the last differing gate has a unique least ternary valuation. Units cannot cancel the unique minimum. Multiplication by -3^{-m} mod2^{K+1} or 2^{-K} mod3^m preserves these valuations, since they are strictly below the corresponding full moduli. Thus

    v_2(x_w-x_w') = L_first+1,
    v_3(Y_m(w)-Y_m(w')) = m-e_last.                            (FD4)

The first identity also holds for arbitrary legal positive lifts of those two distinct words, since lift differences are multiples of 2^{K+1}. The second is an endpoint residue identity, independent of the lift. This is an exact opposite-precision code on a lawful reference family. The two paths are alternatives with different seed cylinders, not simultaneous actual evolutions of one fixed seed.

For apertures r,q>=0, let A_r={gate:L+1<r}, B_q={gate:m-e<q}, with q<=m for the ternary endpoint. On each cube, source residue mod2^r for canonical x_w (or r<=K+1 for arbitrary lifts) identifies exactly the A_r bits: equal on that set iff equal residue, by FD4. Likewise endpoint residue mod3^q identifies exactly B_q. Consequently for a uniform cube conditioned on the skeleton, in bits,

    I(S_r;F_q|skeleton=c)=|A_r ∩ B_q|,
    H(bits|S_r,F_q,skeleton=c)=g-|A_r ∪ B_q|.

This follows since each readout is bijective to its visible bit vector and those bits are independent fair choices. For r>K+1 the canonical representative convention suffices, but an unknown lift introduces additional information; no free lift identification. The two gate sets are opposing chronological initial/final segments. CUCC detects their overlap, gap and the missing cross-report distinctions. Sam retains the actual skeleton and may resolve the gap; it is not another independent source. A coherent marked encoding is 2^{-g/2} sum_bits |bits>|S_r>|F_q>; its diagonal probability readouts obey the preceding information laws. This does not infer a physical entangled state.

## FD-05. Short-source-box chronology debt (PROVED LOCAL)

Fix a skeleton and an interval of W consecutive positive integers. Put r=ceil(log_2 W), with r=0 for W=1. All legal lifts for words agreeing on A_r have the same low residue mod2^r when r<=K+1. If two distinct such seeds are in the interval they differ by a nonzero multiple of 2^r>=W, impossible. Therefore at most one word from each visible bit assignment is realized in the box. If r>K+1 then all gates are visible and the same word-count bound holds trivially (not the lift uniqueness claim). Thus the number of possible gate assignments in the actual box is at most 2^{|A_r|}, regardless of how seeds are sampled. Any law P on the assignments with this support has

    H(P) <= |A_r|,
    D_KL(P || Unif({0,1}^g)) >= g-|A_r|    (bits).

In particular a singleton source permits only one ordering of every gate and pays the full g bits. A box-conditioned law need not be a product law. This is a quantitative aperture obstruction to importing reference phase cancellation to a selected seed and supplements ST-04/short-box likelihood debt; no lower bound on actual survivor frequency. The bound counts assignments, not seeds when large intervals contain multiple lifts. It does not assert every allowed assignment occurs.

## FD-06. Exponential endpoint anti-concentration under rare survival (PROVED LOCAL, paper)

For fixed 0<=s<=s_* define Q_{m,s}(w)=2^{-sK}/Z_m(s) on D_m. Let p=1/theta, u=1-p, s_*=-log_2 u and rho=1-p^4 u in (0,1). For all integers m>=1, 1<=q<=m,

    max_y Q_{m,s}(Y_m mod3^q=y) <= min(1,C_s m^{3/2} rho^{floor(q/4)}).   (FD6)

Proof: let P_* be the iid geometric law P_*(a=k)=p u^{k-1}, mean theta. At each fixed skeleton the Q_{m,s} cube is uniform. Its last floor(q/4) complete end-aligned blocks contain G protected gates; their distinct ternary depths are <q, hence (FD4) gives 2^G distinct equal-probability endpoints when conditioning on the other bits. The maximum conditional atom is <=2^{-G}; mixture over skeletons gives max atom <=E_Q 2^{-G}.

Under P_* the block type event has probability 2p^4 u, independently across these disjoint blocks. Thus E_*2^{-G}=(1-p^4 u)^{floor(q/4)}. To transfer it, put lambda=s_*-s>=0. On D_m the Q law is proportional to P_* times 2^{-lambda H_m}, by cancellation of the common factor 2^{lambda theta m} and geometric normalization. The normalizing expectation N=E_*[1_D 2^{-lambda H_m}] has lower bound c_s m^{-3/2}: choose k=floor(theta m). Negative-binomial mass P_*(K=k)=binom(k-1,m-1)p^m u^{k-m} >= c m^{-1/2} by Stirling at the mean (small m absorbed in constants). For each composition of this k the cyclic rotation immediately after the unique minimum of the heights H_0,...,H_{m-1} belongs to D_m, since all heights at distinct indices are different by irrationality, and H_m in (0,1). Each rotation orbit has at most m elements, with equal weight on that clock. At least a fraction 1/m survives. On those words 2^{-lambda H_m}>=2^{-lambda}. This proves the claimed lower bound. Numerator E_*[1_D 2^{-lambda H_m} 2^{-G}]<=E_*2^{-G}, completing FD6. No balloting asymptotic, renewal mixing, or Tao uniform frequency estimate is needed. At q=m the right side decays exponentially up to a polynomial. Numerically rho≈0.9415165 and -log(rho)/4≈0.0150658 per ternary depth (diagnostic, not proof). For s>s_* this transfer argument does not give the stated bound.

Let p_q denote the endpoint law on M=3^q, and a(ξ)=sum_y p_q(y) exp(2πi ξ y/M). By Parseval sum_allξ |a(ξ)|²=M sum_y p_q(y)². Subtract the characters divisible by 3, i.e. Fourier transform of the mod3^{q-1} law p_{q-1}. Since phi(M)=2M/3,

    avg_{ξ mod M,3∤ξ} |a(ξ)|² =
        (3/2) sum_y p_q(y)² - (1/2) sum_z p_{q-1}(z)²
        <= (3/2) max_y p_q(y).                               (FD6b)

This exact identity was checked with Fraction for the original s=1 conditioned weight. In particular the primitive-frequency average power is exponentially small at linear depth q~m. Markov gives a fraction <=(3/2)C_s m^{3/2+2A}rho^{floor(q/4)} of primitive characters with |a|>=m^{-A}. For q sufficiently larger than a constant times log m this tends to zero. This is a frequency average, not a supremum, and not total-variation mixing: the number of frequencies grows exponentially. For example a uniform distribution on a subinterval of length 2^g≪3^q with 2^g→infinity has small maximum atom and small average Fourier power but its first primitive coefficient tends to modulus one when 2^g/3^q→0, and its TV distance to uniform tends to one.

## FD-07. CUCC coherence and surviving source reweightings (PROVED LOCAL)

In the normalized reference ket |Ω>=sum_w sqrt(Q(w))|w>, let Z_ξ diagonal with phase exp(2πi ξ Y_m(w)/3^q). Its expectation is a(ξ). Given a skeleton the additive endpoint splits exactly into a fixed base plus sum of the gate displacements Δ_i ε_i mod3^q (equal pair slopes). The phase echo is a global phase times product of (1+exp(2πi ξ Δ_i/3^q))/2. For gate counts N_eps with ||ξ Δ_i/3^q||_circle>=eps>0, its modulus is <=exp(-2 eps² N_eps): for x in [0,1/2], sin(πx)>=2x and |cos(πx)|<=sqrt(1-4x²)<=exp(-2x²). The reference averaging after survival does not itself give a uniform lower bound on N_eps at every ξ. Tao's Lemma 7.2 uses a two-ordering phase at fixed pair total, but his renewal law differs from this critical, killed law. Do not replace the latter by the former without paying a likelihood/conditioning budget. Guard positivity does not fix a phase resonance.

For any reweighted law P(w)=L(w) Q(w), L>=0,E_Q L=1, the new endpoint marginal p(y) satisfies

    p(y)^2 <= Q(Y=y) E_Q[L² 1_{Y=y}]
    sum_y p(y)^2 <= (max_y Q(Y=y)) E_Q L².

This is Cauchy-Schwarz fiber by fiber. By FD6 and Parseval the averaged primitive squared amplitude is at most (3/2)C_s m^{3/2}rho^{floor(q/4)} E_Q L². It remains exponentially small at q~m if the second-moment likelihood cost is subexponential (indeed a sufficiently small exponential rate is allowed). This does not require preserved arm independence for P. FD5 shows why a short actual box can require a large information cost; fixed selected words can pay exponentially large likelihood. One cannot infer the required E L² bound for actual surviving positive seeds from this estimate. Nor does the coefficient-survivor event equal actual non-descent. Positive simple-path angular coherence from #883 CC3 is a distinct observable. 

Next discriminator: establish a uniform lower bound, or an appropriate exponentially decaying generating-function upper bound, for the nonresonant protected-gate count under critical survivor conditioning, then control actual source selection with independent seed/endpoint apertures. In particular test frequencies selected adversarially after the skeleton; distinguish annealed from quenched estimates. FD6 is a rigorous weaker result and a usable calibration, not a proof of Tao under killing or universal Collatz. All classical ingredients cited in README; no novelty priority claim.
