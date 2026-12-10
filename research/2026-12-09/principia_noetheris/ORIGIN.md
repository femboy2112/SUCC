# NO-08–09. Primordial interaction order and noise-calibrated selected information

Use the actual full old bank P_B, terminal forbidden roots f_p and NO-05–07. Fix h!=0 and large B>|h|. The bank comparison is active from B onward and has alternative prebirth histories. No changes to the zero seed or source. The statements below distinguish the hard origin boundary from its comparison priors.

## NO-08. The full-prime-order admission vertex (paper proof)

For each p take a distinct selection variable z_p in [0,1]. Let nu_p be uniform on all p residues, or, in the calibrated experiment, uniform on the p-1 residues excluding f_p. In either case the actual allowed zero coordinate is included. Form the product law of

    nu_p(z_p)=(1-z_p)nu_p+z_p delta_0,
    G(z)=E_(product nu_p(z_p)) W_B(s).

At z=1 this is exactly the distinguished W_B(0), not a reference limit. At z=0 it is the unselected comparison law. This is a different expansion point from OR-06's derivative near the hard origin t=0. In the unrestricted law every frequency h b^n is a unit at every bank prime, so its expectation at a site is exactly z_p. Hence

    G(z)=W_B(0) prod_(p in P_B) z_p.

ALL proper subset coefficients vanish exactly and the full mixed derivative at the unselected point equals W_B(0). A finite order local-defect perturbation about the unselected vacuum cannot see this boundary amplitude. This is an exact interaction selection rule for the declared product coordinates, not a claim about every conceivable Feynman expansion.

In the terminal-calibrated law the local expectation is

    z_p-(1-z_p) e(h b^n f_p/p)/(p-1).

Thus G is a multilinear polynomial with coefficient for S subset P_B equal to

    C_S=B^-1 sum_n a_n
          prod_(p in S)(1+e(h b^n f_p/p)/(p-1))
          prod_(p notin S)(-e(h b^n f_p/p)/(p-1)).

This is the explicit source-authenticated all-order boundary vertex: the phases f_p are the actual retarded first-birth and subsequent lane pulses of OR-03. The full coefficient is the mixed derivative in all z_p at zero. Since p>B and m=O(B/log B),

    |C_P-W_B(0)| <= prod_p(1+1/(p-1))-1=O(1/log B),
    sum_(S proper subset P)|C_S|
      <= prod_p(1+2/(p-1))-prod_p(1+1/(p-1))=O(1/log B).

The first inequality follows by expanding the product of 1 plus the small complex term; the second by triangle and expanding the absolute-product bound. Moreover, for fixed 0<epsilon<1, the sum of absolute values of all coefficients with |S|<=(1-epsilon)m is at most

    2^m prod_p(1+1/(p-1)) (p_min-1)^(-epsilon m)
      = exp(-(5 epsilon+o(1))B)   (as an upper bound).

The last estimate uses the full bank's count and p_min>=B+1; a stronger rate is possible with a larger lower bound on p_min. This is an all-order small proper-vertex leakage theorem despite the exact terminal-unit restriction. It identifies the signed, fully coupled primordial term. It does NOT show that the remaining full coefficient tends to zero. For an arbitrary hostile coefficient tape, the same structural estimates hold and C_P can be near one.

Equivalent Hilbert statement. Under the product nu_p at z=0 write E_p for averaging one coordinate, all others fixed. These are commuting orthogonal conditional projections on L2. Let P_full=prod_p(I-E_p), the full-coordinate interaction projection. In the unrestricted law P_full W=W exactly; its squared norm is 1/B by NO-07. Under terminal-only calibration, each |E_p W|<=1/(p-1), by the local character formula. Orthogonal decomposition by subsets or the union bound for commuting orthogonal projections gives

    ||W-P_full W||_2^2 <= sum_p ||E_p W||_2^2
       <= m/(p_min-1)^2 = O(1/(B log B)).

