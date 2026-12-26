# PRINCIPIA SCALAE II — explicit descent, unbounded order, and why depth is not breadth

2026-12-25. Third layer of PR #1061, on top of POLI POLORUM at
`f2f0efb115eedcb9ea33aa377291572fad705f1a`. Additive; no donor theorem, canonical ledger
or registry is changed. **Base-16 normality of π remains OPEN.**
[Ladder](LADDER.md) · [Poli Polorum](POLI_POLORUM.md) · [Route](ROUTE.md) ·
[Claims](CLAIMS.md) · [Receipt](DESCENT_RESULTS.json)

## 0. What happened and what this file does

[LADDER.md](LADDER.md) proved the ladder for `λ>1/2` and named rung S2 (`0<λ≤1/2` on
towers) as the next lamp. POLI POLORUM closed S2 for every fixed `λ>0` on a fixed finite
prime support, by van der Corput differencing along shifts `K∏p^{⌊δe_p⌋}` and lifting the
exponent. That step is real, and it is the step this packet asked for.

This file does three things.

1. **Adjudicates** POLI POLORUM by an independent re-derivation (§1).
2. **Makes the descent explicit**: LK-08 is a finite inequality with no unspecified
   constant, so it certifies numerical bounds at moduli far beyond direct summation, and
   LK-09 uses it to let the order grow without bound, `λ_j→0`.
3. **Measures why the mechanism stops**: LK-10 shows the literal conductor is almost
   entirely first powers of many primes. Descent removes depth; π has breadth.

## 1. Adjudication of POLI POLORUM [independent paper re-derivation; not formalization]

Every step of every proof was checked by re-deriving it from the stated hypotheses.

| Claim | Verdict | What was re-derived |
|---|---|---|
| PP-01 | CONFIRMED | Weights `4,2,1` on `[0,3],(3,4],(4,5]` telescope to the four signed poles; `∫w=15` |
| PP-02 | CONFIRMED | Order bound `ord_M(16)≥M/C_P` from LTE; valuation `c_p+⌊δe_p⌋+v_p(s)` of each shift factor; the window `C_P^{-r}Q^{θ-rε}≤M≤(∏p^r)Q^θ`; the differencing inequality (with the factor `(H-1)/H` that the donor rounds to 1); the `r`-fold return |
| PP-03 | CONFIRMED | Both parts of (PP-3H) are used, the second only for the last partial block; the jumping-ternary control is correct and is the analogue of LK-03(B) |
| PP-04 | CONFIRMED | Reduced conductor `9^{jm}`, gap `9^j`, `λ=1/m`; the `m=2` exponents `3^{5j/2-O(1)}≤M≤3^{3j}` and the rate `√j·3^{-j/4}` |
| PP-05 | CONFIRMED | Integrality of the four tick formulas (`3^{2j-1}≡3 mod 4`, `13·9^{j-1}≡5 mod 8`), the scaled numerators `-8,64,-16,-8`, and the 3-adic leading residues `1,1,·,2`; LK-03 alone also gives the conclusion |
| PP-06 | CONFIRMED | `U_{n+d}-U_n=(16^d-1)U_n+J_{n,d}` and both bounds on `J` |
| PP-07 | CONFIRMED | `β+(-β)=0` |

No mathematical defect was found. Eleven donor tests pass here and the donor receipt
reproduces byte for byte. Two mechanical defects of commit `f2f0efb1` are repaired in this
commit: the generated catalog was not refreshed, so the CI catalog gate failed on both
Python targets (reproduced locally, return code 1), and the packet `SHA256SUMS` no longer
matched the two files that received addenda.

**Scope remark.** The constants `Θ_m` of PP-04 for `m≥2` are sub-series of the derivative
kernels `K^{(m-1)}`, as the donor says. They are not sub-series of the π source, whose
poles are simple. They belong on the ladder, not on the spine.

## LK-08. The descent inequality with every constant explicit [PROVED LOCAL]

