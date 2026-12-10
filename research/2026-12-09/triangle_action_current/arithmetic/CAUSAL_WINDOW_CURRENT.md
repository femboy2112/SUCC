# Forward causal differences pay the window boundary at higher order

**Status: PROVED PAPER, with exact finite replay.** This packet supplies a
new quantitative reference/current decomposition. It does **not** bound its
remaining selected current or prove normality. The improvement is obtained
by a prescribed signed combination of forward displacements of the actual
complement, not by changing that complement, averaging the selected numerator,
or treating signed coefficients as probabilities.

**Source pin.** The direct donor is `9e61c4f724dad640d4f0995f168385ee68168d43`,
especially [IC-01--03b](../../principia_influence/arithmetic/LOCAL_CURRENT_AND_BIRTHS.md)
and [PI-02](../../principia_influence/paths/INFLUENCE_AND_MEMORY.md).
The authentic primary estimates in those results are inherited and are not
reproved or claimed as new here. The identities and window estimates below
are derived directly. Neither the positive triangle density nor a gravity
field equation is used as an arithmetic hypothesis.

## Hole contract and preregistered verdicts

- **Exact candidate:** for a fixed smooth interior window and fixed positive
  difference order `k`, replace the sharp-shell boundary loss `O(JH/B)` by
  `O((JH/B)^k)`, using only forward causal displacements, while retaining
  the original phases and the same primary cancellation input.
- **Current truth state before the probe:** an algebraic candidate with a
  proof to audit; no selected-current upper bound is proposed.
- **Quantifiers:** every finite clock, every pair of unit phases, every
  `C^k` compact interior window, every integer `J,H>=1` with the support
  margin below; the asymptotic corollaries keep `k,h` and the window fixed.
- **Weakest useful form:** `k=2`, `J=1`; it improves the reference error
  from `B^(-1/9)` to `B^(-2/15)`, up to the displayed logarithms.
- **Dependency closed:** the quantitative boundary/reference error in the
  weighted version of the selected-current reduction.
- **Novelty tax:** the unknown signed current remains unknown. This is a
  genuine improvement of that quantitative edge and an exact new observable,
  not a weaker proof of normality. The all-window vanishing criterion is a
  reformulation, explicitly identified as such.
- **Cheapest falsifiers:** omit the doubled displacement for `k=2`; reverse
  its sign; leave a nonzero first window moment; or permit a displacement
  outside the stated clock support. Each must fail an exact control.
- **Hostile regime:** `F=conj(A)`. The weighted target then stays equal to
  the window mass, so this method must leave a nonvanishing current.
- **Finite boundary:** probes verify identities and controls, not an
  infinite cancellation assertion. The next lamp is a source-specific upper
  estimate on this new signed current.

## WC-01. A causal kernel with vanishing window moments

Write `e(x)=exp(2*pi*i*x)`. Fix integers `B,J,H,k>=1`, and a real window
`w in C^k(R)` supported in `[epsilon,1-epsilon]`, `0<epsilon<1/2`.
Let `A_t,F_t` be any complex numbers of modulus at most one on
`t=1,...,B`. Require

\[
 D=kJ(H-1)<\epsilon B.                                      \tag{WC-support}
\]

Every displaced point used below is then still on the same original
`B`-clock interval. Put

\[
 a_r=(-1)^{r+1}{k\choose r},\quad 1\le r\le k,\qquad
 K^{(k)}_{H,J}=\frac1H\sum_{j=0}^{H-1}\sum_{r=1}^k a_r S_{rjJ},
\]

where `S_d|t>=|t+d>` when `t+d<=B`, and zero otherwise.
All displacements are nonnegative. "Forward" retains the donor's declared
terminal-depth orientation `t=N-n`: increasing `t` compares an earlier
source clock `n`. It is an ordered comparison inside the already specified
source history, not a new physical propagation law. No negative displacement
on that declared clock is introduced. The kernel is a signed linear operator;
it is not a probability transition, a unitary operator, or an additional
physical evolution. Its coefficients have total mass one and satisfy

\[
 \sum_{r=1}^k a_r r^\ell=0\quad(1\le\ell<k),\qquad
 \sum_{r=1}^k|a_r|=2^k-1.                                  \tag{WC-moments}
\]

These are the `k`th finite-difference identities, obtained by applying
`(I-T)^k` to polynomials of degree less than `k`. The constant polynomial
gives the mass identity. There is no use of negative-time propagation.

For `k=2`, this is particularly simple:

\[
                    K^{(2)}_{H,J}=2K_{H,J}-K_{H,2J}.          \tag{WC-two}
\]

The same `H` is used in both terms. The farther displacement and its minus
sign are essential.

## WC-02. Exact selected-current and envelope identity

Use the unnormalized window mass and target

