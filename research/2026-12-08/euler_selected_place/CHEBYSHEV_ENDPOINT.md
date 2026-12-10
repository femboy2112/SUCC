# The leading real error of the signed BBP Chebyshev filter

[DA-08 in the concurrent draft #754](https://github.com/femboy2112/SUCC/blob/957a2edd10d1564aaa8ec402e361a5a383130c44/research/2026-12-08/interferentia_dilation_atom/SIGNED_FILTER.md) gives an upper bound for the signed source integral and asks whether cancellation improves its exponential order. Let Q_m(u)=T_m(2u−1), A_m=Q_m(16)=(ρᵐ+ρ⁻ᵐ)/2 with ρ=31+√960. Here T_m denotes the ordinary Chebyshev polynomial. Retain the positive Green density R(t)=(4−2t³−t⁴−t⁵)/(16−t⁸). For the authentic source and the exact DA-08 filter C_{n,m}, the error is

    16ⁿπ/16 − C_{n,m} = (16ⁿ/A_m) I_m,    I_m=∫₀¹ R(t) Q_m(t⁸) dt.

**Asymptotic including the sign.** As m tends to infinity through the integers,
$$
 I_m=(-1)^m\left[2^{-17/4}\Gamma(1/4)\cos(\pi/8)\,m^{-1/4}
                      +O(m^{-1})\right].
$$
The source endpoint gives a polynomial gain relative to the unsigned sup-norm estimate and fixes the eventual sign. It keeps the exponential rate in DA-08 exact for this filter.

Proof. Use y=2 arcsin(t⁴). Then t=sin(y/2)^(1/4), Q_m(t⁸)=(−1)ᵐ cos(my) and the density in y is
$$
 f(y)=\tfrac18 R\big(\sin(y/2)^{1/4}\big)
             \sin(y/2)^{-3/4}\cos(y/2),\qquad 0<y<\pi .
$$
Since R(t)=1/4+O(t³) at zero, f(y)=2^(−17/4)y^(−3/4)+O(1). The remainder after removing the leading power has bounded variation on [0,π]: the convergent Puiseux expansion at zero has a constant term and only positive exponents after it (the first possible positive exponent is 1/4); at π all factors are smooth. Its cosine integral is O(1/m) by integration by parts. Extending the integral of the leading power from π to infinity costs O(1/m) by the Dirichlet estimate. Its Abel-damped Fourier integral gives Γ(1/4) cos(π/8) m^(−1/4), by evaluating the Laplace integral with exponent ε−im and taking ε↓0. This proves the formula and positivity of the leading coefficient.

For any m/n→λ>0 the exact error has exponential rate log 16−λ log ρ per target clock. Hence the threshold λ=(2+log 16)/log ρ for accuracy below the history-grid spacing H_n⁻¹ is necessary and sufficient away from equality **for this family**. The sign eventually brackets each target by filters of adjacent orders. The exponent does not decide the boundary case with arbitrary sublinear changes in m and log H_n=2n+o(n).

The source of the quarter is specific: t⁸ enters the lattice of the native clocks, while the Chebyshev angle near the lower endpoint is asymptotic to 2t⁴. The regular nonzero R(0) becomes an integrable y^(−3/4) density. This account can be tested by changing the leading pole value or the exponent in the native clock.

[Independent rational enclosure](chebyshev_probe.py) · [Receipt](chebyshev_receipt.json)
