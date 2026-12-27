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
| LK-S2 | Normality on towers for `0<λ≤1/2` | CLOSED for fixed `λ>0` on fixed finite support by PP-02/03 ([POLI_POLORUM](POLI_POLORUM.md)); extended to `λ_j→0` by LK-09 | See below |
| AD | Adjudication of PP-01–07 at `f2f0efb1` ([DESCENT §1](DESCENT.md)) | CONFIRMED by step-by-step re-derivation; not formalization | Donor tests and receipt reproduced; new holdouts in `tests/test_principia_scalae_descent.py` |
| LK-08 | Explicit descent inequality (LK-8): `p` odd, `b≡1 (p)`, modulus `p^e`, any `(g,H,r)` satisfying (C_r), every prefix `L≤X` | PROVED LOCAL | Every feasible triple checked against direct maxima on four small moduli (not only the optimum); non-power windows; depth-one hypothesis measured; rejects infeasible triples |
| LK-09 | `Θ_(m)=Σ_j 16^{-n_j}/9^{jm_j}` is 16-normal whenever `m_j` is nondecreasing with `m_j2^{m_j}=o(j)`; `λ_j=1/m_j→0` | PROVED LOCAL | Proof's explicit parameters verified to satisfy (C_r) for `3≤j<1500`, `j=10⁴,10⁵,10⁶`, `v∈{0,1,2,5}` |
| LK-10 | (a) powerful part of `den(U_n)` has log at most `√(8n)log 8n`; (b) a lag `d` removes at most `d log 16` nats; (c) shares at `n=120,240,480` | (a),(b) PROVED; share `→0` needs PF-05b (CITED); (c) OBSERVED | Exact factorization of `den(U_n)`; a tick with larger powerful part refutes (a) |
| LK-σ | Descent with growing prime support (the breadth axis) | ANSWERED by LP-01–03B ([LATITUDINIS](LATITUDINIS.md)): support may grow when synchronization cost is subdominant; `(λ,σ)→(0,0)` is not an obstruction. The Reading paragraph of LK-10 is WITHDRAWN | See [SORTES §0](SORTES.md) |
| AD-2 | Adjudication of LP-01–06 at `fbb74649` ([SORTES §1](SORTES.md)) | CONFIRMED by step-by-step re-derivation; not formalization | Donor tests and receipt reproduced; LP-06 underflow reproduced in `tests/test_principia_scalae_sortes.py` |
| LK-11 | Exact factorization of `E e(h(U_m-U_n))` into carried-state factor times a product of coin factors of modulus `|cos(πΔh16^{m-j}r(j))|` | PROVED LOCAL | Full enumeration of all coin patterns, 14 cases, three laws; dependent coins break it (mutation) |
| LK-12 | Every nonzero `{-1,0,1}`-combination of the lag bank `[(2+ε)log_16B,(3-ε)log_16B]` is a chirp with sum `≤(9.4/H'+6.4H')B^{1-ε}`; bank-product bound `B(3/4)^s+…` | PROVED LOCAL (extends LP-04 from pairs to all combinations) | Exact `r'` against `[λ_1,λ_2]` on shells up to `10^6`; window hypothesis for all dyadic `2^{10}≤B<2^{400}`; measured chirp sums below the bound |
| LK-13 | For independent fair coins (deletion or sign) on every term, `E|W_N(h)|²≤C_hN^{-0.085}` and the member is 16-normal almost surely; almost every sub-series of the BBP series is normal | PROVED LOCAL; second-moment method CLASSICAL (Davenport–Erdős–LeVeque) | A member family with positive probability of non-normality refutes it; nothing finite can |
| LK-14 | Coins on a set of ticks of density zero (`g_B | n`) suffice; for a.e. `A⊂S` both `X_A` and `π/16-X_A` are normal | PROVED LOCAL | Stride table; residue classes meet the bank `≥⌊5 ln ln B⌋` times at `B=2^{300},2^{1000},2^{4000}` |
| LK-15 | (a) normality is a tail event; (b) the law is singular, box dimension `≤1/4`; (c) `π/16=π_A+π_{A^c}` with both normal a.s.; (d) members are heavy and broad; (e) finite digit statistics; (f) the gap to π | (a)–(c) PROVED LOCAL; (d),(e) OBSERVED; (f) reading | Exact split identity; exact factorization of `den(U_n)` for a member |
| LK-coins | Fewer coins: bounded, then `o(1)`, per window; zero coins is π | OPEN | Next lamp |
| LK-frontier | Cross-kick, seed-coupled estimate (TARGET PS); R0, (CH), R1; base-16 normality of π | **OPEN** | No estimate for the literal source is proved here |

Not claimed: any estimate for the literal zero-seeded four-pole source; any statement about
RH, Collatz or physical readings; priority for LK-01–04.
