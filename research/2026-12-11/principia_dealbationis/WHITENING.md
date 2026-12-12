# DE-03–05 — Joint selected whiting out, native Green and retained history

## DE-03. All-shell joint native law (PROVED LOCAL)

For integer B sufficiently large use I=[B,2B), uniformly chosen actual clock N in I. Let p=3,5, choose integers 1<=j_p<=min_I e_p(n), put Q_p=p^j_p, R_p=Q_p/p, and define

    a_p(n)=p^e_p(n) U_n mod Q_p in [0,Q_p),
    y_p(n)=a_p(n)/Q_p.

These are adaptive moving local projections of the actual rational state, not its real phase. On a regime where e_p=e, c_p=c are fixed, transitions that may have a nonzero forcing impulse mod Q_p have at least one literal denominator divisible by L_p=p^(e-j_p+1)=p^e/R_p. A scaled pole of smaller p-valuation is zero mod Q_p. The regime excludes any pole of greater p-valuation than e in its interior transitions: this follows directly from DE-01 (including its cancellation interval) and DE-02. Split at regime starts and such possible impulse clocks. Each lane has one residue class of clocks mod L_p since 8 is invertible. Because p^e is comparable to B on I and each p has boundedly many regimes, the total number K of nonempty joint clean blocks satisfies

    K <= C(1+R_3+R_5),

with an absolute constant independent of B and the admissible apertures. On transitions inside a clean block both coordinates multiply by 16 mod Q_p. The two respective cycles have lengths R_3 and R_5, powers of different primes; their joint cycle length R=R_3 R_5 by CRT. Each full cycle visits every pair of the cosets c_p mod p exactly once. This uses actual clocks and the same literal source; no product-law assumption on inputs.

Define nu as the mixture of product uniform coset-grid laws, one per clean block weighted by its actual length/B. Remove only the unfinished end of each block, of total length D<=K(R-1). The exact total variation (half l1) obeys

    TV(mu,nu)<=D/B<=min(1,K(R-1)/B) =: delta,

where mu is the actual joint empirical law. The mixture nu may correlate the two leading digits, but the offsets of its uniform grids differ only by at most one grid spacing. For any anchored rectangle [0,s)×[0,t) the difference of product-grid mass from st is <=1/R_3+1/R_5, uniformly over offsets. Therefore the two-dimensional star discrepancy obeys

    D*_(3,5)(mu)<=delta+1/R_3+1/R_5.

For R_p=p^floor((log_p B)/4), j_p=1+that exponent, R_p asymp B^(1/4), K=O(B^(1/4)), R=O(B^(1/2)), and both terms tend to zero at O(B^(-1/4)). This proves joint product-Haar whiting out on **every sufficiently large integer shell**, not just special ternary birth shells. The coordinates move with B and e_p(n); the law on the original real completed orbit remains unproved. Fixed bounded continuous joint observables converge by rectangle approximation. All fixed mixed powers of 4 y_p(1-y_p) therefore converge to products of the rational Haar moments from CF-06 (explicit O(B^-1/4) for any fixed Lipschitz product, using grid coupling or bounded variation).

For any fixed integer clock mark n mod q, gcd(q,15)=1, the joint clean cycle with that mark has length qR and visits the full product including the q clock labels. The same remainder estimate with qR gives TV to the product-grid/clock reference <=K(qR-1)/B. This remains vanishing for q=o(B^(1/4)) at the joint schedule. This does not extend to arbitrary parameter functions, nor q divisible by 3 or 5.

## DE-04. Finer scalar CRT readout and Green bound (PROVED LOCAL)

For fixed nonzero integers l_3,l_5 consider S_n={l_3 y_3(n)+l_5 y_5(n)}. On a full joint cycle the pushforward is a translated uniform grid of size

    R'=(R_3/gcd(R_3,|l_3|)) (R_5/gcd(R_5,|l_5|)).

