# PRINCIPIA SCALAE III — SORTES: almost every sub-series of the BBP formula is normal

2026-12-25. Fifth layer of PR #1061, on LATITUDINIS PRIMARIAE at
`fbb74649`. Additive; no donor theorem, canonical ledger or registry is changed.
**Base-16 normality of π remains OPEN. Nothing here proves it.**
[Ladder](LADDER.md) · [Descent](DESCENT.md) · [Latitudinis](LATITUDINIS.md) ·
[Route](ROUTE.md) · [Claims](CLAIMS.md) · [Receipt](SORTES_RESULTS.json)

## 0. What happened, and the change of axis

LATITUDINIS answered the next lamp of [DESCENT](DESCENT.md) and corrected its reading.
LP-03 builds a zero-origin constant whose coordinates `(λ,σ)` both tend to zero and which is
normal; LP-03B does it with a literal four-pole sub-series. So `(0,0)` is not an obstruction.
The **Reading** paragraph of LK-10 overstated: what stops descent is not the weight of the
breadth but the cost of synchronizing it. LK-10(a)–(c) stand as inequalities and
measurements; the reading is withdrawn in favour of LP-03's. LP-06 also found a real defect
in `descent.py` (a finite log bound exponentiated to exactly `0.0`); the receipts were
unaffected because they report logarithms, and the donor's repair is correct.

All constants proved normal so far, by either model, are **light**: the conductor of the
state has `o(n)` nats at tick `n` (`log Q_j≈j²` against `n_j≈9^j` in LP-03). The literal
source is **heavy**: about `6n` nats, almost all of it first powers of unrelated primes, with
a kick at every tick. No theorem so far lives there.

This file changes the axis. Instead of thinning the source until an orbit argument works,
keep the source in its own regime and randomize as little as possible.

> Flip a fair coin for each term of `π/16 = Σ_n r(n)16^{-n}` and delete the term on tails.
> **With probability one the number that remains is normal in base 16** (LK-13). It still
> has a kick at about half of all ticks and a heavy, broad conductor (LK-15(d)). Coins on a
> set of ticks of density zero already suffice (LK-14). π is the outcome in which no coin
> lands tails.

This is a typicality theorem in the tightest ensemble yet around the literal source: every
member has zero seed, rational states and terms taken from π's own series. It is not a
proof for the one member that matters, and §LK-15(f) says exactly what separates them.

## 1. Adjudication of LATITUDINIS PRIMARIAE [step-by-step re-derivation; not formalization]

| Claim | Verdict | Checked |
|---|---|---|
| LP-01 | CONFIRMED | Window `C(P)^{-r}Q^{θ-rε}≤M≤R(P)^rQ^θ`; the example needs only `Σ_{p≤y}(p-1)=o(Ey)` |
| LP-02 | CONFIRMED | `B | 16^{sd}-1` exactly; `A/(Gs)≤M_s≤A` by LTE; one differencing step |
| LP-03 | CONFIRMED | `ord_{p_i}(16)=2^i`; numerator of the state is a unit at `3`, at the new prime and at every old prime; `gcd(9^j,16^{2^j}-1)=3` |
| LP-03B | CONFIRMED | `p_i≡1 (mod 8)` (`p_4=641`); integrality of the four arrivals; `AB | Q | 13AB`; `d=3·2^i`, `G≤9` |
| LP-04 | CONFIRMED | Derivative size `16^e/B³`, monotone; integral and sum–integral bounds. Note `v_d(n)=e(h(16^dT_n-T_{n+d}))`: a statement about the Green tail, seed-blind as the donor says |
| LP-05 | CONFIRMED | Row-sum bound on the Gram matrix; the donor's own caveat on moving state frequency is essential |
| LP-06 | CONFIRMED | Reproduced: the donor's instance has log bound about `-1482` and `exp` of it is `0.0` in double precision; the repair and `bound_exact` are sound |

No mathematical defect found. The donor's tests pass and its receipt reproduces here.

## Notation

`e(x)=exp(2πix)`. `r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)=R(8n-7)` with the exact
representation `R(s)=∫_0^5 w(t)(s+t)^{-2}dt`, `w=4,2,1` on `[0,3],(3,4],(4,5]` (PP-01).
Hence for real `x≥2`, with `s=8x-7`,

    240/(s+5)³ ≤ -r'(x) ≤ 240/s³,        5760/(s+5)⁴ ≤ r''(x) ≤ 5760/s⁴.        (N)

A **coin law** is a pair of integers `u<v`; `Δ=v-u`. Deletion is `(0,1)`, sign flip is
`(-1,1)`. Let `ξ_1,ξ_2,…` be independent, each uniform on `{u,v}`, and

    U_0=0,  U_n=16U_{n-1}+ξ_n r(n),      α_ξ=Σ_n ξ_n r(n)16^{-n}.

