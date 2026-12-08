# The continuum curve forced by the integer period scores

Let F_b(P) denote the least [two-clock defect](MIRROR_ENERGY.md) of any uniformly phased periodic tape of least period P. Use the fixed weights 2⁻ᵏ⁻¹ and radix b=16, or any integer b>2. The observer, rival class, weights and normalization are part of the definition. Write A=1−1/(2b) and φ(u)={u}(1−{u}).

## One real curve interpolates and rescales the entire period table

The floor/ceil histogram formula at depth j rewrites as

    F_b(P) = A/P² · sum over j≥1 of (b/2)^j φ(P/b^j).

Integrality makes every term at j≤0 vanish. Shifting the index gives F_b(bP)=F_b(P)/(2b). These two discrete facts determine a *unique continuous function* on the positive reals with the same rescaling and the same values at positive integers:

    G_b(x) = A/x² · sum over all integers j of (b/2)^j φ(x/b^j),
    G_b(bx) = G_b(x)/(2b).

The negative-j tail is bounded by (1/4)Σ(2/b)^ℓ. On a compact positive x interval the large positive-j terms are at most x 2⁻ʲ. Thus the series converges locally uniformly. An index shift proves the rescaling. At every x=P/b^m the equation forces G_b(x)=(2b)^m F_b(P); these positive points are dense. Continuity proves uniqueness. At noninteger x the value is the continuation of the order-P optimum; a physical periodic trajectory still has an integer period.

The forward computational shift P↦bP and the shrinking continuum mesh x↦x+b⁻ᴸ use precisely the same coefficients. Between 1 and b the formula becomes

    G_b(x) = A/x − 1/(2b) + A T_b(x)/x²,
    T_b(x) = Σ_{ℓ≥0} (2/b)^ℓ φ(b^ℓ x),
    T_b(x) = φ(x)+(2/b)T_b(bx).

The 1-periodic T_b is the part encoding smaller and smaller folds. More generally x² G_b(x)/A decomposes globally into T_b(x) and the sum over j≥1; that latter sum is Lipschitz with constant at most one because φ is 1-Lipschitz.

## The forward exponent reappears as an exact Fourier resonance

Use the convention Fourier(T,h)=∫₀¹T(x) exp(−2πihx) dx. Two integrations by parts give Fourier(φ,h)=−1/(2π²h²) for nonzero integral h, and its mean is 1/6. Only ℓ with b^ℓ dividing h can contribute to Fourier(T_b,h). Changing variables over the b^ℓ periods multiplies the basic harmonic coefficient by (2/b)^ℓ. Consequently

    Fourier(T_b,h) = − [1+(2b)+⋯+(2b)^v] / (2π² h²),
    v = max{ℓ≥0 : b^ℓ divides h},        Fourier(T_b,0) = b/[6(b−2)].

This exhibits the shared resonance explicitly: the factor 2b that rescales the optimum when a causal period gains one radix place also weights every permitted harmonic in the continuum fold. At h=b^k the absolute coefficient has order (2/b)^k. The harmonic belongs to the period-budget problem on the comparison family. No Fourier estimate on the distinguished π orbit is assumed.

## A dense set of two-sided cusps

On every compact subset of x>0 the curve is Hölder with exponent α=1−log_b 2. For the oscillatory part split its series at b^L|x−x′|≈1. The first L+1 differences sum to at most |x−x′| Σ_{ℓ≤L}2^ℓ; the remaining tail is O((2/b)^L). Both are O(|x−x′|^α). The positive-j part and the normalization x⁻² are Lipschitz on the compact interval.

Take a terminating radix point x₀>0 with b^m x₀ integral, h=b⁻ᴸ, L>m, and x₀−h>0. Write S(x)=x²G_b(x)/A. Terms j=−ℓ with ℓ≥m vanish at x₀. At x₀+h and x₀−h they **coincide** by evenness of φ, vanish for ℓ≥L and contribute in total

    Σ_{ℓ=m}^{L−1}(2/b)^ℓ (b^(ℓ−L)−b^(2ℓ−2L))
    = [(2b−2)/(2b−1)] (2/b)^L − 2^m h + (2b)^m h²/(2b−1).

All remaining terms change by at most 2^m h, using the preceding Lipschitz bounds. In particular the absolute error after retaining the displayed leading term of S(x₀±h)−S(x₀) is at most 2^(m+1)h+(2b)^m h²/(2b−1). Returning to the normalized curve gives

    G_b(x₀±h)−G_b(x₀) = (1−1/b)h^α/x₀² + O_{b,x₀}(h).

In hexadecimal the coefficient is 15/(16x₀²), and the exponent is 3/4. The two signs have the same leading rise. In fact each such x₀ is a strict local minimum with rise comparable to |h|^α for *every* sufficiently small nonzero h. Choose ℓ=floor(log_b(1/(2|h|))); for small h this exceeds m and s=b^ℓ|h| lies in (1/(2b),1/2]. The single term (2/b)^ℓ φ(s) is at least a positive constant times |h|^α since (2/b)^ℓ=(|h|/s)^α and φ(s) is bounded below on that interval. All the other newly activated terms with ℓ≥m are nonnegative, while all lower-scale terms and the normalization change by O(|h|). The upper Hölder bound gives the other inequality. The extended-real one-sided slopes are consequently −∞ from the left and +∞ from the right.

At b=2 the negative-j tail loses its contraction; even the uniquely forced values at x=1±2⁻ᴸ approach G₂(1)+1/2, whereas the forced value at x=1 is G₂(1)=F₂(1)=1/2. The same fixed observation weights admit no continuous binary interpolation with this scaling. This supplies a boundary test on the interpretation as continuum geometry.

**Provenance and scope.** The integer optimum uses Nellore and Ward's balanced cyclic sequences. The continuum extension, resonance formula and two-sided local estimate follow from that optimum and the declared mirror weights. The digit-scaling mechanism differs from time equidistribution of the authentic winding. [Period extremum and underlying construction](MIRROR_ENERGY.md) · [Exact real-rational and finite Fourier checks](continuous_periods.py)
