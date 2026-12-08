# How far can a recurring Fourier defect hide from a causal digit observer?

Fix the radix b=16 and write e(t)=exp(2πit). A causal observer of memory k sees the last k consecutive digits before predicting the next digit. Two stationary examples below have a large primitive Fourier coefficient. They give different, exactly computable answers to the question of how much information crosses a temporal cut.

## An ergodic example at every memory depth

Choose m≥1 and 0<δ<1. Run m independent, stationary chains on the digits. A chain repeats its last digit with probability 1−δ and otherwise draws a uniform digit. Interleave the chains cyclically, so the current digit selects the digit m places later using the transition table

    K(i,j) = (1−δ)1[i=j] + δ/b.

The last m digits form a stationary Markov chain with uniform stationary law on the bᵐ states. From any initial m-word every terminal m-word has positive probability after m steps. This proves ergodicity and full support. Write X=Σ_{j≥0}D_j b^(−j−1), T(x)={bx}, and c_h=E e(hX).

**One strong native character at an arbitrarily deep memory threshold.** Set h=bᵐ−1. This is radix-primitive and e(hX)=e(TᵐX−X). The two compared digits at each place agree on a copy transition. On a fresh transition they are independent uniform digits U,V. Since E|U−V|=(b²−1)/(3b), the triangle inequality for the digit expansions gives

    E|TᵐX−X| ≤ δ (b+1)/(3b),
    Re c_h ≥ 1 − 2πδ (b+1)/(3b).

The second line uses 1−cos(2πy)≤2π|y|. For δ=1/64 the lower bound exceeds 0.965 for every m. Every consecutive m-word is exactly uniform. Thus every conditional digit table with fewer than m previous consecutive digits is uniform and its optimal mean log gain over the uniform model is zero. With m previous digits the optimal table is K. The gain per digit in bits is exactly

    d = log₂ b − H₂(K(i,·)) > 0.

The m-digit observer only needs the oldest of those m digits for the current prediction. The threshold concerns consecutive past windows. An observer with a lag-m input can access that one digit directly. This proves that logarithmic growth in |h| of a guaranteed consecutive prediction depth can be necessary, even at a fixed large signal amplitude. It holds for a family of ergodic circle laws, with a different law and frequency for each m.

**Exactly how much information straddles a cut.** Give the observer adjacent windows of L past and L future digits. The mutual information in bits between the two windows is

    I_L = d · min(m, max(0, 2L−m)).

Each chain with digits in both windows contributes the mutual information between its final past and first future digits. These digits are consecutive within that chain. By the Markov property the remaining past and future digits add zero conditional information once those two have been retained. Each such pair contributes d. Different chains are independent. If L≥m, every chain crosses the cut. If L<m, each window touches L consecutive residue classes modulo m and the overlap is max(0,2L−m). This proves the formula. The total information across even an infinite cut is m d. The same d also equals the entire long-run per-digit coding gain of the correct predictor. These have different units, bits across a cut and bits per digit respectively. The iid biased-digit example in [the observer theorem](CAUSAL_MODE_OBSERVER.md) instead has zero information across every cut and positive gain over the uniform predictor.

## A stationary family with genuinely unbounded cut information

A single stationary model can have a nonzero character and I_L→∞. Draw one hidden label Z. With probability 3/4 choose the iid biased digit law (1−a)Uniform+aδ₀ with a=3/4. Otherwise choose m≥1 with conditional probability 1/[m(m+1)] and use the copy chain above with δ=1/64. The label has finite entropy, since Σ(log m)/m² converges. For the iid component Re c₁≥a cos(2π/b) by its independent leading digit. For the whole mixture Re c₁≥(3/4)a cos(2π/b)−1/4>0.26. All components give every finite word positive probability.

The chain rule bounds I(past;future) below by the conditional mutual information given Z minus H(Z). For each finite m the conditional value increases to m d. The weighted sum diverges since Σ m/[m(m+1)] diverges. Monotone convergence gives I_L→∞. The global label mixture is stationary and nonergodic. A trajectory sampled conditionally on its label has finite excess entropy. Counting conditional uncertainty over the stationary ensemble and measuring the limiting frequencies on one typical trajectory answer distinct questions. This construction shows exactly what extra model structure can produce divergence.

## All the way along one native residue class

For any invariant circle law μ, h=r+bk with 1≤r<b, define the complex measure ν_r on the future coordinate by ν_r(A)=∫1_A(Tx)e(rx)dμ(x). Then ν̂_r(k)=μ̂(r+bk), using the plus-sign convention throughout. In conditional predecessor coordinates p(j|t)=Pr(floor(bX)=j | TX=t), its density with respect to μ(dt) is e(rt/b)Σ_j p(j|t)e(rj/b). The observer's branch imbalance therefore has a full Fourier series of its own.

**If one μ̂(r+bk) is nonzero, the sum of |μ̂(r+bj)|² over all integer j diverges.** Indeed the Lebesgue decomposition μ=μ_ac+μ_s is invariant component by component. T maps null sets to null sets and its inverse image of any null set is null. An invariant absolutely continuous density has Fourier coefficients unchanged by multiplying the index by b, so the Riemann–Lebesgue lemma makes every nonconstant coefficient vanish. Thus μ_ac is a multiple of Haar measure and contributes zero to ν_r (uniform predecessor). The remaining complex measure ν_r is supported on the null image under T of a support of μ_s of Lebesgue measure zero. A measure with square-summable Fourier coefficients equals an L² density by Parseval and uniqueness of Fourier coefficients. Such a singular measure must vanish. This proves the implication. In particular the divergence already occurs inside the primitive residue class r mod b. This limiting-law statement supplies no growth rate on the original finite BBP shell. [Finite-shell energy theorem](PRIMITIVE_ENERGY.md)

For BBP the comparison h=16ᵐ−1 can also be read as a lag return in the original chronology. At clock n the exact phase is e(16ⁿ⁺ᵐπ−16ⁿπ). The [lag witness theorem](PRIMITIVE_WITNESSES.md) transfers this reading to the two native four-tap registers with error independent of m. Whether the π orbit sustains any such mode remains open. All model constructions in this note are mathematical controls.

[Reproducible cut, memory, and mutation checks](delayed_defects.py) · [Receipt](delayed_defects_receipt.json)
