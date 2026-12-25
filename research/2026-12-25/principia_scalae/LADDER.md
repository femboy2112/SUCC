# PRINCIPIA SCALAE — the laps-per-kick ladder

2026-12-25. Additive research packet on main `08c107e1c8d963841d947a23213c4764640798c1`.
No donor, canonical ledger, registry, integration or main edits. **Base-16 normality of π
remains OPEN.** This file proves normality for a class of *kick sources* that contains a
literal sub-series of the four-pole BBP source, measures exactly where the method stops, and
places π on the same scale. [Route and consolidation](ROUTE.md) · [claims](CLAIMS.md) ·
[validation](VALIDATION.md)

## 0. Hole contract

**Steelman.** The repository's recurring picture is that an arithmetic rail carries the
orbit around a finite clock, and that a truth which is exact at the finite places can be
transferred to the real place when the rail is run far enough
([PT-06(e)](../../2026-12-11/principia_portarum/THEOREMS.md)). The strongest faithful
reading is quantitative: *how many laps of its current clock does the orbit complete before
the source kicks it onto a new clock?* Make that number the variable, prove everything that
can be proved as a function of it, and read off where π sits.

**Rivals.** (A) Sparsity of kicks alone forces equidistribution. (B) The multiplicative
order of the radix on the current conductor must also be large. (C) The tower structure of
Stoneham-type constants survives when all four BBP lanes are kept. LK-03's control refutes
A, LK-03 proves B is sufficient together with sparsity, LK-05 observes that C fails at the
first four ternary ticks.

**Attribution.** LK-01 is Korobov's orbit bound; LK-03 for a single tower `c^n` is
Bailey–Crandall, *Random generators and normal numbers*, Experimental Mathematics 11 (2002),
Theorem 4.8 (growth exponent γ > 1/2) and Corollary 4.9, building on Stoneham (1973) and on
Korobov as cited there (their Lemma 4.5). The proofs below are written out in full so that
nothing is imported except Wall's criterion (normality in base `b` ⇔ `b^n α` is uniformly
distributed modulo one) and Weyl's criterion. The formulation for arbitrary denominator
banks in terms of the reduced block conductor `D_k` and the order `τ_k`, the BBP lane
instance LK-04 and the placements LK-05/06 are local to this packet. No priority is claimed.

Notation: `e(x)=exp(2πix)`, `b≥2` an integer radix, `ord_m(b)` the multiplicative order of
`b` modulo `m` for `gcd(b,m)=1`, with `ord_1(b)=1`. Logarithms are natural.

## LK-01. Orbit sums of a unit radix [CLASSICAL, proved here]

Let `m≥1`, `gcd(b,m)=1`, `τ=ord_m(b)`, `gcd(a,m)=1`, `c∈Z`, and

    T(a,c) = Σ_{t=0}^{τ-1} e(a b^t/m + c t/τ).

**(a) Complete twisted sum.** `|T(a,c)| ≤ √m`.