Then `16^nα_ξ=U_n+T_n^ξ` with `|T_n^ξ|≤max(|u|,|v|)(8n+1)^{-2}`. Deterministic terms are
allowed: on a set of ticks the coin may be replaced by the constant 1.

## LK-11. Exact factorization of every lag correlation [PROVED LOCAL]

For `n<m` and integer `h`,

    E e(h(U_m-U_n)) = E[e(h(16^{m-n}-1)U_n)] · ∏_{j=n+1}^{m} E e(hξ_j 16^{m-j}r(j)),

and each coin factor has modulus `|cos(πΔh·16^{m-j}r(j))|`; a deterministic term
contributes a factor of modulus one.

*Proof.* `U_m-U_n=(16^{m-n}-1)U_n+Σ_{n<j≤m}ξ_j16^{m-j}r(j)`. The first summand depends on
`ξ_1,…,ξ_n`, the others on distinct later coins. `E e(ξc)=e((u+v)c/2)cos(πΔc)`. ∎

This is the only place randomness is used. The identity is exact: it is checked by full
enumeration of all coin patterns, for five `(n,m,h)` under both laws in the receipt and nine
further cases in the tests, including an unbalanced law `{0,3}`, to `10^{-12}`.

The first factor is the **carried state**. The product is the **innovation**. For the
literal source the innovation is the single unimodular number `e(hJ_{n,m-n})` of PP-06.

## LK-12. The resonant bank is jointly equidistributed [PROVED LOCAL]

Fix `0<ε<1/2`, a dyadic `B≥2^{10}`, and the bank of lags

    I_B = { i ∈ Z : (2+ε)log_16 B ≤ i ≤ (3-ε)log_16 B },     s_B=|I_B| ≥ (1-2ε)log_16 B - 1.

**Lemma (chirps).** Let `k∈{-1,0,1}^{I_B}` be nonzero, `H'≥1` an integer and
`Φ(x)=H'Σ_i k_i16^i r(x-i)`. Then

    | Σ_{B≤m<2B} e(Φ(m)) |  ≤  (9.4/H' + 6.4H') · B^{1-ε}.

*Proof.* Let `i*` be the largest index with `k_{i*}≠0`. On `[B,2B]` every argument `x-i`
lies in `[B-i_max,2B]`, and for `B≥2^{10}` the ratio of the upper bound in (N) at `x-i_max`
to the lower bound at `x` is at most 2 for `r'` and at most `2^{4/3}` for `r''`
(`derivative_window`). The lower-index terms carry total weight
`Σ_{i<i*}16^i<16^{i*}/15`. Hence the top term dominates both derivatives:

    (13/15)·240·H'16^{i*}/(16B)³ ≤ |Φ'(x)| ≤ (16/15)·480·H'16^{i*}/(8B-2)³,

and `Φ''` has constant sign, so `Φ'` is monotone. Call the two bounds `λ_1,λ_2`. Integrating
by parts, `|∫_B^{2B}e(Φ)| ≤ 2/(2πλ_1)+(2π)^{-1}∫|(1/Φ')'| ≤ 3/(2πλ_1)`. Comparing each sample
with its unit interval, `|Σe(Φ(m))-∫e(Φ)| ≤ ∫|(e(Φ))'| ≤ 2πλ_2B`. Insert
`B^{2+ε}≤16^{i*}≤B^{3-ε}`. ∎

LP-04 is the case of two nonzero entries. The point here is that *every* signed
combination of the bank is a chirp, because the scales `16^i` are geometrically separated.

