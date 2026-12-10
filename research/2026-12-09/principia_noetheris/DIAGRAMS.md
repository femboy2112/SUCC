# NO-05–07. Old-charge Feynman diagrams, reference Gaussian limit and selected origin pairing

## Setup and provenance

Inherit #792 OR-02/03/04 (bank mass, first-birth projectors and terminal roots), #791 APX and #790 NU. Read-only #804 post-birth pulse law. Use b=16, R_0=0, R_n=b R_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2), beta=15 pi/16. Let N=2B+1, R_N=A/q reduced odd. Let P_B be the actual old depth-one bank of primes p>B, p>5, p^2>8N, p||q, p|D_B, excluding any retained complete-primary bank Q with log Q=o(B). The OR-02 prime order cutoff may be imposed but is unnecessary here. By its inherited PF-05 saturation and prime-counting argument,

    sum_(p in P_B) log p=(5+o(1))B,
    |P_B|=(5+o(1))B/log B.

Indeed the birth addresses are p up to 8B for p=1 mod4 and 2p up to 4B for p=3 mod4; endpoints cost O(log B), excluded retained bank o(B). This use of inherited saturation is explicit; no new proof of PF-05 is claimed. The exact finite probes factor the actual reduced denominator, so no asymptotic saturation is presumed at small B.

For p in the bank, the actual terminal charge c_p=[A(q/p)^-1]_p is nonzero. Define f_p=[-b^-N c_p]_p. It is the forbidden seed coordinate for terminal unit calibration, with authentic retarded expression

    -f_p = [sum_(n=n_p)^N b^-n p g(n)]_p

(p-integral evaluations, only active p-pulses contribute). Verify before birth the actual p-component is zero. For a subset S of the bank, let M=prod_(p in S)p and m=|S|. A comparison seed is s=sum_(p in S) k_p/p mod1. Freeze every outside coordinate at any fixed allowed value, or zero. On the chosen p-coordinate use one of three product reference laws: uniform ALL residues; uniform excluding f_p (terminal calibration, zero allowed); uniform excluding both 0 and f_p (every chosen prime has a primordial defect). These are explicitly different ensembles. The last two retain the terminal denominator and other charge registers, and the modified paths belong to the native grid from B onward. Neither makes the altered prebirth histories literal zero-seed histories. The full prepared prior is not the selected path.

For fixed integer h!=0 put a_n=e(hR_n) with any frozen offset included if declared, chi_n(s)=e(h b^n s), n=B+1,...,2B, W_B(s)=B^-1 sum a_n chi_n(s). Zero offsets and s=0 give the selected raw W_B(0); completion costs O_h(B^-2) uniformly. Theorems below often allow any bounded coefficient tape to explicitly isolate what is source-blind.

## NO-05. Full-support all-defect reference law and every-word threshold (paper proof)

For a frequency d not divisible by p, the local nonzero-defect allowed characteristic equals -(1+e(d f_p/p))/(p-2) by the complete character sum. The terminal-only law gives -e(d f_p/p)/(p-1); the unrestricted law gives zero. For p|d all three give one. Consequently for any of the three product laws,

    |E e(d s)| <= min(1,4^m gcd(M,d)/M).                   (N-FREQ)

Indeed the nonresonant factors are <=2/(p-2)<=4/p, and M is squarefree. For a signed diagram with L fixed insertions at clocks in [B+1,2B], d=h sum epsilon_j b^(n_j)=b^(B+1) K, where epsilon_j=+/-1 and |K|<=L |h| b^(B-1). Since b is a unit mod M, if K!=0 then the expectation is bounded by

    E_B(L,h)=4^m L |h| b^(B-1)/M.                           (N-NONRES)

This is exponentially small uniformly over all actual charges and all frozen other coordinates if log M >= (log b+eta)B for fixed eta>0. In particular the full bank has exponent -(5-log16+o(1))B. This uses prime *mass*, not assumed statistical temporal independence or a fitted order distribution. It does not bound the diagram with all seed coordinates zero.

