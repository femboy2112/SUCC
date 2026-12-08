# Half-steps at the physical BBP radius

Fix `u>0`, `q` odd, and `N=1+α` with `Re α>0`. The physical endpoint has `u=(log 2)/2`, so `z=exp(-u)=1/√2`. The source's [radial coefficient](../interferentia_reflected_half_density/MACHIN_COFACTOR.md) is `v_Y(a)=8 cos(πa/4)-4(1+(-1)^a)`. The original divisibility filter at order `s=-α` reads

$$
D_q F_Y(-\alpha,e^{-u})=\sum_{n\ge1}v_Y(qn)(qn)^\alpha e^{-qun}.
$$

**Exact transform.** Give `λ_q(k)` period eight, with value −4 on 0 and 4, +4 on ±q modulo eight, and zero elsewhere. These are the Fourier coefficients of `v_Y(qn)` in the inverse transform with no prefactor. Then

$$
D_q F_Y(-\alpha,e^{-u})
=\frac{\Gamma(N)}q\sum_{k\in\mathbb Z}\lambda_q(k)
          \left(u+\frac{i\pi k}{4q}\right)^{-N}.
$$

Use the principal logarithm on the right half-plane. To prove the formula periodize `g(x)=x^α exp(-qux)` for x>0, extended by zero for x<=0, on a circle of length eight. The series of translates converges uniformly on a period. Its k-th Fourier coefficient is `Γ(N)(qu+iπk/4)^(-N)/8` by the Laplace integral. These coefficients are absolutely summable because Re N>1. Uniqueness of the continuous Fourier series gives equality everywhere, including at 0. Sum the eight samples against `v_Y(qr)` and multiply by `q^α`. The real even lane coefficients and the factor `q^α q^(-N)=1/q` give the displayed result. Positive half-integers α therefore probe the literal damped field, with the same formula at complex α in the stated half-plane. [Fourier periodization](https://dlmf.nist.gov/1.8.iv), [Gamma integral](https://dlmf.nist.gov/5.9.E1).

**Large real order.** The k=0 term is `-4Γ(N)/(q u^N)`. For either prime let b be the least positive surviving index, `b=3` at 37 and `b=1` at 73. Write `r_j=|u+iπj/(4q)|` and `θ_j=arg(u+iπj/(4q))`. As real N tends to infinity,

$$
\frac{q}{\Gamma(N)}D_q F_Y+4u^{-N}
=8r_b^{-N}\cos(N\theta_b)+O_u(r_4^{-N}).
$$

After the indicated first pair the remaining frequencies start at 4. Bound their sum for N>=2 by `r_4^(2-N) sum_{|k|>=4}|λ_q(k)|/r_k²`. At fixed u the raw filtered ratio `D_37 F_Y / D_73 F_Y` thus tends to **73/37**. The first nonconstant pair oscillates. Taking its magnitude as a pointwise asymptotic would lose the phase. At the physical radius the literal source sum at α=50,000 gives approximately 1.97297297310648 for the raw ratio. The [unit-radius boundary result](SPECTRUM.md) uses a different order of limits.

**Cancellation at every shared frequency.** The scaled difference `73 D_73 F_Y-37 D_37 F_Y` cancels all shared frequencies. Equality of `k/37` and `l/73` forces `k=37h, l=73h`, and `λ_37(37h)=λ_73(73h)=λ_1(h)`. Its first surviving pair has frequency indices ±1/73 in the common units π/4. The next pair has ±4/73. More generally for every odd modulus q,

$$
\sum_{d\mid q}\mu(q/d)\,dD_dF_Y
=\Gamma(N)\sum_{\gcd(k,q)=1}\lambda_q(k)
                 \left(u+\frac{i\pi k}{4q}\right)^{-N}.
$$

Indeed the term from d lands on indices `k=(q/d)j` and `λ_q(k)=λ_d(j)`, since multiplication by the odd unit `q/d` permutes the three specified coefficient classes modulo eight. Thus a frequency k collects the sum of μ(e) over divisors e of both q and k. For `q=37·73=2701` the first surviving pair is ±3/2701. For `q=73^v` it is ±1/q, and for `q=37^v` it is ±3/q at odd v and ±1/q at even v.

**A specific scale for the phrase “longer chain.”** Relative to its initial geometric envelope, the first pair has attenuation `(u/r_b)^N`. The order scale producing one e-fold is

$$
N_e=\frac{2}{\log(1+(\pi b/(4qu))^2)}.
$$

At fixed u and bounded b this grows asymptotically as `32q²u²/(π²b²)`. The growth is exponential in the exponent v along q=p^v. This measures spectral attenuation of a specified pair. At the physical radius the first integer α satisfying `α+1>=N_e` is 60, 2,076 and 515 at 37, 73 and 109. The 37 value happens to equal its sharp denominator loss under this one-e-fold convention. The other two give arithmetic losses 1 and 3. Changing the attenuation target changes the spectral threshold, and the threshold does not count recurrence steps or memory states.

The [probe](native_probe.py) checks eight-lane normalizations from P and Q, compares direct sums to grouped positive and negative Hurwitz sums at two radii and real, half-integer and complex orders, and checks every mixed-filter coefficient through one full joint period. The integer e-fold thresholds use rational interval bounds on π and log 2 and alternating bounds on log(1+x).