**Lemma (bank product).** With `g(x)=3/4+cos(2πx)/4 ≥ |cos(πx)|` (from `|c|≤(1+c²)/2`) and
any subset `I'⊂I_B`,

    Σ_{B≤m<2B} ∏_{i∈I'} |cos(πH'16^i r(m-i))|  ≤  B·(3/4)^{|I'|} + (9.4/H'+6.4H')·B^{1-ε}.

*Proof.* Bound each factor by `g`, expand the product into `3^{|I'|}` characters
`e(H'Σk_iθ_i)` with nonnegative coefficients, total `1`. The term `k=0` has coefficient
`(3/4)^{|I'|}`; every other term is a chirp sum. ∎

Receipt: the measured shell means of the majorant product are `0.573, 0.575, 0.432` against
`(3/4)^s=0.5625, 0.5625, 0.4219` at `B=2^{10},2^{12},2^{14}`; the true product of `|cos|`
averages `0.418, 0.421, 0.268` against `(2/π)^s=0.405, 0.405, 0.258`. Every measured chirp
sum is below its proved bound.

## LK-13. Almost every coin member is normal [PROVED LOCAL]

**Theorem.** For either coin law, with `γ=0.085`, every `h≠0` and every `N`,

    E | N^{-1} Σ_{n≤N} e(hU_n) |²  ≤  C_h N^{-γ},

and almost surely `α_ξ` is normal in base 16 and in base 2.

In particular, for almost every set `A⊂N` (fair coins) the sub-series
`π_A=Σ_{n∈A}r(n)16^{-n}` is normal, and for almost every choice of signs
`Σ±r(n)16^{-n}` is normal.

*Proof.* Take `ε=0.086` and `H'=Δ|h|`. For `m` in the shell `[B,2B)` put
`d_B=⌈(3-ε)log_16B⌉+1`. If `n≤m-d_B`, every `j=m-i` with `i∈I_B` lies in `(n,m]`, so by
LK-11, `|E e(h(U_m-U_n))| ≤ P(m):=∏_{i∈I_B}|cos(πH'16^i r(m-i))|`. Therefore

    E|Σ_{n≤N}e(hU_n)|² ≤ N + 2Σ_{m≤N}( d_{B(m)} + m·P(m) ).

By LK-12, `Σ_{B≤m<2B}P(m) ≤ (4/3)B^{1-(1-2ε)log(4/3)/log 16}+C_hB^{1-ε} ≤ C_hB^{1-γ}`,
since `(1-2ε)·0.1037>0.085`. Summing `2B·C_hB^{1-γ}` over dyadic shells up to `N` gives
`C_hN^{2-γ}`; shells below `2^{10}` contribute a constant.

Let `N_k=k^{24}`. Then `Σ_kE|W_{N_k}|²<∞`, so almost surely `W_{N_k}(h)→0` (Chebyshev and
Borel–Cantelli), and `|W_N-W_{N_k}|≤2(N-N_k)/N_k→0` for `N_k≤N<N_{k+1}`. Intersect over
`h`. The raw phases `U_n` and the completed phases `16^nα_ξ` differ by `T_n^ξ→0`, so
`(16^nα_ξ)` is uniformly distributed; Wall's criterion gives normality. ∎

The second-moment method here is that of Davenport, Erdős and LeVeque (1963); the needed
step is proved above rather than cited.

## LK-14. Coins on a set of density zero suffice [PROVED LOCAL]

For a dyadic shell `B≥2^{10}` let `g_B=max(1,⌊s_B/(5 ln ln B)⌋)` and

    S = ∪_B { n∈[B,2B) : g_B | n }.

Toss coins only for `n∈S`; keep every other term. `|S∩[1,N]|=O(N·ln ln N/ln N)=o(N)`.

**Theorem.** Almost surely the resulting number is normal in base 16. Explicitly, for almost
every `A⊂S`, both

    X_A = Σ_{n∈A} r(n)16^{-n}      and      π/16 - X_A

are normal.

*Proof.* By LK-11 only the coins in `(n,m]` contribute, and for `m∈[B+d_B,2B)` the bank
indices with `m-i∈S` are `I_ρ={i∈I_B: i≡ρ (mod g_B)}`, `ρ≡m`, with
`|I_ρ|≥min(s_B,⌊5 ln ln B⌋)`. Run the bank-product lemma on each progression `m=ρ+g_Bt`: the chirp
lemma applies to `t↦Φ(ρ+g_Bt)` with `λ_1,λ_2` multiplied by `g_B` and `B/g_B+1` terms, giving
`3/(2πg_Bλ_1)+2πλ_2(B+g_B)`. Summing the `g_B≤log B` progressions,

    Σ_{B≤m<2B}P(m) ≤ B·(4/3)·max( (ln B)^{-5 ln(4/3)}, B^{-0.085} ) + C_hB^{1-ε}log B + d_B,

so `E|W_N(h)|²≤C_h(ln N)^{-1.43}`. With `N_k=⌊exp(k^{0.8})⌋` the series
`ΣE|W_{N_k}|²≤CΣk^{-1.14}` converges and `N_{k+1}/N_k→1`; conclude as in LK-13. The same
proof applies to `X_A` (law `(0,1)` on `S`, constant 0 elsewhere) and to `π/16-X_A`
(law `(0,1)` on `S`, constant 1 elsewhere). ∎

At accessible sizes this is not visible: `g_B=1` (a coin at every tick) until about
`B=2^{250}`, and `g_B=20` at `B=2^{4000}` (receipt). The density of coins tends to zero like
`ln ln N/ln N`. The sparse member in the receipt tosses coins on even ticks only, as an
illustration.

## LK-15. What the ensemble is, and what it is not [PROVED LOCAL / OBSERVED as marked]

**(a) Normality is a tail event.** Changing finitely many coins changes `α_ξ` by a rational
number, and adding a rational preserves normality (Wall). By LK-13 the tail event has
probability one. `π/16` is the member with every coin heads. It shares every finite prefix
of kicks with a full-measure set of normal members, and with the non-normal counterfeits of
TR-07. Prefixes decide nothing; this is the same lesson from the other side.

**(b) The law is singular.** After `N` coins the member lies in one of `2^N` intervals of
length at most `2·16^{-N}`, so the law of `α_ξ` is carried by a set of Lebesgue measure zero
and upper box dimension at most `1/4`; for the sparse coins of LK-14 the dimension is zero.
LK-13 is therefore not Borel's theorem. It is a non-autonomous relative of the theorem of
Dayan, Ganguly and Weiss ([arXiv:2002.00455](https://arxiv.org/abs/2002.00455)) that typical
points of a self-similar set with contraction `1/D` are `D`-normal under an irrationality
condition on the translations; here the translations `r(n)` are rational, and their growing
denominators and smooth dependence on `n` play that role through LK-12.

**(c) π is a sum of two normal sub-series of itself, in continuum-many ways.** For almost
every `A`, both `π_A` and `π_{A^c}` are normal (the map `A↦A^c` preserves the coin measure)
and `π_A+π_{A^c}=π/16`. By PP-07 this implies nothing about the sum.

**(d) The members live in the literal regime.** [OBSERVED] For the member with label `a`:
`66` and `134` kept ticks among the first `120` and `240`, `log den(U_n)/n=3.95, 4.44`,
`88` and `174` primes, powerful share `8.8 %, 6.3 %`. A kick at half of all ticks, a heavy
conductor, breadth without synchronization. These are the first constants proved normal
there, although only almost surely.

**(e) Finite observation.** [OBSERVED] On `12 000` hexadecimal digits, three random
sub-series, a complement, a sign member, a member with coins on even ticks only and π itself all give
`χ²` between `3.6` and `18.9` on 15 degrees of freedom and Weyl means of at most `0.018`.
The receipt cannot distinguish π from its siblings; that is the point, and it proves nothing.

**(f) What separates π from its siblings.** In LK-11 the innovation factor of a member
averages to `∏cos`, which LK-12 makes small. For the literal source the same factor is the
fixed unimodular number `e(hJ_{n,d})`, and the whole burden falls on the carried state
`e(h(16^d-1)U_n)`, exactly as PP-06 and LP-05 found. A coin is an independent source of
phase; the missing estimate for π says that the carried state supplies, across kicks, the
decorrelation that about `5 ln ln B` coins per window of `log B` ticks supply here. That is
"uniqueness → typicality" with a number attached.

The fence of [ROUTE §3](ROUTE.md) is consistent with this: the locked seed, the alias seed
and the counterfeits are not members of the ensemble, and no member is the literal source
except the all-heads corner, which has probability zero.

## 4. Verdict and next lamp

**PROVED LOCAL:** LK-11 factorization; LK-12 joint equidistribution of the resonant bank;
LK-13 almost sure normality of coin members with `E|W_N|²≤C_hN^{-0.085}`; LK-14 density-zero
coins; LK-15(a)–(c). **CONFIRMED:** LP-01–06. **OBSERVED:** LK-15(d),(e); the shell means.
**WITHDRAWN:** the Reading paragraph of LK-10. **OPEN:** the all-heads corner, that is,
base-16 normality of π; TARGET PS.

**Next lamp (one step): how few coins?** Coin density is an axis whose endpoint is
literally π, and every rung on it is in π's regime. LK-14 needs about `5 ln ln B` coins per
window because it uses only lags below `3 log_16 B`, where a first-derivative test works.
Lags up to `K log_16 B` are chirps of higher order and fall to van der Corput's `k`-th
derivative test, with the same top-term dominance. That should bring the requirement down
to a bounded number of coins per window, and then to `o(1)`. Each step down is a theorem
about numbers that differ from π by a thinner random sliver of its own terms. The last step,
zero coins, is the conjecture.

Falsifiers: a pair `(n,m)` and a coin law for which the two sides of LK-11 differ; a shell
and a nonzero `k` whose chirp sum exceeds the lemma's bound; a derivative of `Φ` outside
`[λ_1,λ_2]` on a shell `B≥2^{10}`.


## Addendum: thinner excitations and geodesic gauges (2026-12-25)

[AG-04/05](AEQUIVALENTIA.md) extends the next lamp to arbitrary fixed finite lag-scale ranges by finite differencing and proves, via a staged conditional-block argument, almost-sure normalization on a deterministic excitation set of size o(N/log N). Each fixed deterministic background is allowed; no simultaneous all-background realization or all-heads transfer is asserted. AG-01/02 make genuine pole/temporal gauge equivalence exact and show why LK-11's independent damping cannot be invoked for endpoint-compensated gauges. π normality remains OPEN.