Let `p` be an odd prime, `b≡1 (mod p)`, `c=v_p(b-1)≥1`, `Q=p^e`, `gcd(a,p)=1`. Then
`v_p(b^v-1)=c+v_p(v)` for `v≥1` and `ord_{p^m}(b)=p^{m-c}` for `m≥c` (lifting the exponent).

Fix integers `g≥0`, `H≥2`, `r≥0` and a real `X≥1`. Put `d=p^g`,
`κ=⌊log_p(H-1)⌋`, `ρ=1+(H-1)d/X`,

    m_lo = e - r(c+g+κ),      m_hi = e - r(c+g).

**Theorem.** If `m_lo≥c` and

    (C_r)    p^{c-m_lo/2} + p^{m_hi/2}(2+(m_hi-c)log p)/X  ≤  1/H,

then for every integer `0≤L≤X`

    | Σ_{0≤t<L} e(a b^t/p^e) |  ≤  (2ρ)^{1-2^{-r}} H^{-2^{-r}} · X.            (LK-8)

*Proof.* Call a sequence *of depth `k`* if it is `t ↦ e(a∏_{i≤k}(b^{s_i d}-1)·b^t/p^e)` on an
interval of length at most `X`, with `1≤s_i<H`. A depth-`k` sequence `w` has `|w|≤1`, and
`w_{t+sd}·conj(w_t)` is of depth `k+1` on a shorter interval. Let `β_k` be the supremum of
`|Σw|/X` over depth-`k` sequences.

*Differencing.* For `w` supported on `[0,L)`, `L≤X`, summing `w_{t+vd}` over `0≤v<H` and
over the at most `L+(H-1)d` sites `t` where some term is nonzero gives `H·Σw`. Cauchy–Schwarz
and expansion of the square give

    |Σw|² ≤ (L+(H-1)d)/H² · [ H·L + 2Σ_{s=1}^{H-1}(H-s)|Σ_t w_{t+sd}conj(w_t)| ],

hence `β_k² ≤ ρ(1/H + β_{k+1})`, using `2Σ_{s<H}(H-s)=H(H-1)≤H²`.

*Bottom.* At depth `r` the `p`-adic valuation of the numerator factor is
`r(c+g)+Σ_i v_p(s_i)` with `0≤v_p(s_i)≤κ`, so after reduction the modulus is `p^m` with
`m_lo≤m≤m_hi`, the numerator is a unit, and the lap is `p^{m-c}`. LK-01(b) bounds the sum
over any interval of length `ℓ≤X` by
`p^{m/2}(ℓp^{c-m}+2+(m-c)log p) ≤ X p^{c-m_lo/2}+p^{m_hi/2}(2+(m_hi-c)log p)`. By (C_r),
`β_r≤1/H`.

*Return.* Induction on `k`: `β_{r-k} ≤ (2ρ)^{1-2^{-k}}H^{-2^{-k}}`. It holds at `k=0`. If it
holds at `k`, then `1/H ≤ (2ρ)^{1-2^{-k}}H^{-2^{-k}}` because `2ρ≥2` and `H≥1`, so
`β_{r-k-1}² ≤ 2ρ·(2ρ)^{1-2^{-k}}H^{-2^{-k}}`, which is the claim at `k+1`. ∎

A frequency `h≠0` is handled by replacing `e` with `e-min(v_p(h),e)`. For `r=0` this is
LK-01(b). For `r=1`, `p=3`, `b=16` it reproduces PP-04's one-difference estimate with
numbers attached.

**What explicitness buys.** `descent.py` evaluates (LK-8) in log space. Whenever it returns
a value, that value is a proved bound for *every* prefix of *every* unit orbit of that
modulus. For the double-pole constant `Θ_2` (modulus `3^{4j}`, window `9^j`):

| `j` | modulus | certified `max_L |S_L|/X` |
|---:|---|---:|
| 8 | `3^32` | `0.29` |
| 16 | `3^64` | `1.8·10⁻²` |
| 32 | `3^128` | `7.6·10⁻⁵` |
| 64 | `3^256` | `7.4·10⁻¹⁰` |
| 1024 | `3^4096` | `10^-161.4` |

