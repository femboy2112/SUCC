# Independent-method audit of COMMUNIONIS CM-02–07

Audit target: `femboy2112/SUCC` PR #818, commit
`8ff7af641e65c45b4503fa99e7cefb8444503dc2`.
Read the actual `BAND.md` and `ECHO.md`, RV-04–06 at
`5f02a4eb69fbef51e788fdaea178c21b1dc80593`, HO-08–12 at
`cb46296c49670990eadbfa1249b7b3167e8915b8`, TC-01–05 at
`82174cf3f150e8eaec836903f58e944588ba87c1`, and CO-05/06 locally.
This is a same-model mathematical audit with a separate derivation, not an
external referee, formal proof, or new run of the repository test suite.

## Verdict on the audited claims

No fatal error found in CM-02–07 within their stated hypotheses. The primary
depth and source-transport imports must remain pinned imports; this audit does
not silently promote every ancestor to independently certified status.

* **CM-02:** the four impulse-response assumptions do give the claimed
  equivalence. In particular the fixed short-window parameter must be sent to
  infinity after the shell limit, exactly as written. The signed-kernel bound
  uses total variation, not a probabilistic interpretation of signed weights.
* **CM-03:** the convolution identity is exact. The finite-window dissipation
  defect is a boundary error. For an isometry, `Fix(U)=Fix(U*)` is valid:
  `U*v=v` implies `||Uv-v||²=0`. Thus the closure-of-range argument is sound.
  Zero invariant-factor Green power forces every ordinary nonconstant spatial
  Fourier coefficient to vanish, hence Haar. Stationarity itself remains
  insufficient.
* **CM-04:** the finite localization estimate is valid. One prose correction:
  when comparing the mean input with the mean finite causal output *restricted
  to the same shell*, the omitted output contributions belong to inputs near
  the **right** endpoint. Missing pre-shell inputs are a different, left-end
  effect. The displayed error bound is unaffected. A stronger bound, with an
  optimal order in the aperture, is proved below.
* **CM-05:** the arbitrary temporal tilt is legitimate because the reduced
  echo period is first shown to exceed a fixed multiple of `B`. In the
  large-product branch the tilt disappears into a constant phase after
  differencing. Applying the arbitrary-tilt completion argument directly to
  a short-period derivative would be false; the text does not do that.
* **CM-06:** the bilinear decomposition has the correct signs. Conditional
  expectation commutes with conjugation, so the two cross terms vanish even
  though the displayed pairing is bilinear rather than Hermitian. The
  all-mode summation is absolutely convergent. The signed residual is not
  individually positive, and the weighted sum, rather than every lag, is the
  equivalent criterion. The many-lag lower bound follows with the written
  constants.
* **CM-07:** an arbitrary `K`-mode approximant can be replaced by the
  orthogonal projection of the unit-modulus complement onto those same
  modes. Its norm is at most one and its error is no larger. This supplies the
  norm bound implicit in the written proof. The existence of such an
  approximant is not proved and can be a much stronger premise than needed.

## A. Checkable proof of the primary temporal-tilt step

For a unit `c` modulo `q=p^a`, `p` in `{3,5}`, `a>=2`, let

    f(t)=e(c 16^(-t)/q),   T=q/p.

The inverse orbit enumerates `1+p Z` modulo `q`. Its normalized cyclic
autocorrelation is zero unless `p^(a-2)` divides the lag. At
`d=l p^(a-2)`, it is `e_p(-(15/p)c l)`. Therefore the normalized cyclic DFT
has squared modulus `p/T` on the class
`m=-(15/p)c mod p`, and zero elsewhere. Unnormalized DFT coefficients have
modulus at most `sqrt(q)`. A conductor at most `p` gives a constant port,
period one, and coefficient modulus one.

For two ports the periods are coprime and the DFT factors by CRT. With
`Q=q3 q5`, all unnormalized coefficients have modulus at most `sqrt(Q)`,
and the combined period `T` satisfies `T>=Q/15`.

For an interval of length `M<=B`, Fourier inversion with an arbitrary real
tilt gives

    |sum_I f(t)e(-theta t)|
       <= C sqrt(Q) [M/T + log(2T)].