Proof: multiplication on each additive cyclic grid has image of size R_p/gcd(R_p,|l_p|) with uniform mass. The image groups have coprime sizes; their addition map is a bijection onto the subgroup of order R'. Mixtures retain all Fourier cancellations at h not divisible by R'. TV contracts under readout, so for actual selected law lambda of S_n, |lambda_hat(h)|<=2 delta at those frequencies. At other frequencies use <=1. Thus

    D*(lambda,Haar)<=delta+1/R',
    E(lambda)=(4 pi^2)^(-1) sum_(h!=0) |lambda_hat(h)|^2/h^2
             <= (4 delta^2+(R')^-2)/12.

Choose R_p=p^floor((log_p B)/5), both comparable to B^(1/5). Then R' asymp_(l_3,l_5) B^(2/5), K=O(B^(1/5)), delta=O(B^(-2/5)), and

    D*=O_(l_3,l_5)(B^(-2/5)),   E=O_(l_3,l_5)(B^(-4/5)).

This is a genuinely finer mixed native readout, not the real BBP reconstruction. Its primitive base-16 energy is <=E by orthogonal Fourier restriction (CF-05). If only one l_p nonzero the same theorem with a single bank yields all-shell D*=O(B^-1/3), E=O(B^-2/3) choosing R_p asymp B^(1/3) and K=O(1+R_p), extending RT-02. In general, conditional on having d such native prime-power banks with comparable e_p~log_p B and the same sparsity and coprime cycle hypotheses, R_p asymp B^(1/(2d+1)) optimizes this elementary mixed-sum estimate to D*=O(B^(-d/(2d+1))), E=O(B^(-2d/(2d+1))). This last statement is a template, not a claim those other banks have been proved for BBP.

Validation exact histogram Green energy uses the Bernoulli kernel from CF-05: if sum-grid denominator Q=Q3 Q5, counts H_x and d=(x-y) mod Q, then E=[sum H_x H_y (6d^2-6dQ+Q^2)]/(12 B^2 Q^2). No floating precision used for positivity/bounds. Fourteen shell sizes through 250001 at two schedules, including non-birth shells and valuation transitions, plus independent Python comparison. Finite grids small; proofs supply increasing resolution, not extrapolated trend.

## DE-05. Reversible chronological whiting-out code (PROVED LOCAL)

Let G be the union of all complete R-cycles of the declared joint clean blocks. Its excluded fraction is epsilon=1-|G|/B=D/B<=delta's upper bound (actual TV can be smaller). Keep the rejected clock marks in a separate flagged record, not silent postselection. For a clock n in G let C(n) name its full cycle, including start, regime and leading digits c_p. Set

    D_p(n)=(a_p(n)-c_p)/p in {0,...,R_p-1}.

Given any C the pair (D_3,D_5) is exactly uniform on its product grid. Hence on G these normalized digits are independent of each other and of the cycle label. They are also a bijective encoding of the offset within the cycle: the two local multiplicative logarithms to base 16 relative to the cycle start determine n-start mod R_3,R_5, and CRT recovers the unique offset in [0,R). A table lookup or finite search suffices; no complexity/speedup claim. The actual source is unchanged. Thus (C,D_3,D_5) reconstructs n, and with a source-version mark the original deterministic arithmetic records can be recomputed. It does not reconstruct arbitrary unrecorded random inputs.

With N uniform on G (nonempty), in any consistent logarithm base,

    H(N|G)=log |G|=H(C|G)+log R_3+log R_5,
    I((D_3,D_5);C|G)=0,   I(D_3;D_5|C,G)=0.

This is exact finite information-preserving conditional whitening, even with the cycle identity retained. Full-clock conditioning is different: D_p is determined by N. For a parameter theta determined only by C, any permutation of the normalized product grid chosen by theta leaves exact conditional uniform output. If theta also depends on within-cycle digits, that conclusion fails unless the conditional distribution or joint map is controlled. Hostile control: copy D into theta, apply subtraction (D-theta,theta) on the finite cyclic group. This is globally bijective, preserves total information, and gives constant output on the correlated inputs. Uniform marginals plus reversibility do not prevent this failure. The independent probe enumerates actual complete-cycle product tags and the copied-parameter counterexample.

Define whiting out relative to the declared observation algebra, not as a synonym for physical energy loss. The proofs conserve clock/source labels via a finite bijection and pay incomplete-cycle mass. They make no assertion about a physical Hamiltonian. See COUPLING.md for the actual selected-real conditional correlation.
