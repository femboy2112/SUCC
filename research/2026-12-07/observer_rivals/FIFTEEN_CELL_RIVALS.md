# One nonnormal rival survives the entire fifteen-cell observation

Use the genuine completed phase yₙ={16ⁿ⁻¹π} at n≥1. The observer reports only Jₙ=floor(15yₙ). This hard cell label can be read from the original rational packet at every genuine clock: extend its [centered winding prefix](HARMONIC_ESCAPES.md) until its shrinking circle interval belongs to one cell. Irrationality keeps the actual phase off all fifteen boundaries. Keeping only the label has a calculable information cost relative to retaining the packet bytes or the [two interpolation weights](POLYGON_INVERSE.md).

## The exact fiber of an infinite observation

Write sₙ={15yₙ} and dₙ=floor(16sₙ), so yₙ=(Jₙ+sₙ)/15 and sₙ₊₁={16sₙ}. The identity 16≡1 mod 15 gives

    Jₙ₊₁−Jₙ ≡ dₙ mod 15.

Let vₙ be this difference in {0,…,14}. A nonzero v fixes d=v. At a stay, v=0, the missing digit may be 0 or hexadecimal F (15). Take a starting cell J and a whole forward cell record. Every choice of these digits with *no all-F suffix* defines s=Σᵢ≥0 dᵢ16⁻ⁱ⁻¹ and y=(J+s)/15, which reproduces the whole cell record under y↦16y mod 1. Conversely every actual orbit with that record gives just such a choice, by half-open radix extraction. Canonical expansions terminate in zeros. An eventually all-F choice denotes the next radix endpoint and is excluded because its canonical orbit uses the carried expansion; the choice all F from the start would give s=1 outside its starting cell. Every allowed finite prefix for a finite cell transcript can be continued canonically. For a specified infinite record there are 2ᴴ possible digit prefixes over its first L increments with H stays, since after those L positions one can choose zero on every future stay.

Set d=0 at every stay. The resulting orbit reproduces the original record forever and its s expansion omits F. This is a **single** nonnormal circle rival for the entire observation. More generally, grant any finite prefix of genuine digits and do the replacement after it. The new s then has finitely many F digits. On the actual π tape, the all-zero-on-stays rival from the beginning is provably distinct: the 512-digit enclosure detects 33 genuine F choices. For a general source, or after an arbitrarily prescribed later prefix, the explicit rival can coincide with the source if it already made those future choices. If the original is normal, the two are distinct after every finite prefix. Other lifts correspond to a change of the completed initial phase, which can be realized by changing the BBP seed while following the same four-tap forcing. The authenticated zero seed specifies only the original orbit. These are genuine rivals of the stated coarse observer in the unknown-real-phase class.

There is a causal computation of this single rival. Read J₀ and successive cell increments vᵢ, emitting vᵢ itself as the local digit at each tick (including zero on a stay). From the first L increments the lower approximation to the competitor's initial phase is

    (J₀ + Σ_{i=0}^{L−1} vᵢ /16^(i+1))/15.

Its remaining real error is at most (14/225)16⁻ᴸ, since each future vᵢ is at most 14. Thus each new cell both extends the forecast-compatible history and increases the real precision of the *same* competitor. Each approximation is a rational number obtained from the past and one new cell. This effective construction is stronger than a compactness existence argument for this particular rival.

We used the equivalence of hexadecimal normality for y and {15y}. For the forward implication, multiplication by 15 sends Haar to Haar and commutes with the radix map. Conversely any empirical accumulation measure ν for y projects to Haar if {15y} is normal. Then ν≪Haar: for every Haar-null Borel set A its image under multiplication by 15 is null (split into the fifteen linear branches), and ν(A)≤Haar(15A). Invariance under multiplication by 16 equates the Fourier coefficients at h and 16ʳh. Absolute continuity and the Riemann–Lebesgue lemma force all nonzero coefficients to vanish.

## The rival's displacement and the dimension of the hidden continuum

Use time zero locally and let dᵢ be the digit at that time. For the all-zero-on-stays rival just constructed the ordinary, unwrapped displacement at **each** tick is

    yₙ−y′ₙ = Σₖ≥0 1{dₙ₊ₖ=15}16⁻ᵏ⁻¹.

Both phases occupy the same hard cell, while their distance is a future radix tail with digits in {0,1}. If its leading digit is one, the two true phases differ by at least 1/16 inside a cell of width 1/15. Their increasing separation is then almost the full width the observer can hide in one reading.

