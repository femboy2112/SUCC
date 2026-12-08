# The free rotor, translation tests and the observer's algebra

Work on the circle of length one with Haar probability. Momentum P=−i∂ has periodic H¹ domain, H=P²/2 has periodic H² domain, and ψ_μ=H^(−1/2)(μ−Haar) is in L² for every circle probability. Removing the homogeneous Fourier mode is essential in defining this inverse. With V_t f(x)=f(x−t) the bounded positive observable O_m=m²[I−(V_(1/m)+V_(−1/m))/2] has multiplier m²[1−cos(2πh/m)]. For each integer m≥2,

    ∬ [m(1−m‖x−y‖)_+−1] dμ(x)dμ(y)
       = ⟨ψ_μ,O_m ψ_μ⟩ = (m²/2)‖(I−V_(1/m))ψ_μ‖².

Indeed the unit-mass periodic triangle has nonzero-mode coefficients m²(1−cos(2πh/m))/(2π²h²), by a convolution of two boxes or the second difference of B₂. The signed shuffle energy instead uses ψ_ν−ψ_ρ and its full squared norm. The same Hilbert inner product gives the polarization cross term. The rotor amplitude is an embedding of a measured law; it is neither assumed normalized nor used with a Born measurement axiom. [Original Bernoulli/tent calculation](../interferentia_ternary_shuffle/BERNOULLI_AND_ACCESS.md)

**How much of the full energy can one tent see?** Let E_prim(μ) be the part of E(μ) on h with m not dividing h. The projection onto these harmonics is I−m⁻¹Σ_(a=0)^(m−1) V_(a/m). Hence

    E_prim(μ) = (1/(2m)) Σ_(a=0)^(m−1) ‖(I−V_(a/m))ψ_μ‖²,
    E(μ) = Σ_(r≥0) m^(−2r) E_prim((T_m^r)_*μ).

The second identity partitions every nonzero h by its exact divisibility by powers of m, valid also when m is composite. For T_m-invariant μ this becomes E_prim=(1−m⁻²)E. Therefore the single signed tent above is squeezed between m²(1−cos(2π/m))(1−m⁻²)E and 2m²(1−m⁻²)E. In particular it detects the entire limiting occupation bias at radix 16 with explicit constants. A generic noninvariant law can be invisible to the same tent, for example uniform mass on the m-grid. This is why invariance of the selected physical limit matters for the TARGET PS observable. “Primitive” here means m∤h; for composite m it includes some h with gcd(h,m)>1.

**Three evolutions in this calculation.** A measurable map T acts on observation laws by pushforward and on bounded tests by composition: ∫f d(T_*μ)=∫(f∘T)dμ. For multiplication by b on the Haar circle, U_b f(x)=f(bx) is an isometry, and ψ_(T_b)_*μ = b U_b* ψ_μ (verified coefficient by coefficient). This is a nonunitary reindexing on the projected amplitude. The rotor Schrödinger group exp(−itH) preserves its norm. On the independent innovation-coordinate space, M_c f(i)=exp(2πici)f(i), c an integer, satisfies [P,M_c]=2πc M_c on periodic H¹; its action supplies the orthogonal frequencies in the [finite Bessel calculation](AMPLIFIED_DEFECT.md). Constant test expectations, angular frequencies, and temporal frequencies are distinct measurements. The [temporal spectrum](TEMPORAL_ROTOR.md) shows in which one a persistent digit bias necessarily leaves an atom.