There is a direct whole-word result in the same ensemble. In the all-defect law the number of admissible seeds is D=prod_(p in S)(p-2); CRT maps their independent local restrictions to two excluded classes per prime for the numerator of k/M. For unrestricted or terminal-only law the argument below works with zero or one exclusion instead. Let d<=B, S_word=b^d, start n0=B+1. The completed word is floor(S_word {b^n0(beta+s+offset)}). Multiplication by b^n0 is a permutation of the residue grid; it transports the exclusions to two classes per prime. The preimage for each target word is one circular interval of length 1/S_word, possibly two ordinary pieces, after a shift by beta and offset. Inclusion-exclusion over the two forbidden classes per prime has at most 3^m terms, each a CRT progression count with endpoint error at most one per piece. Thus for every word z,

    |Pr(Z_d=z)*S_word-1| <= epsilon=2 S_word 3^m/D.        (N-WORD)

This is relative error, not an approximation valid only for fixed d. Uniform full-word law follows exponentially for d=B, full bank, since log D=log M+O(m/B) and m=o(B). No need for a separate seed-prefix restriction here: this is different from APX's two-scale threshold, and NO-05 does NOT preserve the first B seed digits. For smaller subsets, log M>(d/B log b+eta)B suffices; if log M<(d/B log b-eta)B the number of seed states is <=M so the fraction of supported words vanishes exponentially. Equality is open. A coarse-prefix-conditioned word law must instead pay APX's additional aperture cost.

Finite relative and covariance bounds for the actual bank are nontrivial even at B=32 in the recorded replay. At B=1024 their base-10 logarithms (h=1,d=B) are -670.74183266 and -591.34071163, respectively, the latter being B*E_B(2,h) with the sharper two-clock |K|<|h|b^(B-1). These are conservative bounds on a declared comparison population, not observations of physical randomness. The JS display underflows to zero at B=1024; independent exact-integer log receipt repairs the display without asserting exact zeros.

## NO-06. All-order diagram pairing and joint Gaussian reference theorem (paper proof)

For any uniformly bounded complex coefficients c_(B,n), set

    Z_B=B^-1/2 sum_n c_(B,n) chi_n(s),
    v_B=B^-1 sum_n |c_(B,n)|^2.

Take fixed nonnegative integers r,s' (s' is moment order, not seed), L=r+s'. Expand E Z_B^r conjugate(Z_B)^s' into chronological exponent diagrams. The terms with nonzero signed integer K from NO-05 have total absolute bound <= ||c||_infty^L B^(L/2) E_B(L,h); this tends to zero exponentially for the chosen sufficiently massive bank. The K=0 diagrams require an actual combinatorial argument; do not replace every zero sum by a Wick pairing.

Sort the L exponents with multiplicity and split into clusters at adjacent gaps greater than g=ceil(log_b(2L)), for L>=1. At each gap the signed lower sum has magnitude < b^(first upper exponent) while the upper sum is divisible by that power. If their total is zero, both sums vanish. By repeated splitting every cluster has zero signed sum. Every cluster has >=2 entries. A cluster of two is one positive and one negative entry at exactly the same exponent. If the positive and negative multisets do not match, at least one cluster has >=3 entries. There are then at most floor((L-1)/2) clusters. For fixed L each cluster has bounded span <=(L-1)g, so such ordered signed tuples number O_L(B^floor((L-1)/2)): choose cluster anchors and then bounded offsets, signs and assignments. Their normalized contribution is O_(L,||c||)(B^-1/2) for odd L and O(B^-1) for even L. Exact nonpairing controls exist, e.g. sixteen b^0 equals b^1, and 16 b^0+b^2=17 b^1; they are not deleted by assuming Gaussianity.

If r=s'=k, the matched-multiset contribution is k! v_B^k+O_(k,||c||)(1/B). To see this, ordered positive indices with all distinct have k! negative permutations; the tuples with repetitions are O_k(B^(k-1)) and their multiplicity error is bounded by k!. If r!=s' there is no matched contribution. Thus for fixed orders, whenever v_B->v, all mixed moments tend to those of the centered proper complex Gaussian of variance E|Z|^2=v (including the degenerate zero case). The Gaussian is moment-determinate: real projections have Gaussian moments, with the exponential-moment criterion/Carleman condition, and tightness follows from the second moment bound. Moment convergence gives weak convergence; or apply the ordinary real method of moments to every real projection. This proof is uniform in the bounded coefficient tapes and the three reference laws.