Among the tested sizes `j=8,16,32,…`, the first where the certificate is nontrivial grows
with the order: `j=16` for `m=3`, `j=32` for `m=4`, `j=64` for `m=5` (receipt
`LK-08_certified_large`). On the seven instances
small enough to sum directly the true maximum is between 60 and 320 times smaller than the
certificate; (LK-8) is a proof instrument, not a sharp estimate.

## LK-09. Unbounded differential order: `λ_j→0` [PROVED LOCAL]

Let `(m_j)` be nondecreasing positive integers with `m_j·2^{m_j}=o(j)`, for instance
`m_j=1+⌊(log₂ j)/2⌋`. With `n_j=(9^j+7)/8` as in LK-04 define

    Θ_(m) = Σ_{j≥1} 16^{-n_j} / 9^{j·m_j}.

**Theorem.** `Θ_(m)` is normal in base 16 and in base 2.

Here the block conductor is `Q_j=9^{jm_j}` and the gap is `9^j=Q_j^{1/m_j}`, so
`λ_j=1/m_j→0`: the gap is `Q_j^{o(1)}`. With the example schedule it is about
`Q_j^{2/log₂log₃Q_j}`. PP-04 is the case of constant `m_j`, where the donor's constants are
not uniform in `m`.

*Proof.* The exponents `jm_j` strictly increase and the newest numerator is 1, so the state
after kick `j` is `u_j/3^{2jm_j}` with `u_j` a unit; kicks are bounded by 1 (LK-02).
Fix `h≠0`, `v=v_3(h)`, and write `x=2j`, `m=m_j`, `e=2jm-v`. Apply LK-08 with `p=3`, `c=1`,
`X=9^j`,

    k = ⌊ (x - 2log₃(4.4x(m+1))) / (m+1) ⌋,   H=3^k,   g=x-k,   r=m-1.

Then `κ=k-1`, `c+g+κ=x`, `ρ<2`, `m_lo=x-v`, `m_hi=x-v+(m-1)(k-1)≤x+(m-1)k`. The first
term of (C_r) is `3^{1-(x-v)/2}≤3^{-k}/2` as soon as `k≤(x-v)/2-2`. For the second,
`2+m_hi log 3 ≤ 2.2x(m+1)` and `m_hi/2-x+k ≤ ((m+1)k-x)/2`, so it is at most `3^{-k}/2`
by the choice of `k`. Both side conditions (`k≥1`, `k≤(x-v)/2-2`) hold for `j≥j₀(h)`
because `m=o(j)`. Therefore, uniformly over prefixes of block `j`,

    |block sum| ≤ 4·3^{-k/2^{m-1}}·9^j + O_h(1),

the last term being the LK-02 completion cost. Since `k≥j/(m+1)` eventually,
`k/2^{m-1} ≥ 2j/((m+1)2^m)→∞`. Complete blocks therefore contribute `o` of their length.
The last partial block is bounded relative to `X=9^j≤8n_j≤8N`, so it contributes `o(N)`.
The number of kicks up to `N` is `O(log N)`. Weyl and Wall conclude. ∎

The test `test_lk09_analytic_choice_always_satisfies_c` evaluates this exact choice of
`(k,g,r)` for every `3≤j<1500`, three larger `j` and four harmonic defects `v`, and checks
both (C_r) and the displayed bound. Receipt `LK-09_unbounded_order`: the certified block
bound is `10^-0.78, 10^-1.9, 10^-9.5, 10^-18.3, 10^-36.9, 10^-169` at
`j=10,…,10⁶`, where `m_j=2,4,5,7,9,10`.

**Boundary.** Nothing is claimed for orders growing faster than about `log₂ j`. With
`m_j=j` the gap is `exp(√(log Q))`-like; whether a Vinogradov-type bound reaches it was not
examined. OPEN.

## LK-10. Depth is not breadth [PROVED bound; CITED asymptotic; OBSERVED rows]

Both descents above work by removing **depth**: a shift `p^g` strips `g` layers of one
prime. Ask how much depth the literal conductor `D_n=den(U_n)` has.