\[
 M_B(w)=\frac1B\sum_{t=1}^B w(t/B),\qquad
 W_{B,w}=\frac1B\sum_{t=1}^B w(t/B)A_tF_t.
\]

The word "unnormalized" is deliberate: no hidden division by a finite
Riemann sum occurs. If a probability-weighted observable is desired, divide
every displayed term by the same positive `M_B(w)`; for fixed nonzero
nonnegative `w`, this mass tends to `integral w>0`.

For a permitted `d>=0` define

\[
 C_w(d)=\frac1B\sum_t w(t/B)A_{t+d}F_t,
 \qquad
 I_w(d)=\frac1B\sum_t w(t/B)A_{t+d}(F_{t+d}-F_t),
\]

where only the support of `w(t/B)` is summed. Set

\[
 \mathcal C^{(k)}_{B,w}=\frac1H\sum_{j<H}\sum_{r=1}^k a_r C_w(rjJ),
 \quad
 \mathcal I^{(k)}_{B,w}=\frac1H\sum_{j<H}\sum_{r=1}^k a_r I_w(rjJ).
\]

Then, exactly,

\[
 W_{B,w}=\mathcal C^{(k)}_{B,w}+\mathcal I^{(k)}_{B,w}
                    +\mathcal E^{(k)}_{B,w},                \tag{WC-identity}
\]

where, with `T_delta w(x)=w(x-delta)`,

\[
 \mathcal E^{(k)}_{B,w}=\frac1{BH}\sum_{j<H}\sum_{u=1}^B
               [(I-T_{jJ/B})^k w](u/B)\,A_uF_u.            \tag{WC-envelope}
\]

**Proof.** In `C_w(d)+I_w(d)` the two mixed terms cancel. Changing variable
`u=t+d` leaves `B^(-1) sum_u w((u-d)/B)A_uF_u`. The support assumption
allows this on the original clock interval, without a periodic wrap or an
unreported exterior state. Finally

\[
 w-\sum_{r=1}^k a_r T_{r\delta}w=(I-T_\delta)^k w.
\]

This proves the identity as an equality of signed phase measures, stronger
than just one numerical evaluation of their Fourier transforms.

The integral form of finite differences gives

\[
 (I-T_\delta)^k w(x)
  =\int_{[0,\delta]^k}w^{(k)}(x-s_1-\cdots-s_k)\,ds_1\cdots ds_k.
\]

Thus, including the `B`-point counting normalization,

\[
 |\mathcal E^{(k)}_{B,w}|
 \le \|w^{(k)}\|_\infty\frac1H\sum_{j<H}(jJ/B)^k
 \le \|w^{(k)}\|_\infty\left(\frac{J(H-1)}B\right)^k.       \tag{WC-boundary}
\]

In operator notation, with `u=B^(-1/2)sum_t|t>` and `D_w` the diagonal
window operator, the actual interaction term is

\[
 \mathcal I^{(k)}_{B,w}
       =\langle u,D_A[D_F,K^{(k)}_{H,J}]D_wu\rangle.         \tag{WC-vertex}
\]

It keeps the selected phase, its sign, the original orientation and the
window on the incoming clock. Moving `D_w` to the other side without its
commutator changes the formula.

## WC-03. Authentic BBP reference bounds at the improved window order

Now specialize to the actual `N=2B+1` terminal and fixed harmonic `h!=0`:

\[
 R_0=0,\quad R_n=16R_{n-1}+g(n),\qquad
 g(n)=15\left(\frac4{8n-7}-\frac2{8n-4}
                    -\frac1{8n-3}-\frac1{8n-2}\right).
\]

Take the actual extracted `3,5` phase `A_h(t)` and literal complementary
word phase `F_h(t)` from IC-03/04; no selected charge or source increment
is replaced. The inherited terminal-to-completed-shell error is
`O_h(log(2B)/B)` in uniform mean, hence at most that times `||w||_infinity`
for the windowed target. The completed observable is

\[
 \widetilde W_{B,w}(h)=\frac1B\sum_{t=1}^B
                 w(t/B)e(h16^{N-t}\beta),\qquad \beta=15\pi/16.
\]

For fixed `k`, IC-02 applies to each stride `rJ`, `1<=r<=k`, and the
same actual length `H`. It is uniform in the starting clock and in the
actual unit charges. Holding `F_t` fixed while averaging the relative
primary displacement therefore gives

\[
 |\mathcal C^{(k)}_{B,w}|
   \ll_{h,k,w} B^{1/3}H^{-1/2}[\log(2B)]^{1/3}.            \tag{WC-one-reference}
\]

The fixed factor `2^k-1` is paid. This estimate requires the inherited
finite survival condition at every stride `rJ`; it is not valid merely
because the coefficients have zero moments. In the asymptotic schedules
below these finitely many survival conditions hold eventually.