Let H_L count stays in the first L increments of a fixed infinite record. Its real fiber has Hausdorff dimension

    dim_H fiber = liminf H_L/(4L).

Indeed the 2ᴴᴸ compatible prefix cylinders have width at most 16⁻ᴸ/15. This gives the upper bound on a subsequence approaching the liminf. For a lower bound give the two choices at each stay equal independent weight. Two compatible phase names first differing in position i≥1 differ by at least (15−1)16⁻ⁱ/15, even after summing all later digits. Thus a ball of radius 16⁻ᴸ/2 about a support point meets only its length-L cylinder. Its mass is at most 2⁻ᴴᴸ. For each exponent below the liminf this is a constant times at most the radius to that exponent for all large L, giving the lower bound by the mass distribution principle. Removing the countable eventually-F names preserves the answer. With finite H the fiber is finite and has dimension zero.

## Exactly when the same observer trace also admits a normal lift

The increment record of a normal orbit has the Bernoulli word frequencies of q(0)=1/8 and q(i)=1/16 for 1≤i≤14. This condition on the **entire** increment record is sufficient for a normal lift, too. Independently choose a fair 0/F mark at every stay. For a requested k-digit true word projecting to v with z stays, each matching occurrence of v receives the specified digits with probability 2⁻ᶻ. The assigned coins at positions separated by at least k use disjoint sets, so the variance of its occurrence count through N is O(kN). Chebyshev and Borel–Cantelli on N=t², then interpolation between consecutive squares, give the true word frequency q(v)2⁻ᶻ=16⁻ᵏ almost surely. Countably many words may be enforced at once. Altering finitely many selected marks preserves normality. The generated sequence is canonical almost surely. This is an existence result for every fixed generic visible tape; the all-zero-on-stays rival is deterministic.

Consequently any given record either **already excludes normality** by a visible word-frequency defect, or it admits both verdicts after every finite set of correctly oriented stays. If the visible record has only finitely many stays it fails the frequency test and has a finite fiber. Under the normal image law it has infinitely many and continuum many lifts. This gives the order of quantifiers in which one fixed counterexample survives all future readings. For the finer winding record the source supplies more measurements.

A generic visible tape has H_L/L→1/8, so its fiber has dimension exactly **1/32**. Its normal subset has full conditional probability and dimension 1/32 by the fair-lift argument and the same ball bound. Its nonnormal subset also has dimension 1/32. Use independent F probability p at each stay, with 0<p<1, p≠1/2. Almost surely the overall F-digit frequency is p/8, different from 1/16. Typical length-L cylinder weights are 2 raised to −H_L(H₂(p)+o(1)) by the strong law, where H₂ is binary entropy in bits. For any exponent below H₂(p)/32 there is a positive-mass set on which the corresponding cylinder bound holds uniformly from some level onward (take the countable union over onset levels). The separated balls give a lower bound H₂(p)/32 for the nonnormal subset. Taking p→1/2 gives its full dimension. A zero conditional probability of nonnormality under fair marks coexists with full Hausdorff dimension in the same real fiber.

**What π would have to prove.** For each finite reduced word v with z zero positions, record the binary marks b there in order. For an empirical distribution on k-digit windows let C be the full digit word and V its reduction. The chain rule in bits gives the exact finite budget

    D(P_C || uniform digits) = D(P_V || qᵏ)
                              + Σᵥ P_V(v) D(P_{b|v} || uniform on 2ᶻ).

The two distributions on the right refer to the same physical windows; empty observed words contribute zero. The first records the visible bias and the second the remaining orientation bias. If the actual reduced words have Bernoulli frequencies, π is normal precisely when every such conditional distribution of marks tends to uniform. Under Haar the increments are IID with entropy 31/8 bits per tick, while the hidden orientations cost 1/8 bit per tick. Equivalently, J₁ followed by the entire forward label record leaves one independent fair bit unread at each stay: J₁ is uniform and independent of s₁ under Haar. For an interval of L increments and H stays the exact finite conditional entropy is H bits given that realized label record. A coarse trace can therefore look exactly as a normal one should while a systematic failure at a positive fraction of its unread bits persists.

The [finite probe](fifteen_cell_rivals.py) independently encloses genuine BBP and Machin digits, confirms actual hidden marks, replaces future F digits behind several genuine prefixes, and compares complete hard-label records. A pair of periodic rational lifts proves infinite indistinguishability by returning jointly to the starting states. A radix endpoint control checks the noncanonical all-F candidate. [Receipt](fifteen_cell_rivals_receipt.json)