**(a) Depth is `O(√n log n)` nats.** `D_n` divides the least common multiple of the pole
denominators through tick `n`, each at most `8n`. A prime with exponent `a≥2` in `D_n`
therefore has `p^a≤8n`, so `p≤√(8n)` and its whole contribution is at most `log 8n`. Hence

    Σ_{p^a ‖ D_n, a≥2} a·log p  ≤  √(8n)·log(8n).

With `log D_n=(6+o(1))n` (PF-05b, cited, not replayed) the powerful share of `log D_n` is
`O(n^{-1/2}log n)`.

**(b) A lag buys `log 16` nats per tick.** By PP-06, differencing at lag `d` removes at most
`gcd(D_n,16^d-1)≤16^d`, that is `d·log 16≈2.77d` nats, from a conductor weighing about
`6n`. Bringing the conductor to its square root needs lags totalling at least
`3n/log 16≈1.08n`: more than the entire history.

**(c) Measured.**

| `n` | `log D_n/n` | primes | powerful share | best lag `≤4 log n` removes | best lag `≤4n` removes |
|---:|---:|---:|---:|---:|---:|
| 120 | 5.859 | 123 | 7.6 % | 5.1 % (`d=18`) | 14.5 % (`d=420`) |
| 240 | 5.932 | 225 | 5.8 % | 2.9 % (`d=15`) | 10.9 % (`d=945`) |
| 480 | 6.012 | 412 | 4.2 % | 1.4 % (`d=15`) | 6.9 % (`d=1890`) |

Every share falls as `n` grows. On a tower all of the conductor is depth and one shift
removes a fixed fraction of it; on the literal source more than nine tenths is first powers
of distinct primes, and a first power is removed only by a lag divisible by that prime's own
order.

**Reading.** The ladder has two axes, not one: laps per kick `λ`, and the depth share `σ`
of the conductor. Everything proved so far lives on the line `σ=1` (towers, or a fixed
finite support, where `σ→1`). The literal source sits at `(λ,σ)=(0,0)`. Rows (c) are a
finite observation; (a) and (b) are proved inequalities; none of this bounds a Weyl sum.

## 4. Verdict and next lamp

**PROVED LOCAL:** LK-08 explicit descent inequality; LK-09 normality of `Θ_(m)` for
unbounded order with `m_j2^{m_j}=o(j)`; LK-10(a),(b). **CONFIRMED by re-derivation:**
PP-01–07. **OBSERVED:** LK-10(c); the certified tables. **OPEN:** orders beyond `log₂ j`;
any support that grows; `λ=0`; TARGET PS and base-16 normality of π.

Two models have now climbed the same axis. LK-06, PP-06 and LK-10 agree that this axis
does not end at π: the mechanism needs depth and the literal conductor has none to speak
of. Another rung on `σ=1` would be a theorem about towers and nothing more.

**Next lamp (one step).** Move along `σ`. Take conductors `Q_k=∏_{p≤y_k}p^{e_k}` with
`y_k→∞` and make PP-02 explicit in the support: its constants enter through
`K=lcm ord_p(16)` and `C_P=∏p^{c_p}`, and the hostile bank `16^k-1` (PP-02) shows the
support cannot grow freely. The question with a yes/no answer is: *how fast may `y_k` grow
before the descent fails?* That rate is the first quantitative statement about breadth,
which is the only thing separating the proved region from the literal source.

Falsifiers: a prefix sum exceeding a value returned by `bound_for`; a `j≥j₀(h)` at which the
LK-09 parameters violate (C_r); a tick `n` with powerful part above `√(8n)log(8n)`.


## Addendum: numerical certificate boundary and breadth (2026-12-25)

[LP-06](LATITUDINIS.md) reproduces a positive analytic bound that underflowed to 0 in the legacy floating API and repairs that defect. The numeric tables above are diagnostic evaluations of the proved analytic bound, not exact outward enclosures. Use the new integer-input `bound_exact` for a conservative rational certificate. LP-01–03B address the next lamp: growing support, short-period breadth screening, a model with both scale coordinates vanishing, and an authentic four-pole subseries with unbounded retained primes. The literal BBP conductor is not shown to obey the screening hypotheses.