Now use the *same* seed in both arms,

    X_B=B^-1/2 sum_n a_n chi_n(s),
    Y_B=B^-1/2 sum_n chi_n(s).

Their separate limit laws are standard proper complex Gaussian for ANY unimodular a_n, including a perfectly locked hostile tape. Along any subsequence with W_B(0)->w, apply the preceding proof to every complex linear combination c_n=u a_n+v. Its variance is |u|^2+|v|^2+2 Re(u conjugate(v) w). Real projections exhaust the joint real vector, so the Cramer-Wold theorem gives joint convergence to a centered proper complex Gaussian pair with covariance matrix

    [[1,w],[conjugate(w),1]].

In particular the two reference arms are asymptotically independent iff the actual selected W_B(0)->0. The joint statement is crucial. Marginal Gaussianity, even at all orders, is not source-specific evidence of normality. This is an exact all-order reference Feynman diagram derivation with paid nonpairing and modular alias errors; the off-diagonal *origin-to-source* covariance is the selected quantity, not assumed zero by a Gaussian approximation. At a locked tape the joint Gaussian can be degenerate (w=1) even though both marginals are standard.

## NO-07. Exact origin projection, optimal uniform reconstruction and a robust selected pairing (paper proof)

Under the unrestricted uniform seed law, if M>|h| b^(B-1) then chi_n are distinct orthonormal characters: the difference after removing b^(B+1) is a nonzero integer of magnitude <=|h|b^(B-1)<M. Therefore

    E_uniform X_B conjugate(Y_B)=W_B(0),
    E_uniform |X_B|^2=E_uniform |Y_B|^2=1.

The reference is independent of the source coefficient tape, but the two arms share the same seed. Independently resampling seeds would discard the selected cross pairing. For either allowed law, keep diagonal n=l and bound the offdiagonal terms by N-NONRES with the sharper two-clock |K|<=|h|b^(B-1). Then

    |E X_B conjugate(Y_B)-W_B(0)|
        <= (B-1)4^m |h| b^(B-1)/M.

This is a genuinely small finite reference error even when every chosen prime is defective, but the cross moment is not itself shown small. Marginal means vanish asymptotically by NO-06; call this the cross moment at finite B, not centered covariance without paying means. The open origin information survives in a correlation of individually mixed reference observables. It must not be declared absent because each marginal looks thermal.

The exact origin reproducer in the unrestricted law is K_B(s)=sum_n conjugate(chi_n(s)), with

    E W_B(s) K_B(s)=W_B(0),  ||K_B||_2^2=B.

In the span of these B characters this is the unique minimum-L2 linear reconstruction kernel valid for ALL coefficient tapes. Indeed any F with E W_B(s)F(s)=W_B(0) for all choices |a_n|=1 must satisfy E chi_n F=1 separately (vary one phase); Bessel gives ||F||_2^2>=B. More generally a uniform absolute reconstruction error <=epsilon<1 forces B^-1 sum_n|1-E chi_n F|<=epsilon by aligning the a_n to these errors; Bessel and Cauchy-Schwarz give ||F||_2>=sqrt(B)(1-epsilon). This rules out a bounded-L2 generic averaging argument for origin recovery, not a clever source-specific estimator. On the full bank the actual zero seed is one of M states; uniformizing it would erase the selected signal by orthogonality. The coherent open projection has exactly the cost that the ordinary reference average omits.

Numerical diagnostics: the literal raw h=1 W_B(0) has magnitude 0.0141268474 at B=1024. A hostile moving rational seed -R_N/b^N with the same forcing locks the raw phase near zero, giving 0.99999999999995 in the same shell (floating). That control is not asserted to lie in this bank or preserve all terminal invariants; OR-03 and APX give stronger same-envelope comparisons when needed. Both coefficient tapes satisfy the same marginal Gaussian theorem. Neither the small finite selected value nor the enormous reference suppression proves an asymptotic selected bound. The new cross criterion is a precise discriminating probe.
