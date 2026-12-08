# The temporal zero-frequency atom and an innovation-width BBP tent

Fix any limiting shell law η of the genuine rational registers (X,I) in [TS-06](../interferentia_ternary_shuffle/SCALAR_SHUFFLE.md). The second coordinate is Haar. The map T(X,I)=(16X,I) preserves η. Write ν for the X marginal, C(ν)=Σ_(h≠0) w_h |ν̂(h)|², and w_h=1/(2π²h²). Write v_z for the one-point inverse-rotor amplitude with h-th coefficient √w_h e(hz); exclude h=0. Here e(t)=exp(2πit). The scalar lift and the self-pair Fourier sums use the same sign throughout. Consider the Hilbert-valued variable

    Φ(X,I) = v_(16X+10I) − v_(16X).

The Hilbert space for time evolution is L²(η;ℓ²(ℤ∖{0})). Composition Kf=f∘T is an isometry and P is the orthogonal projection onto its fixed vectors. This extra Hilbert coordinate records clock correlations of the actual angular amplitudes. No Hamiltonian evolution in physical time is assumed. Define the real temporal correlations c(k)=Re⟨Φ,K^kΦ⟩. In this case the complex inner products are real by pairing opposite angular harmonics.

**Atom theorem.** At temporal frequency zero (equivalently at eigenvalue one), the signal has the mass

    α = ||PΦ||²
      = lim_(L→∞) ||L⁻¹ Σ_(j<L) K^j Φ||²
      ≥ (4π²√6/27) C(ν)^(3/2).

If ν is Haar for a genuine limit then c(0)=1/3 and c(k)=0 for every k≥1, so α=0. In fact c(0)=1/3 for every genuine limit, and the Haar case gives exactly 1/(3L) for the block norm squared. Consequently α vanishes exactly on the normal branch of the limiting marginal. These are temporal correlations within a given limiting process. The static signed shuffle energy in TS-07 is ||∫Φ dη||². The constants lie in the invariant subspace, so the temporal atom always dominates that scalar energy. It measures a possibly stronger defect.

For the first equality of limits use the mean ergodic theorem, or observe that averages vanish on each (I−K)f by telescoping and extend to its closed span. For an isometry Fix K*=Fix K, so that span is the orthogonal complement of the fixed vectors. Equivalently c defines a positive-definite bilateral correlation sequence by c(−k)=c(k), and its Fourier measure has mass α at zero by the Fejér averaging identity for the block norm. This copy of frequency zero is in *time*. All angular amplitudes have their constant spatial mode removed.

To prove the lower estimate, let f_h=P e(16hX) in the scalar L² space. Conditional expectation onto the invariant sigma algebra gives |f_h|≤1 and ∫f_h dη=ν̂(h) by invariance. The bounded variable e(10hI) is time invariant, allowing its multiplier to pass through P. Thus

    α=Σ_(h≠0) w_h ∫ |1−e(10hI)|² |f_h|² dη.

For a=|ν̂(h)|>0 remove the near-resonant set ||10hI||<δ, whose mass is 2δ by Haar I. On the complement Cauchy–Schwarz bounds (a−2δ)², for δ≤a/2, by the product of the h-th integral above and

    ∫_δ^(1−δ) [4 sin²(πu)]⁻¹ du = cot(πδ)/(2π) ≤ 1/(2π²δ).

Taking δ=a/6 gives the lower bound 4π²a³/27 for that integral. The weights have total 1/6; Jensen for the powers 2 and 3 completes the proof. For Haar ν, extremality of Haar under T₁₆ gives independent Haar (X,I), as in #758. The L different e(16^(j+1)hX) are orthogonal and the independent difference multiplier has mean squared modulus two, giving the claimed block norm. With arbitrary ν the h-th contribution at zero lag is still 2w_h by Haar I. In that last statement only the pointwise norm |e(16hX)|=1 enters.

## A single moving-width observable on the genuine source

For B≤n<2B−k define u_n=||10I_n||, d_(n,k)=||16X_(n+k)−16X_n||. With k≥1 fixed, the following chronological mean along a subsequence converging to η converges to c(k):

    c_B(k) = (2/B) Σ_n [ (u_n−d_(n,k))₊ − u_n² ].

The missing k endpoints carry O(k/B) cost. Indeed the two paths in the true amplitude differ by 10I_n. Across fixed k the innovation changes by o(1) uniformly on late shells, and X_(n+k)−16^k X_n→0 on the circle. The exact autocorrelation of neighboring amplitudes thus reduces in the limit to 2b(t)−b(t+w)−b(t−w), with w=10I and t=16(16^k−1)X. The periodic quadratic b gives exactly 2[(||w||−||t||)₊−||w||²]. Its signed uniform reference at width u is u², the integral of an unnormalized circular tent of height and radius u≤1/2. This is the same Green second difference as the primitive tent with its width now supplied by each original innovation. All quantities in c_B(k) are rational on the authentic moment path.

**Polynomial lag witness.** Set β=(4π²√6/27) C(ν)^(3/2) when C(ν)>0. Take L=ceil(2/(3β)). Among 1≤k<L there is a lag with c(k)≥β/2. Indeed the length-L Fejér expression for the block norm is

    c(0)/L + (2/L²) Σ_(k=1)^(L−1) (L−k)c(k) ≥ α ≥ β.

