# The original entropy deficit is exactly the information shared by two normal streams

Use the [sparse dyadic row program](SPARSE_NORMALIZATION.md), writing Z=Σₖ16^(−k−10J(k))p(k)ξₖ for the positive correction. The changed BBP endpoint is π−Z and re-injection adds Z. The same binary gate tape specifies both. Independently drawn copies would describe a different computation.

**Theorem.** Fix a real α, and use the gate spacing J/d_J→∞. For almost every gate tape all non-diagonal Fourier modes of the paired radix orbit of (α−Z,Z) tend to zero. The diagonal modes are exactly those of α at *every finite length*. In particular both components are hexadecimal normal. Every limiting law of the two streams is determined by the corresponding limiting law of the original orbit. Base-16 normality of α is equivalent to joint uniformity of the two streams on the torus.

For a,b∈ℤ we have the pointwise identity

    e(16ⁿ[a(α−Z)+bZ]) = e(16ⁿ[aα+(b−a)Z]),     e(x)=exp(2πix).

When a=b the Z term disappears. Otherwise the sparse normalization proof applies to the nonzero harmonic b−a with fixed bounded clock factor e(16ⁿaα); this has modulus one, so the integral estimate and finite-memory variance bound are unchanged. Equivalently apply the proof to the multiplier −(b−a) with baseline −aα/(b−a). Countably many pairs can be imposed on one tape.

Along any subsequence on which the genuine phase has limiting distribution μ, the joint limit is

    sample s from μ and r independently from uniform circle measure,
    report (s−r mod 1, r).

Its Fourier coefficients are exactly those just computed, which determine the measure on the compact torus. The limiting coordinates need not be independent; their sum has precisely the original law. This is a theorem about chronological empirical measures of a fixed successful program. The independent variables in this display represent its limiting measure. The two source computations use the *same* mask at every clock. Each fixed α permits a computable deterministic tape with the same conclusion when α is computable: apply the finite annulus minimization of [the effective selection proof](COMPUTABLE_MASK.md) to the first finitely many rational-multiple baselines at each stage, assigning summable positive weights. Bounded tails and convergence of the expected score for each fixed test give convergence for all of them. Tests and approximate finite minimizations are computable. No π digit distribution hypothesis enters.

## The rate paid for losing the pairing

Any prefix empirical limit μ for the radix-16 map T is invariant by endpoint telescoping. Let h(μ) be its entropy rate in bits per clock, using the canonical hexadecimal partition; successive digit words generate the Borel sigma-field. Along the corresponding limit of the twin and correction, each marginal has entropy four. Their **joint** entropy rate is h(μ)+4. To see this, the torus map (s,r)↦(s−r,r) has inverse (x,r)↦(x+r,r) and commutes with multiplication by 16. It carries the product system above to the observed joint system. Entropy is invariant under this conjugacy; the independent factor r adds four bits. Each marginal digit boundary in the pair has zero mass, as both marginals are Haar. The canonical digit entropies of μ are defined on μ itself, allowing an atom at zero.

The boundary carry costs at most one bit, even for a finite word. Put M=16ᴸ. In the limiting law write s=(A+V)/M and r=(B+U)/M with integer word indices A,B and 0≤U,V<1. Because r is independently uniform, B is a uniform word independent of (A,V,U), and U is uniform on [0,1). The word of s−r on the circle is A−B−C modulo M, where C=1 if U>V and zero otherwise. Conditional on B, its entropy is H((A−C) mod M). Its marginal is uniform. Since either of A and (A−C) mod M is recovered from the other and the single carry C,

    | I(twin word ; correction word) − [4L−H(original word)] | ≤ 1 bit.

This also handles an original atom exactly on a word boundary by using half-open digit intervals.

It follows that the mutual information rate of the two marginal digit streams in this stationary limiting law is exactly

    lim_{L→∞} I(twin word of length L ; correction word of length L)/L = 4−h(μ).

Here the empirical subsequence limit is taken *before* the stationary word-length limit. Conditional on α being nonnormal, some invariant empirical limit differs from Haar and has entropy strictly less than four. Indeed if h=4 then subadditivity of word entropy forces every finite word uniform. Thus for α=π, nonnormality is **equivalent** to positive-rate information shared by the paired streams in some limiting law of this construction. The entropy identity and the independently normal marginals have been proved. An upper bound forcing that mutual information rate to vanish on every original-source limit remains open. This gives an explicit pair for the earlier [information-rate obstruction](../ordinal_carrier/README.md).

A finite reading also distinguishes a persistent bias. If a genuine h-mode has magnitude at least η>0 on a sequence of windows, use L-digit bins of width 16⁻ᴸ with 4π|h|16⁻ᴸ≤η/2 and 16ᴸ>|h|. Replacing x and r by the lower endpoints of their bins changes the diagonal character by at most η/2. Its exact uniform-grid mean is zero. On those same windows the paired distribution has total variation distance at least η/4 from the uniform product. Along limiting prefix windows the marginal word distributions are uniform, so this deviation concerns the pairing itself. [Exact common-mask identities and stationary join controls](paired_streams.py)
