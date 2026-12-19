# RH frontier as reconstructed by A5 (main @ 58fc90ef, 2026-12-19)

Scope: the Riemann-hypothesis application family of femboy2112/SUCC. "Proved" below means proved inside the archive with a proof A5 read, unless marked otherwise. SUCC `RH_PROVED` = **NO** everywhere. An external Lean proof of RH (Alpöge–Claude, 2026-11-20) is reported in the archive (docs/RH_HANDOFF.md:3–24) and corroborated by public sources. It is not SUCC work and was not replayed.

## 1. Strongest unconditional statements actually proved

| Claim | Statement (short) | Where | A5 check |
|---|---|---|---|
| CH-03 | Completed Weil form with both poles: Q(g,g) ≥ (53399/53760)‖g‖² > ½‖g‖² for every g ∈ C_c^∞(−R,R), R ≤ 1/4096 | research/2026-12-14/principia_chebyshevi/THEOREMS.md:44–60 | Rederived the digamma integral, the pole bound and the end bound. Rational value checked exactly. This is the known small-support phenomenon. |
| WB4-12 | First window a = ½: Q_ζ(f) > 0.020699‖f‖² for all f ∈ C_c^∞(−½,½) whose moments of degree 0–3 vanish | docs/CLAIM_SUPPLEMENT_TATE_WEIGHTED_BESSEL_FOUR.md:12 | Statement only. Supersedes AMW-06/06B, which needed 101 and 30 moments. |
| WB4-index / WB4-LOW | On the first window, the negative Morse index of the original operator G is ≤ 4. The completed low 4×4 block A_∞ is strictly positive definite. | same file:16–21 | Statement only |
| PV-06 / PV-11 | Rigorous enclosures of the Báez-Duarte distances d_N² for N ≤ 200 (d_200² ∈ [0.00892072538346996, …97]). Every innovation is strictly positive, including the 78 squareful ones. | principia_perventionis/THEOREMS.md:96–104, 180–188 | Coercivity proof checked. Independent float solve for N ≤ 20 agrees to 1e−15. The certifier needs NumPy/SciPy and was not replayed. |
| PA-03 | Exact restriction-coherent prime-deficit decomposition of Q (finite prime support, both poles kept) | principia_acuum/THEOREMS.md:60–88 | Rederived. It is near-tautological, because Q is one fixed functional. |
| CH-06/07 | Every prime power p^k with k ≥ 2, the Gamma remainder and each first-prime self-energy are harmless at the RH scale. The only obstruction is the signed off-diagonal first-prime pair sum. | principia_chebyshevi/THEOREMS.md:119–194 | Rederived the shell formula and the change of variables |
| UZ-1/UZ-2 | Zero-free local readout of Λ(n)/√n with a δ⁵ remainder. A matched Euler/non-Euler family whose jets coalesce while the contact readings differ by exactly −log N. | principia_unitatis_cucc/BBP_AND_WEIL.md §L | Algebra rechecked |

## 2. RH-equivalent criteria recorded (criteria, not progress)

- **PA-04/PA-05 (Weil–Bombieri pinbed):** RH ⇔ K_m ⪰ 0 for all m along the countable dense chain ⇔ for every m, b_m ∈ ran K_m and **Δ_m = c − b*K_m^+ b ≥ 0**. The equivalence is imported (Weil 1952; Bombieri 2000, Thm 2). The Schur step is classical.
- **CH-05/06/07 (one-pin Chebyshev):** RH ⇔ C(a) = Q(g, R_a g) is subexponential ⇔ Σ_n Λ(n)W(n/X) = BX + O(X^{½+ε}) ⇔ ∫^Y |E|²/X² dX = Y^{o(1)}. This is a Landau-type equivalence and classical in substance.
- **PV-03 (Báez-Duarte):** RH ⇔ d_N² → 0, imported. PV-10 gives the classical necessity bound.
- **ND-02:** RH ⇔ the absolute charge C_m of the completed binomial sheet stays bounded (= h_0). It is Li/Keiper-like.
- **FSW-03:** RH ⇔ d_−(G_a) = 0 for all a, by Yoshida/Suzuki.
- **CW-20, NM-08 and MM-09:** further criteria of the same kind.

## 3. Conditional results

- **PA-06:** Fredholm slot compiler, conditional on RH.
- **PDQ-03/08:** source-conditional on the pinned signed-Weil budget. That budget is paid within the archive by the WB4 lineage.
- **AMW-07:** a sufficient Schur certificate, conditional on a rigorous complement gap. The real-source matrices have not been built.
- **CFS-01:** inherits D_4 ⪰ κK, which is paid by WB4-13.
- **ND-02, the R_* > 1 branch, plus HM-06/07 and the BR results:** conditional on an off-line zero. The archive retains them as conditional mathematics (RH_HANDOFF.md:22).

## 4. Refuted, with receipts

| Refuted inference | Receipt |
|---|---|
| Diagonal positivity, local deficits or a compatible Herm section implies RH | Synthetic pair K = [[2, 5/2], [5/2, 2]] with eigenvalue −½ and Δ = −9/8 (A5 exact recheck). NM-07 matched artificial conductor. |
| Generic positive amplitude, reflection or phase memory implies RH | NM-07 and MM-04 (artificial conductor 36, b = 2 and 6) |
| Innovations vanish at squareful n | PV-11 certified positive gains, e.g. step 4 buys 0.0287… |
| Circle (GCD-bank) reachability encodes RH | PV-02: reachability is unconditional |
| Weil distribution positive on pointwise-nonnegative tests | CTW-12 (smooth log 2 bump, W < −19/75), a classical fact |
| Sparse dyadic sampling detects growth | CH-05 synthetic quartet sinh(δa) sin(πa) |
| Uniform stable source reconstruction from initial jets | UZ-2 varying-conductor family |
| Positive moments or an auxiliary Green form identify completed Weil | ABC-CLK-08, PJG-13, RH_HANDOFF UZ-1 note |

## 5. Smallest open steps

1. **Signed first-prime pair remainder (CH-OPEN).** For the one explicit CH-04 pin, show log(1+∫_{a0}^T |R_1|²)/(2T) → 0, which means bounding the off-diagonal first-prime correlations minus the main and cross terms. This is equivalent to RH.
2. **First-window Schur sign (CFS-04).** Decide the sign of S_4 = A_4 − R_4 at a = ½. It is a finite 4×4 (2+2 parity) problem. The certified lower bracket is (−0.029, −0.015) and is dominated by enclosure radius. A positive answer is a first-window theorem only, not RH.
3. **Cofinal innovation sign (PA-05).** Produce a zero-free, source-derived reason that Δ_m ≥ 0 along the dense chain. This is equivalent to RH.
4. **Genuine primitive non-Euler comparator.** The Davenport–Heilbronn-type control is missing across the whole family. It is marked UNVERIFIED in ACUUM, CHEBYSHEVI, NUMMI and MEMORIAE.

## 6. AGENTS rule 7 (no nontrivial zero positions as inputs)

No violation found. Only two places in the tree read actual zeros, and both are calibrations, not constructions:

- research/2026-11-05/prime_jet_reservoir/guinand_triangle_probe.py:51 uses mpmath.zetazero on the zero side of a non-certified sign oracle.
- research/2026-11-17/causal_clock_scrambling/ZETA_NEGATIVE_ONE_ZERO_PIN_VALIDATION.md:58 has a 40-zero sanity table.

Proofs in PA-02/06, CH-05 and ND-01/02 use zeros only as symbolic summation variables, and they say so.