With c(0)=1/3 the diagonal is at most β/2; the positive off-diagonal weights sum to (L−1)/L. In fact, for every L≥2/(3β), the fraction by these weights of lags with c(k)≥β/4 has a lower bound depending only on β: their unnormalized weight is at least 3β/4 since each c(k)≤1/3. The ordinary unweighted fraction among 1,…,L is then at least 3β/8, since each lag weight is at most 2/L.

Thus base-16 normality is equivalent to all the upper bounds limsup_B c_B(k)≤0 for fixed k≥1. Normality gives zero limits individually. If a genuine limit has positive C(ν), it gives a strictly positive response at a finite lag selected by the bound. The test needs all fixed lags in principle, yet an angular energy defect of specified size has a lag and height bounded polynomially in that size. The proved criterion does not assume that successive arithmetic states are independent. A positive estimate for the actual innovation-width shoulder remains necessary; a measurement at a few lags cannot supply that proof.

**Controls.** In the static projected lock X=0 with I Haar, the time signal is itself invariant, c(k)=α=1/3 at all lags. For a mixture with independent uniform I and ν=(1−p)Haar+pδ₀, one has C(ν)=p²/6 and α=p/3 by direct temporal decomposition. Positive coefficients can survive after adding arbitrarily much Haar mass. Replacing the time-invariant trick by unconditioned positive angular-frequency repetition would lose the finite-norm calculation above.

[Actual lag probe](temporal_rotor.py) · [Exact enclosures](temporal_rotor_receipt.json). The probe measures the finite signed tent in native time at fixed lags; its signs are allowed to fluctuate before taking a limiting law. The block formula and source thresholds are theorems in the stated domains.

## The complete temporal spectrum of a rational-grid comparison

Let X be uniform on the q-point subgroup for any q≥1 coprime to 16, and take an independent Haar I, still static in time. This is an invariant comparison satisfying the same limiting axioms, with a different real source. Integrating the innovation first leaves 2 times the mean of b(16(16^k−1)X). The latter angle is uniform on the subgroup of size q/gcd(q,16^k−1). The mean of b on an m-grid equals 1/(6m²), by its Fourier series. Consequently, for every integer k≥0,

    c(k)=gcd(q,16^k−1)²/(3q²),
    α=(1/(3q²)) Σ_(d|q) J₂(d)/ord_d(16).

Here J₂(d)=d²∏_(p|d)(1−p⁻²) is the Jordan totient, the number of ordered residue pairs jointly primitive modulo d; set ord₁(16)=1. Classifying all pairs by their common divisor gives t²=Σ_(d|t)J₂(d). The remaining divisibility condition d|16^k−1 is exactly ord_d(16)|k. Its temporal Fourier measure is uniform on the ord_d(16)-th roots of unity. Thus the *whole temporal spectral measure* is a convex combination of these finite combs with weights J₂(d)/q², times the common mass 1/3. Its mass at temporal zero gives the displayed α. At q=37 and 73 the period is nine, and their off-period echoes are respectively 1/(3·37²) and 1/(3·73²). At q=43 the period is seven. These exact comparison laws distinguish clock period, baseline height and temporal spectral weight. They use a uniform grid of real inputs rather than the one selected BBP numerator. The inverse-square factors in the Jordan totient enter through a count of primitive pairs.

## Why the exponent 3/2 is optimal for this observer's axioms

For every real r<3/2 and every proposed constant K>0 there is an invariant (X,I) with I Haar, C(ν)>0 and α<K C(ν)^r. Thus the lower theorem attains the best possible *power* across these observer laws. This is a sharpness statement for the exponent, without claiming the preceding numerical constant is best or that the comparison arises from π.

To see this, choose a strictly positive, nonuniform iid hexadecimal digit distribution β with largest symbol probability b just above 1/16. It induces an ergodic T₁₆-invariant circle law. Set s=−log(b)/log(16), as close to one as desired. Every length-16⁻ᵐ aligned arc has β-mass at most bᵐ; a general small arc of length t is covered by at most two cells of length 16⁻ᵐ when 16⁻ᵐ⁻¹<t≤16⁻ᵐ. Hence its mass is O_β(t^s). The continuous β differs from Haar, so C(β)>0.

Take I uniform. If ||10I||≤p/2, use X with conditional law β; otherwise use Haar, with 0<p<1. The resulting invariant law has ν=(1−p)Haar+pβ and C(ν)=p²C(β). Given i, time ergodicity of both choices projects e(16hX) onto its conditional mean. Consequently α is the integral over the resonant window of the rotor energy of β minus its translate by 10i. At t=||10i|| this energy equals

    2 ∫∫ [(t−||x−y||)₊−t²] dβ(x)dβ(y) ≤ O_β(t^(1+s)).

The equality uses the same signed Bernoulli second difference as the measured lag. The inequality follows from the arc-mass bound. Integrating on the window gives α=O_β(p^(2+s)). For r<3/2 choose s with 2+s>2r, then send p to zero. If the affine moment-coordinate form is desired, lift X=15Y+I by taking conditional uniform mass on the fifteen preimages of X−I under Y↦15Y. The map Y↦16Y+I sends each such fiber bijectively onto the required next fiber because gcd(16,15)=1. This lift preserves the corresponding affine-invariance axiom. Any stronger exponent on the actual zero-seeded orbit would therefore have to use further source information.
