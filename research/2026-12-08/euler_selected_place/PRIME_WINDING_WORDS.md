# Nine-step windings at 37 and 73 recover the chronological carry dynamics

**Source and scope.** Write b=16 and take the literal four-pole forcing r(n), U₀=0, Uₙ=bUₙ₋₁+r(n), xₙ={Uₙ}. Put Iₙ=⌊Uₙ⌋ and cₙ=Iₙ−bIₙ₋₁=⌊b xₙ₋₁+r(n)⌋. The positive tail Tₙ=Σ_{j≥1}b⁻ʲr(n+j) gives zₙ={xₙ+Tₙ}={16ⁿπ/16}, with Tₙ positive, decreasing and O(n⁻²). Eventually 0≤cₙ≤16, since 0<r(n)<1. Everything needed to compute Iₙ modulo a chosen integer uses the rational source and the real floor at each finite clock. This readout differs from reducing Uₙ in a local field. A denominator of Uₙ can itself contain the chosen prime. [Source and tail](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md) · [The winding in the selected pair decoder](https://github.com/femboy2112/SUCC/blob/0fef4c27bd0191354959e0fa30a7808a6897d35f/research/2026-12-08/chronological_tent/SELECTED_NUMERATOR.md)

## A single finite residue and its chronological differences

**Exact transport.** Let s≥1 and choose q>32 dividing bˢ−1. Observe the stream Yₙ=(Iₙ₊ₛ−Iₙ) mod q. Then

    Yₙ = Σ_{j=1}^s b^(s−j)cₙ₊ⱼ mod q,
    Yₙ₊₁−bYₙ = cₙ₊ₛ₊₁−cₙ₊₁ mod q.

The latter residue lifts uniquely to the ordinary signed integer in [−16,16]. The observer reads one winding lag per clock, and s initial carries suffice to reconstruct all subsequent raw carries by addition of these signed differences. Indeed the first identity follows by iterating the raw carry recurrence; the term (bˢ−1)Iₙ vanishes at this modulus. Consecutive word residues give the second identity. The register needed for Iₙ mod q updates as bIₙ₋₁+cₙ mod q. Computing each cₙ still requires the actual source path or an equivalent observer.

Both 37 and 73 have multiplicative order nine for b=16, as direct powering verifies. Either modulus therefore gives the **same signed lag-nine integer innovations**, and both decoders can be cross-checked against one another. The composite 35 also divides 16⁹−1 and works for this transport. For the smaller divisor 19, the signed differences 9 and −10 have the same residue. The sufficient uniqueness threshold comes directly from the carry alphabet.

## Exact criterion for base-16 normality using one of the primes

On the genuine shell B≤n<2B, let C(B,L;q) be the fraction of the B² ordered pairs of starts with identical L consecutive Y-readings, including the diagonal. Read the next L+s−2 source positions beyond the last shell start when needed. Fix q and s as above, including either (q,s)=(37,9) or (73,9). For each L put M=L+s−1. Then

    π is normal in base 16
      ⇔ limsup_{L→∞} (1/L) log[16^M limsup_{B→∞} C(B,L;q)] = 0.

**A stronger alternative** is obtained by replacing the right side with

    for every L≥1,  lim_{B→∞} C(B,L;q) equals the iid reference in the next section.

This criterion retains the chronological joint law at increasing lengths on one fixed modulus. At fixed L each comparison is an equality of computer-readable finite words. The limit over shell size comes first; at fixed B the diagonal alone gives a floor 1/B. An all-length upper bound on the original weighted carry stream remains open.

**Proof.** First, clocks with cₙ₊₁=16 have zero upper density on doubling shells, for every seed with this forcing. Such a clock requires xₙ≥1−r(n+1)/16. Consequently Tₙ₊₁/16≤zₙ<Tₙ and Tₙ₊₁≤zₙ₊₁<16Tₙ for large n. The next floor(log₁₆B) iterates grow without wrapping as long as n∈[B,2B), because Tₙ=O(B⁻²). Throughout this interval z stays at least its new tail threshold, which decreases, so another 16 cannot occur. There are O(B/log B) such carries on the shell. Every fixed-window limit of the raw carry process is therefore supported on the ordinary 16 digits.

If π is normal, its completed digit stream is generic for iid uniform digits. The seam indicator eₙ=⌊xₙ+Tₙ⌋ can equal one only at zₙ<Tₙ for large n. By equidistribution, the shell density of those clocks tends to zero (first bound by a fixed arc, then shrink it). The completed digit dₙ₊₁=⌊16zₙ⌋ satisfies dₙ₊₁=cₙ₊₁+eₙ₊₁−16eₙ. Thus all fixed raw carry words have the iid limiting frequencies, including on every doubling shell. Projection to the finite observation words gives exactly the claimed iid collisions. In particular, for iid input the equality probability lies between 16^(−M) and 16ˢ·16^(−M). The lower bound keeps the identical raw words. The upper bound follows because any output word and its first s input digits determine its entire M-digit input.

Conversely, failure of normality gives a subsequence of doubling shells with a nonuniform completed phase limit. If all such shells tended to Haar then decomposing an arbitrary prefix into successively halved shells, with a bounded number of endpoint adjustments at each retained scale, would give full prefix equidistribution. Pass to a further subsequence where the empirical raw carry streams have a common weak limit μ on the compact one-sided alphabet. This measure is shift invariant by the two endpoint error and is supported on the 16 digits by the count above. Telescoping the raw recurrence gives

    zₙ = { Σ_{j≥1} 16^(−j)cₙ₊ⱼ }.

This digit-series map is continuous as a map to the circle, even with a raw carry 16. Therefore μ has nonuniform phase image and differs from the uniform iid law. Some fixed j-digit block has entropy Hⱼ<j log16, using natural logarithms. By splitting a length-M word into j-blocks, its Shannon entropy is at most floor(M/j) Hⱼ + j log16. The equality probability of two independent μ-words is at least the exponential of minus their Shannon entropy (Jensen's inequality). Equality of input words implies equality of all output readings. Consequently along that same subsequence 16ᴹ C grows at least as exp(cM−O(j)) for c=log16−Hⱼ/j>0, in the iterated limits. This contradicts either right-side condition. Here the two independent draws simply enumerate ordered pairs from an empirical distribution.

## The reference product and an explicit fourfold asymmetry

In the iid comparison two M-digit words give identical Y-windows precisely when their coordinate differences are periodic with period s over the overlap **and** the initial difference word lies in the modular kernel. Write uᵣ for the s differences and mᵣ for the number of positions congruent to r. Each uᵣ lies in [−15,15]. The number of input-word pairs with those differences is the product over r of (16−|uᵣ|) raised to mᵣ. The iid collision probability is therefore

    16^(−2M) Σ_{u: Σ b^(s−1−r)uᵣ ≡ 0 mod q} ∏_{r=0}^{s−1}(16−|uᵣ|)^mᵣ.

Equivalently apply finite character orthogonality: replace the constrained sum by q⁻¹ Σ_{a mod q} ∏ᵣ Σ_{u=−15}^{15}(16−|u|)^mᵣ exp(2πi a b^(s−1−r)u/q). The source of the factorization is independent input positions in the stated comparison law. A single congruence couples all the factors. The identical-word term is 16^(−M).

For s=9 and M=9k let E_q(k)=16ᴹ times this reference probability minus one. Reversing the names of the nine classes gives

    E_q(k) = Σ_{u≠0: Σ 16ʳuᵣ≡0 mod q} (∏ᵣ(1−|uᵣ|/16))ᵏ.

For both primes, the largest weight is λ=(15/16)³=3375/4096. Exactly 24 patterns achieve it modulo 37 and six modulo 73. All remaining weights are at most η=(14/16)(15/16)=210/256<λ. Hence E₃₇(k)=24λᵏ+O(31⁹ηᵏ), E₇₃(k)=6λᵏ+O(31⁹ηᵏ), and

    lim_{k→∞} E₃₇(k)/E₇₃(k) = 4.

A single nonzero difference cannot lie in the kernel. Two unit differences cannot cancel because the powers of 16 have odd order nine and are distinct. Two larger differences cost at least one factor 14/16 and one 15/16. Three unit differences therefore dominate, provided they occur. For either prime, supports {a,a+3,a+6} modulo nine with all equal signs give six patterns, by 1+16³+16⁶≡0. For 37 there are eighteen more from rotations and sign reversal of −1+16³+16⁷≡0. For 73 the same signed expression has residue 9. Exhaustion requires only the 8·binomial(9,3)=672 signed triples per prime; the complete loop is in the accompanying probe. With four or more nonzero entries the weight is at most (15/16)⁴<η. Three entries with one magnitude at least two also lie below η.

The factor of four measures the *excess* equality probability after the common identical-word contribution has been removed, with a uniform iid source. The uncentered probability ratio tends to one. On the genuine zero seed equality to this product is an unproved assertion at arbitrary lengths. This gives a separate observable for the 37/73 asymmetry; it does not assign this factor to previously studied signed power cancellations.

## A dynamical Euler product with different peripheral pole phases

The same observer benchmark has an actual primitive-orbit Euler product. Let K_q be the finite bank of nonzero signed patterns u appearing in E_q. Cyclic rotation R preserves K_q because multiplication by the unit 16 shifts the weights modulo q and 16⁹≡1. Define the weighted permutation T on functions of these patterns by (Tf)(u)=(1−|u₀|/16)f(Ru). After nine steps T⁹ is diagonal with entries W(u)=∏ᵣ(1−|uᵣ|/16). Consequently **tr(T⁹ᵏ)=E_q(k)**. Each primitive rotation cycle O has length d dividing nine and weight w(O)=∏_{j<d}(1−|(Rʲu)₀|/16) for any u on that cycle. Decomposing the weighted permutation into cycles gives the rational function identity

    det(I−tT)⁻¹ = ∏_{primitive cycles O} (1−t^d w(O))⁻¹.

On a single weighted d-cycle only the identity term and the full cycle survive in the determinant. This proves the product without an analytic continuation. Equivalently its log near zero is Σ_{a≥1} tr(Tᵃ)tᵃ/a. The atoms in this product are primitive signed **rotation cycles for the stated prime observation**, an explicit dynamical interpretation of the Euler form.

Write v=15/16. At the leading pole radius |t|=v^(−1/3), the complete factors are

| Observation modulus | Factors producing poles on the first circle |
| --- | --- |
| 73 | (1−v t³)⁻² |
| 37 | (1−v t³)⁻² (1−v³ t⁹)⁻² |

Indeed the six geometric signed patterns form two length-three cycles (one sign per cycle). The other eighteen leading patterns at 37 form two length-nine cycles. Every remaining cycle has W(u)≤η<v³, so all its poles have strictly larger modulus; no determinant numerator can cancel the displayed poles. Thus 73 has three leading phase angles, all with order two. At 37 the three common angles have order four and the six primitive ninth-root angles have order two. These are literal peripheral poles of an explicitly defined classical transfer, and the differences are observable in its ninth-multiple trace sequence. This product is a derived property of the iid reference comparison; applying the reference block law to the genuine winding is exactly the normality obligation above. No analytic continuation of the Riemann zeta function enters.

**Hostile control.** For any maximum output length L₀, take a cyclic base-16 de Bruijn word of order L₀+s−1, so every input word of that length occurs once per cycle. Its periodic repetition realizes the exact reference output distributions for all L≤L₀ at both primes. The periodic completed amplitude can be used with the original forcing by changing the seed to that amplitude minus π/16. The periodic orbit avoids zero; all sufficiently late raw carries equal its canonical digits. Its long-block entropy rate is zero. Thus every prescribed finite bank, including both complete one-time prime histograms, admits a periodic false positive. This explains why the exact source selection and the order of limits are load-bearing.

[Exact source replay, modular kernel and mutation controls](prime_word_probe.py) · [Finite receipt](prime_word_receipt.json)
