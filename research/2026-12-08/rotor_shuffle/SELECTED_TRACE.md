# The scalar shuffle itself is an ordinary trace, with a source-computable pole

For a real finite signed circle measure τ let C_τf(x)=∫f(x−t)dτ(t). It is bounded on L² by the total variation. On angular momentum h it has eigenvalue τ̂(−h) in the positive Fourier convention. H=−∂²/2 on the unit circle and K=H/(2π²) in dimensionless angular units. For real s>1/2,

    Z_(τ,H)(s)=Tr′(C_τ* H^(−s) C_τ)
              =2(2π²)^(−s) A_τ(2s),
    Tr_(h>0)(C_τ* K^(−s) C_τ)=A_τ(2s),
    A_τ(z)=Σ_(h≥1) |τ̂(h)|²/h^z.

These are ordinary basis-independent traces on the specified Hilbert spaces. The complex-s extension uses the same absolutely convergent Fourier series on Re s>1/2. With τ=δ₀, C_τ is the identity, and the positive dimensionless trace at s=1 is literally ζ(2). With the actual signed scalar shuffle, Z_(σ_B,H)(1)=J_B and the positive dimensionless trace is π²J_B. This last operator uses the two source measures as a convolution filter on *every* harmonic. It also explains which spectral reading changes when the source changes. For any finite measure the initial identity at z=2 can equivalently be evaluated at −1 through the [symmetric Hurwitz reflection in #759](https://github.com/femboy2112/SUCC/blob/fbd789f2f304a63a48b999a92e6991bf0cec1c5f/research/2026-12-08/basel_two_three/SPECTRAL_SEAM.md).

If τ is supported on a rational q-grid, the squared amplitudes repeat modulo q. Then A_τ(z)=q^(−z)Σ_(l=1)^q|τ̂(l)|²ζ(z,l/q), with residue d=Σ_x τ({x})² at z=1. This follows from finite character orthogonality. Hence Z_(τ,H) has residue d/(√2 π) at s=1/2. At s=1 its value depends on the angular locations as well as their weights.

## The two actual finite paths have disjoint support, including several amplifications at once

Let P_k=16X_k and Z_k=P_k+10I_k, retaining their unwrapped rational values. For all sufficiently large B the circle readings

    {16^r P_k}, {16^r Z_k},      B≤k<2B,   0≤r≤⌊B/2⌋,

are pairwise distinct. The scale B/2 is a sufficient bank size. The proof uses the binary signature of the actual selected registers and the size of their real orbit, with no prime-distribution hypothesis.

Write V_k=v₂(Y_k)=12k−2 popcount(k)−1. The [source valuation](../opposed_green_reflection/DIAGONAL_DRIFT.md) gives v₂(I_k)=V_k+4. Since V_(k+1)−V_k≥10, X_k=Y_(k+1)−Y_k has order V_k; hence P_k has order V_k+4. The added 10I_k has order V_k+5. Both P_k and Z_k thus have order V_k+4, differing at the *next* order by a nonzero rational. Both are Θ_k+O(k^(3/4)) over the reals, where Θ_k=15·16^k π. All differences of the displayed values have binary valuation at least 12B−O(log B) unless they are zero; their ordinary absolute values are bounded by O(2^(10B)). A nonzero integer would have to exceed the latter bound. Coincidence on the circle would therefore require exact equality on the line.

If k+r differs between two labels, the leading real terms differ by at least a factor 16 and the relative errors are O(poly(B)/16^B) uniformly. If k+r agrees but k differs, the binary valuations 4r+V_k+4 are distinct because V_k−4k is strictly increasing. At the same k and r the difference is 16^r·10I_k≠0. This exhausts the possibilities.

In consequence for σ_B=law_B(P)−law_B(Z), and even τ=Σ_(r=0)^R u_r(T₁₆^r)_*σ_B with arbitrary real coefficients and R≤B/2, the exact finite residue is

    Res_(s=1/2) Z_(τ,H)(s) = √2/(π B) Σ_r u_r².

For a single shuffle this is √2/(πB). Its two finite measures have total variation distance one on every sufficiently late shell (sup-event convention). Their Green distance may still tend to zero: arbitrarily close distinct points are indistinguishable to a bounded-resolution rotor measurement. This pole pins down the microscopic diagonal exactly while leaving its real pair correlations free. At the crossover scale 16^r can amplify small real displacements, as the [two-output calculation](COMPENSATED_CHANNEL.md) quantifies. [Finite spectral and source checks](selected_trace.py)
