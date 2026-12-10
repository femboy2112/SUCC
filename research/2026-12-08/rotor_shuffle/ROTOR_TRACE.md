# Which Hamiltonian has trace ζ(2)?

Use normalized Haar measure and e_h(x)=exp(2πihx) for x mod 1. The periodic operator H=−∂ₓ²/2 has Sobolev domain H², a one-dimensional constant kernel, and eigenvalues 2π²h². Write C for its inverse on the nonconstant subspace, extended by zero on constants. C is positive trace class. Its continuous convolution kernel is b(x)=B₂({x}) by its Fourier coefficients. In particular Tr C=b(0)=ζ(2)/π²=1/6. For this normalization the rational number also equals |6|₂|6|₃, using |p|ₚ=1/p. The kernel is unchanged by choosing real sine and cosine coordinates instead of the complex frequencies. [Bernoulli Fourier series](https://dlmf.nist.gov/24.8) · [Zeta values](https://dlmf.nist.gov/25.6)

## The ordinary trace with every positive integer present exactly once

On an angle θ mod 2π put N=−i∂θ, so K=N² measures kinetic energy in units of the first nonzero level. The unitary angular reparametrization sends H to 2π²K. Its change of variable alone preserves the trace; measuring energy in the new unit accounts for the factor. The positive-momentum subspace has basis exp(ihθ), h≥1. Exactly

    Tr_(h>0) K⁻¹ = ζ(2),     Tr′ K⁻¹ = 2ζ(2).

There is also a real model with no choice of clockwise orientation. Odd parity about the origin restricts K to the Dirichlet Laplacian on the half-circle (0,π), with eigenstates sin(hθ), h≥1. Its full inverse trace is ζ(2). Its Green diagonal is θ(π−θ)/π; integration gives π²/6 directly. Restoring physical units H_phys=ℏ²N²/(2I) multiplies the positive-sector inverse trace by 2I/ℏ². These conventions name which operator, energy scale and multiplicity are being measured.

The spectral zeta of the original H is

    Z_H(s) = Tr′ H^(−s) = 2(2π²)^(−s) ζ(2s),  Re s>1/2.

Meromorphic continuation and Riemann reflection pair s with 1/2−s. Thus *within this one rotor family* the ordinary inverse trace at 1 and the continued half-power trace at −1/2 satisfy

    Tr C = −Z_H(−1/2)/(√2π) = −2ζ(−1).

The negative-order evaluation uses continuation. In angular units the cutoff Tr′(|N| exp(−t|N|))=2 exp(−t)/(1−exp(−t))² equals 2/t²−1/6+O(t²); its additive-clock finite part supplies the same opposite sign. Heat evolution supplies an ordinary positive-time alternative: ∫₀^∞ Tr′ exp(−tH) dt = Tr C by termwise integration of nonnegative functions. The Fredholm determinant also retains the normalization: det(I+zC)=[sinh(√(z/2))/√(z/2)]², by the Euler product, and its logarithmic derivative at zero equals 1/6. On positive angular momenta the corresponding determinant is sinh(π√z)/(π√z), with derivative ζ(2). [Functional equation](https://dlmf.nist.gov/25.4) · [Infinite products](https://dlmf.nist.gov/4.36)

## The reciprocal-square measure after deleting the 2 and 3 factors

In the positive angular-momentum sector, projecting onto modes prime to p removes the proportion p⁻² of Tr K⁻¹. Projections for distinct primes commute. The [uniqueness of the 2,3 square normalization in #759](https://github.com/femboy2112/SUCC/blob/fbd789f2f304a63a48b999a92e6991bf0cec1c5f/research/2026-12-08/basel_two_three/BASEL_NORMALIZATION.md) gives a trace of (π/3)². There is a spatial realization without Euler multiplication. On all integer angular frequencies use (6N+1)², equivalently a covariant derivative with boundary twist exp(2πi/6) and energy scale 36. The absolute values of 6n+1 for n∈ℤ visit every positive integer coprime to 6 once. Its inverse is defined on the whole space, including the n=0 state of energy one, and

    Tr (6N+1)⁻² = π²/[36 sin²(π/6)] = π²/9.

The csc² sum follows by differentiating the classical cotangent partial fractions. The analogous single-shift realization covers all positive reduced residues only when the units modulo q are exhausted by a pair ±r (with the two signs distinct); among integers q≥3 this gives 3,4,6. For q=8 two inequivalent pairs are required. At q=9 there are three. A twist identity over the integers does not identify an individual zero-seeded BBP phase. [Trigonometric partial fractions](https://dlmf.nist.gov/4.22)

## Where the trace meets the selected scalar

For a real signed finite measure σ with mass zero, let ψ_σ=C^(1/2)σ in L², defined by its nonconstant Fourier coefficients. Then ‖ψ_σ‖²=∬b(x−y)dσ(x)dσ(y). Finite measures have bounded Fourier coefficients, which ensures convergence. The trace is the squared norm of the amplitude of a single point relative to Haar. For an empirical mixture the quadratic form also contains all its off-diagonal amplitudes. For the [actual scalar shuffle](https://github.com/femboy2112/SUCC/blob/dea76c7754b8c3da4869f2fd80805b5ef2457fe0/research/2026-12-08/interferentia_ternary_shuffle/SCALAR_SHUFFLE.md) σ is the difference between the two equally weighted readouts {16X_k} and {16X_k+10I_k}. The [finite observation theorem](ROTOR_SAMPLE_TRACE.md) gives the exact trace unresolved by any finite set of these readings, plus the signed occupation still to be controlled. The scalar equality on the original source remains open.
