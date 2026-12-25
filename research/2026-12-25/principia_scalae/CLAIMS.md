# LK scoped claim ledger

Local ledger, candidate for later reviewed integration; the canonical ledger is not edited.
PROVED LOCAL means a complete paper derivation in [LADDER.md](LADDER.md) inside the stated
domain, without formalization or external review. CLASSICAL keeps the original authors'
attribution. OBSERVED means exact finite replay. Prefix `LK` was unused in
`docs/CLAIM_NAMESPACE_REGISTRY.json` and in `docs/`, `research/` at main `08c107e1`.

| ID | Statement and domain | Status | Crucible / falsifier |
|---|---|---|---|
| LK-01 | Unit orbit sums modulo any `m` coprime to `b`: complete twisted `≤√m`; incomplete `≤√m(ℓ/τ+2+log τ)`; `ord_{D/g}(b) ≥ ord_D(b)/g` | CLASSICAL (Korobov), proved in full | Exhaustive `b∈{2,10,16}`, `m≤64`, all units, all twists, 92,609 incomplete cases; holdout bases 3, 7; non-unit mutation at `m=57` exceeds `√m` |
| LK-02 | Exact block form of a kick source; tail `≤2C b^{-(n_{k+1}-n)}`; completion cost `≤2C` per kick | PROVED LOCAL | Exact `Fraction` identity against direct `b^nα mod 1` on the ternary lane and on a signed non-tower bank |
| LK-03 | Finite block inequality (LK-3); (A) `√D_k/τ_k→0` and (B) `Σ_{k≤K}√D_k(2+log D_k)=o(n_K)` imply base-`b` normality; any bank of towers | PROVED LOCAL; one tower CLASSICAL (Bailey–Crandall 2002, Thm 4.8) | Bound checked on tower and non-tower banks; order-2 conductor shows (A) cannot be dropped |
| LK-04 | `β=Σ_j 4/(9^j16^{(9^j+7)/8})` is 16-normal; blocks are exactly three laps; full-block sums vanish exactly when `v_3(h)≤2k-2` | PROVED LOCAL instance; CLASSICAL family (generalized Stoneham) | Orders `3^{2k-1}` to `k=8`; coset `1+3Z`; resonant `h=27` does not vanish; mutated kick time changes the states |
| LK-05 | Four lanes at the ternary ticks: `√D_k/τ_k = 9.5, 13.7, 60.8, 64.5`, gap below the square-root lap, `k≤4` | OBSERVED finite | Exact integers; not an asymptotic statement |
| LK-06 | At unit gaps every term of (LK-3) is `≥2`: the block inequality is vacuous for the literal source; `λ_π=0` given PF-05b | PROVED (vacuity); asymptotic CITED, not replayed | `log den(U_n)/n = 5.42, 6.02, 5.86, 5.93` at `n=30,60,120,240` |
| LK-07 | Innovations `e(M_n r(n))-1` are identical for every seed | PROVED, trivial; scope note | Exact for seeds `0, 1/16, 1/3, -22/7`, 400 ticks |
| SN-1..4 | Scope notes on CP-14, CP-15/DGm-07, DGm-03 at pinned commits ([ROUTE §6](ROUTE.md)) | READING with proofs where stated; donors unchanged | SN-2 would be refuted by a seed on which the CP-15 limit differs |
| LK-S2 | Normality on towers for `0<λ≤1/2` | OPEN; literature pointer UNVERIFIED | Next lamp |
| LK-frontier | Cross-kick, seed-coupled estimate (TARGET PS); R0, (CH), R1; base-16 normality of π | **OPEN** | No estimate for the literal source is proved here |

Not claimed: any estimate for the literal zero-seeded four-pole source; any statement about
RH, Collatz or physical readings; priority for LK-01–04.