To check this, choose the frequency `k/T` nearest `theta`; its geometric sum
costs at most `M`. The other geometric sums cost `C T/j` at the `j`th nearest
frequency, and Fourier inversion divides by `T`. In the actual polynomial
echo aperture `|h|d<=B^(1-epsilon)`, LTE gives

    Q >= c B^(1+epsilon),

so `M/T=O(1)`. For `Q<=B^(5/3)` this proves the claimed
`O(B^(5/6) log B)` estimate.

For the complementary case `Q>B^(5/3)`, each `q_p` exceeds
`B^(2/3)/C0`. Use pure ternary stride
`L=3^floor((2/3)log_3 B)` and `K=floor(B^(1/3))` shifts. Each nonzero
correlation at shift `jL`, `j<K`, has ternary conductor at most
`C B^(1/3)` and quinary conductor between `c B^(1/3)` and `C B`.
The quinary port is nonconstant for sufficiently large `B`; unmodulated
completion bounds the correlation by `C B^(2/3) log B`. The temporal tilt
contributes only `e(-theta jL)`, a scalar of modulus one. The averaged
Cauchy inequality then gives

    |sum_I f(t)e(-theta t)|² <= C B^(5/3) log B.

All constants are uniform in the stated echo aperture. There is no large
`16^d` transport loss because the two endpoints are transported together.

**Exact mutation control.** Without the long-period hypothesis the tilted
bound is false. For `q3=9`, `c=1`, `q5=1`,

    16^(-t) = 1+3t (mod 9),
    f(t)=e(1/9)e(t/3).

At tilt `theta=1/3`, every summand equals `e(1/9)` and the sum has modulus
`M`. This control explains why the large-period step is load-bearing.

## B. General finite-filter localization lemma

Let `v_1,...,v_B` be vectors in a Hilbert space with norm at most `C`, and
extend the tape by zero outside this interval. Define

    J_B = ||B^(-1) sum_(n=1)^B v_n||²,
    d sigma_B(theta)
       = B^(-1) ||sum_(n=1)^B v_n e(-n theta)||² dtheta.

Let a two-sided sequence `k_j>=0` have mass one and finite first absolute
moment `A=sum |j| k_j`. Write `K(theta)=sum k_j e(-j theta)` and suppose
`|K|<=1` everywhere and `|K|²<=epsilon` outside an arc `I`.
Then

    J_B <= sigma_B(I) + C² epsilon + 2 C² A/B.       (AF-LOCAL)

**Proof.** For `Y=k*v`, its mean over the original interval gives input
`v_i` the coefficient `sum_(n=1)^B k_(n-i)`. This coefficient lies in
`[0,1]`. The total missing coefficient is

    sum_j k_j min(B,|j|) <= A.

Consequently the two means differ in norm by at most `CA/B`, and both have
norm at most `C`. Their squared norms differ by at most `2C²A/B`.
Jensen and Parseval give

    ||mean_(1..B) Y_n||²
        <= B^(-1) sum_(n in Z)||Y_n||²
        = int |K(theta)|² d sigma_B(theta).

The mass of `sigma_B` is at most `C²`. Split the integral over `I` and its
complement to prove AF-LOCAL. This proof is valid for arbitrary bounded
tapes, not just radix orbits.

## C. Optimal-order analytic aperture certificate

**PROVED LOCAL.** For any `0<delta<=1/2`, with
`I_delta={theta: ||theta||<=delta}`, every bounded Hilbert tape satisfies

    J_B <= sigma_B(I_delta) + 4 C²/(B delta).         (AF-SHARP)

The constant 4 may be replaced by `12/pi²+3/pi`, approximately 2.171.

This uses a noncausal *analysis kernel*. It does not assert that a physical
observer can receive the future. Its role is a deterministic certificate
computed from the finite tape. The communication equivalence in CM-02
continues to use the causal receiver stated there.

**Proof.** Set `a=delta/2<=1/4` and define the periodic triangle

    tau_a(theta)=(1-||theta||/a)_+.

Its Fourier coefficients are `a sinc²(a j)`, with
`sinc(x)=sin(pi x)/(pi x)` and the value one at zero. Therefore

    K(theta)=(3/(2a))(tau_a*tau_a)(theta)