*Proof.* Both factors are `τ`-periodic in `t`, so reindexing `t→t+s` gives
`T(a b^s,c)=e(-cs/τ)T(a,c)`. The residues `a b^s`, `0≤s<τ`, are distinct modulo `m`
because `a` is a unit. Hence

    τ |T(a,c)|² ≤ Σ_{x mod m} |T(x,c)|²
                = Σ_{t,t'} e(c(t-t')/τ) Σ_{x mod m} e(x(b^t-b^{t'})/m) = m τ,

since `b^t≡b^{t'} (mod m)` with `0≤t,t'<τ` forces `t=t'`. ∎

**(b) Incomplete sum.** For every integer `ℓ≥0`,

    | Σ_{t=0}^{ℓ-1} e(a b^t/m) | ≤ √m ( ℓ/τ + 2 + log τ ).

*Proof.* Write `ℓ=qτ+ℓ₀`, `0≤ℓ₀<τ`. The `q` full periods contribute `q·T(a,0)`, at most
`(ℓ/τ)√m` by (a). For the remainder insert
`1[t<ℓ₀] = τ^{-1} Σ_{c mod τ} Σ_{u<ℓ₀} e(c(t-u)/τ)` for `0≤t<τ`:

    Σ_{t<ℓ₀} e(a b^t/m) = τ^{-1} Σ_{c mod τ} T(a,c) Σ_{u<ℓ₀} e(-cu/τ).

The inner geometric sum is `ℓ₀` at `c=0` and at most `1/(2‖c/τ‖)` otherwise. Pairing `c`
with `τ-c` gives `Σ_{c=1}^{τ-1} 1/(2‖c/τ‖) ≤ τ Σ_{1≤c≤τ/2} 1/c ≤ τ(1+log τ)`. With (a) the
remainder is at most `√m(ℓ₀/τ+1+log τ) ≤ √m(2+log τ)`. For `τ=1` the remainder is empty. ∎

**(c) Reduction of a non-unit frequency.** Let `D≥1`, `gcd(b,D)=1`, `gcd(u,D)=1`, `h≠0`,
`g=gcd(h,D)`, `D'=D/g`. Then `h u b^t/D = a b^t/D'` with `a=(h/g)u` a unit modulo `D'`, and

    ord_{D'}(b) ≥ ord_D(b)/g.

*Proof.* `b^{ord_{D'}(b)}` lies in the kernel of `(Z/D)^× → (Z/D')^×`, whose order is
`φ(D)/φ(D') ≤ g`. ∎

The unit hypothesis in (a) is necessary: for `m=57`, `b=2`, `a=19` the complete sum has
modulus `9>√57` (test `test_lk01_unit_hypothesis_is_needed`). After the reduction (c) the
bound holds at modulus `3`.

## LK-02. Kick sources and their exact block form [PROVED LOCAL]

A **kick source** in radix `b` is a strictly increasing sequence of ticks
`1≤n_1<n_2<…` with rationals `c_k`, `|c_k|≤C`, whose reduced denominators are coprime to
`b`. Put

    α = Σ_{k≥1} c_k b^{-n_k},   V_k = Σ_{j≤k} c_j b^{n_k-n_j} ≡ u_k/D_k (mod 1),

with `gcd(u_k,D_k)=1`, `gcd(D_k,b)=1`. Call `D_k` the block conductor, `τ_k=ord_{D_k}(b)`
its lap length and `L_k=n_{k+1}-n_k` the gap. For `n_k≤n<n_{k+1}` and `t=n-n_k`,

    b^n α ≡ u_k b^t / D_k + ρ_n (mod 1),   0 ≤ |ρ_n| ≤ 2C b^{-(n_{k+1}-n)}.

*Proof.* `b^n α = b^t V_k + Σ_{j>k} c_j b^{n-n_j}`, and `n_j-n ≥ (n_{k+1}-n)+(j-k-1)`, so
the tail is at most `C b^{-(n_{k+1}-n)} Σ_{i≥0} b^{-i}`. ∎

Consequently `Σ_{n_k≤n<n_{k+1}} |ρ_n| ≤ 2C/(b-1) ≤ 2C`: the real completion costs a bounded
amount **per kick**, wherever the kick falls. The literal zero-seeded BBP recurrence is the
kick source with `b=16`, `n_k=k`, `c_k=r(k)`; its block states are the repository's `U_n`.

## LK-03. The block inequality and the normality criterion [PROVED LOCAL; CLASSICAL for one tower]

**Finite inequality.** Let `h≠0`, `n_K≤N≤n_{K+1}`, `ℓ_k=L_k` for `k<K`, `ℓ_K=N-n_K`,
`g_k=gcd(h,D_k)`, `D'_k=D_k/g_k`, `τ'_k=ord_{D'_k}(b)`. Then

    | Σ_{n_1≤n<N} e(h b^n α) |
        ≤ Σ_{k=1}^{K} √D'_k ( ℓ_k/τ'_k + 2 + log τ'_k ) + 4π|h| C K.          (LK-3)

*Proof.* On block `k` replace `e(h b^n α)` by `e(h u_k b^t/D_k)`; the error is at most
`2π|h||ρ_n|`, summing to at most `4π|h|C` per block by LK-02. Apply LK-01(c) and then
LK-01(b) with modulus `D'_k`. ∎

**Theorem.** Suppose

    (A)  √D_k / τ_k → 0,
    (B)  n_K^{-1} Σ_{k≤K} √D_k (2 + log D_k) → 0.

Then `α` is normal in base `b`.

*Proof.* Fix `h≠0`. By LK-01(c), `D'_k≤D_k` and `τ_k/|h| ≤ τ'_k ≤ D_k`, so the `k`-th term
of (LK-3) is at most `|h| ℓ_k √D_k/τ_k + √D_k(2+log D_k)`. The first parts sum to a weighted
mean of a null sequence with total weight `N-n_1→∞`, hence `o(N)` by (A). The second parts
sum to `o(n_K)=o(N)` by (B). Each summand in (B) is at least `2`, so `K=o(n_K)` and the
last term of (LK-3) is `o(N)`. The first `n_1` ticks are a bounded prefix. Thus
`N^{-1}Σ_{n<N}e(h b^n α)→0` for every `h≠0`, which is Weyl's criterion for `(b^n α)`, and
Wall's criterion gives normality. ∎

**The two hypotheses in one picture.** (A) says a lap is long compared with the square root
of the track: the rail is not a short cycle. (B) says the source waits more than a
square-root lap before kicking again. In the exponent `λ = liminf log L_k / log D_k` the
theorem needs `λ>1/2` together with (A). Bailey–Crandall's hypothesis for a single tower is
the same threshold.

**Several towers at once.** Nothing in the theorem asks for a single tower. For kicks on
`9^i` and `5^j` in base 16 the conductor is `D=9^i5^j` and
`ord_D(16)=3^{2i-1}5^{j-1}=D/15` (test `test_lk03_two_towers_order`), so (A) holds and (B)
is again a square-root gap condition on the *product* conductor.

**Control for rival A (sparsity alone).** Modulus `255=16²-1` has `ord_255(16)=2`. The
orbit `16^t/255` has two points; `|Σ_{t<4000}|/4000 = 0.983` (receipt
`LK-03_control_order`). Arbitrarily long gaps on such a conductor never equidistribute.
(LK-3) correctly returns a bound larger than the trivial one there.

## LK-04. A literal BBP lane that is normal [PROVED LOCAL instance; CLASSICAL family]

The first pole of the four-pole source is `4/(8n-7)`. Its denominator is a power of three
exactly when `8n-7=9^j`, i.e. at the ternary birth ticks `n_j=(9^j+7)/8`
(`2, 11, 92, 821, 7382, 66431, …`). Define the **ternary lane constant**

    β = Σ_{j≥1} 4 / ( 9^j · 16^{(9^j+7)/8} ).

**Theorem.** `β` is normal in base 16, hence in base 2.

*Proof.* Here `c_j=4/9^j`, `C=4/9`. In `V_k=Σ_{j≤k}4·16^{n_k-n_j}/9^j` the term `j=k` has
reduced denominator `9^k` and the others divide `9^{k-1}`, so `D_k=9^k`. Lifting the
exponent at `3`, `v_3(16^t-1)=1+v_3(t)`, so `τ_k=ord_{3^{2k}}(16)=3^{2k-1}=D_k/3`. Thus
`√D_k/τ_k=3^{1-k}→0`, which is (A). `Σ_{k≤K}3^k(2+2k log 3) ≤ 3^{K+1}(1+K log 3)` and
`n_K=(9^K+7)/8`, which is (B). Apply LK-03; normality in base `2^4` is normality in base 2. ∎

**(b) Exact laps.** The gap is `L_k=(9^{k+1}-9^k)/8=9^k=3τ_k`: every block is exactly three
laps. The subgroup `1+3Z` of `(Z/3^{2k})^×` has order `3^{2k-1}=τ_k` and contains 16, so one
lap of the block orbit is the whole coset `u_k(1+3Z)`. For any `h`,

    Σ_{y mod 3^{2k-1}} e(h u_k (1+3y)/3^{2k})
        = e(h u_k/3^{2k}) Σ_{y mod 3^{2k-1}} e(h u_k y/3^{2k-1}),

which is **exactly** zero unless `3^{2k-1} | h`, because `u_k` is a unit. So a full block
contributes nothing to the rational Weyl sum once `v_3(h)≤2k-2`; only the finitely many
early blocks with `3^{2k-1} | h` survive. The receipt shows `0` for `h∈{1,2,5,16}` and the
predicted early-block residue for `h∈{3,9,27}`; at `N=n_7=597872` the proved bound on
`|W_N(h)|` is below `0.034` for all seven tested `h`. This is the "perfect lap" case of the
steelman: equidistribution is a finite-group count, and the real place inherits it because
the completion costs `O(1)` per kick.

`β` is a generalized Stoneham constant in base 16 over the tower `3^{2j}`. Its interest
here is its **location**: it is a sub-series of lane 0 of the literal BBP source, taken at
that lane's own ternary births.

## LK-05. Keeping all four lanes breaks the tower [OBSERVED finite; obstruction]

Keep all four signed poles but only at the same ticks `n_j=(9^j+7)/8`. The other three
lanes inject the odd parts of `2n-1`, `8n-3`, `4n-1`, which are unrelated to the tower:

| `k` | `n_k` | `log D_k` | `τ_k` | `√D_k/τ_k` | gap | `√D_k(2+log D_k)` |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 6.71 | 3 | 9.54 | 9 | 2.5·10² |
| 2 | 11 | 17.11 | 378 | 13.7 | 81 | 9.9·10⁴ |
| 3 | 92 | 35.92 | 1037610 | 60.8 | 729 | 2.4·10⁹ |
| 4 | 821 | 53.58 | 6677020350 | 64.5 | 6561 | 2.4·10¹³ |

Both hypotheses fail on this finite range: the lap ratio in (A) grows, and the gap is far
below the square-root lap in (B). This is a four-row exact observation, not an asymptotic
theorem. It measures the statement "for π the conductors do not form a tower" on the
smallest non-trivial sub-source. Restoring (B) for all four lanes needs gaps beyond
`(n_1⋯n_k)^2`; (A) then asks that 16 have order beyond `√D_k` on products of unrelated
primes, an Artin-type input that is **not** available for individual moduli.

## LK-06. Where the literal source sits [PROVED vacuity + CITED asymptotics]

For the literal source `L_k=1`. Then `ℓ_k/τ'_k+2+log τ'_k ≥ 2`, so every term of (LK-3) is
at least `2√D'_k ≥ 2`, above the trivial bound `1` per tick: the block inequality is vacuous
for every `h`, at every `N`, **whatever** the conductors are. With the saturation theorem
`log den(U_n)=(6+o(1))n`
([PF-05b](../../2026-11-04/frobenius_prime_saturation/CLAIM_LEDGER.md), cited, not
replayed; the probe finds `5.42, 6.02, 5.86, 5.93` at `n=30,60,120,240`), the laps exponent
is `λ_π = lim log 1/log D_n = 0`.

In the normalized anchor chart of COHAERENTIAE PRIMARIAE the picture is the same one scale
down: CP-14 (pinned in [ROUTE §6](ROUTE.md)) shows that the anchor moves by pure radix
multiplication except on about `(50/3)N/log N` structural event ticks, so the gap is of
order `log n` against a conductor with `log H_n∼2n`. Again `λ=0`; the gap is about
`log log` of the track.

**Consequence.** Every proved rung of this ladder obtains its cancellation *inside* a
block, between two kicks. At `λ=0` there is no inside. Any proof for π must take its
cancellation **across** kicks, and therefore from the law that relates consecutive kicks
(the four signed poles and the zero seed), not from the clocks.

## LK-07. A force-only statistic cannot be the cross-kick estimate [PROVED, trivial; scope note]

For every seed `s`, every tick `n` and every integer `M`,
`M(U_n(s)-16U_{n-1}(s)) = M r(n)`. Hence any statistic built from innovations of the form
`e(M_n r(n))-1` — with `M_n` any conductor computed from the forcing — takes the same value
on the zero seed, on the alias seed `1/16` and on the locked seed `-π/16`, whose completed
phase is identically zero. By
[XB-01](../../2026-12-14/principia_reditus/bbp/MANUSCRIPT.md) such a statistic cannot
separate the literal source from a non-normal same-force rival. The scope note on CP-15 and
DGm-07 in [ROUTE §6](ROUTE.md) applies this.

## 8. Verdict and next lamp

**PROVED LOCAL / CLASSICAL:** LK-01 orbit bounds, LK-02 block form with `O(1)` completion
cost per kick, LK-03 finite inequality and criterion, LK-04 normality of the ternary lane
constant with exact three-lap blocks, LK-06 vacuity at unit gaps, LK-07 seed-blindness of
force-only innovations. **OBSERVED:** LK-05 four exact rows. **REFUTED:** sparsity alone
(order-2 control); unit-free orbit bound (modulus 57). **OPEN:** every rung with
`0≤λ≤1/2`; base-16 normality of π.

**The rungs, in order.**

| Rung | Gap against conductor | Status |
|---|---|---|
| S1 | `λ>1/2`, order condition (A), any bank of towers | PROVED here (LK-03); one tower CLASSICAL |
| S2 | `0<λ≤1/2`, prime-power towers | OPEN here. Short orbit sums modulo a high prime power are polynomial Weyl sums in `t` (`16^t=Σ_j C(t,j)15^j` 3-adically), the setting of Vinogradov-type bounds of Korobov and Postnikov–Gallagher. **UNVERIFIED POINTER**: no exact statement was checked in this session |
| S3 | `0<λ≤1/2`, unrelated primes | OPEN. Complete sums over subgroups of size `p^γ` are bounded by Bourgain–Glibichuk–Konyagin (Theorem 1.1 as quoted in [arXiv:2401.04756](https://arxiv.org/abs/2401.04756)); the accumulation of old primes in `D_k` is not handled by that theorem |
| S4 | `λ=0`, structured kicks | OPEN. The literal source is here (LK-06) |

**Next lamp (one step).** Rung S2 on the ternary lane: replace the birth ticks by
`n_{j+1}-n_j≈9^{λj}` with `λ<1/2`, write the block sum as a polynomial Weyl sum of degree
about `2j` over the 3-adic expansion of `16^t`, and decide whether a stated classical bound
gives `o(L_j)`. A yes extends LK-04 to every `λ>0` on towers; a no locates the first rung
where the kick law itself must be used. Either outcome is a theorem about a sub-source of
BBP rather than another equivalent form of the target.

Falsifiers of this packet: a kick source satisfying (A) and (B) with a non-vanishing Weyl
mean; a block sum of the ternary lane with `v_3(h)≤2k-2` that is nonzero; a unit orbit sum
exceeding `√m`.


## Addendum: PRINCIPIA POLI POLORUM (2026-12-25)

[PP-02/03](POLI_POLORUM.md) extends the historical S2 row above to **every fixed positive scale on a fixed finite prime support**, with an explicit last-block hypothesis; PP-04 applies it to all fixed pole orders. PP-05 proves a synchronized four-pole subseries normal. The literal unrestricted same-tick source is not covered: PP-06 identifies the cross-kick correction budget. The original estimates and observations are unchanged. See [scoped ledger and validation](POLI_POLORUM_CLAIMS.md). Base-16 normality of π remains OPEN.
