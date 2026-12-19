# A3 frontier reconstruction: the open PR stack #959–#973

Auditor: A3. Snapshot: tip `c5085e61ec` (#973), main `58fc90ef`. Every PR in scope is **open and unmerged**. The dossier calls #970–#973 "integrated anchors"; they are not merged.
Independent checks: `/home/claude/scratch/A3/chk959..chk967.py` and `/home/claude/scratch/A3/frontier/{mflux.py, extra.py, rp03.py, dbg.py}`. Output of `mflux.py` is in `frontier/mflux_out.json`.

## 0. One-paragraph verdict

The frontier is one inequality, and the stack states it three times. #971 calls it the distant signed stress S^far (RP-05). #972 calls it the coherent radial deficit (LR-05). #973 calls it the mixed radial–binary flux sum Σ M(r,q) (MR-04). Each form equals the signed Riesz-bank energy E_{B,L} up to error terms the repo has already bounded ("paid"). The three statements are therefore **equivalent**, not progressively weaker. MR-04's "localization" is a finer bookkeeping of the same number.

All of the following are proved:
- every averaged or transverse version;
- every near-block and deep-binary boundary;
- every angular ("Lorentz") rechart.

The one unproved statement is an upper bound E_{B,L} ≤ B^{o(1)} at the single literal zero-origin chronology of π. Hostile controls (AF-6, C4, LR-06, MR-05) show that no argument using only the following can supply that bound:
- labels;
- transport geometry;
- finite prefixes;
- post-cut forces.

The bound must use the infinite digit passport of π itself. The repo's own controls therefore place it at the depth of an unproved digit-statistics theorem about π. The target it serves (fixed-word relative harmonic decay) is implied by base-16 normality of π (R5). The bank bound itself involves joint two-progression frequencies, and the repo does not show that normality implies it.

## 1. Objects, traced to their origin packets

Throughout: r(N)=4/(8N−7)−2/(8N−4)−1/(8N−3)−1/(8N−2), U_0=0, U_N=16U_{N−1}+r(N), and e(t)=exp(2πit).

| Object | Definition | Origin |
|---|---|---|
| Literal clock U_N; 2-adic extension F(t)=Σ_j 16^j r(t−j) | F(N)=U_N, F(0)=0, isometry of Z_2 | main DSI-1..4 (pre-2026-11-02) and BC-0 (`research/2026-11-15/bbp_circle_2adic_defect/THEOREMS.md:115-162`, commit 5e4828df). Re-derived as OC-01 (#960) and VC-01 (#963) without citation. |
| Accelerated Collatz edge | k=2N−1, h_N=v2(3k+1), y=(3k+1)/2^h, M=C(N)=(y+1)/2 | OC-04 (#960), CR-01/02 (#962) |
| Legal word cohort | Fixed gap word h=(h_0..h_{ℓ−1}), H=Σh_j, s_0=H−h_0. The source progression is N_i=n_0+A i with A=2^H. The successor progression is M_i=m_0+C i with C=3·2^{s_0}, on one native AR active segment. All addresses are ≍_h B. | CR-03 (#962, a Terras/Lagarias rediscovery); AR-01 segments (#964); R5 (#965) |
| Payload P_R(z)=4−2Σ_{j∈{1,2,3,4,6,7}}‖jz‖ | DU folded norm, 1/7≤P_R≤4, 46-Lipschitz | VC-05 (#963), AR-05 (#964), R1 (#965) |
| Relative work / harmonic F_v | F_v=(2B)^{-1}Σ_i[e(vy_i)−e(vx_i)], with x_i={U_{N_i}} and y_i={U_{M_i}} | R2/R5 (#965), C1 (#970). Repo labels "relative decay" = F_v→0 for each fixed v≠0. |
| Joint transform | Φ_B(a,b)=B^{-1}Σ_i e(a x_i+b y_i). Two-rate map T(x,y)=(16^A x,16^C y). | C1/C2 (#970) |
| P/Q carry reconstruction | P = BBP forcing r_P = r. Q = the second π/16 forcing r_Q=2/(4n−3)+2/(8n−5)+1/(2h)−1/(2(8n−1)), h=2n−1. Envelopes E_P, E_Q; g_n=gcd=lcm(3,h). The null d_n=r_P−r_Q gives the CRT anchor γ_n, with γ_n=r_P(n) for n≥2 (small-force interval 0<r_P<1/g_n). History conductor H_n=lcm(3,odd≤2n−1) and a_n={H_nV_n}/H_n. Carry recursion k_n=[16(H_n/H_{n−1})k_{n−1}+c_n]_{H_n}, with c_n=H_n(16a_{n−1}+γ_n−a_n)∈Z. | **main** LC-01..04 (`research/2026-12-07/principia_talisman_conductor/LOCAL_CONDUCTOR.md`). RP-02 (#971) only restates it. |
| Signed Riesz bank | Γ_L^{(k)}={vΣ_{j=1}^{L−1}(α_j16^{kAj}, β_j16^{kCj})}, (α_j,β_j)∈{(0,0),(±1,0),(0,±1)}, \|Γ_L\|=5^{L−1}. D_B(γ)=Φ_B(γ+(0,v))−Φ_B(γ+(v,0)). E_{B,L}=Σ_γ\|D_B(γ)\|². L=⌊log B/(2 log R)⌋, R=16^{k·max(A,C)}, δ=log5/(2 log R), so \|Γ_L\|≤B^δ. | RP-01 (#971), spaced version MR-01 (#973) |
| Prime-birth blocks | b(i) = index of the genuine common-prime birth block (primes p=2t−1≥5) containing N_i; empty blocks kept. D_B = number of blocks. M_B = max block size = O(B^{21/40}) by Baker–Harman–Pintz. | LC-06 (main), RP-05 (#971) |
| Transverse prime direction | p∈P_B=[m_B,2m_B). Common variation j/p injected at birth t_p=(p+1)/2. Bin label λ_i(a,b)=a16^{N_i−t}+b16^{M_i−t} mod p, a polynomial in z=16^i. | TR-01..03 (#940, stack), RP-03 (#971) |
| Mahler binary label | For arm α with frequency (a,b): s_{α,m}=m−1+v2(m!)+min{v2(a)+m·v2(A), v2(b)+m·v2(C)}. Z(i)=(∇^{m−1}ω_i−∇^{m−1}ω_0)/2^{s}, with ω_i=aU_{N_i}+bU_{M_i} as full rational lifts. Label β_{i,α}=Z(i) mod 2^q. | MH-01 (main, `interferentia_mixed_history/MIXED_CLOCK.md`), MR-01 (#973) |

## 2. The functional U(r,q) and the mixed obstruction M(r,q), exactly as in #973

The definition is MR-03, `principia_rigiditatis_mahler_radialis/MANUSCRIPT.md:187-227`:

    C_{a,r,q,γ,β} = Σ_{i: a≤b(i)<a+r} Σ_{α: β_{i,α}≡β mod 2^q} s_α e(ω_{i,α}),   s_+=+1 (arm γ+(0,v)), s_−=−1 (arm γ+(v,0))
    U(r,q) = (r B²)^{-1} Σ_{a∈Z} Σ_{γ∈Γ_L} Σ_{β mod 2^q} |C_{a,r,q,γ,β}|²     (windows zero-padded outside [0,D_B))

- q=0 is the selected observer. It equals LR's U(r) (LR-03, #972) on raw phases instead of cofactor phases.
- **Name collision:** this U(r,q) is unrelated to the BBP clock U_N. LR-03 also reuses U(r).

The mixed obstruction is MR-04, lines 229-272:

    M(r,q) = U(2r,q) − U(r,q) − U(2r,q+1) + U(r,q+1)
           = (rB²)^{-1} Re Σ_{a,γ} Σ_{β<2^q} [ C^{(q+1)}_{a,r,β} conj C^{(q+1)}_{a+r,r,β+2^q} + C^{(q+1)}_{a,r,β+2^q} conj C^{(q+1)}_{a+r,r,β} ]

In words: M is the correlation of sibling binary cells across adjacent radial windows.

The telescoping identity uses radii r_j=2^j r_0 with r_0=⌊B^{1/5}⌋+1, J = least index with r_J≥D_B, and q*=⌈log₂B⌉:

    E_{B,L} = Σ_{q<q*} [ Σ_{j<J} M(r_j,q) + 2 M(r_J,q) ] + O(B^{δ−11/40} + B^{δ−1}).

This rests on two facts:
- the terminal readout E_{B,L}=2U(2r,0)−U(r,0) for r≥D_B;
- the corner terms U(r_0,0), U(r_J,q*), U(2r_J,q*) and U(r_0,q*), each bounded by MR-03's occupancy bound 0≤U(r,q)≤4|Γ_L|·min(rM_B/B, 2^{-q}+1/B).

### What I verified (exact or double precision; independent code, no repo import)

1. **Parallelogram and sibling identity.** Each cell's mixed difference equals the sibling-cross formula to 1e-9, and the parallelogram step U(2r)−U(r)=(rB²)^{-1}ReΣ_a C_a conj(C_{a+r}) holds. Six real cases: words (3,2) on segment [92,365) with B=8, and (1,1) on [547,821) with B=69; banks L=1 and L=2; Mahler orders m=1 and m=3. The identity also holds for random synthetic atoms (`dbg.py`). It is **pure algebra**, valid for arbitrary complex atoms and labels.
2. **Terminal readout.** 2U(2r_J,0)−U(r_J,0)=E_{B,L} to 1e-15. Also 4|F_v|²=E_{B,1}, since Γ_1={0}.
3. **Telescoping.** The residual E_B − (ΣwM + exact corners) is below 1e-14 in all six cases.
4. **MR-01 isometry.** v2(Z(i)−Z(j))=v2(i−j) holds with zero failures for m=1 and m=3, including the nonzero bank coordinates at L=2.
5. **Bounds and kernel.**
   - MR-03 occupancy bound: holds at every computed (r,q).
   - RP-03 prime-bin occupancy ≤2d(1+⌊(B−1)/ord_p16⌋): 276 (prime, γ) cases, 0 violations.
   - RP-02 kernel expansion of E_{B,L}: matches the direct bank energy at L=2.
6. **Signs.** M cells take both signs. For example, word (1,1) with L=1 has 30 positive and 24 negative cells out of 56. At these sizes the corner terms are **not** small (word (3,2), L=1: E_B=0.056, ΣwM=−0.196, corners=0.252). This agrees with the repo's own warning that finite cases are algebraic checks only.
7. **Scale of the asymptotics.** The Riesz horizon L≥2 needs B≥R⁴:
   - word (3,2), k=1: B ≳ 10^{154};
   - word (1,1): B ≳ 10^{29}.

   At every computable size the bank is Γ_1={0} or is an artificial depth. Every asymptotic statement in #971–#973 concerns astronomically large B.

### Structural finding: the Mahler label adds nothing on a single arm

Any 2-adic isometry Z with Z(0)=0 satisfies Z(i)≡Z(j) mod 2^q exactly when i≡j mod 2^q. So for **one arm**, the fibres of the high-order Mahler label at every depth are just index classes i mod 2^q, whatever the order m. In word (3,2) with B=8 the M-tables for m=1 and m=3 are identical, for this reason.

The only information the "arbitrarily high order Mahler inverse clock" contributes is the **cross-arm sewing permutation** σ_{m,q}=Z_−^{-1}∘Z_+ mod 2^q. In (1,1) the tables for m=1 and m=3 differ only through σ. MR-04 does name this twist (lines 215-217), but the packet presents MR-01 as a new clock. Any proof that uses the binary resolution has to work through σ.

## 3. What is proved about M and the bank

**Exact identities** (proved; rechecked above): MR-04, LR-04/05, RP-02, RP-05, C1/C2.

**Lower amplification** (RP-01, proved; constants rechecked by hand). If |F_v|≥ε persists along native windows, then

    E_{B,L} ≥ B^{ε²/(16 log R) − o(1)},

and hence Σ_{q,j} w_j M(r_j,q) ≥ B^{ε²/(16 log R)−o(1)}. The proof is a Riesz product on the completed orbit plus Parseval: the norm is (1+t²/4)^j, and 2g−log a ≥ 29η²/48 with t=η/2 and η=ε/2.

The trivial bound is E ≤ 4|Γ_L| ≤ 4B^δ, and ε²/(16 log R) < δ for all ε≤1. A contradiction therefore needs an upper bound E ≤ B^{η} for **every** η>0.

**Averaged and transverse cancellation** (proved). This is cancellation in averages over auxiliary directions, never at the literal point:

| Result | Statement | Bound |
|---|---|---|
| RP-03 | Mean over primes p∈P_B and all j mod p of the transverse-shifted bank | O_{h,v}(B^{δ−1/2}) |
| LR-03 | Every angular rechart T_ℓ(r), uniformly in r and adaptive rows | τ_B=O(B^{δ−1/2}); total dyadic rechart work O(log B·τ_B)=o(1) |
| MR-02 | Joint (binary × prime) reference, using E_p(1/odd(ord_p16))=O(B^{−1/3}(log B)^{2/3}) | O(B^{δ−1}+B^δ·min[B^{−1/2}, B^{−1/3}(log B)^{2/3}/2^q]) |
| MANG M2 / I4 / I6 (#966–#967) | Galois-cell (principal-unit subgroup) averages | trace work O_word(1/L); cell RMS ≪ w(B^{−1/4}+R^{−1/2}); overlap ≪ B^{−1/6}+3^{ν/4}R^{−1/4} |

The cell bounds become O(1) at the identity cell R=1; INC-6's spike g=1_{0} is the receipt for this.

**Literal (selected) partial results** (proved). These hold at the actual π chronology, but on sub-sums only:
- RP-05: near-block pairs contribute O(B^{δ−11/40}).
- MR-03: deep binary levels contribute O(B^{δ−1}).
- A2 (#968): fine-scale real phase-pair anti-contact. The fraction of pairs within c/(B² log B) of any Farey centre of denominator ≤√B is O(1/log B). The harmonic band of width K≥B²log²B has mean |F|² = O(1/log B).

These are genuine selected statements, but they control only near pairs, deep levels, or very high harmonics.

**Separating literal from averaged.** Every bound in the averaged/transverse group is a mean over j, over p, over a Galois cell, or over a frame row. The repo's own receipts show that small averages do not force the identity value:
- INC-6: the spike;
- O1: the bare port versus the coherent port;
- RP-04: the literal point j=0 is uniquely *selected* by the small-force interval (LC-03), not typical. Its Markov "thin section" estimate shows a biased π would sit in a thin section in almost every prime direction, and nothing excludes that.

## 4. What remains open (one statement)

> **Selected coherent work bound (open).** For each fixed legal word h (ℓ≥2; A, C even, or after the parity split), fixed v≠0 and spacing k with 4kC>h, along expanding native active-window cohorts of the literal zero-seeded chronology:
> E^{raw}_{B,L}(0) = Σ_{q<q*}[Σ_{j<J} M(r_j,q) + 2M(r_J,q)] + o(1) ≤ B^{o(1)}.

Equivalent forms, each differing by already-bounded terms:
- RP-05: S_B^far ≤ B^{o(1)};
- LR-05: Σ_j Δ^U_j + 2Δ^U_J ≤ B^{o(1)};
- MR-04: the mixed sum above.

What it would give: F_v→0 for each fixed v and word ("relative fixed-harmonic decay"). For a fixed word, trigonometric approximation of P_R then gives vanishing normalized relative work.

What it would not give: π normality. The repo says this correctly (RP ledger; MR-05).

It is the two-rate, paired-arm analogue of main's one-rate LC-07 target (F_B(u) ≤ B^{o(1)}). In turn, main's TARGET PS (`docs/principia/PROOF_SPINE.md:96-98`) is proved **equivalent to π normality**. So the stack frontier is a *sufficient condition* for a *consequence* of normality. It is not on main's normality spine.

### The "Stokes-CUCC" direction

LR-05 asks for "a potential V(r) with 0≤V≤B^{o(1)} and Δ^U_j ≤ V(r_j)−V(r_{j+1})+B^{o(1)}". MR-04 asks for "a source-derived signed mixed-difference potential with paid boundary values". In discrete-Stokes form: find V(r,q) whose mixed dyadic difference ∂_r∂_q V dominates M(r,q) up to B^{o(1)} per cell, with boundary values ≤ B^{o(1)}. Since there are O(log² B) cells, a per-cell bound of B^{o(1)} suffices.

**Audit point.** U(r,q) itself is an exact potential for M, because M is by definition its mixed difference. The discrete Stokes identity is just the MR-04 telescoping, and its boundary consists of the paid corners plus E_{B,L} itself. So "a potential exists" is **equivalent** to the bound and carries no information in itself. All of the content is in the extra requirement that V be built from **phase-independent arithmetic data**:
- the P/Q integers c_n and k_n of LC-04;
- the Mahler/TF numerators;
- the small-force interval.

The hostile controls fix what V must be sensitive to:
- **MR-05** (same labels, decoupled phases, E=4|Γ|): V must depend on the registration of the actual phases, not only on labels or geometry.
- **LR-06** (a common period-4 rational orbit on genuine edges, E≈|Γ||d|²≍B^{δ}): V must use π's non-periodic passport.
- **C4 and AF-6** (finite rational force edits that preserve any finite prefix, all local 2- and 3-primary marks, and later forces, yet keep the bias above 1/2): no finite-prefix or post-cut information suffices. C4's edits leave the P/Q instantaneous envelope class, though. Main LC-03 and RP-04 exclude them through the small-force interval.
- **TR-06** (#940, a common-null mutant that preserves the envelopes): it violates the interval.

So the only unrefuted ingredient is the small-force interval and positivity rigidity, used **quantitatively**.

## 5. Strongest defensible frontier statement

For each fixed legal Collatz word h with ℓ≥2, each fixed v≠0, and Riesz spacing k (4kC>h), the following hold for the literal zero-seeded BBP chronology and its exact P/Q carry reconstruction (main LC-01..04):

- (a) persistent |F_v|≥ε forces E_{B,L} ≥ B^{ε²/(16 log R)−o(1)} (RP-01/MR-01);
- (b) E_{B,L} equals the weighted signed mixed radial–binary flux Σ_{q<q*}[Σ_{j<J}M(r_j,q)+2M(r_J,q)] up to O(B^{δ−11/40}) (MR-04, exact, verified);
- (c) every prime-direction, Galois-cell, angular-frame and joint binary–prime **average** of the same bank decays polynomially (RP-03, LR-03, MR-02, I4), and the near-block and deep-binary **selected** parts are O(B^{δ−11/40}) (RP-05, MR-03).

**Not proved:** any upper bound below the trivial 4B^δ for the literal selected E_{B,L}. Consequently relative decay, π normality, Collatz consequences and every physical reading remain open.

## 6. The single most precise missing implication

> From the literal zero-origin P/Q chronology — the integer carries c_n, k_n of LC-04 together with the small-force interval 0 < r_P(n) < 1/g_n (LC-03), which singles out j=0 in every transverse prime direction (RP-04) — derive, for every η>0 and all sufficiently large native windows,
> E^{raw}_{B,L}(0) ≤ B^{η},
> equivalently Σ_{q<q*}[Σ_j M(r_j,q) + 2M(r_J,q)] ≤ B^{η}.

In one line: **turn uniqueness of the selected point (proved) into typicality of the selected point (open).**

The point must be typical with respect to the transverse averages that already decay (RP-03/LR-03/MR-02). The proof must not use labels-only, geometry-only or finite-prefix information, which MR-05, LR-06 and C4 rule out.

## 7. How the anchors' NEXT sections state the frontier, and whether I agree

| Anchor | NEXT section says | My assessment |
|---|---|---|
| CO #970 §5 | Show source-specific suppression of the positive signed K ladder | Superseded within the stack: RP-06 shows the positive-part gate is stronger than necessary (period-5 control). C3 is van der Corput's inequality. Agree with RP-06's correction. |
| RP #971 ledger | OPEN: S^far upper bound at the original zero-origin carry, using LC-4 carry products and TF numerators | **Agree.** This is the correct and most transparent statement. |
| LR #972 | OPEN: coherent radial deficit; next, a multiscale Ward potential from the Mahler numerator/height and P/Q carry | Agree that it is open. Disagree with the framing as a narrowing: it is an exact rewriting of RP-05, and the Lorentz/angular machinery pays only terms that were already transverse. The O(2,2) "boost" (LR-01) is the tautological tangent–cotangent pairing of diag(16^A,16^C). |
| MR #973 | OPEN: bound the weighted signed mixed sum; "more localized than LR's one-scale coherent deficit"; next, express cross-sibling phases by P/Q carry products | Agree that it is open and that the identity is exact (verified). **Disagree that localization is progress:** M(r,q) is the mixed difference of an exact potential whose boundary is E_B itself, and the per-arm Mahler label reduces to i mod 2^q (§2). The only new handle is the cross-arm permutation σ=Z_−^{-1}Z_+, and the NEXT section should say so explicitly. |

Two caveats the anchors do not state:
- (i) The target bank bound involves joint (x,y) frequencies, and its relation to π normality is not established in either direction. It is a sufficient condition for a consequence of normality.
- (ii) All asymptotic content lives at B ≳ 10^{29} (word (1,1)) or B ≳ 10^{154} (word (3,2)). Finite receipts test identities, not the inequality. The repo's VALIDATION files acknowledge this.

## 8. Physical readings

These are not mathematical content:
- "Lorentz", "boost", "ER/EPR-shaped record", "Ward potential", "radial work", "dark record" (#968–#973);
- atoms, isotopes, helium and binding (#959–#961).

The repo labels them interpretations, and none is load-bearing in any proof I checked.