has Fourier coefficients

    k_j=(3a/2)sinc⁴(a j)>=0.

Since `int tau_a²=2a/3`, we have `K(0)=1`. Absolute convergence of the
Fourier series gives `sum k_j=1`. Cauchy-Schwarz yields `0<=K(theta)<=1`.
The convolution support is contained in `I_delta`; the restriction
`a<=1/4` pays the periodic wraparound. Thus epsilon is zero in AF-LOCAL.

The first absolute moment is bounded using

    A=3a sum_(j>=1) j sinc⁴(a j)
      <=3a sum_(j>=1) min(j, 1/(pi⁴ a⁴ j³)).

The envelope `f(x)=min(x,r⁴/x³)`, `r=1/(pi a)`, is unimodal, has maximum
`r`, and integral `r²` on the positive half-line. The elementary unimodal
sum bound `sum_(j>=1) f(j)<=int_0^infinity f(x)dx+max f` follows by
integrating the fact that the number of integers in an interval is at most
its length plus one. Hence

    A <= 3/(pi² a)+3/pi
      <= [3/pi²+3/(4pi)]/a
      = [6/pi²+3/(2pi)]/delta
      <= 2/delta.

Substitute in AF-LOCAL. This proves both constants without a floating
estimate, Poisson summation assumption, or uncomputed spectral tail.

### Optimality of the order

Take a constant tape `v_n=v`, `||v||=C`. Then `J_B=C²` and

    J_B-sigma_B(I_delta)
      = (2C²/B) int_delta^(1/2)
                     sin²(pi B theta)/sin²(pi theta) dtheta
      = C² cot(pi delta)/(pi B)
          + O(C²/(B² delta²)).

For the second equality expand `sin²` into a constant and a cosine. The
constant integrates exactly. Integration by parts bounds the cosine term:
`csc²(pi theta)` is decreasing on `[delta,1/2]`, and its value at delta is
`O(delta^(-2))`. Therefore whenever `delta->0` and `B delta->infinity`,

    J_B-sigma_B(I_delta) ~ C²/(pi² B delta).

No universal error `o(1/(B delta))` is possible under only the bounded-tape
hypothesis. The old `O((B delta)^(-2/3))` bound can thus be improved to the
optimal order, but cannot be eliminated.

## D. Causal realization with a logarithmic overhead

If a causal kernel is desired, let `u_L` be uniform on lags `0,...,L-1`,
take `L=ceil(1/delta)`, and cascade `m>=1` copies. The kernel is positive,
has mass one and mean lag `m(L-1)/2`. Its frequency response obeys

    |U_L(theta)| <= min(1, 1/(L|sin(pi theta)|))
                   <=1/2 outside I_delta.

AF-LOCAL therefore gives the exact stated-constant bound

    J_B <= sigma_B(I_delta)
            + C² [m/(B delta)+4^(-m)].               (AF-CAUSAL)

For `B delta>1` choose `m=max(1,ceil(log_4(B delta)))`; then

    J_B <= sigma_B(I_delta)
            + C² [log_4(B delta)+2]/(B delta).

The filter's mean delay is `O(log(B delta)/delta)`, which is `o(B)` when
`B delta/log(B delta)->infinity`. No infinite-precision receiver at a
finite time is invoked; the kernel has finite support and is a cascade of
finite running means. For the theorem that merely compares finite spectra,
the noncausal AF-SHARP has no logarithmic overhead.

## E. Consequences and boundary

For the Green feature in COMMUNIONIS, `C²=1/6`. A witnessing harmonic with
`|W_B(h)|>=eta` therefore forces

    sigma_B(I_delta)
       >= eta²/(pi² h²) - 2/(3B delta),

using the simple constant in AF-SHARP. The improved aperture certificate
is unconditional and finite. It may be applied to a source-specific
upper bound on the *actual signed product* spectral mass if one is found.

It does **not** turn the proven primary bound into a bound on the product
with the authenticated complement. A product of two individually
oscillatory signals can be constant. CM-05's short-period mutation and
the inherited same-primary changed-seed lock remain required controls.
The uniform source-specific cross-spectrum upper bound remains OPEN.

No repository files, branches, or remote state were modified by this audit.
