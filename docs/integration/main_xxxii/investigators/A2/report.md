# A2 report — mathematical archaeology of unmerged PRs #946–#958 and #933

Auditor A2, 2026-12-19. Universe: main 58fc90ef, stack tip c5085e61 (worktree tip973), #933 head b80f9994 (worktree obj933).
Outputs: `claims.jsonl` (162 records), `edges.jsonl` (109 edges), `coverage.json`, this file, `checkpoint.md`.
Exact rechecks are scripts in `/home/claude/scratch/A2/` (`ip_check.py`, `ip06.py`, `pa_check.py`, `pl_check.py`, `va_check.py`, `ar_check.py`, plus inline checks for DO/DU/EI/OB that are logged in each record's `recheck_notes`). I did not run any repository test or probe.

## 1. Principal findings

1. **Every arithmetic packet in #946–#954 reduces base-16 normality of π to an equivalent target. None proves a bound.** The algebra I rechecked holds. The packets record a chain of equivalent reformulations:
   IP-07 β(μ_B)→0 ⇔ PA3-U K_B→0 ⇔ PA4-B A_B=o(B³) ⇔ PL-07 (high-order residual) ⇔ AR-07 (coherent character sum) ⇔ HI-07 (dark channel) ⇔ DO-OPEN ⇔ WC-TARGET F_B(w_B)→0 ⇔ HR-07 (scale inequality, sufficient) ⇔ DU-06.
   The IP and PA equivalences use upstream TR-04/AS-08, which are unmerged stack claims (see §3).
2. **The "selected" theorems that are actually proved all fall into three kinds:**
   - (i) **Narrow-contact (refractory) counts.** These are PL-05, HI-04, DO-03 and DO-04. They are the SP1 argument run at resolution ≲B⁻²(log B)⁻¹.
   - (ii) **Pointwise exponential smallness of low ANOVA orders.** These are PL-04, AR-03, HI-03, WC-07 and HR-05. Each one proves that the selected value is carried by the near-full-order component. That relocates the obligation; it does not reduce it.
   - (iii) **Trivial lag-band counting.** This is PA4-B with sublinear lags, and it holds for arbitrary marks.
3. **Every "reference ensemble" theorem has the same shape.** In each case the reference mean equals the value for i.i.d. uniform points, the ensemble concentrates, and conditioning on the literal source collapses the ensemble at extensive cost.
   - Ensembles: Galois units (PL-03, VA-05), common-null labels (AR-04/04b), the uniform winding word (WC-06/07, HR-05/06), uniform origin digits (OB-12/16/17/47) and the UK-1 character field (OB-02/03).
   - Collapse costs: VA-04/VA-COST, WC-06 and OB-56 (log φ(M)≈4B, or D log 16).
   - Hostile shadows show that each ensemble is consistent with macroscopic bias at a single admissible point: OB-05, OB-11, OB-55, PL-06, AR-06, WC-08, HR-07 and MR-05.
4. **WC-03 makes the "selected integer winding word" explicit.** It is the B-digit block ⌊16^N·π/16⌋ mod 16^B of hexadecimal digits of π, with a possible borrow from the positive tail T_N. So TARGET WC is literally equidistribution along hexadecimal digit blocks of π.
5. **The physics packets #955–#958 have classical mathematics underneath.** DU-01/02 are the BBP integral and the Bernstein/Hausdorff moment inverse. DU-04 is polarization. DY-02/03/04 and MA-07 are textbook circle (Kaluza–Klein) reductions to 2D dilaton gravity and its mass function. MA-06 is a Rabi two-level model. MA-01 rediscovers the Fermi–Dirac-prime factorization (every integer is a unique product of distinct p^{2^k}; OEIS A050376) without citing it. The packets themselves disclaim all physical identification, and the physical readings are recorded separately as PHYSICAL_INTERPRETATION.
   The genuinely new material is:
   - EI-02/03: phase tomography and lattice decoding;
   - EI-04: exact closure of the inverse loop on the 3-parameter family (EI-04b is a finite certificate on that family);
   - EI-05: the post-Gamma jet (−7/180 rechecked);
   - DY-05, DY-07 and MA-02/03: obstructions.

## 2. Reconstruction of the mixed history action and the frontier M(r,q)

**PA4, exact form.** The source at clock n is the signed 4-cut field g_n = Σ_{i=0..3} s_i h_{t_i}, where:
- s_i = (−1)^{bit_i(w)};
- t_i = ((w mod 2^i)+y)/2^i;
- h_t = 1[t≤x] − ½.

X_j is the unique antiperiodic solution of ∂_x(X_j − X_{j−1}) = source_{B+j−1} with X_0 = 0. Then

  A_B = Σ_{j=1}^B ‖X_j‖² = Σ_{n,m∈I_B} (2B − max(n,m)) ⟨g_n|g_m⟩,  ⟨h_t|h_u⟩ = ¼ − |t−u|/2.

PL-01 rewrites this as A_B = Σ (2B−max) Σ_{s,t∈{1,2,4,8}} L(s z_n − t z_m), with L = 2[G − G(2·)/4] = ¼ − ‖·‖. HR-03 writes it as F_B(g) = ‖C₊g‖²_B, and DU-04 as B⁻¹Σ_j T_{j,11}. All of these were verified (`pa_check.py`, `pl_check.py`).

The cut tensor T_j = [[⟨S,S⟩, Re⟨S,F⟩], [·, ⟨F,F⟩]] (past prefix S, future suffix F) satisfies:
- E + C = ‖S+F‖²/2 is conserved along cuts;
- ΔC = −ΔE.

The signed mixed stress is therefore the polarization cross term. At a midpoint, HR-DEFECT D_I = 2α(1−α)Re⟨m_L, m_R⟩ = 2T_12.

**Frontier (MR-04, #973, outside my scope; read for context at MANUSCRIPT.md:236–280).** M(r,q) is the mixed second difference of U(r,q) over radial doubling and binary depth. Only sibling binary bins across adjacent radial windows survive in it. The radial half U(2r,q) − U(r,q) is exactly the HR-TREE / DU-04 polarization cross term, now with two arms and binary bins. **No packet in my scope bounds M or supplies a source-derived potential for it.** The trivial potential is U itself, and its corner value is E_B, which is the target.

**Candidate bridges (all PROPOSED_ROUTE; edges with proved=false).**
- **B1 — polarization.** U(2r,q) − U(r,q) = (1/rB²) Re Σ C_a C̄_{a+r}. HR-05 kills the low-order part of this cross term pointwise in the single-arm, q=0 case. Hypotheses: same windows; the phases expressed on the WC winding chart. Gap: the two-arm Riesz bank of MR-01 is not on that chart.
- **B2 — low-order exclusion for macroscopic radial lags (r ≥ εB in block units).**
  - Hypotheses: raw rational lifts (not cofactor rounding); arm coefficients nonzero mod every isolated pole prime p > 8B born between the paired clocks; the PL-PULSE residue α_p ≠ 0.
  - Conclusion: PL-04 / AR-03 / HI-TOP give M(r,q) = M_high + exp(−c·r) pointwise.
  - Limit: M_high is unbounded by this route (PL-06, AR-06 and MR-05 carry full bias in M_high).
- **B3 — analytic remainder (main MH-01/02).**
  - Same-arm siblings have v₂(i−k) = q (MR-03). Their phase difference is a·Δ_{A(i−k)}U_{N_k} = a[16^{N_k}x(16^{A(i−k)} − 1) + J], with 0 < J ≤ 16A(i−k)/∏_{j=1}^3(8N_k+j) = O(B⁻²) (MH-2, m=1).
  - So M(r,q) equals a 2-adically lag-filtered autocorrelation of the completed π orbit at multipliers 16^ℓ − 1, with v₂(ℓ) = v₂(A) + q, plus O(B⁻²) per pair. MH-1 gives the exact ℤ₂ isometry of these lags.
  - This is precisely the "genuine analytic finite-difference remainder" that MR-05 requests. It types M as a correlation sum; it gives no sign.
- **B4 — HR-CONT / HR-TAIL.** Temporal zero-sum details contract by ℓ/B in the mixed-history norm. This matches MR-03's small-radius payment and does not touch coarse sibling coherence.
- **B5 — DO-STABLE.** Any "selected coherent work bound" for M must be aperture-independent at fine resolution: dark and full actions differ by O(1/log B) uniformly.
- **B6 — DY-PASCAL (formal).** Δ_iΔ_k V = V with V = C(i+k, i) > 0 is an exact positive solution of a mixed-difference equation. A comparison potential Φ with Δ_rΔ_qΦ ≥ |M| and paid corners would close MR-04. None is derived.

Any valid selected coherent work bound must:
- use the exact zero origin quantitatively;
- fail on the decoupled-phase comparison of MR-05;
- fail on the B-dependent locks: PL-06 (coprime seed), AR-06 (common-null label), OB-05 (dyadic seed), OB-55 (distributed polynomial-height lock);
- fail on TR-06 (fixed envelope mutant).

**RH, Collatz and EHHS bridges.**
- **RH.** There are no RH bridges in scope. IP-01 uses ζ(2) = π²/6 only as a reflected Green value. PL-01 shares the Chebyshev phase law with main CH-02, which carries no Weil-form content. AR-ORDER and OB-02 order counting are unconditional; no GRH/Artin input is used.
- **Collatz.** Only the VA-03 remark comparing product-formula slopes with principia_pisot_adelici (#935), and the 2-adic isometry MH-01, which is suggestive of Collatz 2-adic conjugacy. No bridge is proved.
- **EHHS.** #933 OB-14…22 and #956–#958 are typed models. Every physical reading is recorded as PHYSICAL_INTERPRETATION.

## 3. Status disagreements (17; receipts in claims.jsonl)

- **IP-04 and PA3-U: should be CONDITIONAL.** The abstract inequalities are proved and rechecked. The "⇔ base-16 π normality" clause rests on TR-04/AS-08, unmerged stack packets #940/#941 outside main. Recommendation: split each into an abstract part (ORIGINAL_PROVED) and a literal part (CONDITIONAL).
- **Classical content labeled PROVED / PROVED LOCAL:**
  - HI-02: phase-estimation / Fejér Kraus decomposition.
  - HI-05: Choi–Jamiołkowski.
  - WC-01 and HR-01: the BBP tail identity.
  - DU-01: BBP integral and Bernstein degree elevation.
  - DU-02: Bernstein factorial-moment inverse.
  - DU-04: polarization.
  - DY-01: Pascal rule and I₀(2√(uv)).
  - DY-03/04: dilaton mass function and double-null equations.
  - MA-06: Rabi.
  - DY-02 and MA-07: Kaluza–Klein reductions (IMPORTED).
- **DY-06: CONDITIONAL.** The Goursat existence is classical, and every arithmetic→geometry coupling is declared.
- **MA-01: REDISCOVERY** of the Fermi–Dirac-prime factorization (uncited).

I recorded no REFUTED or INVALID_PROOF verdicts. Every load-bearing identity I rechecked held exactly.

Softer remarks (status agreed, but recorded in audit_notes):
- PA4-B's "selected bound obtained" is mark-independent counting.
- DO-04's "Gamma-resolved dark-current cancellation" uses only |D_J| ≤ ¼ and the readout envelope.
- PL-04, AR-03, HI-03, WC-07 and HR-05 are nearly vacuous for the selected value.
- #933 OB-01 and OB-14 are classical Fourier identities.

## 4. #933 and the stack

**(a) Use and re-derivation.**
- My 13 packets do not cite #933. Stack packet #935 (principia_stress_transport IT-06, principia_routing_rigidity) cites OB-44…47 and OB-58 through GitHub URLs pinned to b80f9994. #933 is therefore an unmerged premise donor of the stack's ancestry.
- The stack **re-derives #933 results without citation:**
  - IP-03 (IP-CHART) and PA1 ≡ OB-01 / OB-34 (b-adic primitive Green split).
  - IP-05 (IP-TENT) ≡ OB-58: same piecewise-affine K_prim, same constants 8 ≤ K/β ≤ 2b².
  - IP-INV ≡ OB-42 (Neumann series).
  - PL-06 / AR-06 ≡ OB-05 / OB-11: odd-prime-preserving wrong-origin locks; both lines credit main GA-24/BC-09.
  - HR-06 ≡ four-cut version of OB-17 (McDiarmid; C²=10/3 vs C₀≈13.2).
  - AR-TRACE / WC-TRACE / HR-TRACE ≡ OB-16 / OB-47 (reference means).
  - VA-06 ≡ OB-49 (height debt).
  - VA-COST / WC-06 ≡ OB-56 (conditioning entropy).
  - IP-02's 1/(6M²) floor ≡ OB-31's 1/(6B²).
- Integrating #933 changes no stack claim's truth value. It supplies priority (OB-01/58 precede IP-03/05 by two days), and it makes the #935 citations resolvable in-tree.

**(b) Claim-ID prefix collisions** (bare prefixes; checked against docs/CLAIM_NAMESPACE_REGISTRY.json and section headings on main and in the stack):

| Prefix | In scope | Collides with |
|---|---|---|
| AR | rank_adelici AR-01..07 | **Registry namespace ARITHMETIC_RESONANCE (AR)**; main tau_saddle AR-01..; stack rigiditatis_adjunctae and rigiditatis_acquisitionis |
| PA | pascalis PA1–PA4 | **Same stack:** principia_pisot_adelici PA-01..06 (#935), which VA-03 also cites as "HP/PA" while its header cites "PA #947". Main: tenacious_d PA-01..07, principia_observatoris PA-01–04 |
| VA | vacui_adelici VA-01..07 | Main principia_vacui VA-01..08 (2026-12-12); different meaning, same Latin root |
| WC | clausurae WC-01..08 | Main triangle_action_current WC-01..03 |
| HR | recursionis HR-01..07 | Main principia_incrementi HR-1..3 |
| DU | dualitatis DU-01..06 | Main principia_duorum and principia_potestatis DU-01..03 |
| DY | dynamica DY-01..07 | Main principia_dyadis DY-01..05 |
| MA | materiae MA-01..08 | Main principia_massae MA-01.., observer_carrier_model MA-01 |
| OB | #933 OB-01..58 | Main leah_gamma_twist, joint_time_lag_response OB-01.. |

Collision-free: IP, PL, HI, DO, EI.

Recommendation: register FQIDs, e.g.
- AR.RANK
- PA.PASC (with PA.PISOT for #935)
- VA.ADEL
- WC.CLAUS
- HR.RECUR
- DU.DUAL
- DY.DYN
- MA.MAT
- OB.OBJ

Also fix the in-stack PA ambiguity at VA MANUSCRIPT.md:205.

**(d) Terminology translation table**

| Repo name(s) | Standard / unifying object |
|---|---|
| branch stress β (IP); fifteen-character current energy (PA1); reciprocal heat ‖μ−RT*μ‖² (OB-01, ×2); primitive band ‖Qη‖² (OB-44) | Green (H⁻¹) energy of the non-16-divisible Fourier modes of the empirical measure |
| fixed signed tent K_b (IP-05, PS-04); A₁ sinc² collision (OB-58); triangular carry target G₀(B) | Fejér-kernel pair energy, spectrally equivalent to β |
| mixed history action A_B (PA4); PL-A; historical metric F_B (HR-03); B⁻¹ΣT_{j,11} (DU-04); winding action F_B(W) (WC-04) | Prefix-sum (inverse temporal difference) quadratic form of the folded feature sequence |
| recursive defect D_I (HR-05); signed mixed stress T₁₂ (DU-04); corner source d (DY-06); radial cross term U(2r)−U(r) (LR/MR) | Polarization cross term between adjacent windows |
| selected integer winding word w_B (WC-03); AS-08/TD-04 endpoint word | Block of hexadecimal digits of π |
| virtual reservoir / virtual current T_n (WC, HR-01, OB-41, DU-01) | BBP tail Σ16^{−j}r(n+j) |
| bright / dark current (HI, DO) | Fejér-filtered near-resonance count / its complement (≈ full action) |
| Oily chart metric (DU-02b, EI-04) | Hessian of a log-partition function (Fisher information of the tilted family) |
| Galois-unit / common-null / winding-word / origin-digit / UK-1 character references | Reference ensembles, all with i.i.d.-uniform means |
| "Pascal" (three senses) | PA2: Lucas bits of the hex digit; PL-04/AR/WC: Boolean ANOVA lattice over prime labels; VA-03/DY-01/MA-01: binomial dimension counts |

## 5. Gaps, circularities, recommended destinations

- **No circularity found.** Each packet keeps the selected target OPEN.
- **Unpaid upstream premises:** TR-04, AS-08, TD-04, TR-05, LC-01..04 (main), UK-1 (main), and CA-09/10 (cited by DU-02b/EI-05; not found as headings in the stack — only referenced).
- **Recommended destinations** (given per record in claims.jsonl):
  - Fold IP-03/05 into the main proof-spine companion, citing OB-01/58.
  - Collect the "reference ensemble" lemmas (PL-03, VA-05, AR-04, WC-06/07, HR-05/06, OB-02/03/16/17/47) into one chapter with the collapse theorems (VA-04, OB-56).
  - Register the hostile controls in one table.
  - Move DY/MA/HI-05/DO-06 to a physics-analogy appendix.

## 6. Counts

- Packets examined: 14 (13 stack + #933). All 13 stack MANUSCRIPTs (pascalis: README) read in full. #933: THEOREMS.md and OB-44..47 and OB-58 read in full; other OBs at statement level.
- Claims: 162. Audited status:

| Audited status | Count |
|---|---|
| ORIGINAL_PROVED | 93 |
| CLASSICAL | 21 |
| UNCHECKED | 15 |
| CONJECTURE | 11 |
| CONDITIONAL | 9 |
| PHYSICAL_INTERPRETATION | 8 |
| EXACT_FINITE_CERTIFICATE | 2 |
| IMPORTED | 2 |
| REDISCOVERY | 1 |

- Edges: 109, including 9 bridge edges, 7 of them into MR-04.
- Rechecks: 96 records carry independently_rechecked = true. About 25 of these are script-backed exact or float rechecks; the rest are hand re-derivations of constants and identities, and recheck_notes says which is which.
- Not done: no repository tests or probes were run, and the finite receipts (EI-04b 6544-member certificate, PL-OBS B=32/64) were read but not reproduced.
