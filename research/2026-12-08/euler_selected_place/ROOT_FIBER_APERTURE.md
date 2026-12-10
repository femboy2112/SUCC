# Which real window sees the source on one binary cancellation class?

Fix an exceptional mixed-step bank from [the binary root theorem](MIXED_STEP_PHASE.md). Write e for its base valuation and α for its binary root. Fix j≥1, d=2ʲ and β=16ᵈ. Selecting all n with v₂(L(n))≥e+1+j picks exactly the clock class n≡α mod d. The one-step real map between consecutive selected endpoints is circle multiplication by β. Both the bank and j remain fixed as B increases.

For integer B take all selected clocks in [B,2B). Let μ_B be the empirical probability on their completed endpoints z_n={16ⁿπ/16}. The same test can use the selected rational cofactors v_n of the canonical history. For a probability ν on the circle and an arc width 0<a<1 set

$$
 {\cal E}_a(\nu)=\int_0^1 \big(\nu([u,u+a))-a\big)^2\,du
  =\sum_{k\ne0}\frac{\sin^2(\pi k a)}{\pi^2 k^2}|\widehat\nu(k)|^2 .
$$

Arcs wrap around the circle and endpoints integrate away. The identity is the translated-interval convolution and Parseval. Its kernel in point differences is $(c-\|x-y\|)_+-c^2$ with $c=\min(a,1-a)$, by overlap of arcs or their complements. Hence this energy is continuous for weak convergence. Moving every point by circular distance ≤η changes the energy by at most 2η. On this shell the rational-cofactor replacement costs $O(B^{-2}+H_B^{-1})$, also after selecting a single class. This uses the uniform tail and grid estimate in [Main XXVII](https://github.com/femboy2112/SUCC/blob/a050f794e65363fd52d619068240e853390bd98a/docs/principia/PROOF_SPINE.md).

**Prior results.** GA-01–06 already prove the golden-window criterion on the entire source and identify the mean of its conditional energies across all dyadic state fibers. The present question conditions on the single mixed-difference root and classifies which *rational* instruments suffice on its newly sampled radix. Classical base-power normality gives the qualitative stride transfer. The proof below includes the details for doubling shells and this one selected class. [#540 golden apertures and state fibers](https://github.com/femboy2112/SUCC/blob/a050f794e65363fd52d619068240e853390bd98a/research/2026-11-07/golden_aperture_fejer/THEOREMS.md)

## Sharp aperture test

**Theorem.** For every irrational width a, base-16 normality of π is equivalent to $\mathcal E_a(\mu_B)\to0$ on this one root class. For rational a=u/q in lowest terms (0<u<q), the instrument detects Haar measure among all β-invariant circle laws **if and only if β divides q**. With such a q the same normality equivalence holds on the genuine source. At every q failing the test there is a fixed ergodic non-Haar orbit law whose width-u/q energy is exactly zero. This shows the universal obstruction for that observation protocol. It assigns no such law to π.

Proof. At an irrational width every nonzero frequency has positive weight. At reduced rational width u/q the weights vanish precisely on multiples of q. If β divides q, every k indivisible by β has positive weight. For a β-invariant law, $\widehat\nu(k)=\widehat\nu(\beta k)$. Strip out all β powers to see that energy zero then kills every nonzero coefficient, hence ν is Haar.

Conversely suppose β does not divide q. Let $I_0,I_1,\ldots$ be independent uniform integers in $\{0,\ldots,q-1\}$ and take the circle law of $X=q^{-1}\sum_{l\ge0} I_l\beta^{-l}$. The zeroth coordinate makes it invariant under translation by 1/q, so its width-u/q energy is zero. Multiplication by β combines the old first two digits as $(\beta I_0+I_1)\bmod q$, uniform and independent of the remaining digits. Its law is consequently β-invariant. At frequency q the zeroth factor is one, and the lth factor for l≥1 is the mean of $\exp(2\pi i I_l/\beta^l)$. This finite geometric sum vanishes exactly when βˡ divides q. All factors survive, and their deviations from one have summable absolute values. The product is nonzero, proving a non-Haar law.

The law also occurs on actual orbit histories. Start with a bi-infinite independent sequence $K_n$ of uniform q-residues. Let $J_n=(K_{n+1}-\beta K_n)\bmod q$ in least residues and set $X_n=(K_n+\sum_{l\ge1} J_{n+l-1}\beta^{-l})/q\bmod1$. For each n, $K_n,J_n,J_{n+1},\ldots$ have independent uniform finite-dimensional laws by the triangular bijection on each block. Direct substitution gives $X_{n+1}=\beta X_n\bmod1$. This process is a factor of the Bernoulli shift, hence ergodic, and typical histories realize the constructed law. Choosing such a completed phase on the selected stride can be realized by a changed real seed for the same forcing.

To prove transfer for π, any subsequential weak limit on one fixed residue class is β-invariant, since shifting its arithmetic progression by one place loses at most two endpoints. For the stated detecting widths, energy tending to zero therefore forces Haar on the selected class. A shift by at most d−1 original clocks maps that law to each other class, again at a bounded endpoint cost. Haar is preserved under these advances. The full doubling shells are consequently equidistributed and so are the prefixes, by splitting them into successive half-size shells. This gives base-16 normality. Conversely normality gives Haar on full doubling shells. Any simultaneous limit of the d residue laws averages to Haar, so each law is absolutely continuous with respect to Haar. Each is β-invariant; its Fourier coefficient at k≠0 equals that at βᵐk for every m. Riemann–Lebesgue sends the latter coefficients to zero. Every class therefore converges to Haar and its fixed-width energy tends to zero.

## A real instrument whose width can stay fixed across all these strides

The established SUCC golden aperture $\lambda=(\sqrt 5-1)/2$ works at every fixed d. If m is nearest to kλ with k positive, then $|m^2+mk-k^2|\ge1$ and $|m+k(1+\sqrt5)/2|\le3k$. Factoring the integer gives $\|k\lambda\|\ge1/(3k)$. Since $|\sin(\pi x)|\ge2\|x\|$, the Fourier weight is at least $4/(9\pi^2 k^4)$ at every nonzero k, independent of the selected stride. In contrast the old width 1/16 fails the universal rational test at every d>1. A rational width can also stay macroscopic if its *denominator* is sufficiently divisible. The minimum detecting denominator is β. More generally a finite bank of reduced rational apertures with denominators q₁,…,q_h detects Haar exactly when β divides their least common multiple Q. The joint set of invisible frequencies is Qℤ, and the hostile construction with q=Q applies unchanged. Since β is a power of two, adding odd prime factors to the bank never compensates for missing binary precision. Every fixed finite rational bank becomes blind on sufficiently sparse root classes.

There is an explicit cost if j is allowed to grow. For a shell containing M selected endpoints, advance its residue class by r=0,…,d−1 original ticks. Up to at most 2d omitted or displaced boundary readings, these advances cover the shell once. If d≤B, the full shell's mean $W_B(k)$ therefore satisfies
$$
 |W_B(k)|\le
 \frac{3\pi k^2}{2d}\,\frac{16^{2d}-1}{16^2-1}
        \sqrt{\mathcal E_\lambda(\mu_B)}+O(d/B),
$$
by the fixed-frequency lower weight and the finite geometric sum over frequencies $k16^r$. The factor M/B can be replaced by 1/d at cost O(d/B) using the trivial bound of one for each original mean. For growing d=o(B), $\mathcal E_\lambda(\mu_B)=o(d^2\,16^{-4d})$ on the completed points would suffice. This is a sufficient moving-stride bound. Substituting cofactor energies at that precision requires including their above additive transport error. Neither this moving estimate nor decay on a fixed root fiber is established for π.

## Finite calibration

The fixed bank (1,2) at j=3 selects n≡5 mod 8, independently recovered from its raw mixed difference modulo 128. Four genuine zero-seed cofactor shells tested the golden width using integer enclosures in $\mathbb Q(\sqrt5)$. At B=257 the 32 selected clocks gave energy in [0.004063,0.004064]. The finite hostile control uses β=256, q=16: two uniform digits give exactly zero width-1/16 energy and positive width-1/256 energy. The infinite law's frequency-16 phases have fractional part in [0,1/17], certifying nonvanishing directly. [Probe](root_fiber_probe.py) · [Receipt](root_fiber_receipt.json)