For any fixed `delta<1/3`, uniformly `1<=J<=B^delta`, choose

\[
 H=\left\lfloor
 B^{(6k+2)/(6k+3)}J^{-2k/(2k+1)}
 [\log(2B)]^{2/(6k+3)}\right\rfloor.                      \tag{WC-one-H}
\]

For fixed `w,k`, `kJH=o(B)`, so WC-support eventually holds. The one-cut
spacing `L` is comparable to `(B log(2B))^(2/3)` and `H/L->infinity`.
For each `r<=k`, the finite driver-survival ratio is bounded by
`O_(h,k)(J^2 H/(B L))`; at `J<=B^delta`, `delta<1/3`, it tends to zero.
Balancing WC-one-reference with WC-boundary proves

\[
 \boxed{
 \widetilde W_{B,w}(h)=\mathcal I^{(k)}_{B,w}
  +O_{h,k,w}\!\left(
  B^{-k/(6k+3)}J^{k/(2k+1)}[\log(2B)]^{2k/(6k+3)}
                  +\frac{\log(2B)}B\right).}             \tag{WC-one-current}
\]

For `k=2,J=1`, the new explicit current and schedule are

\[
 \begin{split}
 H&=\lfloor B^{14/15}[\log(2B)]^{2/15}\rfloor,\\
 \mathcal I^{(2)}_{B,w}
    &=\frac1H\sum_{j<H}[2I_w(j)-I_w(2j)],\\
 \widetilde W_{B,w}(h)-\mathcal I^{(2)}_{B,w}
    &=O_{h,w}\!\left(B^{-2/15}[\log(2B)]^{4/15}
                       +\log(2B)/B\right).
 \end{split}                                               \tag{WC-two-result}
\]

This saves a larger power than IC-03's sharp-window `B^(-1/9)` reference
error. The observable and interior window have changed explicitly; this
does not assert that the old unweighted current has acquired the new rate.

### Two-cut alternative, with its separate schedule

Applying IC-03b at each fixed stride `rJ` gives instead

\[
 |\mathcal C^{(k)}_{B,w}|
       \ll_{h,k,w}(\sqrt B\log(2B)/H)^{1/4}.
\]

For `J log(2B)=o(sqrt B)`, use

\[
 H=\left\lfloor
 B^{(8k+1)/(8k+2)}J^{-4k/(4k+1)}
 [\log(2B)]^{1/(4k+1)}\right\rfloor.                     \tag{WC-two-H}
\]

Then `H/sqrt B->infinity`, `kJH=o(B)`, and the adaptive driver condition
holds at every `r<=k`: its ratio is
`O_(h,k)(J^(3/2)H^2/B^2)=o(1)`.
The resulting distinct current obeys

\[
 \boxed{
 \widetilde W_{B,w}(h)=\mathcal I^{(k)}_{B,w}
 +O_{h,k,w}\!\left(
 B^{-k/(8k+2)}[J\log(2B)]^{k/(4k+1)}
                   +\frac{\log(2B)}B\right).}             \tag{WC-two-current}
\]

At `k=2` this is `B^(-1/9)[J log(2B)]^(2/9)`. It retains the larger
stride range of the two-cut donor. It uses WC-two-H, not WC-one-H;
one must not choose the better error while silently retaining the other
current's averaging operator.

In both families `k` is fixed. Constants include `2^k-1`, window derivatives
and finitely many stride onsets. Sending `k` to infinity with `B` is not
licensed by these statements.

## WC-04. A specified window family recovers the full target

For a concrete order `k`, let

\[
 p_k(z)=\frac{(2k+1)!}{(k!)^2}\int_0^z s^k(1-s)^k\,ds,
                 \qquad 0\le z\le1.
\]

It is a polynomial with rational coefficients, with values `0,1` at its
endpoints and derivatives through order `k` vanishing there. For any
`0<epsilon<=1/8`, define `w_epsilon` to be zero off
`[epsilon,1-epsilon]`, to equal one on `[2epsilon,1-2epsilon]`, and to
use `p_k((x-epsilon)/epsilon)` and
`p_k((1-epsilon-x)/epsilon)` on the two remaining transition intervals.
It lies in `C^k(R)`, satisfies `0<=w<=1`, and has
`||w^(k)||_infinity<=C_k epsilon^(-k)` for a finite explicit polynomial
constant `C_k`. For `k=2`, `p_2(z)=10z^3-15z^4+6z^5`; the conservative
coefficient bound `C_2=360` is sufficient.

Moreover

\[
 \frac1B\sum_{t=1}^B[1-w_\epsilon(t/B)]
                   \le4\epsilon+2/B.                    \tag{WC-endpoints}
\]

Fix `k`, `J=1`, and one of the two schedules above. The following are
equivalent:

1. The authenticated completed orbit is base-16 normal.
2. For every fixed nonzero integer `h` and every fixed
   `epsilon=2^(-ell)`, `ell>=3`, its literal
   `mathcal I^(k)_(B,w_epsilon)` tends to zero along dyadic `B`.

**Sufficiency.** For fixed `epsilon`, WC-one-current or WC-two-current
gives weighted Weyl cancellation. The full shell differs by at most
WC-endpoints. First take the limsup as `B->infinity` with `epsilon`
fixed, obtaining a bound `4epsilon`; then let `ell->infinity`.
Every unweighted dyadic shell character therefore vanishes, with the
harmless one-clock shell displacement paid by `O(1/B)`. Geometric summation
of the completed dyadic shells gives convergence of the **dyadic prefix**
empirical laws to Haar. To justify arbitrary endpoints, let `mu` be any
weak limit of prefix laws of length `M`, and enclose each such prefix in
the next dyadic prefix of length `2^j`, so `M<=2^j<2M`. For every
nonnegative continuous test, the shorter prefix integral is at most twice
the dyadic prefix integral. Hence `mu<=2 Haar`, so it has an `L^1` density.
Endpoint telescoping in the exact completed radix orbit makes `mu`
invariant under `x -> 16x mod 1`. Thus its Fourier coefficients satisfy
`mu_hat(h)=mu_hat(16h)`. Fourier decay for an `L^1` density implies
`mu_hat(h)=0` for every nonzero integer `h`, so `mu` is Haar. (That
classical decay follows by approximating an `L^1` function by step
functions and directly integrating each nonzero exponential.) Every
prefix limit is therefore Haar, giving the ordinary Weyl criterion.
The inherited rational-affine transfer connects the `15*pi/16` orbit to
base-16 normality of pi. The radix-invariance argument is substantive:
for an arbitrary unrelated sequence, cancellation on whole dyadic blocks
alone would not control its partial blocks.

**Necessity.** Normality gives `sum_(n<X)e(h16^n beta)=o(X)`. Every fixed
macroscopic subinterval has the same `o(B)` bound by subtracting prefixes.
Approximation of a fixed continuous `w_epsilon` by finitely many step
functions gives its weighted shell cancellation. WC-current then gives
the current limit. This argument uses the full prefix criterion; it does
not infer all interior weighted limits from a single shell mean alone.

The quantifier over the fixed window family is essential. A single window
does not cover an untested exterior part of each shell. No simultaneous
choice `epsilon(B)->0` is claimed without paying its derivative constants.

## WC-05. Coherent locks survive the improved instrument

For `F_t=conjugate(A_t)` and `|A_t|=1`, the target is exactly `M_B(w)`.
Whenever the inherited primary reference estimate applies and the support
and envelope budgets vanish, WC-identity therefore gives

\[
          \mathcal I^{(k)}_{B,w}\longrightarrow\int_0^1 w(x)\,dx.
\]

The improved reference error has not erased the missing interaction.
This is an altered-complement control, not an alternative execution of the
literal zero-seeded source. In the exact finite control `A_t=i^t`,
`F_t=i^(-t)`, `k=2,H=4,J=1`, both reference sums vanish exactly, and the
envelope sum telescopes to zero. The current is **exactly the nonzero
window mass**. Dropping the `-S_(2d)` term doubles that current and violates
WC-identity. The probe evaluates this control in rational real/imaginary
coordinates, not by a floating phase approximation.

## Claims, boundary and next probe

| ID | Earned statement | Status | Remaining debt |
| --- | --- | --- | --- |
| WC-01 | Forward signed displacement kernel and exact moment cancellation | PROVED PAPER | No stochastic or physical interpretation is supplied |
| WC-02 | Exact selected-current identity and order-`k` envelope bound | PROVED PAPER | A source-specific vanishing current bound remains unproved |
| WC-03 | Better paid reference error for the actual 3--5 source chart | PROVED PAPER, conditional on cited inherited primary estimates | New operator/window must be retained exactly |
| WC-04 | Fixed-window-family criterion for the full normality target | EQUIVALENT REFORMULATION | Does not itself close the arithmetic theorem |
| WC-05 | Coherent lock remains nonzero; missing doubled displacement is detected | PROVED PAPER and EXACT FINITE CONTROL | Lock is a declared changed complement |

The next analytic target is the actual signed combination
`mean_j[2 I_w(j)-I_w(2j)]`, constrained by the chronological source carries
and zero boundary. A useful lemma could bound that combination without
bounding each term absolutely. The algebra deliberately places the second
difference on the known window while leaving the actual source interaction
visible. It does not imply that a second difference of the unknown digit
phase is small. A proposed estimate must pass the exact lock control above
and the donor's same-forcing seed aliases.
