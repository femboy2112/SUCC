# A6 — π / BBP normality frontier, reconstructed (main @ 58fc90ef)

Scope: main only, plus the off-main MR packet (PR #973, tip c5085e61), read only to fix the definition of M(r,q). "Rechecked" means A6 re-derived the statement or ran an exact test (scripts in /home/claude/scratch/A6/). Claim IDs refer to work/A6/claims.jsonl.

## 0. The source (rechecked)

r(n)=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2), U_0=0, U_n=16U_{n−1}+r(n), T_n=Σ_{j≥1}16^{−j}r(n+j).

- U_n+T_n=16^n·π/16.
- 0<T_n<r(n+1)/15≤(8n+1)^{−2}.
- Pole split r=6/[s(s+3)]+4/[s(s+4)]+5/[s(s+5)] with s=8n−7.
- r(1)=47/15, and n²r(n)→15/64.

All of these were rechecked exactly with Fractions and 400-digit Machin π for n<60 (`proof_spine:BBP-SOURCE`). The BBP evaluation itself is imported (CLASSICAL). The exact dyadic rigidity also holds: v₂(Δ^k r(t))=k−1+v₂(k!) and v₂(Δ₂^m U_t)=2m−1+v₂(m!), with 0 mismatches on the tested range (`pi_pascal_mahler:V2-DELTA`).

## 1. Exact strongest proved statements (none is an estimate on the literal orbit)

| Statement | Audited status | Where |
|---|---|---|
| TARGET PS ⇔ base-16 normality (one-sided signed far-pair count at fixed width 1/16, all integer shells) | ORIGINAL_PROVED equivalence; the TARGET itself is OPEN | PROOF_SPINE §4 |
| The tent kernel K_q has spectrum sinc²(πh/16q) on 16∤h, 0 otherwise (PSD primitive energy) | CLASSICAL (Fejér) | PROOF_SPINE §2 |
| Near-block pairs are paid unconditionally: O(B^{−11/40}) at q=1 and O(B^{−3/40}) at q≈B^{1/5} | IMPORTED (Baker–Harman–Pintz) | PROOF_SPINE §3, LC-06 |
| SP1 isolated tip hits and SP2 moving-centre tube (derivative bounds rechecked exactly) | ORIGINAL_PROVED | SELECTED_PAIR_ESTIMATE |
| SP3: liminf(15\|S_B\|−B²L_B(1))≥12−16 log 2, attained by the locked seed −π/16 | ORIGINAL_PROVED, sharp, only O(B^{−2}) | SELECTED_PAIR_ESTIMATE §3 (constant rechecked) |
| Riesz amplification: \|W_B(h)\|≥η persistent forces Σ_{K_L}\|V_B(k)\|²≥B^{13η²/(24 log 16)−o(1)} | ORIGINAL_PROVED (classical technique); valid for every radix orbit | #741 SINGLE_RESIDUE_ENERGY (telescoping and constants rechecked) |
| Exact cross-resolution innovation identities TA-2/TA-3, HB-05 and the 16-ary martingale energy | CLASSICAL form, original application | #745, #743, 11-03 front |
| OSP conductor-growth clocks paid; the flat clocks carry the obstruction | ORIGINAL_PROVED partial-timeline saving | PI_FRONTIER_CONTRACT |
| Main XXIX: the PE-07 bounded-variation complement is refuted; Fourier budget M²log(2M)≫log B is needed | ORIGINAL_PROVED no-go results | frontier §PE-07 |
| XB-03: hex P-periodic stretches satisfy k≤41n+42P−42 (Mahler 1953); κ_P≤μ(π)−1≤6.1032 | IMPORTED or CONDITIONAL; the arithmetic was rechecked | REDITUS XB-03 |
| XB-01, XB-04 and XB-05: seed-blindness, Diophantine ceiling, density wall | BOUNDARY or no-go | REDITUS |

## 2. What is equivalent to normality (restatements, not progress)

The following are all equivalent to normality:

- TARGET PS
- C_B→0 (TA-07 compass)
- J(μ_B−m)→0 and Δ_E→0 (TD-04)
- J(ν)→0 for the a^r=16 pools (BF-05, nonlinear inverse)
- the Basel gate B_A(h)→0
- ‖t_{B,q}−u_q‖₁→0 for every fixed q (GA-22; conditional on Bourgain–Chang)
- D_{N,L_N}/L_N→0 for some L_N→∞ (DI-04)

The following are sufficient but not necessary:

- the moving-resolution gate log(1+max(L_B(q_J),0))/log B→0
- TARGET HB, LC-07 F_B≤B^{o(1)}, HB-06(#918) coherent energy, and the bounded-debt version of DI-04

## 3. Conditional results (with the exact premise)

- GA-19–22 are conditional on Bourgain–Chang Thm 2.5 and PE-05/06. The donor text still says "unconditional"; the integration audit corrects it.
- UK-1 is conditional on Bourgain–Chang and is not source-specific.
- XB-03 is conditional on Mahler 1953. XB-03(c) is conditional on Zeilberger–Zudilin 2020.
- R1 holds if liminf p_B>0, where p_B is the density of raw two-step returns (#745).
- R0 holds if the carry density gate holds (11-15 and 11-21 dossiers). The e_n refractory bound is proved for every seed; the δ_n tail crossing is uncontrolled.

## 4. Refuted routes, with receipts and residual mathematics

| Route | Receipt | Residual |
|---|---|---|
| Source identity alone determines the shell law | locked seed −π/16; rational alias 1/16 | Zero-seed authentication Z_n=s is required |
| Every selected far sum ≤0 | donor values: negative at B=31,67, positive at 259,1021 | Only the limsup matters |
| PE-07 o(B^ε) variation of the complement | three-shell overlap argument (Main XXIX) | Cancellation against an oscillating complement stays open |
| Linear two-rate inverse transport | BF-06 Bernoulli alternation; XB-02(f) base-16 masking | Only a nonlinear inverse (BF-05; power θ≤1/2 open) |
| Bank plus local forcing improves the leading loss coefficient | UK-3 3-adic rounding (shell-dependent seeds that violate XB-03) | A density of departures from lock is needed |
| Pointwise lock-depth or Diophantine inputs give the diagonal | XB-05: Shallit y, x_N, x*_M, the ⌈log₂n⌉ control and TM | The minimal missing input is a density statement such as (CH) |
| Frame change, two-clock return or smooth window gives cancellation | OR-F | A source-specific angular–radial inequality is needed |
| A flat prime-gradient potential implies mixing | SPH-08 counterfeit, with mixed phase ≤1/(16n²) | The potential must use the four-pole forcing |
| Matched moments carry the Oily cancellation | Oily verdict: the matched-moment control lacks B-uniform mod 1 | The cancellation is full-source, but in the log observable, not the Green-tail one |

## 5. Smallest open steps (all OPEN for π)

1. R0: limsup Re W_B(1)<1. This is the weakest rung and is equivalent to binary digit changes having positive lower density (LMF-03).
2. (CH): positive lower density of hex digit changes. XB-05(b1) gives explicit non-collapse from (CH), and it is the minimal input that XB-05, UK-2 and UK-3 all point to.
3. TARGET PS, or equivalently the GA-22 diagonal. Main XXX describes this as "a restatement, not progress".
4. The off-main MR open arrow: a per-cell B^{o(1)} bound on M(r,q). It is sufficient, not necessary, and is a localization of LC-07.

## 6. Candidate bridges for M(r,q)=U(2r,q)−U(r,q)−U(2r,q+1)+U(r,q+1)

M is the discrete mixed second difference, or cell curvature, of U on the lattice (log₂ r, q). A6 verified exactly two forms:

- MR-04's sibling cross-term form. This requires sliding windows at every integer a, zero padding, and parent bin equal to the union of siblings β and β+2^q.
- A new equivalent form (`a6_audit:MR-SWAP-FORM`): M=Ũ_σ(2r,q+1)−U(r,q+1)=(Ũ_σ⁺−Ũ_σ⁻)/2. Here Ũ_σ is the energy of the doubled window whose later half has its binary label XOR-swapped at bit q. Since U(r,q+1)≥0, the one-sided per-cell bound needed is a bound on the nonnegative energy Ũ_σ⁺, which is window-relative, against U(r,q+1).

The historical results below bear on M. Each is listed with its exact hypotheses.

| # | Result | Exact hypotheses | What it can supply |
|---|---|---|---|
| B1 | MX-3 flux (incrementi, rechecked): d²≤2[F(y,z)−F(x,y)]+17m²/S with F(x,y)=(y−x)³/(x+y), d=x+z−2y, m=xz−y², S=x²+y²+z². Cyclic sum gives Σd²≤17L | nonnegative entries a_j (square-root masses); cyclic index; zeros allowed | The only explicit historical Stokes-type potential: a target second difference bounded by a telescoping flux plus a controllable remainder. Unsigned (bounds squares). Template for a one-sided potential inequality for M. |
| B2 | MX-1 two-resolution entropy increment: Δ=D_{bM}−D_M=2I+C, with C≤Δ≤4(1+log b)αG and G≤(16τ+34b²αL)/d_*² | any probability on T; τ=TV(μ,T_*μ) (approximate stationarity; ≤1/B on completed shells); α=(b²−1)/6 | A q-direction increment controlled by adjacent minors plus stationarity defect |
| B3 | TA-2/TA-3, HB-05, 16-ary martingale identity (rechecked) | exact; nested bins; uniform-split reference | The q-leg of M as a Gram norm of doubly centered innovations |
| B4 | LC-06 Gram/norm form I_j=B^{−2}‖Σ_iX_{i,j}‖² | actual cofactor phases; prime-birth blocks (BHP or PNT) | Near-block cells are nonnegative and paid. This is what MR-03/RP-05 reuse. It does not control far cells. |
| B5 | BF-04 two-rate parallelogram [J(μ)+J(T_aμ)]/2=J(ν)+‖(ψ(μ)−ψ(T_aμ))/2‖², and BF-05's nonlinear inverse (Haar mean of G_K rechecked) | a^r=16; completed consecutive orbit; positivity μ≤rν | Exact two-rate splitting, and an inverse with logarithmic loss only (BF-06 forbids linear) |
| B6 | Overlap identity D_{2M}=(D_−+D_+)/2−Ω_M | any two adjacent blocks (weighted for odd N) | L1 analogue of the radial leg. Ω_M≥γD_−−b_M would be a sufficient route (OPEN). |
| B7 | Riesz telescoping P_L−1=tΣf(16^{L−1−j}x)P_j(16^{L−j}x) (rechecked) | persistent bias η; 16^L≤B; dissociated signed-digit bank | The lower-bound side: what any upper bound must beat. The constants are depth-consistent: 13/24 at depth log₁₆B (#741); 13/48 in q (HB-7); 13/96 at q=B^{1/2} (TA-06); 13/240 at q=B^{1/5} (LC-7 and spine). MR quotes ε²/(16 log R). |
| B8 | SPH-06 discrete Poincaré lemma (commuting squares ⇔ gradient potential), together with the SPH-08 counterfeit | all-prime edge phases; the counterfeit keeps the gradient lifts but changes the four-pole forcing | A potential exists iff the curvature vanishes. Flat potentials do not imply mixing, so a Stokes-CUCC potential must use the forcing. |
| B9 | OCT-01 discrete Stokes for path odds; PC-03 Hodge cycle-period bound max_e\|A_e−d₀f\|≥\|⟨A,c⟩\|/m | positive edge laws (OCT-01); finite cochain complex (PC-03) | The exact bookkeeping behind MR-04's telescoping. PC-03 lower-bounds the error of any attempted potential by loop circulation. |
| B10 | Pascal–Mahler v₂(Δ^k r)=k−1+v₂(k!); TF signatures (rechecked) | four-pole forcing; t∈Z₂ | The finite-difference or numerator constraint named by MR's "next lamp". Source-specific, so it can distinguish the counterfeits of B8. |
| B11 | Carry coboundary d_n=b_n+e_n+δ_n−16δ_{n−1}; e_n refractory 2log₁₆n+O(1) | every seed for e_n; δ_n uncontrolled | A historical carry potential δ. The boundary terms of a Stokes potential would be δ-type tail crossings. |
| B12 | OSP conductor-growth saving | prescribed width H_N~√log N | Prime-birth clocks are paid; any M bound only needs the flat clocks |
| B13 | XB-02 exact AP-energy invariance under rational mutation, and the XB-05 controls | rational seed; same forcing | Hostile set: any bound on M must fail for y−α, x_N−α, W1−α, TM−α, the dyadic shell lock, the coherent seed, and MR-05's decoupled phases |

**Assessment.** No historical result on main bounds a signed mixed difference on the literal orbit.

- The telescoping itself (B3, B9) is exact and is already used in MR-04.
- The only true potential inequality is B1 (MX-3). It is unsigned and lives on histogram minors, not on cross-window correlations.
- By B8 and B13, a Stokes-CUCC potential must incorporate the four-pole forcing through B10 or B11 and the zero seed. Otherwise the counterfeits pass.
- Lower bounds (B7) show that per-cell B^{o(1)} is the right scale.

## 7. Status disagreements and unpaid assumptions (details in report.md)

- GA-19/20 are called "unconditional" in the donor text but are conditional on Bourgain–Chang (per the audit).
- UK-2 reproduces the SP3 constant 3−4 log 2 without citing SP3.
- DI-05 duplicates the source passport.
- The TRANSDUCTIONIS E16 receipt is off by a factor of 100. A6 confirmed this exactly; the donor receipt still holds the false value.
- Bare-ID collisions are not in the Main XXX collision list:
  - HB-06: #743 versus #918, both cited in π docs.
  - BF: 12-09 bifurcationis versus #920.
  - PS: #749 versus PRIME_SPHERE.
  - OR: observer_relative_return versus orbitarum/originis.
- The spine's step-6 label "conditional paper theorem" refers to the open premise. The equivalence itself is unconditional given classical imports.
