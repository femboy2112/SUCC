# Principia Luminis · What survives an infinite observer loop?

Research continuation, 10 December 2026. Based on [Circuitus Vacui #852](https://github.com/femboy2112/SUCC/pull/852) at 093f4c8a07ccb5b333a69dde90d3a4c2e75b40dc. The separate developments in [Expansionis](https://github.com/femboy2112/SUCC/blob/5c7f62c99d2c1034536855900080fd30f892c4c9/research/2026-12-10/principia_expansionis/OBSERVATIONAL_GR.md) and [Transportis](https://github.com/femboy2112/SUCC/blob/2246c084cea2b7b847b681bc7af577d391685f89/research/2026-12-10/principia_transportis/CURVATURE.md) motivate the optical question. Their branches have not been merged here.

### The strongest result

The forced register visits every location at every fixed binary depth. An observer can keep reading fresh structure from it, even though an ordinary clock predicts the entire register. The question is what remains when the observer subtracts this predictable contribution.

Let $F_k$ be the forced register and $W_k$ the centered winding of the same BBP rational, both modulo $16^k$. The rounded real output is $F_k-W_k$ modulo $16^k$. The quotient still has a joint law. For **every** stationary subsequential limit of the authentic chronology, with completed digit entropy rate $h$ in bits,

$$
\lim_{k\to\infty}\frac{H_2(W_k)}{k}=4,\qquad
\boxed{\lim_{k\to\infty}\frac{I_2(W_k;F_k)}k=4-h.}
$$

The resolution entropy of the winding is maximal even if the digits have a persistent deficit. The deficit appears in the information the two registers **share**. The first quantity describes larger and larger snapshots after a stationary limit. It is not the time entropy rate of the winding stream. Base-16 normality is equivalent to zero shared-information rate in every such limit. We do not know that rate for the actual source.

![Conditional winding tables for the selected source, a single shared bit, and full lock](clock.svg)

The image fixes a one-digit clock on each row. The middle and right laws both have exactly uniform winding marginals, yet the middle reveals one clock bit and the right reveals all four. The left is a finite BBP sample. [Reproduction and exact data](VALIDATION.md).

### The proposed infinite loop

The observer uses a talisman to sort the carrier, returns the talisman to its original state, pays any net debit from its momentum, and keeps going. We tested the claim that this forces a null residual at the infinite place. The answer depends on the meaning of “null.”

| What the observer can establish | Does it force normality here? |
|---|---|
| Every finite operation can be continued and reversed | No. The compatible lock continues indefinitely. |
| The winding has maximal entropy per unit of resolution | No. L2 proves this for every stationary limit. |
| The internal ray returns each tick, the beam stays open and integrated null focusing is finite | No. The lock meets all three in L5–L6. |
| The forced clock offers no extensive extra predictive saving in the specified online contest | Yes. This is equivalent by L10. |
| The beam recovers the vacuum rate of expansion in the specified calibrated experiment | Yes. L6–L7 give two equivalent readings on one unreset geometry. |
| All limiting relative-clock mixtures extend smoothly in the Hadamard sense on the fixed bridge | Yes, under the chosen encoding in L8–L9. |

The operational conclusion is that the observer needs a way to detect **persistent dependence**. Having ever more hidden structure is compatible with a fully locked output. This is also why the quantum probe retains its entanglement while its accessible joint signal changes.

### Claim ledger and reading order

| Results | Scope and evidence |
|---|---|
| [L1–L3 · Carrier quotient](QUOTIENT.md) | PROVED LOCAL. Clock permutation, exact finite changed-seed lock, sparse seams, entropy identities and one-symbol criterion. |
| [L10–L11 · Maxwell's demon](DEMON.md) | PROVED LOCAL for two predictors and the pathwise regret bound. CONDITIONAL for a physical reservoir law. Neutrality alone fails. |
| [L4–L7 · Einstein, Schrödinger and Heisenberg](OPTICS.md) | PROVED LOCAL for signed covariance pulses, a classical massless Einstein solution, optical recovery and a quantum probe without backreaction. |
| [L8–L9 · The native Einstein–Rosen seam](HORIZON.md) | PROVED LOCAL given PO-07/08 and the Hadamard form. Relative-boost rigidity and tomography in fixed geometry. The map from covariances is an explicit design choice. |
| [L12–L13 · Resource limits](LIMITS.md) | PROVED LOCAL. Finite score bound and normal comparison histories with opposite relative-area outcomes. |
| [L14 · How much sharing can the detector miss?](RESOLUTION.md) | PROVED LOCAL. Two-sided bounds. Exponent $1/9$ is optimal for the chosen weights on compatible tables, with a one-bit falsifier. |
| [L15–L16 · Reacting native geometry](NATIVE.md) | PROVED LOCAL comparison for the radial equation of the existing native model. CONDITIONAL implication for the observer. Bounded relative lag along any cofinal subsequence limits the detector charge. |
| [Executed receipts](VALIDATION.md) | TESTED MODEL and finite exact comparisons. No inference from finite data to an infinite law. |

### What changes when the carrier reacts?

[The radial comparison](NATIVE.md) uses the kinetic function of the existing native Einstein solution. Under its assumptions, an observer carrying persistent bias on a positive-radius ray with sustained detection must fall behind the reference, with the ratio of the reacting scalar to its reference tending to zero. Proving that the observer catches up to even a fixed fraction infinitely often, while retaining this detection law, would therefore suffice. The plane-wave experiment does not establish those assumptions on the native bridge.

### Next verdict-changing estimate

At each fixed $k$, remove the known permutation by sorting the observed clocks into their actual residue classes. Estimate the signed excess of a winding Walsh sign in each class over its **own** unconditional mean. It suffices to prove for every fixed $k$, $j\bmod16^k$ and $1\le s<16^k$ that

$$
\sum_{n\le N}\left(1_{n\equiv j\bmod16^k}-16^{-k}\right)\chi_s(W_k(n))=o(N).
$$

This follows from the L4 criterion in both directions by the finite clock permutation, its bounded endpoint error and Walsh inversion. Only the authentic zero boundary can be used. L1's alternative seed passes all prescribed clock checks over any given finite horizon. A separate physical route would have to derive L11's signed reservoir law or L6's relative recovery from independently specified dynamics. Neither a programmed shift nor a chosen probe proves that input estimate. No proof of normality, physical ER=EPR, quantum gravity or a universal complexity law is claimed.