By NO-07 and N-FREQ (or direct diagonal expansion), ||W||_2^2=1/B+O(4^m |h| b^(B-1)/M). So the full interaction contains 1-O(1/log B) of reference power, even with the source-dependent terminal calibration. Evaluation of P_full W at the all-zero coordinates is exactly C_P; local differences delta_0-E_p produce the derivative above. The norm is small, but point evaluation is not a bounded functional uniformly over this growing reference space; NO-07 gives the sharp reconstruction cost on the lacunary span. This explains why an apparently weak field in average power need not have a weak selected origin amplitude.

## NO-09. Noise-calibrated mutual information at the origin/field interface (paper proof)

The joint Gaussian theorem NO-06 gives a robust information-theoretic instrument. Take the same reference ensemble and same seed for X_B,Y_B, and add independent centered proper complex Gaussian noises of fixed variance sigma^2>0 to the two arms, independent also of the seed. Define

    I_B^sigma = I(X_B+sigma G_1 ; Y_B+sigma G_2),

where G_i have E|G_i|^2=1 and mutual information uses natural logarithms. This is a declared finite-resolution detector, not an assumption that the arithmetic source is random, or a measured physical thermal channel. Noise is essential to the entropy claim: convergence in distribution alone does not imply convergence of discrete or differential entropies.

Then for any of the three reference ensembles on the sufficiently massive bank,

    I_B^sigma =
       -log(1-|W_B(0)|^2/(1+sigma^2)^2)+o(1).             (N-INFO)

Proof: along any subsequence W_B(0)->w, NO-06 gives the joint proper complex Gaussian limit. Convolution by the fixed nondegenerate Gaussian kernel gives pointwise convergence of the smoothed joint and marginal densities, since the translates of the kernel are bounded continuous functions. All densities have a common finite sup bound. On a compact set, f log f converges under dominated convergence (extend 0 log 0=0). For tails, fourth moments are uniformly bounded by NO-06, also after adding noise. The positive part of f log f is bounded by max(0,log sup f) f. For the negative part choose a reference density r(x)=c exp(-|x|^2) with r<=1 (a subprobability is also fine) and use f log(1/f)=f log(1/r)+f log(r/f) <= C(1+|x|^2)f+r/e on f<=1. Uniform fourth moments and the Gaussian tail make the integrated tail arbitrarily small uniformly. Therefore joint and marginal differential entropies converge. The limiting complex covariance has diagonal 1+sigma^2, off-diagonal w; the ordinary proper complex Gaussian entropy formula log((pi e)^d det covariance) yields the displayed limit. Since the compact unit disk contains every W_B(0), the subsequence argument proves N-INFO without assuming convergence of W_B(0).

Consequences: for a fixed nonzero h, vanishing noisy mutual information is equivalent to selected Weyl decay; for every fixed h on all dyadic shells, the inherited 15-times orbit/Weyl/dyadic transfer gives base-16 normality of pi. This is a criterion, not a proof of its premise. A persistent selected amplitude eta forces liminf along that witnessing subsequence at least -log(1-eta^2/(1+sigma^2)^2). Even when both reference arms are separately Gaussian and have the same local variance, the joint detector distinguishes the locked reference covariance from actual cancellation. In the limit |w|=1, independent detector noise keeps the information finite. At sigma=0 no entropy-continuity conclusion is asserted; exact continuous-valued summaries of finite seeds can encode much more than their limiting covariance.

## Next signed gate

The best next target is no longer marginal dephasing, a lower-order Taylor expansion, or a source-independent Ward identity. Prove decay of the actual full-order C_P with the original retarded f_p and coefficient tape, or a bound on the common-seed X/Y cross pairing (equivalently N-INFO) that uses more than generic unit-modulus coefficients. An admissible proposed approximation must retain the literal root, the source pulse signs, the conductor filtration and both phase quadratures; it must beat the coherent same-forcing lock and survive an independent phase-reference/seed control. Do not insert a prior on the actual seed or infer independence from the two separate Gaussian marginals. Source-specific estimates on the old-charge signed interactions, rather than positive geometry or reference power, remain OPEN. No physical QED/QCD/GR, pi normality, or RH proof.
